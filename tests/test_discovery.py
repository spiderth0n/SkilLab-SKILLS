"""Discovery dedupe, the three-filter chain ordering, and malicious-issue deduplication (GitHub API mocked)."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "discovery"))

import catalog  # noqa: E402
import checks  # noqa: E402
import discover  # noqa: E402
import issues  # noqa: E402
import nightly  # noqa: E402

UPSTREAM = """---
name: {name}
description: {desc}
---

# {name}

{body}
"""
BODY = ("Read the quarterly sales notes and group them by region before writing anything.\n\n"
        "Write one short paragraph per region, naming the biggest change and its likely cause.\n\n"
        "Finish with three follow-up questions the reader should ask the regional leads.")


# --------------------------------------------------------------------------- dedupe

def _mk_library(root: Path) -> None:
    d = root / "skills" / "handy" / "writing" / "region-notes"
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(
        "---\nname: region-notes\ndescription: Summarises notes by region. Use when asked.\n---\n\n# Region notes\n\n"
        "## Expert guidance\n\n" + BODY + "\n", encoding="utf-8")
    (d / "skill.yaml").write_text(
        "id: region-notes\nsource:\n  repo: someone/notes-skills\n  path: skills/region-notes/SKILL.md\n", encoding="utf-8")
    (root / "licenses").mkdir()
    upstream = UPSTREAM.format(name="region-notes", desc="Summarises notes by region. Use when asked.", body=BODY)
    (root / "licenses" / "PROVENANCE-batch2.json").write_text(json.dumps(
        {"imported": [{"id": "region-notes", "sha256_upstream": catalog.norm_hash(upstream)}]}), encoding="utf-8")


def test_dedupe_by_content_hash_source_and_lines(tmp_path):
    _mk_library(tmp_path)
    cat = catalog.Catalog(tmp_path)
    assert cat.count == 1 and cat.known_repo("Someone/Notes-Skills")
    upstream = UPSTREAM.format(name="region-notes", desc="Summarises notes by region. Use when asked.", body=BODY)
    assert cat.duplicate(upstream.replace("\n", "\r\n")) == "same content hash"
    assert cat.duplicate("anything", "someone/notes-skills", "skills/region-notes/SKILL.md") == "same source repo and path"
    mirror = UPSTREAM.format(name="regional-notes", desc="Groups notes by region. Use when asked.",
                             body=BODY + "\n\nKeep the tone neutral and factual throughout the summary.")
    assert (cat.duplicate(mirror) or "").startswith("same content as region-notes")
    fresh = UPSTREAM.format(name="tide-tables", desc="Explains tide tables for sailors. Use when asked.",
                            body="Look up the tide table for the harbour and date.\n\nReport high and low water times "
                                 "with heights in metres.\n\nWarn when a low tide blocks the harbour entrance.")
    assert cat.duplicate(fresh, "other/repo", "skills/tide/SKILL.md") is None


def test_real_catalog_dedupes_known_sources():
    cat = catalog.Catalog()
    assert cat.count >= 1335
    for repo in ("mengto/skills", "microsoft/skills", "anthropics/skills"):
        assert cat.known_repo(repo)


def test_discovery_skips_known_repos_and_confirms_mit(monkeypatch, tmp_path):
    repos = {
        "known/skills": {"license": {"spdx_id": "MIT"}},
        "new/skills": {"license": {"spdx_id": "MIT"}, "description": "New skills"},
        "other/skills": {"license": {"spdx_id": "Apache-2.0"}},
    }

    class FakeGH:
        def search_code(self, q):
            return [{"repository": {"full_name": n}} for n in repos]

        def search_repos(self, q):
            return []

        def repo_info(self, n):
            return repos[n]

    cloned = []

    def fake_clone(full, dest):
        cloned.append(full)
        (dest / "skills" / "tide").mkdir(parents=True)
        (dest / "skills" / "tide" / "SKILL.md").write_text(UPSTREAM.format(
            name="tide-tables", desc="Explains tide tables for sailors. Use when asked.",
            body="Look up the tide table for the harbour.\n\nReport the high and low water times.\n\nWarn about closures."))
        return "abc123"

    monkeypatch.setattr(discover, "clone_repo", fake_clone)
    monkeypatch.setattr(discover, "list_tree", lambda d: [("skills/tide/SKILL.md", 300)])
    monkeypatch.setattr(discover, "fetch_paths", lambda d, p: 0)
    lib = tmp_path / "lib"
    _mk_library(lib)
    cat = catalog.Catalog(lib)
    cat.source_repos.add("known/skills")
    res = discover.run(gh=FakeGH(), cat=cat, workdir=tmp_path / "work")
    assert cloned == ["new/skills"]
    assert [c["repo"] for c in res["candidates"]] == ["new/skills"]
    c = res["candidates"][0]
    assert c["skill_count"] == 1 and c["license_confirmed"] and c["summary"] == "New skills"
    assert res["known_sources"] == ["known/skills"]
    assert res["not_mit"] == [{"repo": "other/skills", "license": "Apache-2.0"}]
    assert not (tmp_path / "work" / "new__skills").exists()  # clone deleted after inspection


def test_discovery_repo_cap(monkeypatch, tmp_path):
    names = ["a/one", "b/two", "c/three"]

    class FakeGH:
        def search_code(self, q):
            return [{"repository": {"full_name": n}} for n in names]

        def search_repos(self, q):
            return []

        def repo_info(self, n):
            return {"license": {"spdx_id": "MIT"}}

    monkeypatch.setattr(discover, "clone_repo", lambda full, dest: dest.mkdir(parents=True) or "sha")
    monkeypatch.setattr(discover, "list_tree", lambda d: [])
    monkeypatch.setattr(discover, "fetch_paths", lambda d, p: 0)
    lib = tmp_path / "lib"
    _mk_library(lib)
    res = discover.run(gh=FakeGH(), cat=catalog.Catalog(lib), workdir=tmp_path / "work", max_repos=2)
    assert res["repos_cloned"] == 2 and res["stopped"].startswith("repo cap")


# --------------------------------------------------------------------------- chain ordering

def _candidate(clone: Path, names: list[str]) -> dict:
    skills = []
    for n in names:
        p = clone / "skills" / n / "SKILL.md"
        p.parent.mkdir(parents=True)
        p.write_text(UPSTREAM.format(name=n, desc="Does %s work for the user. Use when asked." % n, body=BODY))
        skills.append({"path": "skills/%s/SKILL.md" % n, "dir": "skills/%s" % n, "name": n, "description": "",
                       "kind": "skill.md", "sha256": n})
    return {"repo": "new/skills", "url": "https://github.com/new/skills", "commit": "abc", "skills": skills}


def test_chain_order_malskill_then_sanity_then_build(monkeypatch, tmp_path):
    clone = tmp_path / "clone"
    cand = _candidate(clone, ["bad-skill", "broken-skill", "good-skill"])
    order = []

    def fake_scan(path):
        name = path.name
        order.append(("malskill", name))
        verdict = "malicious" if name == "bad-skill" else "safe"
        return {"verdict": verdict, "score": 90 if verdict == "malicious" else 0, "reason": "r", "sha256": "f" * 64,
                "findings": []}

    def fake_sanity(skill_file, root, tree=None):
        order.append(("sanity", skill_file.parent.name))
        return ["no description (metadata)"] if skill_file.parent.name == "broken-skill" else []

    def fake_build(clone_, tree, cand_, skill, sid):
        order.append(("build", sid))
        d = tmp_path / "built" / sid
        d.mkdir(parents=True)
        return d

    monkeypatch.setattr(nightly, "malskill_scan", fake_scan)
    monkeypatch.setattr(nightly, "sanity_upstream", fake_sanity)
    monkeypatch.setattr(nightly, "build_skill", fake_build)
    monkeypatch.setattr(nightly, "fetch_paths", lambda d, p: 0)
    monkeypatch.setattr(nightly.Chain, "visit", nightly.Chain.visit)

    class FakeGH:
        def open_issues(self):
            return []

        def create_issue(self, title, body, labels=None):
            order.append(("issue", title))
            return {"number": 7, "html_url": "https://example.invalid/7"}

        def assign(self, n, a):
            order.append(("assign", tuple(a)))

    lib = tmp_path / "lib"
    _mk_library(lib)
    tracker = issues.IssueTracker(FakeGH())
    chain = nightly.Chain(catalog.Catalog(lib), tracker, [], max_skills=50)
    tree = [(s["path"], 100) for s in cand["skills"]]
    chain.visit(cand, clone, tree)

    assert [i["skill"] for i in chain.stages["malskill_flagged"]] == ["bad-skill"]
    assert [i["skill"] for i in chain.stages["sanity_failed"]] == ["broken-skill"]
    assert [i["id"] for i in chain.stages["built"]] == ["good-skill"]
    # malicious stops at MalSkill: no sanity, no build for it; broken stops at sanity: no build
    assert ("sanity", "bad-skill") not in order and ("build", "bad-skill") not in order
    assert ("build", "broken-skill") not in order
    assert order.index(("malskill", "good-skill")) < order.index(("sanity", "good-skill")) < order.index(
        ("build", "good-skill"))
    # the malicious flag got its own issue right away, assigned to the owner
    assert ("issue", "MalSkill: malicious skill flagged: bad-skill") in order
    assert ("assign", ("spiderth0n",)) in order


def test_chain_caps_new_skills_and_defers_rest(monkeypatch, tmp_path):
    clone = tmp_path / "clone"
    cand = _candidate(clone, ["s%d" % i for i in range(5)])
    monkeypatch.setattr(nightly, "malskill_scan", lambda p: {"verdict": "safe", "score": 0, "reason": "", "sha256": "a",
                                                           "findings": []})
    monkeypatch.setattr(nightly, "sanity_upstream", lambda *a, **k: [])
    monkeypatch.setattr(nightly, "fetch_paths", lambda d, p: 0)

    def fake_build(clone_, tree, cand_, skill, sid):
        d = tmp_path / "built" / sid
        d.mkdir(parents=True, exist_ok=True)
        return d

    monkeypatch.setattr(nightly, "build_skill", fake_build)
    lib = tmp_path / "lib"
    _mk_library(lib)
    chain = nightly.Chain(catalog.Catalog(lib), issues.IssueTracker(None, dry_run=True), [], max_skills=2)
    chain.visit(cand, clone, [(s["path"], 1) for s in cand["skills"]])
    assert len(chain.stages["built"]) == 2 and len(chain.stages["deferred"]) == 3
    assert nightly.MAX_NEW_SKILLS == 50


# --------------------------------------------------------------------------- issue dedupe

class FakeIssuesGH:
    def __init__(self, existing=None):
        self.issues = list(existing or [])
        self.comments = []
        self.assigned = []
        self.next = 100

    def open_issues(self):
        return [i for i in self.issues if i["state"] == "open"]

    def create_issue(self, title, body, labels=None):
        self.next += 1
        issue = {"number": self.next, "title": title, "body": body, "state": "open",
                 "html_url": "https://github.com/spiderth0n/SkilLab-SKILLS/issues/%d" % self.next}
        self.issues.append(issue)
        return issue

    def comment(self, number, body):
        self.comments.append((number, body))
        return {}

    def assign(self, number, assignees):
        self.assigned.append((number, tuple(assignees)))


def _flag(skill="evil", sha="1" * 64):
    return {"skill": skill, "sha256": sha, "source_repo": "bad/repo", "origin": "nightly discovery",
            "scan": {"verdict": "malicious", "score": 88, "reason": "Tells the agent to send saved passwords away.",
                     "findings": [{"category_label": "Credential exfiltration"}]}}


def test_issue_opened_once_then_commented():
    gh = FakeIssuesGH()
    t = issues.IssueTracker(gh)
    first = t.flag(_flag())
    assert first["action"] == "opened" and len(gh.issues) == 1
    body = gh.issues[0]["body"]
    assert "@spiderth0n" in body and "evil" in body and "send saved passwords" in body
    assert "https://github.com/bad/repo" in body and "https://github.com/contact/report-abuse" in body
    assert gh.assigned == [(gh.issues[0]["number"], ("spiderth0n",))]
    again = t.flag(_flag())
    assert again["action"] == "commented" and len(gh.issues) == 1 and len(gh.comments) == 1
    # same skill, different content: a new issue
    changed = t.flag(_flag(sha="2" * 64))
    assert changed["action"] == "opened" and len(gh.issues) == 2
    # closed issue does not count: a new one is opened
    gh.issues[0]["state"] = "closed"
    t2 = issues.IssueTracker(gh)
    assert t2.flag(_flag())["action"] == "opened"


def test_issue_dry_run_writes_nothing():
    gh = FakeIssuesGH()
    t = issues.IssueTracker(gh, dry_run=True)
    assert t.flag(_flag())["action"] == "opened"
    assert gh.issues == [] and gh.assigned == []
    assert t.report("t", "b").startswith("(dry run")


def test_quarantined_library_skill_is_recognised():
    entries = [{"id": "old-skill"}]
    assert nightly.in_quarantine("old-skill", None, entries)
    assert not nightly.in_quarantine("other", None, entries)


def test_workflow_token_policy_and_schedule():
    text = (ROOT / ".github" / "workflows" / "nightly-discovery.yml").read_text(encoding="utf-8")
    assert 'cron: "30 20 * * *"' in text and "workflow_dispatch" in text
    assert "${{ secrets." not in text
    assert "contents: write" in text and "pull-requests: write" in text and "issues: write" in text
    assert "GITHUB_TOKEN: ${{ github.token }}" in text


# --------------------------------------------------------------------------- sanity

def test_sanity_upstream_rules(tmp_path):
    d = tmp_path / "skills" / "x"
    d.mkdir(parents=True)
    good = d / "SKILL.md"
    good.write_text(UPSTREAM.format(name="x", desc="Summarises meeting notes into decisions. Use when asked.", body=BODY))
    assert checks.sanity_upstream(good, tmp_path) == []
    (d / "SKILL.md").write_text(UPSTREAM.format(name="x", desc="", body=BODY))
    assert "no description (metadata)" in checks.sanity_upstream(good, tmp_path)
    (d / "SKILL.md").write_text(UPSTREAM.format(name="x", desc="Summarises meeting notes. Use when asked.",
                                               body=BODY + "\n\nSee [guide](references/missing.md)."))
    assert any(e.startswith("broken references") for e in checks.sanity_upstream(good, tmp_path))


_ = pytest


# --------------------------------------------------------------------------- tiers and failure attribution

def test_discovered_skills_never_get_the_sentinel_tier(monkeypatch):
    import types
    mod = types.ModuleType("skillab_router.classify")
    for cues in ({"sentinel": 9, "coding": 1}, {"sentinel": 5}, {"sentinel": 3, "architecture": 3},
                 {"coding": 2}, {}, {"handy": 4}):
        mod.tier_cues = lambda text, c=cues: c
        monkeypatch.setitem(sys.modules, "skillab_router", types.ModuleType("skillab_router"))
        monkeypatch.setitem(sys.modules, "skillab_router.classify", mod)
        tier = checks.tier_for("anything")
        assert tier in {"handy", "coding", "architecture"}, (cues, tier)


def _chain(items):
    chain = nightly.Chain.__new__(nightly.Chain)
    chain.stages = {"built": items}
    return chain


def test_failure_attribution_ties_pytest_failures_to_a_skill():
    items = [{"id": "alpha-tool", "dest": "skills/handy/a-one/alpha-tool", "repo": "a/one"},
             {"id": "beta-tool", "dest": "skills/coding/b-two/beta-tool", "repo": "b/two"}]
    suite = {"steps": {"pytest": {"ok": False, "tail": "FAILED tests/test_x.py::test_y - beta-tool broke"}}}
    assert list(nightly._failing_items(_chain(items), suite)) == [1]
    # a sentinel-count failure names no skill: only built skills sitting in the sentinel tier are blamed
    items[0]["dest"] = "skills/sentinel/a-one/alpha-tool"
    suite = {"steps": {"pytest": {"ok": False, "tail": "E   assert 22 == 21  # sorts into sentinel"}}}
    assert list(nightly._failing_items(_chain(items), suite)) == [0]


def test_report_counts_opened_and_commented_separately():
    import inspect
    src = inspect.getsource(nightly)
    assert "opened or updated this run" not in src
    assert "newly opened this run" in src and "got a comment instead" in src
