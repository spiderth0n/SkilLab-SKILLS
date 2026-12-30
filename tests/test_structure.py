import json
import re
import subprocess
import sys

import jsonschema
import pytest
import yaml

TIERS = ["handy", "coding", "architecture", "sentinel"]


def run(root, *args):
    return subprocess.run([sys.executable, *args], cwd=root, capture_output=True, text=True, encoding="utf-8")


def test_validate_passes(root):
    r = run(root, "tools/validate.py")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OK" in r.stdout


def test_manifest_is_current(root):
    r = run(root, "tools/build_manifest.py", "--check")
    assert r.returncode == 0, r.stdout + r.stderr


def test_manifest_matches_schema(root, manifest):
    schema = json.loads((root / "schemas" / "manifest.schema.json").read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(schema).validate(manifest)


def test_counts(root, manifest):
    skills = manifest["skills"]
    assert len(skills) >= 300
    assert manifest["counts"]["total"] == len(skills)
    on_disk = [p.parent for p in (root / "skills").glob("*/*/*/SKILL.md")]
    assert len(on_disk) == len(skills)
    for tier in TIERS:
        assert manifest["counts"]["by_tier"][tier] == sum(1 for s in skills if s["tier"] == tier)
    assert [t["id"] for t in manifest["tiers"]] == TIERS


def test_ids_unique_and_paths_exist(root, manifest):
    ids = [s["id"] for s in manifest["skills"]]
    assert len(ids) == len(set(ids))
    for s in manifest["skills"]:
        assert (root / s["path"] / "SKILL.md").is_file()
        assert s["path"] == "skills/%s/%s/%s" % (s["tier"], s["category"], s["id"])


def test_indexes(root, manifest):
    for tier in manifest["tiers"]:
        idx = json.loads((root / "skills" / tier["id"] / "index.json").read_text(encoding="utf-8"))
        assert sum(c["count"] for c in tier["categories"]) == tier["count"]
        assert len(idx["skills"]) == tier["count"]
        for cat in tier["categories"]:
            assert (root / "skills" / tier["id"] / cat["id"] / "index.json").is_file()


def test_flagships_per_tier(manifest):
    for tier in TIERS:
        n = sum(1 for s in manifest["skills"] if s["tier"] == tier and s["flagship"])
        assert 2 <= n <= 3, (tier, n)


@pytest.mark.parametrize("tier", TIERS)
def test_cases_have_positive_and_negative(root, tier):
    for path in (root / "skills" / tier).glob("*/*/cases.yaml"):
        cases = yaml.safe_load(path.read_text(encoding="utf-8"))["cases"]
        assert len(cases) >= 2, path
        assert any("expect" in c and c["expect"].get("uses_skill") for c in cases), path
        assert any(c.get("expect_not", {}).get("uses_skill") or c.get("expect", {}).get("uses_skill") is False for c in cases), path


def test_descriptions_are_skill_voice(manifest):
    for s in manifest["skills"]:
        d = s["description"]
        assert "Use when Use" not in d, s["id"]
        assert "use this agent" not in d.lower(), s["id"]
        assert not d.lower().startswith("you are"), s["id"]
        assert not re.search(r"\bTODO\b|\bTBD\b", d), s["id"]  # word match: "JTBD" is fine
        assert len(s["triggers"]["positive"]) >= 1, s["id"]


def test_readme_tables_generated(root, manifest):
    text = (root / "README.md").read_text(encoding="utf-8")
    start, end = text.index("<!-- BEGIN GENERATED: tiers -->"), text.index("<!-- END GENERATED: tiers -->")
    block = text[start:end]
    for tier in manifest["tiers"]:
        assert str(tier["count"]) in block
