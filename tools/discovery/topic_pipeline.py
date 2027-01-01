"""Run the topic-driven discovery pipeline end to end (see topic.py for the stages).

    python -m tools.discovery topic --topic tools/discovery/topics/storytelling.yaml --work /tmp/topic
    python -m tools.discovery topic --topic ... --stage prescreen     # stop after the QG pre-screen ranking
    python -m tools.discovery topic --topic ... --open-pr             # push the branch and open ONE review PR

Python:  from topic_pipeline import run_pipeline
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(HERE), str(ROOT / "tools"), str(ROOT / "tools" / "importers")):
    if p not in sys.path:
        sys.path.insert(0, p)

import topic as T  # noqa: E402
import yaml  # noqa: E402
from catalog import Catalog  # noqa: E402
from checks import malskill_scan  # noqa: E402
from github import GitHub  # noqa: E402
from issues import IssueTracker  # noqa: E402

STAGES = ["search", "dedupe", "licence", "malskill", "convert", "prescreen", "tune", "pr"]
PROTECTED = {"main", "master", "SkilLab-SKILLS-V1", "SkilLabV1"}


def git(*args: str, check: bool = True) -> str:
    res = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and res.returncode:
        raise RuntimeError("git %s: %s" % (" ".join(args), res.stderr.strip()))
    return res.stdout.strip()


def candidate_key(repo: str, path: str) -> str:
    return "%s:%s" % (repo, path)


def gather(spec: dict, gh: GitHub, log=print) -> list[dict]:
    """Stage 1. Saved candidates (replay) or live multi-query search, plus extra sources such as prompt collections."""
    out = []
    if spec["candidates"]:
        for c in spec["candidates"]:
            out.append(dict(c))
    else:
        out = search_topic_live(spec, gh)
    for e in spec.get("extra_sources", []):
        out.append(dict(e))
    for c in out:
        c.setdefault("key", candidate_key(c.get("repo", ""), c.get("path", "")))
    log("stage 1 search: %d candidates" % len(out))
    return out


def search_topic_live(spec: dict, gh: GitHub) -> list[dict]:
    return T.search_topic(spec, gh)


def materialize(c: dict, fetcher: T.Fetcher, cache: Path) -> dict:
    """Load the candidate text (and licence files) from the local cache, a local file, or GitHub pinned to a commit."""
    local_text = None
    if c.get("local") and Path(c["local"]).is_file():
        local_text = Path(c["local"]).read_text(encoding="utf-8", errors="replace")
        c["text"] = local_text
        c.setdefault("commit", "")
        if not c.get("repo") or c.get("license_override") or not c.get("fetch_license", True):
            return c
    repo, path = c["repo"], c["path"]
    ref = c.get("commit") or fetcher.head(repo)
    c["commit"] = ref
    safe = T.slug(repo + "-" + path)
    cached = cache / safe / "SKILL.md"
    if local_text is not None:
        pass
    elif cached.is_file():
        c["text"] = cached.read_text(encoding="utf-8", errors="replace")
    elif local_text is None:
        data = fetcher.file(repo, path, ref)
        c["text"] = data.decode("utf-8", "replace") if data else ""
        cached.parent.mkdir(parents=True, exist_ok=True)
        cached.write_text(c["text"], encoding="utf-8")
    folder = str(Path(path).parent)
    lics = {}
    if folder not in (".", ""):
        for name in T.LICENSE_NAMES:
            lp = cache / safe / ("folder-" + name)
            if lp.is_file():
                lics[name] = lp.read_text(encoding="utf-8", errors="replace")
                continue
            data = fetcher.file(repo, folder + "/" + name, ref)
            if data:
                lics[name] = data.decode("utf-8", "replace")
                lp.write_text(lics[name], encoding="utf-8")
    c["folder_licenses"] = lics
    info = fetcher.repo(repo)
    c["repo_spdx"] = ((info.get("license") or {}).get("spdx_id")) or "none"
    (cache / safe).mkdir(parents=True, exist_ok=True)
    rl = cache / safe / "repo-LICENSE"
    if rl.is_file():
        c["repo_license_text"] = rl.read_text(encoding="utf-8", errors="replace")
    else:
        text = None
        for name in T.LICENSE_NAMES:
            data = fetcher.file(repo, name, ref)
            if data:
                text = data.decode("utf-8", "replace")
                break
        c["repo_license_text"] = text
        rl.write_text(text or "", encoding="utf-8")
    return c


def run_pipeline(topic_path: Path, work: Path, stage: str = "tune", max_candidates: int = 60, open_pr: bool = False,
                 dry_run: bool = False, log=print, qg_threshold: float | None = None) -> dict:
    spec = T.load_topic(topic_path)
    threshold = float(qg_threshold if qg_threshold is not None else spec["qg_threshold"])
    spec.setdefault("extra_sources", [])
    work.mkdir(parents=True, exist_ok=True)
    cache = work / "cache"
    cache.mkdir(exist_ok=True)
    gh = GitHub()
    fetcher = T.Fetcher(gh)
    tracker = IssueTracker(gh, dry_run=dry_run or not open_pr)
    report: dict = {"topic": spec["topic"], "qg_threshold": threshold, "stages": {}, "skills": []}
    stop_at = STAGES.index(stage)

    cands = gather(spec, gh, log)[:max_candidates]
    for c in cands:
        if not c.get("text"):
            materialize(c, fetcher, cache)
        c.setdefault("folder_licenses", {})
        fm = T.frontmatter(c["text"])
        c["name"] = str(fm.get("name") or Path(c.get("path", c["key"])).parent.name or c["key"])
        c["description"] = T.skill_description(c["text"]) or " ".join(str(c.get("summary", "")).split())
    report["stages"]["search"] = [{"key": c["key"], "name": c["name"]} for c in cands]
    if stop_at < 1:
        return report

    # 2. dedupe
    cat = Catalog()
    sim = T.SimilarityIndex()
    kept = []
    dupes = []
    for c in cands:
        why = None
        if c.get("repo") and c.get("path"):
            why = cat.duplicate(c["text"], c["repo"], c["path"])
        else:
            why = cat.duplicate(c["text"])
        meta = spec["skills"].get(c["key"], {})
        sid = meta.get("id") or T.slug(c["name"])
        if not why and sid in cat.ids:
            why = "same id as %s" % sid
        if not why:
            why = sim.similar(sid, meta.get("description") or c["description"])
        if why and not meta.get("keep"):
            dupes.append({"key": c["key"], "reason": why})
            continue
        sim.add(sid, meta.get("description") or c["description"])
        c["sid"] = sid
        kept.append(c)
    report["stages"]["dedupe"] = {"kept": len(kept), "duplicates": dupes}
    log("stage 2 dedupe: %d kept, %d duplicates" % (len(kept), len(dupes)))
    if stop_at < 2:
        return report

    # 3. licence (routing, not rejection)
    lic_rows = []
    for c in kept:
        if c.get("license_override"):
            res = {"license": c["license_override"], "basis": "source collection licence",
                   "permissive": c["license_override"] in T.PERMISSIVE}
            res["route"] = "import" if res["permissive"] else "clean-room"
        else:
            res = T.resolve_candidate_license(c["text"], c.get("folder_licenses") or {}, c.get("repo_spdx", "none"),
                                              c.get("repo_license_text"))
        c.update({"license": res["license"], "license_basis": res["basis"], "route": res["route"]})
        lic_rows.append({"key": c["key"], **res})
    report["stages"]["licence"] = lic_rows
    log("stage 3 licence: %d import, %d clean-room" % (sum(r["route"] == "import" for r in lic_rows),
                                                     sum(r["route"] == "clean-room" for r in lic_rows)))
    if stop_at < 3:
        return report

    # 4. MalSkill
    flagged, suspicious = [], []
    scanned = []
    for c in kept:
        d = cache / T.slug(c["key"])
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(c["text"], encoding="utf-8")
        scan = malskill_scan(d)
        c["malskill"] = {"verdict": scan["verdict"], "score": scan["score"], "reason": scan["reason"]}
        if scan["verdict"] == "malicious":
            flag = {"skill": c["name"], "source_repo": c.get("repo", ""), "sha256": scan["sha256"], "scan": scan,
                    "origin": "topic discovery (%s)" % spec["topic"]}
            flag["issue"] = tracker.flag(flag)
            flagged.append({"key": c["key"], "issue": flag["issue"]})
            continue
        if scan["verdict"] == "suspicious":
            suspicious.append({"key": c["key"], "reason": scan["reason"]})
        scanned.append(c)
    report["stages"]["malskill"] = {"flagged": flagged, "suspicious": suspicious}
    log("stage 4 MalSkill: %d flagged, %d suspicious" % (len(flagged), len(suspicious)))
    if stop_at < 4:
        return report

    # 5. convert
    built = []
    convert_failed = []
    taken: set[str] = set()
    for c in scanned:
        sid = cat.unique_id(c["sid"], c.get("repo", "skillab"), taken)
        if c["route"] == "import":
            folder = str(Path(c["path"]).parent)
            url = ("https://github.com/%s/tree/%s/%s" % (c["repo"], c["commit"], folder) if folder not in (".", "")
                   else "https://github.com/%s/blob/%s/%s" % (c["repo"], c["commit"], c["path"]))
            if c.get("url"):
                url = c["url"]
            holder = c.get("author") or T.copyright_holder(c.get("repo_license_text"), c["repo"].split("/")[0])
            c["source"] = {"repo": c["repo"], "url": url, "path": c["path"], "commit": str(c.get("commit", ""))[:12],
                           "license": c["license"], "author": holder}
        if c["route"] == "import":
            lic_path = ROOT / "licenses" / ("%s-%s.txt" % (c["source"]["repo"].replace("/", "__"), c["license"]))
            if not lic_path.is_file():
                own = c.get("folder_licenses") or {}
                text = next(iter(own.values()), None) or c.get("repo_license_text")
                if text:
                    lic_path.write_text(text, encoding="utf-8", newline="\n")
        try:
            dest = T.convert(c, spec, sid)
        except Exception as exc:  # noqa: BLE001
            convert_failed.append({"key": c["key"], "error": "%s: %s" % (type(exc).__name__, exc)})
            continue
        problems = T.lint_clean(dest)
        if c["route"] == "clean-room":
            chk = T.near_copy((dest / "SKILL.md").read_text(encoding="utf-8"), c["text"])
            c["similarity"] = chk
            if chk["near_copy"]:
                problems.append("clean-room rewrite is a near-copy of the source: %s" % chk)
        if problems:
            shutil.rmtree(dest, ignore_errors=True)
            convert_failed.append({"key": c["key"], "id": sid, "problems": problems})
            continue
        taken.add(sid)
        rubric = ROOT / "evals" / "rubrics" / (sid + ".yaml")
        meta = spec["skills"].get(c["key"], {})
        if not rubric.exists() or meta.get("prompt"):
            write_rubric(dest, rubric, meta.get("prompt"))
        c["dest"] = dest
        c["id"] = sid
        built.append(c)
    report["stages"]["convert"] = {"built": [c["id"] for c in built], "failed": convert_failed}
    log("stage 5 convert: %d built, %d failed" % (len(built), len(convert_failed)))
    subprocess.run([sys.executable, "tools/build_manifest.py"], cwd=ROOT, capture_output=True)
    if stop_at < 5:
        report["built"] = built
        return report

    # 6. pre-screen
    gen = T.gen_settings(spec["category"], spec.get("category_max_tokens"))
    for c in built:
        r = T.qg_score(c["id"], work / ("%s-prescreen.json" % c["id"]), gen)
        c["prescreen"] = r["score"]
        log("  prescreen %s: %.1f" % (c["id"], r["score"]))
    built.sort(key=lambda c: -c["prescreen"])
    report["stages"]["prescreen"] = [{"id": c["id"], "score": c["prescreen"], "route": c["route"]} for c in built]
    if stop_at < 6:
        report["built"] = built
        return report

    # 7. tune: scorecard -> (below the bar) skill-tuner -> re-score; import only if it passes, else pending
    import scorecard as SC
    import tuner as TU

    passed, dropped = [], []
    for c in built:
        rubric = ROOT / "evals" / "rubrics" / (c["id"] + ".yaml")
        partner = spec["chain_with"]
        card = SC.scorecard(c["dest"], threshold=threshold, partner=partner, rubric=rubric, gen=gen)
        log("  scorecard %s: %s alone min %.1f chained min %.1f" % (
            c["id"], "PASS" if card["passed"] else "below bar", card["alone"]["min"],
            (card["chained"] or card["alone"])["min"]))
        if card["passed"]:
            res = {"passed": True, "variant": "original", "iterations": 0, "plateaued": False,
                   "alone": card["alone"], "chained": card["chained"] or card["alone"], "history": [],
                   "truncated": False, "max_tokens": gen.get("max_tokens", T.DEFAULT_MAX_TOKENS)}
            tuned = None
        else:
            tuned = TU.tune_skill(c["dest"], card=card, threshold=threshold, partner=partner, rubric=rubric,
                                  out=work / "tuned" / c["id"], gen=gen, log=log)
            if tuned["passed"]:
                shutil.rmtree(c["dest"])
                shutil.copytree(tuned["tuned_path"], c["dest"])
            final = SC.scorecard(c["dest"], threshold=threshold, partner=partner, rubric=rubric, gen=gen)
            ok = bool(tuned["passed"] and final["passed"])
            limit = gen.get("max_tokens", T.DEFAULT_MAX_TOKENS)
            ch = final["chained"] or final["alone"]
            res = {"passed": ok, "variant": tuned["variant"], "iterations": tuned["iterations"],
                   "plateaued": tuned["plateaued"], "alone": final["alone"], "chained": ch, "history": tuned["history"],
                   "truncated": (not ok) and (final["alone"].get("max_words", 0) >= 0.75 * limit
                                             or ch.get("max_words", 0) >= 0.75 * limit),
                   "max_tokens": limit}
            res["scorecard_before"] = SC.compact(card)
            res["scorecard_after"] = SC.compact(final)
        if card["passed"]:
            res["scorecard_before"] = SC.compact(card)
            res["scorecard_after"] = SC.compact(card)
        row = {"id": c["id"], "key": c["key"], "route": c["route"], "license": c["license"],
               "source": c.get("source") if c["route"] == "import" else None,
               "prescreen": c["prescreen"], **{k: res[k] for k in ("passed", "variant", "iterations", "plateaued")},
               "alone": res["alone"]["score"], "chained": res["chained"]["score"], "history": res["history"],
               "alone_samples": res["alone"].get("samples"), "chained_samples": res["chained"].get("samples"),
               "alone_min": res["alone"].get("min"), "chained_min": res["chained"].get("min"),
               "scorecard_before": res.get("scorecard_before"), "scorecard_after": res.get("scorecard_after"),
               "truncated": res["truncated"], "max_tokens": res["max_tokens"], "threshold": threshold,
               "gap_to_100": round(100 - min(res["alone"]["score"], res["chained"]["score"]), 2)}
        if c.get("similarity"):
            row["similarity"] = c["similarity"]
        if not res["passed"]:
            row["status"] = "pending"
            pend = work / "pending" / c["id"]
            pend.parent.mkdir(parents=True, exist_ok=True)
            if pend.exists():
                shutil.rmtree(pend)
            shutil.move(str(c["dest"]), str(pend))
            if rubric.exists():
                pend_r = work / "pending" / "rubrics"
                pend_r.mkdir(parents=True, exist_ok=True)
                shutil.move(str(rubric), str(pend_r / rubric.name))
        else:
            row["status"] = "pass"
        (passed if res["passed"] else dropped).append(row)
        log("  tune %s: %s alone %.1f chained %.1f" % (c["id"], "PASS" if res["passed"] else "pending",
                                                    res["alone"]["score"], res["chained"]["score"]))
    passed = passed[:T.MAX_PR_SKILLS]
    report["stages"]["tune"] = {"threshold": threshold, "passed": passed, "pending": dropped, "dropped": dropped}
    (work / "scores.md").write_text(scores_table(report), encoding="utf-8")
    subprocess.run([sys.executable, "tools/build_manifest.py"], cwd=ROOT, capture_output=True)
    report["skills"] = passed
    report["next_options"] = pipeline_next_options(passed, dropped)
    report["sources"] = [r["source"] for r in passed if r.get("source")]
    (work / "topic-result.json").write_text(json.dumps(report, indent=1, default=str), encoding="utf-8")
    return report


def pipeline_next_options(passed: list, pending: list) -> list[str]:
    """Conversational next options after the scorecard -> tuner -> re-score stage."""
    opts = []
    if passed:
        opts.append("Open ONE review pull request with the %d passing skill(s) (--open-pr)" % len(passed))
    if pending:
        opts.append("Review the %d pending skill(s) in pending/ and their before/after scorecards" % len(pending))
        opts.append("Add a skill-specific bounded example reply and run: python -m tools.discovery tune-skill <pending skill>")
    opts.append("Score any skill again: python -m tools.discovery scorecard <skill> --threshold <n>")
    return opts[:4]


def scores_table(report: dict) -> str:
    """Markdown table of every tuned skill's final QG scores, for the pull request body."""
    tune = report["stages"].get("tune") or {}
    lines = ["QG threshold for this run: %s (alone and chained, qwen2.5:1.5b, temperature 0, seeds 42/43/44)."
             % report.get("qg_threshold"), "",
             "| skill | route | licence | variant | alone | chained | gap to 100 | iterations | result |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in tune.get("passed", []):
        lines.append("| `%s` | %s | %s | %s | %.1f | %.1f | %.1f | %d | pass |" % (
            r["id"], r["route"], r["license"], r["variant"], r["alone"], r["chained"], r["gap_to_100"], r["iterations"]))
    for r in tune.get("dropped", []):
        lines.append("| `%s` | %s | %s | %s | %.1f | %.1f | %.1f | %d | pending%s |" % (
            r["id"], r["route"], r["license"], r["variant"], r["alone"], r["chained"], r["gap_to_100"], r["iterations"],
            ", truncated" if r.get("truncated") else ""))
    return "\n".join(lines) + "\n"


def write_rubric(dest: Path, rubric: Path, prompt: str | None) -> None:
    from skillab_test.golden import scaffold_rubric

    data = yaml.safe_load(scaffold_rubric(dest))
    if prompt:
        data["inputs"] = [{"id": "core", "prompt": prompt}]
        data["notes"] = "QG rubric for %s. Written once before tuning; never loosened." % dest.name
    rubric.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")


def open_pr(report: dict, branch: str, base: str = "main", dry_run: bool = False, log=print) -> str:
    """Stage 8: commit the passing skills on `branch`, push it and open ONE review pull request into `base`.
    Never merges. Refuses protected branches."""
    from nightly import update_attributions

    if branch in PROTECTED:
        raise RuntimeError("refusing to push to protected branch %s" % branch)
    passed = report.get("skills") or []
    if not passed:
        return "no passing skills; no pull request"
    gh = GitHub()
    imported = [{"repo": s["repo"], "url": s.get("url", "")} for s in report.get("sources", [])]
    update_attributions(imported)
    subprocess.run([sys.executable, "tools/build_manifest.py"], cwd=ROOT, capture_output=True)
    if dry_run:
        return "(dry run: no branch pushed, no pull request opened)"
    existing = gh.open_pulls(branch)
    if existing:
        return "open pull request already waiting: %s (not changed)" % existing[0].get("html_url")
    git("checkout", "-q", "-B", branch)
    git("add", "-A", "skills", "licenses", "evals/rubrics", "tools/importers/categories.py", "ATTRIBUTIONS.md",
        "skills.manifest.json", "docs", "README.md")
    if git("status", "--porcelain"):
        git("-c", "user.name=Replin Dev", "-c", "user.email=dev@example.com", "commit", "-q", "-m",
            "Discovery (%s): %d new skills" % (report["topic"], len(passed)))
    git("push", "origin", "HEAD:refs/heads/" + branch)
    body = "\n".join([
        "Skills found by the topic discovery pipeline for **%s**. Each passed MalSkill, conversion with clean hub lint, "
        "and QG tuning to the threshold below, alone and chained." % report["topic"], "",
        scores_table(report), "Please review and merge yourself. Nothing is auto-merged."])
    pr = gh.create_pull("Discovery (%s): %d new skills for review" % (report["topic"], len(passed)), branch, base, body)
    gh.assign(pr["number"], ["spiderth0n"])
    log("pull request: %s" % pr.get("html_url"))
    return pr.get("html_url") or "#%s" % pr.get("number")
