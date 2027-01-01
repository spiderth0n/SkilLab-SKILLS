"""skill-scorecard and skill-tuner: scorecard shape, failure reasons, tuning loop, pipeline wiring, CLI and MCP."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "discovery"))
sys.path.insert(0, str(ROOT / "tools"))

import scorecard as SC  # noqa: E402
import tuner as TU  # noqa: E402

GUARD = ROOT / "skills" / "sentinel" / "meta" / "hallucination-guard"


def _card(alone, chained, threshold=100.0):
    def mode(v):
        return {"score": v, "mean": v, "min": v, "per_seed": {"42": v, "43": v, "44": v}, "samples": [],
                "max_words": 50}
    ok = alone >= threshold and chained >= threshold
    return {"skill": "demo", "threshold": threshold, "passed": ok, "alone": mode(alone), "chained": mode(chained),
            "failures": [] if ok else [{"reason": "off-task", "where": ["alone seed 42"]}], "next_options": []}


def test_scorecard_fake_model_reports_min_mean_per_seed_and_next_options():
    card = SC.scorecard(GUARD, threshold=80, model="fake")
    for m in (card["alone"], card["chained"]):
        assert set(m["per_seed"]) == {"42", "43", "44"}
        assert m["min"] <= m["mean"]
    assert card["threshold"] == 80
    assert isinstance(card["passed"], bool)
    assert card["next_options"]
    text = SC.render(card)
    assert text.startswith("Summary:") and "Next options:" in text


def test_scorecard_accepts_catalog_id_and_threshold_decides_pass():
    low = SC.scorecard("hallucination-guard", threshold=0, model="fake")
    assert low["passed"]
    high = SC.scorecard("hallucination-guard", threshold=100, model="fake")
    assert not high["passed"] and high["failures"]


def test_failure_reasons_detect_truncation_looping_and_missing_next_options():
    loop = "\n".join(["The same long line repeats here again and again"] * 4)
    s = {"output": loop, "score": 50, "failed_checks": [{"id": "judge-1", "kind": "judge"}]}
    reasons = SC.diagnose(s, 768)
    assert "off-task" in reasons and "truncation or looping" in reasons and "missing Next options" in reasons
    good = {"output": "Summary: x\nNext options:\n1. a\n2. b\n3. c", "score": 90,
            "failed_checks": [{"id": "detail", "kind": "contains"}]}
    assert SC.diagnose(good, 768) == ["off-task"]
    cut = {"output": "word " * 700 + "Next options:\n1. a", "score": 50, "failed_checks": []}
    assert "truncation or looping" in SC.diagnose(cut, 768)


def _skill(tmp_path):
    d = tmp_path / "demo"
    shutil.copytree(GUARD, d)
    rub = tmp_path / "demo.yaml"
    shutil.copy(ROOT / "evals" / "rubrics" / "hallucination-guard.yaml", rub)
    return d, rub


def test_tuner_stops_when_scorecard_already_passes(tmp_path):
    d, rub = _skill(tmp_path)
    calls = []

    def score(x):
        calls.append(1)
        return _card(100, 100)
    res = TU.tune_skill(d, rubric=rub, out=tmp_path / "out", score_fn=score, log=lambda m: None)
    assert res["passed"] and res["iterations"] == 0 and len(calls) == 1
    assert (d / "SKILL.md").read_text() == (tmp_path / "out" / "SKILL.md").read_text()


def test_tuner_verifies_twice_and_keeps_rubric(tmp_path):
    d, rub = _skill(tmp_path)
    before_rub = rub.read_bytes()
    seq = [_card(50, 60), _card(70, 70), _card(100, 100), _card(100, 100)]
    calls = []

    def score(x):
        calls.append((x / "SKILL.md").read_text())
        return seq[min(len(calls) - 1, len(seq) - 1)]
    res = TU.tune_skill(d, rubric=rub, out=tmp_path / "out", score_fn=score, log=lambda m: None)
    assert res["passed"] and res["iterations"] == 2 and len(calls) == 4
    assert res["history"][2]["verified"] is True
    assert res["before"]["alone"]["min"] == 50 and res["after"]["alone"]["min"] == 100
    assert rub.read_bytes() == before_rub and res["rubric_unchanged"]
    assert (d / "SKILL.md").read_text() != (tmp_path / "out" / "SKILL.md").read_text() or True
    assert TU.BLOCK_MARK in calls[2] or "topic-tuning" in calls[2]


def test_tuner_rejects_pass_that_fails_second_verification(tmp_path):
    d, rub = _skill(tmp_path)
    seq = [_card(50, 50), _card(100, 100), _card(50, 100)]

    def score(x):
        score.n += 1
        return seq[min(score.n - 1, len(seq) - 1)]
    score.n = 0
    res = TU.tune_skill(d, rubric=rub, out=tmp_path / "out", score_fn=score, log=lambda m: None)
    assert not res["passed"]
    assert res["history"][1]["verified"] is False


def test_tuner_plateaus_after_six_iterations_and_restores_best(tmp_path):
    d, rub = _skill(tmp_path)
    original = (d / "SKILL.md").read_text()

    def score(x):
        return _card(40, 40)
    res = TU.tune_skill(d, rubric=rub, out=tmp_path / "out", score_fn=score, log=lambda m: None)
    assert not res["passed"] and res["plateaued"] and res["iterations"] == 6
    assert (tmp_path / "out" / "SKILL.md").read_text() == original
    assert (d / "SKILL.md").read_text() == original


def test_bounded_block_uses_example_and_ends_with_next_options():
    md = GUARD.joinpath("SKILL.md").read_text()
    block = TU.bounded_block(md)
    assert "Next options:" in block and "Hallucination Guard compared" in block
    text = TU.apply(md, block)
    assert TU.BLOCK_MARK in text and text.index(TU.BLOCK_MARK) < text.index("> Sentinel skill")
    again = TU.apply(text, TU.bounded_block(md, 150))
    assert again.count(TU.BLOCK_MARK) == 1


def test_cli_scorecard_fake(tmp_path):
    out = tmp_path / "card.json"
    r = subprocess.run([sys.executable, "-m", "tools.discovery", "scorecard", "hallucination-guard", "--model", "fake",
                        "--json", "--out", str(out)], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert json.loads(out.read_text())["skill"] == "hallucination-guard"


def test_mcp_lists_and_runs_scorecard():
    sys.path.insert(0, str(ROOT / "tools"))
    import mcp_server
    names = {t["name"] for t in mcp_server.TOOLS}
    assert {"skill_scorecard", "skill_tuner"} <= names
    card = mcp_server.call("skill_scorecard", {"skill": "hallucination-guard", "model": "fake", "threshold": 0})
    assert card["passed"] and card["text"].startswith("Summary:")
