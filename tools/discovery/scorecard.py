"""skill-scorecard: score any skill with QG alone and chained, and report a scorecard.

The scorecard runs the same QG protocol as `skillab-test qg` and the discovery pipeline: model
ollama:qwen2.5:1.5b, the same model as judge, temperature 0, seeds 42/43/44 (3 samples), max_tokens 768
unless the category has its own limit. The skill is scored alone and chained after a partner skill, with
the skill's own rubric. The rubric, judge, model and seeds are never changed here.

Pass rule: the MIN across seeds, alone AND chained, is at least the threshold (default 100, e.g. 80).

    python -m tools.discovery scorecard poet --threshold 80 --chain-with narrative
    python -m tools.discovery scorecard skills/handy/creative-writing/poet --model fake --json

Python:  from scorecard import scorecard
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(HERE), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

import topic as T  # noqa: E402

DEFAULT_THRESHOLD = 100.0
DEFAULT_PARTNER = "pii-scrubber"
SEEDS = (42, 43, 44)
REASONS = ("off-task", "truncation or looping", "missing Next options")


def find_skill(ref: str | Path) -> Path:
    """A skill folder path, or a skill id looked up in the catalog."""
    p = Path(ref)
    if p.is_dir() and (p / "SKILL.md").is_file():
        return p.resolve()
    if p.is_file() and p.name == "SKILL.md":
        return p.resolve().parent
    found = T._skill_dir(str(ref))
    if found is None:
        raise FileNotFoundError("no skill folder or catalog id %r" % ref)
    return found


def find_rubric(skill_dir: Path, rubric: str | Path | None = None, rubric_id: str | None = None) -> Path:
    if rubric:
        r = Path(rubric)
        if not r.is_file():
            raise FileNotFoundError("rubric not found: %s" % r)
        return r
    r = ROOT / "evals" / "rubrics" / ((rubric_id or skill_dir.name) + ".yaml")
    if not r.is_file():
        raise FileNotFoundError("rubric not found: %s (pass rubric=...)" % r)
    return r


def category_of(skill_dir: Path) -> str | None:
    try:
        return skill_dir.parent.name
    except Exception:  # noqa: BLE001
        return None


def _samples(res: dict) -> list[dict]:
    out = []
    for inp in res.get("inputs", []):
        for smp in inp.get("samples", [inp]):
            out.append({"input": inp.get("input"), "seed": smp.get("seed"), "score": smp.get("score"),
                        "output": smp.get("output") or "",
                        "failed_checks": [{"id": c.get("id"), "kind": c.get("kind"), "detail": c.get("detail")}
                                          for c in smp.get("checks", []) if not c.get("passed")]})
    return out


def _looping(text: str) -> bool:
    lines = [ln.strip() for ln in text.splitlines() if len(ln.strip()) > 12]
    if not lines:
        return False
    counts: dict[str, int] = {}
    for ln in lines:
        counts[ln] = counts.get(ln, 0) + 1
    if max(counts.values()) >= 3:
        return True
    # a repeated block: the same 3 consecutive lines twice
    grams = [tuple(lines[i:i + 3]) for i in range(len(lines) - 2)]
    return len(grams) != len(set(grams)) and len(grams) > 3


def diagnose(sample: dict, max_tokens: int) -> list[str]:
    """Failure reasons for one reply: off-task, truncation or looping, missing Next options."""
    if not sample["failed_checks"] and (sample.get("score") or 0) >= 100:
        return []
    out = sample["output"]
    reasons = []
    failed = sample["failed_checks"]
    content_fail = [c for c in failed if c["id"] not in ("next-options", "summary-line")
                    and "next" not in str(c["id"])]
    if any(c["kind"] == "judge" for c in failed) or content_fail:
        reasons.append("off-task")
    words = len(out.split())
    if words >= 0.75 * max_tokens or _looping(out):
        reasons.append("truncation or looping")
    if not re.search(r"next\s+options", out, re.I):
        reasons.append("missing Next options")
    if not reasons and failed:
        reasons.append("off-task")
    return reasons


def _mode(skill_dir: Path, rubric: Path, partner: str | None, gen: dict, model_spec: str) -> dict:
    from skillab_test import golden as g

    model = g.make_model(model_spec)
    judge = g.make_judge(None, model, gen)
    rub = g.load_rubric(rubric)
    if partner is None:
        res = g.run_skill(rub, skill_dir, model, judge, gen)
    else:
        partner_md = next((ROOT / "skills").rglob(partner + "/SKILL.md"), None)
        if partner_md is None:
            raise FileNotFoundError("partner skill %r not found" % partner)
        first = partner_md.read_text(encoding="utf-8").split("---", 2)[2].strip()
        parts = (skill_dir / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
        head, body = parts[1], parts[2].strip()
        wrapper = ("You run two skills in order on the user's request. Step 1, %s: apply the first skill below; if the "
                   "request has nothing for it to change, keep the request as it is. Step 2, %s: apply the second skill "
                   "to the result of step 1 and write the final answer in the second skill's output shape.\n\n"
                   "--- STEP 1: %s ---\n\n%s\n\n--- STEP 2: %s ---\n\n%s\n")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / skill_dir.name
            folder.mkdir()
            (folder / "SKILL.md").write_text("---" + head + "---\n" + wrapper % (
                partner, skill_dir.name, partner, first, skill_dir.name, body), encoding="utf-8")
            res = g.run_skill(rub, folder, model, judge, gen)
    samples = _samples(res)
    per_seed: dict[str, float | None] = {}
    for s in SEEDS:
        vals = [x["score"] for x in samples if x["seed"] == s and x["score"] is not None]
        per_seed[str(s)] = round(sum(vals) / len(vals), 2) if vals else None
    scores = [x["score"] for x in samples if x["score"] is not None]
    limit = int(gen.get("max_tokens", T.DEFAULT_MAX_TOKENS))
    for x in samples:
        x["reasons"] = diagnose(x, limit) if (x["score"] is None or x["score"] < 100) else []
        x["words"] = len(x["output"].split())
    return {"score": round(float(res.get("score", 0.0)), 2),
            "mean": round(float(res.get("score", 0.0)), 2),
            "max_words": max([x["words"] for x in samples] or [0]),
            "min": min(scores) if scores else 0.0,
            "per_seed": per_seed,
            "samples": samples}


def scorecard(skill: str | Path, threshold: float = DEFAULT_THRESHOLD, partner: str | None = DEFAULT_PARTNER,
              rubric: str | Path | None = None, rubric_id: str | None = None, gen: dict | None = None,
              model: str = T.MODEL, category: str | None = None, keep_outputs: bool = False) -> dict:
    """Score one skill alone and chained; returns the scorecard dict."""
    d = find_skill(skill)
    rub = find_rubric(d, rubric, rubric_id)
    if gen is None:
        gen = T.gen_settings(category or category_of(d))
    gen = dict(gen)
    alone = _mode(d, rub, None, gen, model)
    chained = _mode(d, rub, partner, gen, model) if partner else None
    threshold = float(threshold)
    a_ok = alone["min"] >= threshold
    c_ok = chained is None or chained["min"] >= threshold
    reasons: dict[str, list[str]] = {}
    for label, m in (("alone", alone), ("chained", chained)):
        if m is None:
            continue
        for x in m["samples"]:
            if x["score"] is None or x["score"] < threshold or x["reasons"]:
                for r in x["reasons"]:
                    reasons.setdefault(r, []).append("%s seed %s" % (label, x["seed"]))
    failures = [{"reason": r, "where": sorted(set(reasons[r]))} for r in REASONS if r in reasons]
    passed = a_ok and c_ok
    if not keep_outputs:
        for m in (alone, chained):
            if m:
                for x in m["samples"]:
                    x.pop("output", None)
    card = {
        "skill": d.name, "path": str(d), "rubric": str(rub), "threshold": threshold, "partner": partner,
        "model": model, "generation": gen, "pass_rule": "min across seeds 42/43/44, alone and chained, >= threshold",
        "alone": alone, "chained": chained, "passed": passed,
        "alone_pass": a_ok, "chained_pass": c_ok,
        "failures": failures if not passed else [],
        "next_options": next_options(passed, failures),
    }
    return card


def next_options(passed: bool, failures: list[dict]) -> list[str]:
    if passed:
        return ["Import or keep the skill", "Score another skill", "Raise the threshold and score again"]
    opts = ["Tune it with skill-tuner", "Show the failing replies", "Score another skill"]
    if any(f["reason"] == "truncation or looping" for f in failures):
        opts[1] = "Check the length limit and repeated lines in the failing replies"
    return opts


def _fmt_mode(label: str, m: dict | None, threshold: float) -> list[str]:
    if m is None:
        return []
    seeds = ", ".join("%s: %s" % (k, v) for k, v in m["per_seed"].items())
    return ["%s: min %.2f, mean %.2f, per seed {%s} -> %s" % (
        label, m["min"], m["mean"], seeds, "pass" if m["min"] >= threshold else "fail")]


def render(card: dict) -> str:
    th = card["threshold"]
    lines = ["Summary: %s %s the scorecard at threshold %g (alone min %.2f%s)." % (
        card["skill"], "passes" if card["passed"] else "fails", th, card["alone"]["min"],
        ", chained min %.2f" % card["chained"]["min"] if card["chained"] else "")]
    lines += _fmt_mode("Alone", card["alone"], th)
    lines += _fmt_mode("Chained after %s" % card["partner"], card["chained"], th)
    lines.append("Result: %s" % ("PASS" if card["passed"] else "FAIL"))
    if card["failures"]:
        lines.append("Failure reasons:")
        lines += ["- %s (%s)" % (f["reason"], ", ".join(f["where"])) for f in card["failures"]]
    elif not card["passed"]:
        lines.append("Failure reasons: score below the threshold")
    lines.append("Next options:")
    lines += ["%d. %s" % (i, o) for i, o in enumerate(card["next_options"], 1)]
    return "\n".join(lines)


def compact(card: dict) -> dict:
    """Small view used inside tuner and pipeline reports."""
    def m(x):
        return None if x is None else {"min": x["min"], "mean": x["mean"], "per_seed": x["per_seed"]}
    return {"skill": card["skill"], "threshold": card["threshold"], "passed": card["passed"],
            "alone": m(card["alone"]), "chained": m(card["chained"]), "failures": card["failures"]}


def dumps(obj) -> str:
    return json.dumps(obj, indent=1, ensure_ascii=False, default=str)
