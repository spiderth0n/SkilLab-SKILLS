"""Topic-driven discovery pipeline: licence routing, clean-room originality, configurable QG threshold, tuning stop."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "discovery"))

import topic as T  # noqa: E402
import topic_pipeline as TP  # noqa: E402

MIT = "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy"
GPL = "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007"


def test_license_routing_prefers_skill_license_and_routes_non_permissive_to_clean_room():
    res = T.resolve_candidate_license("---\nname: x\n---\nbody", {"LICENSE": GPL}, "MIT", MIT)
    assert res["route"] == "clean-room" and res["basis"] == "skill licence file"
    res = T.resolve_candidate_license("---\nname: x\nlicense: MIT\n---\nbody", {}, "GPL-3.0", GPL)
    assert res["route"] == "import" and res["license"] == "MIT"
    res = T.resolve_candidate_license("---\nname: x\n---\nbody", {}, "BSD-3-Clause", None)
    assert res["route"] == "import"
    res = T.resolve_candidate_license("---\nname: x\n---\nbody", {}, "none", None)
    assert res["route"] == "clean-room" and res["license"] == "none"


def test_similarity_check_flags_near_copies_only():
    src = " ".join("word%d" % i for i in range(300))
    assert T.near_copy(src, src)["near_copy"]
    own = " ".join("fresh%d" % i for i in range(300))
    assert not T.near_copy(own, src)["near_copy"]


def test_clean_room_guidance_is_original_and_has_no_source_reference():
    text = T.clean_room_guidance("Storyteller", "tell a short bedtime story", "Use when asked for a story.")
    assert "inspired" not in text.lower() and "github.com" not in text


def _skill(tmp_path):
    d = tmp_path / "demo-story"
    d.mkdir()
    (d / "SKILL.md").write_text("---\nname: demo-story\n---\n\n# Demo story\n\nWrite a story.\n", encoding="utf-8")
    return d


def _scorer(seq, calls):
    def f(i):
        calls.append(i)
        v = seq[min(i, len(seq) - 1)]
        return {"score": v, "samples": [v], "fails": [], "max_words": 100}
    return f


def test_threshold_defaults_to_100_and_is_configurable(tmp_path):
    spec = tmp_path / "t.yaml"
    spec.write_text("topic: demo\n", encoding="utf-8")
    assert T.load_topic(spec)["qg_threshold"] == 100
    spec.write_text("topic: demo\nqg_threshold: 80\n", encoding="utf-8")
    assert T.load_topic(spec)["qg_threshold"] == 80


def test_tuning_stops_once_threshold_is_met(tmp_path):
    d = _skill(tmp_path)
    calls = []
    res = T.tune(d, tmp_path / "r.yaml", "narrative", tmp_path, scorer=_scorer([50, 70, 85, 95], calls),
                 chain_scorer=_scorer([60, 75, 82, 99], []), threshold=80)
    assert res["passed"] and res["iterations"] == 2 and calls == [0, 1, 2]
    assert res["alone"]["score"] == 85 and res["chained"]["score"] == 82


def test_default_threshold_keeps_tuning_toward_100(tmp_path):
    d = _skill(tmp_path)
    res = T.tune(d, tmp_path / "r.yaml", "narrative", tmp_path, scorer=_scorer([50, 85], []),
                 chain_scorer=_scorer([60, 85], []))
    assert not res["passed"] and res["iterations"] == len(T.tune_variants())


def test_tuning_drops_after_plateau_and_restores_best(tmp_path):
    d = _skill(tmp_path)
    original = (d / "SKILL.md").read_text(encoding="utf-8")
    res = T.tune(d, tmp_path / "r.yaml", "narrative", tmp_path, scorer=_scorer([40], []),
                 chain_scorer=_scorer([40], []), threshold=80)
    assert not res["passed"] and res["plateaued"] and res["iterations"] == 6
    assert (d / "SKILL.md").read_text(encoding="utf-8") == original


def test_category_max_tokens_override():
    assert T.gen_settings("creative-writing")["max_tokens"] == 768
    g = T.gen_settings("creative-writing", {"creative-writing": 2048})
    assert g["max_tokens"] == 2048 and g["temperature"] == 0.0 and g["seed"] == 42 and g["samples"] == 3
    assert T.gen_settings("writing", {"creative-writing": 2048})["max_tokens"] == 768


def test_scores_table_lists_gap_to_100():
    report = {"qg_threshold": 80, "stages": {"tune": {"passed": [
        {"id": "a", "route": "import", "license": "MIT", "variant": "contract", "alone": 88.9, "chained": 83.3,
         "gap_to_100": 16.7, "iterations": 1}], "dropped": []}}}
    md = TP.scores_table(report)
    assert "| `a` | import | MIT | contract | 88.9 | 83.3 | 16.7 | 1 | pass |" in md and "threshold for this run: 80" in md
