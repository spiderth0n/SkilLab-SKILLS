"""The golden set (evals/) is consistent with the library: 20 skills, 6/6/4/4 by tier, every rubric present and sane."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"
KINDS = {"contains", "contains_any", "not_contains", "regex", "not_regex", "min_words", "max_words", "code_block", "judge"}


def _golden():
    return yaml.safe_load((EVALS / "golden" / "golden.yaml").read_text(encoding="utf-8"))


def _manifest():
    return {s["id"]: s for s in json.loads((ROOT / "skills.manifest.json").read_text(encoding="utf-8"))["skills"]}


def test_golden_set_shape():
    g = _golden()
    ids = [s["id"] for s in g["skills"]]
    assert len(ids) == 20 == len(set(ids))
    assert Counter(s["tier"] for s in g["skills"]) == {"handy": 6, "coding": 6, "architecture": 4, "sentinel": 4}
    m = _manifest()
    for s in g["skills"]:
        assert s["id"] in m and m[s["id"]]["tier"] == s["tier"], s["id"]
        assert bool(s.get("flagship")) == bool(m[s["id"]]["flagship"]), s["id"]
        assert len(s["why"]) > 20


def test_every_rubric_is_sane():
    m = _manifest()
    for p in sorted((EVALS / "rubrics").glob("*.yaml")):
        r = yaml.safe_load(p.read_text(encoding="utf-8"))
        assert r["skill"] == p.stem.removesuffix("-more") and r["skill"] in m, p.name
        assert 1 <= len(r["inputs"]) <= 5, p.name
        input_ids = {i["id"] for i in r["inputs"]}
        assert len(r["criteria"]) >= 3 and any(c["kind"] != "judge" for c in r["criteria"]), p.name
        for c in r["criteria"]:
            assert c["kind"] in KINDS and c["weight"] > 0, (p.name, c)
            assert set(c.get("inputs") or []) <= input_ids, (p.name, c)
            if c["kind"] in ("regex", "not_regex"):
                re.compile(c["value"])


def test_baseline_matches_golden_set():
    g = _golden()
    b = json.loads((EVALS / "golden" / "baseline.json").read_text(encoding="utf-8"))
    assert set(b["skills"]) == {s["id"] for s in g["skills"]}
    assert 0 <= b["score"] <= 100 and b["model"]["digest"] and b["threshold"]["value"] >= 40
    assert b["generation"]["seed"] == g["generation"]["seed"]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{b['score']:.1f}" in readme, "record the baseline score in README.md"
