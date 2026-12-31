"""The 2 AM IST nightly run: discovery + three-filter chain + one pull request, plus the full-library sweep.

Order for every discovered candidate skill (strict):
  1. MalSkill   - malicious: stop, own issue for the owner
  2. Sanity     - structure, valid metadata, coherent purpose, no broken references; failures reported, not built
  3. Build/test - build into the SKILLS format, then the full suite (validate, manifest, ruff, pytest, hub lint +
                  fake model, QG on the new skills with Ollama qwen2.5:1.5b) inside this job
Skills that pass go to ONE pull request on branch discovery/nightly for the owner to review and merge.
Never auto-merged, never imported directly into main.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml
from catalog import ROOT, Catalog
from checks import build_skill, malskill_scan, remove_built, run_cmd, run_suite, sanity_library, sanity_upstream
from discover import fetch_paths, root_extras, skill_folder_paths, slug
from discover import run as discover_run
from github import GitHub
from issues import OWNER, IssueTracker

PR_BRANCH = "discovery/nightly"
MAX_NEW_SKILLS = 50          # per run; the rest stay candidates for later nights
MAX_ATTEMPTS = 150          # candidate skills put through the chain per run
MAX_CLONE_BYTES = 1024**3   # total clone data per run


def ist_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30)))


def git(*args: str, check: bool = True) -> str:
    res = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and res.returncode:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), res.stderr.strip()))
    return res.stdout.strip()


# ------------------------------------------------------------------------------ quarantine
def quarantine_entries() -> list[dict]:
    try:
        import skillab_malskill

        return list(skillab_malskill.list_quarantine(ROOT))
    except Exception:  # noqa: BLE001
        p = ROOT / "_quarantine" / "quarantine.json"
        if p.is_file():
            return json.loads(p.read_text(encoding="utf-8")).get("entries", [])
        return []


def in_quarantine(skill_id: str, skill_md: str | None, entries: list[dict]) -> bool:
    try:
        import skillab_malskill

        fp = skillab_malskill.body_fingerprint(skill_md) if skill_md else None
    except Exception:  # noqa: BLE001
        fp = None
    for e in entries:
        if skill_id and e.get("id") == skill_id:
            return True
        if fp and fp == e.get("original_body_sha256"):
            return True
    return False


def source_repo_of(skill_dir: Path) -> str:
    sy = skill_dir / "skill.yaml"
    if sy.is_file():
        try:
            src = (yaml.safe_load(sy.read_text(encoding="utf-8")) or {}).get("source") or {}
            return str(src.get("repo") or "")
        except yaml.YAMLError:
            return ""
    return ""


# ------------------------------------------------------------------------------ sweep
def sweep() -> dict:
    """Sanity + MalSkill on ALL skills in the library."""
    from skilllib import skill_dirs

    entries = quarantine_entries()
    res = {"skills": 0, "malicious": [], "suspicious": [], "sanity_failed": [], "quarantined": []}
    for d in skill_dirs():
        res["skills"] += 1
        sid = d.name
        errs = sanity_library(d)
        if errs:
            res["sanity_failed"].append({"skill": sid, "path": d.relative_to(ROOT).as_posix(), "errors": errs[:5]})
        scan = malskill_scan(d)
        if scan["verdict"] == "safe":
            continue
        item = {"skill": sid, "path": d.relative_to(ROOT).as_posix(), "source_repo": source_repo_of(d),
                "sha256": scan["sha256"], "scan": scan, "origin": "nightly full-library sweep"}
        md = (d / "SKILL.md").read_text(encoding="utf-8", errors="replace") if (d / "SKILL.md").is_file() else None
        if in_quarantine(sid, md, entries):
            res["quarantined"].append(item)
        elif scan["verdict"] == "malicious":
            res["malicious"].append(item)
        else:
            res["suspicious"].append(item)
    for q in entries:
        if not any(i["skill"] == q.get("id") for i in res["quarantined"]):
            res["quarantined"].append({"skill": q.get("id"), "path": q.get("quarantine_path", "_quarantine"),
                                       "source_repo": "", "note": "in the quarantine registry"})
    return res


def sweep_text(res: dict) -> str:
    return "sweep: %d skills, %d malicious, %d suspicious, %d failed sanity, %d quarantined" % (
        res["skills"], len(res["malicious"]), len(res["suspicious"]), len(res["sanity_failed"]), len(res["quarantined"]))


# ------------------------------------------------------------------------------ discovery chain
class Chain:
    """Runs the three filters over candidate skills, repo by repo, within the per-run caps."""

    def __init__(self, cat: Catalog, tracker: IssueTracker, quarantine: list[dict], max_skills: int) -> None:
        self.cat, self.tracker, self.quarantine = cat, tracker, quarantine
        self.max_skills = max_skills
        self.taken: set[str] = set()
        self.attempted = 0
        self.stages = {"malskill_flagged": [], "malskill_suspicious": [], "sanity_failed": [], "build_failed": [],
                       "built": [], "passed": [], "deferred": [], "quarantined": []}

    def full(self) -> bool:
        return len(self.stages["built"]) >= self.max_skills or self.attempted >= MAX_ATTEMPTS

    def visit(self, cand: dict, clone: Path, tree: list[tuple[str, int]]) -> None:
        paths = dict(tree)
        for skill in cand["skills"]:
            label = {"skill": skill["name"], "repo": cand["repo"], "path": skill["path"],
                     "url": "%s/blob/%s/%s" % (cand["url"], cand.get("commit", "HEAD"), skill["path"])}
            if self.full():
                self.stages["deferred"].append(label)
                continue
            self.attempted += 1
            # fetch this skill's whole folder for MalSkill (scripts included) and for the build
            fetch_paths(clone, [p for p, _ in tree if (clone / p).is_file()] + skill_folder_paths(tree, skill["path"])
                        + root_extras(tree))
            folder = clone / skill["dir"] if skill["dir"] else clone / skill["path"]
            # (a) MalSkill
            scan = malskill_scan(folder)
            if scan["verdict"] == "malicious":
                flag = {**label, "source_repo": cand["repo"], "sha256": scan["sha256"], "scan": scan,
                        "origin": "nightly discovery"}
                md_file = clone / skill["path"]
                md = md_file.read_text(encoding="utf-8", errors="replace") if md_file.is_file() else None
                if in_quarantine(skill["name"], md, self.quarantine):
                    self.stages["quarantined"].append(flag)
                else:
                    flag["issue"] = self.tracker.flag(flag)  # immediately, its own issue
                    self.stages["malskill_flagged"].append(flag)
                continue
            if scan["verdict"] == "suspicious":
                self.stages["malskill_suspicious"].append({**label, "reason": scan["reason"], "score": scan["score"]})
            # (b) sanity
            errs = sanity_upstream(clone / skill["path"], clone, set(paths))
            if errs:
                self.stages["sanity_failed"].append({**label, "errors": errs})
                continue
            # (c) build (the suite runs once, after all builds)
            sid = self.cat.unique_id(slug(skill["name"]) or slug(Path(skill["path"]).parent.name), cand["repo"], self.taken)
            try:
                dest = build_skill(clone, tree, cand, skill, sid)
            except Exception as exc:  # noqa: BLE001  (MalSkillBlocked from write_skill lands here too)
                self.stages["build_failed"].append({**label, "id": sid, "errors": ["%s: %s" % (type(exc).__name__, exc)]})
                continue
            self.taken.add(sid)
            self.stages["built"].append({**label, "id": sid, "dest": dest.relative_to(ROOT).as_posix() if dest.is_relative_to(ROOT) else dest.as_posix(),
                                         "_dest": dest})


ATTRIB_HEAD = "\n## Discovered skills (nightly discovery)\n\n| Source | Commit | Licence | Copyright | Skills |\n| --- | --- | --- | --- | ---: |\n"
ATTRIB_MARK = "## Discovered skills (nightly discovery)"


def update_attributions(passed: list[dict]) -> None:
    """List every new source repo in ATTRIBUTIONS.md (tests/test_licenses.py requires every source repo there)."""
    path = ROOT / "ATTRIBUTIONS.md"
    text = path.read_text(encoding="utf-8")
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8") if (ROOT / "NOTICE").is_file() else ""
    rows: dict[str, list] = {}
    for item in passed:
        rows.setdefault(item["repo"], []).append(item)
    add = []
    for repo, items in sorted(rows.items()):
        if repo in text + notice:
            continue
        url = items[0].get("url", "")
        commit = url.split("/blob/")[1].split("/")[0][:12] if "/blob/" in url else ""
        licenses = set()
        for item in items:
            meta = ROOT / item.get("dest", "missing") / "skill.yaml"
            data = yaml.safe_load(meta.read_text(encoding="utf-8")) if meta.is_file() else {}
            licenses.add((data or {}).get("license", "MIT"))
        license_text = "MIT" if licenses == {"MIT"} else ", ".join(sorted(licenses)) + " (per skill)"
        add.append("| [%s](https://github.com/%s) | %s | %s | %s | %d |\n" % (
            repo, repo, commit, license_text, repo.split("/")[0], len(items)))
    if not add:
        return
    if ATTRIB_MARK not in text:
        text = text.rstrip("\n") + "\n" + ATTRIB_HEAD
    path.write_text(text.rstrip("\n") + "\n" + "".join(add), encoding="utf-8", newline="\n")


def refresh_attributions(passed: list[dict]) -> None:
    """Rewrite the discovery rows in ATTRIBUTIONS.md from the skills that finally passed."""
    path = ROOT / "ATTRIBUTIONS.md"
    text = path.read_text(encoding="utf-8")
    if ATTRIB_MARK in text:
        head, _, rest = text.partition(ATTRIB_MARK)
        lines = rest.split("\n")
        keep = [ln for ln in lines[1:] if not ln.startswith("|")]
        text = head.rstrip("\n") + "\n" + ("\n".join(keep) if any(k.strip() for k in keep) else "")
        path.write_text(text.rstrip("\n") + "\n", encoding="utf-8", newline="\n")
    update_attributions(passed)


def drop(chain: Chain, item: dict, reason: str) -> None:
    remove_built(item["_dest"])
    chain.stages["build_failed"].append({k: v for k, v in item.items() if k != "_dest"} | {"errors": [reason]})
    chain.stages["built"].remove(item)


def _failing_items(chain: Chain, suite: dict) -> dict[int, str]:
    """Built skills named in the failure output of pytest, hub lint / fake model or validate.

    A skill is named by its destination path or source repo. When a failure names none of them (for example a
    library test that pins a fixed count), fall back to the built skill's folder name / id if it appears in the
    output, and to every built skill in the sentinel tier if the failure is about the sentinel tier.
    """
    out: dict[int, str] = {}
    for name in ("pytest", "hub-lint-and-fake-model", "validate", "manifest-check"):
        step = suite["steps"].get(name) or {}
        if step.get("ok", True):
            continue
        tail = step.get("tail", "")
        for i, item in enumerate(chain.stages["built"]):
            if item["dest"] in tail or item["repo"] in tail:
                lines = [ln.strip() for ln in tail.splitlines() if item["dest"] in ln or item["repo"] in ln]
                out[i] = "%s failed: %s" % (name, " ".join(lines)[:300] or name)
        if any(i in out for i in range(len(chain.stages["built"]))):
            continue
        for i, item in enumerate(chain.stages["built"]):
            keys = [k for k in {item.get("id", ""), item["dest"].rstrip("/").rsplit("/", 1)[-1]} if len(k) >= 4]
            if any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(k), tail) for k in keys):
                out[i] = "%s failed and names this skill: %s" % (name, " ".join(tail.split())[-300:])
            elif "sentinel" in tail and "/sentinel/" in item["dest"]:
                out[i] = "%s failed on the sentinel tier, which holds this skill" % name
    return out


def test_built(chain: Chain, golden: bool) -> dict:
    """Run the full suite; drop skills that fail validation, lint, tests or QG, then rerun."""
    import validate

    suite: dict = {"ok": True, "steps": {}, "golden_failed": {}}
    for _round in range(6):
        if not chain.stages["built"]:
            run_cmd([sys.executable, "tools/build_manifest.py"])
            return suite
        for item in list(chain.stages["built"]):
            errs = validate.validate_skill(item["_dest"])
            if errs:
                drop(chain, item, "validate: " + "; ".join(errs[:4]))
        if not chain.stages["built"]:
            continue
        update_attributions(chain.stages["built"])
        run_cmd([sys.executable, "tools/build_manifest.py"])
        ids = [i["id"] for i in chain.stages["built"]]
        suite = run_suite(ids, golden=golden)
        if suite["ok"]:
            break
        dropped = False
        failed = suite["golden_failed"]
        for item in list(chain.stages["built"]):
            if item["id"] in failed:
                drop(chain, item, "qg: " + failed[item["id"]])
                dropped = True
        for i, why in sorted(_failing_items(chain, suite).items(), reverse=True):
            if i < len(chain.stages["built"]):
                drop(chain, chain.stages["built"][i], why)
                dropped = True
        if not dropped:
            for item in list(chain.stages["built"]):
                bad = [n for n, s in suite["steps"].items() if not s["ok"]]
                detail = " | ".join(suite["steps"][n]["tail"][-300:] for n in bad)
                drop(chain, item, "full suite failed (%s): %s" % (", ".join(bad), " ".join(detail.split())[:400]))
            break
    else:
        for item in list(chain.stages["built"]):
            drop(chain, item, "suite still failing after retries")
    chain.stages["passed"] = [{k: v for k, v in i.items() if k != "_dest"} for i in chain.stages["built"]]
    refresh_attributions(chain.stages["passed"])
    run_cmd([sys.executable, "tools/build_manifest.py"])
    return suite


# ------------------------------------------------------------------------------ pull request
def open_pr(gh: GitHub, passed: list[dict], dry_run: bool) -> str:
    if not passed:
        return ""
    if dry_run:
        return "(dry run: no branch pushed, no pull request opened)"
    existing = gh.open_pulls(PR_BRANCH)
    if existing:
        return "open pull request already waiting: %s (not changed)" % existing[0].get("html_url")
    branch = PR_BRANCH
    remote = git("ls-remote", "--heads", "origin", PR_BRANCH, check=False)
    if remote:  # an old branch from a closed PR: use a dated branch, never force-push
        branch = "%s-%s" % (PR_BRANCH, ist_now().strftime("%Y%m%d"))
        if git("ls-remote", "--heads", "origin", branch, check=False):
            return "branch %s already exists on origin; no pull request opened" % branch
    git("checkout", "-q", "-B", branch)
    git("add", "-A", "skills", "licenses", "evals/rubrics", "tools/importers/categories.py", "ATTRIBUTIONS.md", "skills.manifest.json",
        "docs", "README.md")
    if not git("status", "--porcelain"):
        return ""
    git("-c", "user.name=Replin Dev", "-c", "user.email=dev@example.com", "commit", "-q", "-m",
        "Discovery: %d new skills that passed MalSkill, sanity and the full suite" % len(passed))
    git("push", "origin", "HEAD:refs/heads/" + branch)
    body = ["New skills found by the nightly discovery. Each passed, in order, MalSkill, the sanity check and the full "
            "suite (validate, manifest, ruff, pytest, hub lint and fake model, QG).", "",
            "Please review and merge yourself. Nothing is auto-merged.", ""]
    body += ["- `%s` from %s (`%s`)" % (p["id"], p["repo"], p["path"]) for p in passed]
    pr = gh.create_pull("Discovery: %d new skills for review" % len(passed), branch, "main", "\n".join(body))
    gh.assign(pr["number"], [OWNER])
    return pr.get("html_url") or "#%s" % pr.get("number")


# ------------------------------------------------------------------------------ report
def _lst(items: list, fmt) -> list[str]:
    return [fmt(i) for i in items] or ["- none"]


def report_md(disc: dict, chain: Chain, suite: dict, sw: dict, pr_url: str, dry_run: bool, tracker: IssueTracker) -> str:
    st = chain.stages
    L = ["Nightly skill discovery and full-library sweep, %s IST.%s" % (
        ist_now().strftime("%d %b %Y %H:%M"), " **Dry run:** nothing was pushed or opened." if dry_run else ""), "",
         "Chain for every candidate skill: 1. MalSkill, 2. sanity check, 3. build and full suite. "
         "Skills that pass go to one pull request for @%s to merge." % OWNER, "",
         "## 1. Discovery", "",
         "- Catalog: %d skills. Repos seen: %d, cloned: %d, fetched %.1f MB.%s" % (
             disc["catalog_skills"], disc["repos_seen"], disc["repos_cloned"], disc["bytes_fetched"] / 1024**2,
             (" Stopped: %s." % disc["stopped"]) if disc.get("stopped") else ""),
         "- Candidate repos with new skills: %d" % len(disc["candidates"]), ""]
    L += _lst(disc["candidates"], lambda c: "- %s: %d new skills, licence %s%s. %s" % (
        c["url"], c["skill_count"], c["license"], " (confirmed MIT)" if c["license_confirmed"] else "", c["summary"]))
    L += ["", "## 2. Filter chain", "",
          "- Flagged malicious by MalSkill: %d" % len(st["malskill_flagged"])]
    L += ["  - `%s` (%s): %s" % (f["skill"], f["repo"], f["issue"]["issue"]) for f in st["malskill_flagged"]]
    L += ["- Suspicious (MalSkill, not blocked; review): %d" % len(st["malskill_suspicious"])]
    L += ["  - `%s` (%s): %s" % (f["skill"], f["repo"], f["reason"]) for f in st["malskill_suspicious"]]
    L += ["- Failed sanity: %d" % len(st["sanity_failed"])]
    L += ["  - `%s` (%s): %s" % (f["skill"], f["repo"], "; ".join(f["errors"])) for f in st["sanity_failed"]]
    L += ["- Failed build or tests: %d" % len(st["build_failed"])]
    L += ["  - `%s` (%s): %s" % (f.get("id") or f["skill"], f["repo"], "; ".join(f["errors"])) for f in st["build_failed"]]
    L += ["- Passed into the pull request: %d" % len(st["passed"])]
    L += ["  - `%s` from %s" % (f["id"], f["repo"]) for f in st["passed"]]
    L += ["- Pull request: %s" % (pr_url or "none (no skill passed)")]
    L += ["- Carried over to later nights (per-run cap of new skills): %d" % len(st["deferred"])]
    if suite.get("steps"):
        L += ["", "Suite: " + ", ".join("%s %s" % (n, "ok" if s["ok"] else "FAILED") for n, s in suite["steps"].items())]
    L += ["", "## 3. Full-library sweep", "",
          "- Skills swept: %d" % sw["skills"],
          "- Malicious: %d" % len(sw["malicious"])]
    L += ["  - `%s`: %s" % (f["skill"], f["scan"]["reason"]) for f in sw["malicious"]]
    L += ["- Suspicious: %d" % len(sw["suspicious"])]
    L += ["  - `%s`: %s" % (f["skill"], f["scan"]["reason"]) for f in sw["suspicious"]]
    L += ["- Failed sanity: %d" % len(sw["sanity_failed"])]
    L += ["  - `%s`: %s" % (f["skill"], "; ".join(f["errors"])) for f in sw["sanity_failed"][:50]]
    L += ["- Already in quarantine (listed here, not re-issued): %d" % len(sw["quarantined"] + st["quarantined"])]
    L += ["  - `%s`" % f["skill"] for f in sw["quarantined"] + st["quarantined"]]
    if disc.get("errors"):
        L += ["", "## Errors", ""] + ["- " + e for e in disc["errors"][:20]]
    opened = sum(1 for a in tracker.actions if a.get("action") == "opened")
    commented = sum(1 for a in tracker.actions if a.get("action") == "commented")
    L += ["", "Malicious-flag issues: %d newly opened this run; %d existing open issue(s) for an unchanged "
          "re-flag got a comment instead (no duplicates)." % (opened, commented)]
    return "\n".join(L) + "\n"


def run(dry_run: bool = False, max_repos: int = 40, max_skills: int = MAX_NEW_SKILLS, golden: bool = True,
        report_out: Path | None = None, result_out: Path | None = None, gh: GitHub | None = None) -> int:
    max_skills = max(0, min(int(max_skills), MAX_NEW_SKILLS))  # never more than the per-run cap
    gh = gh or GitHub()
    cat = Catalog()
    quarantine = quarantine_entries()
    tracker = IssueTracker(gh, dry_run=dry_run)

    # full-library sweep first, so malicious flags in the library are issued straight away
    sw = sweep()
    for item in sw["malicious"]:
        tracker.flag(item)

    chain = Chain(cat, tracker, quarantine, max_skills)
    day = ist_now().timetuple().tm_yday
    disc = discover_run(max_repos=max_repos, gh=gh, cat=cat, max_bytes=MAX_CLONE_BYTES, visit=chain.visit,
                        rotate=day * max_repos)
    suite = test_built(chain, golden=golden) if chain.stages["built"] else {"ok": True, "steps": {}, "golden_failed": {}}
    pr_url = open_pr(gh, chain.stages["passed"], dry_run)
    if dry_run:  # leave the checkout as it was
        git("checkout", "-q", "--", ".", check=False)
        git("clean", "-fdq", "skills", "licenses", "evals/rubrics", "tools/importers", check=False)
    md = report_md(disc, chain, suite, sw, pr_url, dry_run, tracker)
    print(md)
    if report_out:
        Path(report_out).write_text(md, encoding="utf-8")
    url = tracker.report("Nightly discovery and sweep report, %s" % ist_now().strftime("%d %b %Y"), md)
    print("Report issue: %s" % url)
    if result_out:
        Path(result_out).write_text(json.dumps({
            "dry_run": dry_run, "pr": pr_url, "report": url,
            "stages": {k: [{kk: vv for kk, vv in i.items() if kk != "_dest"} for i in v] for k, v in chain.stages.items()},
            "sweep": sw, "issues": tracker.actions}, indent=2, default=str) + "\n", encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(md)
    return 0
