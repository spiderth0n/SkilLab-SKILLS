"""skill-tuner: tune a failing skill until its scorecard passes, without touching the rubric.

The loop is the one proven on the storytelling import:
  * content variants: the discovery pipeline's deterministic rewrites (output contract, length budget,
    do-the-task rule, plain labels), then bounded "full example reply" blocks built from the skill's own
    example output (a fixed reply shape that ends with the line "Next options:" and three numbered options);
  * a variant counts as passing only when its scorecard passes (min across seeds 42/43/44, alone and chained,
    >= threshold) and it passes again on a second verification run;
  * it stops as soon as a variant is verified, or after PLATEAU (6) iterations without a new best score.

It NEVER changes the rubric, the judge, the model or the seeds. The input skill folder is not modified: the
tuned copy is written to the output folder.

    python -m tools.discovery tune-skill poet --threshold 80 --chain-with narrative --out tuned/poet
    python -m tools.discovery tune-skill poet --model fake --json

Python:  from tuner import tune_skill
"""

from __future__ import annotations

import hashlib
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(HERE), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

import scorecard as SC  # noqa: E402
import topic as T  # noqa: E402

PLATEAU = 6
BLOCK_MARK = "<!-- skill-tuner: bounded example reply -->"
VERIFY_RUNS = 2
FENCE = "(?:~~~|" + chr(96) * 3 + ")"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def example_reply(skill_md: str) -> str | None:
    """The skill's own example output block, if it has one."""
    m = re.search(r"^## Example output.*?^" + FENCE + r"[^\n]*\n(.*?)^" + FENCE, skill_md, re.M | re.S)
    return m.group(1).strip() if m else None


def bounded_block(skill_md: str, words: int = 220) -> str:
    """A bounded full-example-reply block: fixed shape, length budget, ends with Next options."""
    q = T.BT
    lines = [BLOCK_MARK,
             "**OUTPUT RULE: every reply starts with " + q + "Summary:" + q + " and ends with the line " + q +
             "Next options:" + q + " followed by three numbered choices. Always write that last " + q +
             "Next options:" + q + " line. Do the task the user asked for and write the result itself, not advice "
             "or a plan. Keep the reply under %d words and never repeat a line.**" % words]
    ex = example_reply(skill_md)
    if ex and not re.search(r"next\s+options", ex, re.I):
        ex = ex.rstrip() + "\nNext options:\n1. Refine this result\n2. Try another input\n3. Show the assumptions"
    if not ex:
        ex = "\n".join(["Summary: <one sentence that answers the request>", "Draft:",
                        "<the result the user asked for>", "Assumptions: <one sentence>", "Next options:",
                        "1. <option>", "2. <option>", "3. <option>"])
    lines += ["", "Write the reply in exactly this shape:", "", "~~~text", ex, "~~~"]
    return "\n".join(lines) + "\n"


def variants(skill_md: str) -> list[tuple[str, str]]:
    """Ordered (name, block) variants. Content variants first, then bounded example-reply blocks."""
    tv = T.tune_variants()
    out = list(tv)
    out.append(("bounded-example", bounded_block(skill_md, 220)))
    out.append(("bounded-example-short", bounded_block(skill_md, 150)))
    contract = dict(tv)["contract+length+do-task"]
    out.append(("contract+bounded-example", contract + "\n" + bounded_block(skill_md, 220)))
    return out


def _strip_blocks(text: str) -> str:
    """Remove blocks this tuner or the pipeline inserted earlier, so variants do not stack."""
    for mark in (BLOCK_MARK, T.CONTRACT_MARK):
        while mark in text:
            start = text.index(mark)
            rest = text[start + len(mark):]
            m = re.search(r"^(> |## |# )", rest, re.M)
            end = start + len(mark) + (m.start() if m else len(rest))
            text = text[:start] + text[end:]
    return text


def apply(original: str, block: str) -> str:
    return T.apply_variant(_strip_blocks(original), block)


def _best_score(card: dict) -> float:
    vals = [card["alone"]["min"]]
    if card.get("chained"):
        vals.append(card["chained"]["min"])
    return min(vals)


def tune_skill(skill, card: dict | None = None, threshold: float = SC.DEFAULT_THRESHOLD,
               partner: str | None = SC.DEFAULT_PARTNER, rubric=None, rubric_id: str | None = None,
               out=None, gen: dict | None = None, model: str = T.MODEL, plateau: int = PLATEAU,
               verify_runs: int = VERIFY_RUNS, score_fn=None, log=print) -> dict:
    """Tune a skill on a copy. Returns before/after scorecards, the history and the tuned folder."""
    src = SC.find_skill(skill)
    rub = SC.find_rubric(src, rubric, rubric_id)
    rub_hash = _sha(rub)
    if gen is None:
        gen = T.gen_settings(SC.category_of(src))
    threshold = float(threshold)
    score = score_fn or (lambda d: SC.scorecard(d, threshold=threshold, partner=partner, rubric=rub, gen=gen,
                                                model=model))
    dest = Path(out) if out else src.parent / (src.name + "-tuned")
    if dest.resolve() == src.resolve():
        raise ValueError("output folder must differ from the skill folder")
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest)
    md = dest / "SKILL.md"
    original = md.read_text(encoding="utf-8")

    before = card or score(dest)
    history = [{"iteration": 0, "variant": "original", "score": _best_score(before),
                "alone_min": before["alone"]["min"],
                "chained_min": before["chained"]["min"] if before.get("chained") else None,
                "passed": before["passed"], "failures": [f["reason"] for f in before["failures"]]}]
    best = {"score": _best_score(before), "text": original, "card": before, "variant": "original"}
    verified = bool(before["passed"])
    since_best, it = 0, 0
    if not verified:
        for name, block in variants(original):
            if since_best >= plateau:
                break
            it += 1
            md.write_text(apply(original, block), encoding="utf-8", newline="\n")
            c = score(dest)
            s = _best_score(c)
            row = {"iteration": it, "variant": name, "score": s, "alone_min": c["alone"]["min"],
                   "chained_min": c["chained"]["min"] if c.get("chained") else None, "passed": c["passed"],
                   "failures": [f["reason"] for f in c["failures"]]}
            history.append(row)
            log("  tune %s iter %d %s: alone min %.2f chained min %s %s" % (
                src.name, it, name, c["alone"]["min"], row["chained_min"], "PASS" if c["passed"] else ""))
            if c["passed"]:
                ok = True
                for _k in range(1, verify_runs):
                    again = score(dest)
                    row.setdefault("verify", []).append({
                        "alone_min": again["alone"]["min"],
                        "chained_min": again["chained"]["min"] if again.get("chained") else None,
                        "passed": again["passed"]})
                    if not again["passed"]:
                        ok = False
                        if _best_score(again) < s:
                            c, s = again, _best_score(again)
                        break
                row["verified"] = ok
                if ok:
                    best = {"score": s, "text": md.read_text(encoding="utf-8"), "card": c, "variant": name}
                    verified = True
                    break
                row["passed"] = False
            if not verified:
                if s > best["score"]:
                    best = {"score": s, "text": md.read_text(encoding="utf-8"), "card": c, "variant": name}
                    since_best = 0
                else:
                    since_best += 1
    md.write_text(best["text"], encoding="utf-8", newline="\n")
    after = best["card"]
    if _sha(rub) != rub_hash:
        raise RuntimeError("rubric changed during tuning; this must never happen")
    result = {
        "skill": src.name, "threshold": threshold, "partner": partner, "tuned_path": str(dest),
        "passed": verified, "variant": best["variant"], "iterations": it,
        "plateaued": (not verified) and since_best >= plateau,
        "before": SC.compact(before), "after": SC.compact(after), "history": history,
        "rubric_sha256": rub_hash, "rubric_unchanged": True,
        "fixed": {"model": model, "judge": "same as model", "seeds": list(SC.SEEDS), "rubric": str(rub)},
    }
    result["next_options"] = (["Import the tuned skill", "Show the tuned SKILL.md", "Tune another skill"] if verified
                              else ["Keep it pending and review the history",
                                    "Add a skill-specific bounded example reply", "Tune another skill"])
    return result


def render(res: dict) -> str:
    b, a = res["before"], res["after"]

    def mins(c):
        return "alone min %.2f%s" % (c["alone"]["min"],
                                     ", chained min %.2f" % c["chained"]["min"] if c["chained"] else "")
    lines = ["Summary: %s %s tuning (variant %s, %d iterations)." % (
        res["skill"], "passes after" if res["passed"] else "still fails after", res["variant"], res["iterations"]),
        "Before: %s -> %s" % (mins(b), "pass" if b["passed"] else "fail"),
        "After: %s -> %s" % (mins(a), "pass" if a["passed"] else "fail"),
        "Threshold: %g. Rubric, judge, model and seeds unchanged." % res["threshold"],
        "Tuned skill: %s" % res["tuned_path"]]
    if res["plateaued"]:
        lines.append("Stopped after %d iterations without a new best score." % PLATEAU)
    lines.append("Next options:")
    lines += ["%d. %s" % (i, o) for i, o in enumerate(res["next_options"], 1)]
    return "\n".join(lines)
