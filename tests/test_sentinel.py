import json
import subprocess
import sys

CLASSES = ["drift", "hallucination", "format-loss", "context-overflow"]
TIERS = ["handy", "coding", "architecture"]
HEALER = "skills/sentinel/meta/self-expanding-healer"


NON_HEALERS = {"audit-log", "skimmer", "hallucination-guard", "hallucination-fix",
               "rate-limit-guardian", "pii-scrubber", "drift-detector", "cost-sentinel",
               "skill-scorecard", "skill-tuner"}  # original sentinel skills that are not healers (audit-log: local audit logging; skimmer: prompt skimming; hallucination-guard: claim checks; hallucination-fix: repairs content about a person; the last four watch tokens, personal data, QG scores and cost; skill-scorecard and skill-tuner score and tune skills)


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
        if s["tier"] == "sentinel" and s["origin"] == "original" and s["id"] not in NON_HEALERS | {"malskill"}:  # these are not healers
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


def tool(root, folder, *args, stdin=""):
    script = next((root / "skills/sentinel" / folder / "scripts").glob("*.py"))
    r = subprocess.run([sys.executable, str(script), *args], input=stdin, capture_output=True, text=True, timeout=60)
    assert "Traceback" not in r.stderr, r.stderr
    return r


def test_rate_limit_guardian_script(root):
    def check(*args):
        r = tool(root, "meta/rate-limit-guardian", *args, "--json")
        return r.returncode, json.loads(r.stdout)

    assert check("1000", "500", "--quota", "10000")[1]["verdict"] == "allow"
    code, rep = check("4000", "2000", "2500", "--quota", "10000", "--max-delay-ms", "1000")
    assert code == 1 and rep["verdict"] == "stop"               # 1500 left, the largest call took 4000
    code, rep = check(*["1000"] * 9, "--quota", "10000", "--max-delay-ms", "1000")
    assert (code, rep["verdict"], rep["delay_ms"]) == (0, "throttle", 550)
    code, rep = check("700")
    assert rep["verdict"] == "not_judged" and rep["quota"] is None and rep["share"] is None
    assert tool(root, "meta/rate-limit-guardian", "700", "--quota", "0").returncode == 2


def test_pii_scrubber_script(root):
    key = "gh" + "p_" + "a" * 36
    text = f"Mail ana@example.com or ring +1 555-201-7788. Mail ana@example.com about order 8812. {key}"
    r = tool(root, "security/pii-scrubber", "--file", "-", "--json", stdin=text)
    rep = json.loads(r.stdout)
    assert rep["verdict"] == "scrubbed"
    assert "Mail [EMAIL_1] or ring [PHONE_1]. Mail [EMAIL_1] about order 8812." in rep["clean_text"]
    assert not any(x in r.stdout for x in ("ana@", "555-201", key))         # keys go through the audit-log skill's own rules
    for clean in ("The report is ready on Monday.", "Version 10.2.3, 1200 900 2400 tokens, 2026-12-24, total 4111111111111112."):
        rep = json.loads(tool(root, "security/pii-scrubber", "--file", "-", "--json", stdin=clean).stdout)
        assert (rep["verdict"], rep["clean_text"]) == ("clean", clean)


def test_drift_detector_script(root, tmp_path):
    def run(name, day, score):
        f = tmp_path / f"{name}.json"
        f.write_text(json.dumps({"skill": "cold-email", "date": day, "score": score}), encoding="utf-8")
        return str(f)

    base = tmp_path / "base.json"
    base.write_text(json.dumps({"cold-email": 80}), encoding="utf-8")

    def check(*files):
        return json.loads(tool(root, "meta/drift-detector", *files, "--baseline", str(base), "--tolerance", "15", "--json").stdout)

    a, b = run("a", "2026-12-01", 79), run("b", "2026-12-08", 60)
    assert check(a, b)["skills"][0]["status"] == "drifting"
    assert check(b)["skills"][0]["status"] == "not_enough_data"         # one low week can be one bad run
    assert check(a, run("c", "2026-12-08", 80))["skills"][0]["status"] == "steady"


def test_cost_sentinel_script(root, tmp_path):
    prices = tmp_path / "prices.json"
    prices.write_text(json.dumps({"m1": {"in": 1.0, "out": 2.0}}), encoding="utf-8")

    def check(rows, *args):
        return json.loads(tool(root, "meta/cost-sentinel", "-", *args, "--json", stdin=json.dumps(rows)).stdout)

    rows = [{"skill": "s", "request": f"r{i}", "model": "m1", "tokens_in": 1000, "tokens_out": 500} for i in range(6)]
    assert check(rows, "--prices", str(prices))["verdict"] == "normal"
    rows.append({"skill": "s", "request": "r6", "model": "m1", "tokens_in": 9000, "tokens_out": 500})
    rep = check(rows, "--prices", str(prices))
    assert rep["verdict"] == "alert" and rep["alerts"][-1]["request"] == "r6" and rep["alerts"][-1]["value"] == 0.01
    rep = check(rows[:1])
    assert rep["verdict"] == "unpriced" and rep["total_spend"] is None


def test_the_watching_scripts_have_no_network_and_no_built_in_price(root):
    for folder in ("meta/rate-limit-guardian", "security/pii-scrubber", "meta/drift-detector", "meta/cost-sentinel"):
        src = next((root / "skills/sentinel" / folder / "scripts").glob("*.py")).read_text(encoding="utf-8")
        assert not any(f"import {m}" in src for m in ("urllib", "requests", "socket", "http")), folder
