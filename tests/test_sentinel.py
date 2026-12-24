import json
import subprocess
import sys

CLASSES = ["drift", "hallucination", "format-loss", "context-overflow"]
TIERS = ["handy", "coding", "architecture"]
HEALER = "skills/sentinel/meta/self-expanding-healer"


NON_HEALERS = {"audit-log", "skimmer", "hallucination-guard", "hallucination-fix"}  # original sentinel skills that are not healers (audit-log: local audit logging; skimmer: prompt skimming; hallucination-guard: claim checks; hallucination-fix: repairs content about a person)


def test_fourteen_healers(manifest):
    ids = {s["id"]: s for s in manifest["skills"] if s["tier"] == "sentinel" and s["origin"] == "original"
           and s["id"] not in NON_HEALERS}
    for cls in CLASSES:
        for tier in TIERS:
            s = ids["%s-healer-%s" % (cls, tier)]
            assert s["category"] == cls
            assert s["origin"] == "original"
    assert "self-expanding-healer" in ids
    assert "malskill" in ids
    assert len(ids) == 14  # 12 class healers + self-expanding healer + MalSkill; imported sentinel-tier skills are not healers


def test_sentinel_flagships(manifest):
    flag = sorted(s["id"] for s in manifest["skills"] if s["tier"] == "sentinel" and s["flagship"])
    assert flag == ["format-loss-healer-coding", "hallucination-healer-architecture", "self-expanding-healer"]


def test_healers_are_proposal_only(root, manifest):
    for s in manifest["skills"]:
        if s["tier"] == "sentinel" and s["origin"] == "original" and s["id"] not in ("malskill", "audit-log", "skimmer", "hallucination-guard", "hallucination-fix"):  # these are not healers
            md = (root / s["path"] / "SKILL.md").read_text(encoding="utf-8").lower()
            assert "diff" in md and "proposal" in md, s["id"]
            assert "never" in md, s["id"]


def test_proposals_folder_is_not_a_skill(root, manifest):
    assert (root / "skills/sentinel/_proposals/REVIEW_QUEUE.md").is_file()
    queue = json.loads((root / "skills/sentinel/_proposals/review-queue.json").read_text(encoding="utf-8"))
    assert queue == {"queue": []}
    assert not any("_proposals" in s["path"] for s in manifest["skills"])


def cluster(root, *args):
    cmd = [sys.executable, str(root / HEALER / "scripts/cluster_failures.py"), str(root / HEALER / "data/sample-results.json"), *args]
    return subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8")


def test_cluster_dry_run_writes_nothing(root):
    before = sorted(p.name for p in (root / "skills/sentinel/_proposals").iterdir())
    r = cluster(root)
    assert r.returncode == 0, r.stderr
    assert "context-overflow=1" in r.stdout
    assert "asks-confirmation-asking-first-healer" in r.stdout
    assert "dry run" in r.stdout
    assert sorted(p.name for p in (root / "skills/sentinel/_proposals").iterdir()) == before


def test_cluster_write_and_never_overwrite(root, tmp_path):
    r = cluster(root, "--write", str(tmp_path))
    assert r.returncode == 0, r.stderr
    draft = tmp_path / "asks-confirmation-asking-first-healer"
    for name in ("SKILL.md", "skill.yaml", "cases.yaml"):
        assert (draft / name).is_file()
    assert "proposed" in (draft / "skill.yaml").read_text(encoding="utf-8")
    queue = json.loads((tmp_path / "review-queue.json").read_text(encoding="utf-8"))["queue"]
    assert [q["id"] for q in queue] == ["asks-confirmation-asking-first-healer"]
    assert queue[0]["status"] == "pending-review"
    (draft / "SKILL.md").write_text("edited by a reviewer", encoding="utf-8")
    r2 = cluster(root, "--write", str(tmp_path))
    assert "not overwritten" in r2.stdout
    assert (draft / "SKILL.md").read_text(encoding="utf-8") == "edited by a reviewer"
    assert len(json.loads((tmp_path / "review-queue.json").read_text(encoding="utf-8"))["queue"]) == 1


def test_hallucination_guard_script_against_the_manifest(root, manifest):
    script = root / "skills/sentinel/meta/hallucination-guard/scripts/hallucination_guard.py"

    def verdict(text):
        r = subprocess.run([sys.executable, str(script), "check", text, "--json"], cwd=root, capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stderr
        return json.loads(r.stdout)["verdict"]

    total = manifest["counts"]["total"]
    assert verdict(f"I used the cold-email skill from the handy tier. The library has {total:,} skills.") == "pass"
    assert verdict("I used the quantum-invoice-wizard skill.") == "flag"
    assert verdict(f"The library has {total + 1:,} skills.") == "flag"


def test_hallucination_fix_script(root):
    script = root / "skills/sentinel/meta/hallucination-fix/scripts/hallucination_fix.py"

    def run(record):
        r = subprocess.run([sys.executable, str(script), "check", "-"], input=json.dumps(record), capture_output=True, text=True, encoding="utf-8")
        assert r.returncode in (0, 1), r.stderr
        return json.loads(r.stdout)

    said = [{"id": "a1", "text": "I keep a paper ledger. My sister uses QuickBooks, and I never use Excel."}]
    assert run({"answers": said, "questions": [{"id": "q", "text": "You keep a ledger. What goes in it?"}], "seed": {"personal_keywords": ["ledger"]}})["verdict"] == "clean"
    rep = run({"answers": said, "questions": [{"id": "q", "text": "How do you set up your Excel sheets?", "fallback": "How do you keep records?"}]})
    assert rep["verdict"] == "corrected" and rep["questions"][0]["text"] == "How do you keep records?"
    rep = run({"answers": said, "seed": {"personal_keywords": ["ledger", "QuickBooks", "Excel", "Salesforce"]}})
    assert rep["verdict"] == "quarantined" and rep["seed"]["personal_keywords"] == ["ledger"] and len(rep["quarantine"]) == 3
