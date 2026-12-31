from pathlib import Path

import pytest
import yaml

ALLOWED = {"MIT", "Apache-2.0", "CC0-1.0"}


def test_every_skill_has_allowed_license(manifest):
    for s in manifest["skills"]:
        assert s["license"] in ALLOWED, s["id"]


def test_imported_skills_record_source_and_license_file(root, manifest):
    imported = [s for s in manifest["skills"] if s["origin"] == "imported"]
    assert imported
    for s in imported:
        src = s["source"]
        assert src and src["url"].startswith("https://github.com/" + src["repo"]), s["id"]
        assert src["license"] == s["license"] and src["author"], s["id"]
        lic = root / "licenses" / ("%s-%s.txt" % (src["repo"].replace("/", "__"), src["license"]))
        assert lic.is_file(), lic
        md = (root / s["path"] / "SKILL.md").read_text(encoding="utf-8")
        assert src["url"] in md, s["id"]


def test_original_skills_are_mit(manifest):
    for s in manifest["skills"]:
        if s["origin"] == "original":
            assert s["license"] == "MIT" and s["source"] is None, s["id"]


def test_attributions_list_every_source(root, manifest):
    text = (root / "ATTRIBUTIONS.md").read_text(encoding="utf-8") + (root / "NOTICE").read_text(encoding="utf-8")
    for repo in {s["source"]["repo"] for s in manifest["skills"] if s["source"]}:
        assert repo in text, repo
    assert "ComposioHQ/awesome-claude-skills" in text


def test_no_nul_bytes_in_text_files(root):
    for p in (root / "skills").rglob("*"):
        if p.is_file() and p.suffix in {".md", ".yaml", ".json", ".py", ".txt"}:
            assert b"\x00" not in p.read_bytes(), p


def test_recorded_licenses_match_skill_folder(root, manifest):
    from license_files import detect_license, folder_license_files

    errors = []
    for s in manifest["skills"]:
        d = root / s["path"]
        files = folder_license_files(d)
        if not files:
            continue
        md = (d / "SKILL.md").read_text(encoding="utf-8")
        parts = md.split("---", 2) if md.startswith("---") else []
        front = parts if len(parts) == 3 else None
        fm = yaml.safe_load(front[1]) if front else {}
        sy = yaml.safe_load((d / "skill.yaml").read_text(encoding="utf-8"))
        recorded = {"manifest": s["license"], "SKILL.md": fm.get("license"), "skill.yaml": sy.get("license")}
        if s["source"]:
            recorded["manifest source"] = s["source"]["license"]
            recorded["SKILL.md source"] = (fm.get("metadata") or {}).get("source_license")
            recorded["skill.yaml source"] = (sy.get("source") or {}).get("license")
        for p in files:
            actual = detect_license(p.read_text(encoding="utf-8"))
            for where, value in recorded.items():
                if actual is None or value != actual:
                    errors.append(f"{s['id']}: {where} records {value}, {p.name} contains {actual}")
    assert not errors, chr(10).join(errors)


SOURCE_FILES = {
    "MIT": "licenses/Atlas-Agents-Hub__muse-hub-MIT.txt",
    "Apache-2.0": "licenses/anthropics__skills-Apache-2.0.txt",
    "CC0-1.0": "licenses/PatrickJS__awesome-cursorrules-CC0-1.0.txt",
}
UPSTREAM = """---
name: sample-skill
description: Summarise sales notes and group them by region.
---

# Sample skill

Read the quarterly sales notes and group them by region before writing anything.

Write one short paragraph per region, naming the biggest change and its likely cause.
"""


@pytest.mark.parametrize("own", ["Apache-2.0", "CC0-1.0", "MIT", None])
def test_discovery_import_prefers_skill_license(root, tmp_path, monkeypatch, own):
    monkeypatch.syspath_prepend(str(root / "tools" / "discovery"))
    monkeypatch.syspath_prepend(str(root / "tools" / "importers"))
    import checks
    import common

    clone = tmp_path / "clone"
    skill = clone / "skills" / "sample-skill"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(UPSTREAM, encoding="utf-8")
    (clone / "LICENSE").write_text((root / SOURCE_FILES["MIT"]).read_text(encoding="utf-8"), encoding="utf-8")
    if own:
        (skill / "LICENSE.txt").write_text((root / SOURCE_FILES[own]).read_text(encoding="utf-8"), encoding="utf-8")
    dest = tmp_path / "dest"
    dest.mkdir()
    written = {}

    def fake_write(spec):
        written.update(spec)
        return dest

    monkeypatch.setattr(common, "write_skill", fake_write)
    (tmp_path / "library" / "evals" / "rubrics").mkdir(parents=True)
    (tmp_path / "library" / "evals" / "rubrics" / "sample-skill.yaml").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(checks, "ROOT", tmp_path / "library")
    monkeypatch.setattr(checks, "register_category", lambda *a: None)
    monkeypatch.setattr(checks, "tier_for", lambda text: "handy")
    tree = [(p.relative_to(clone).as_posix(), p.stat().st_size) for p in sorted(clone.rglob("*")) if p.is_file()]
    checks.build_skill(clone, tree, {"repo": "owner/repo", "commit": "a" * 40},
                       {"path": "skills/sample-skill/SKILL.md", "dir": "skills/sample-skill"}, "sample-skill")
    expected = own or "MIT"
    assert written["license"] == written["source"]["license"] == expected
    shared = tmp_path / "library" / "licenses" / f"owner__repo-{expected}.txt"
    original = skill / "LICENSE.txt" if own else clone / "LICENSE"
    assert shared.read_text(encoding="utf-8") == original.read_text(encoding="utf-8")
    if own:
        assert (dest / "LICENSE.txt").read_bytes() == original.read_bytes()
        if own != "MIT":
            # The repo-wide licence must not be stored under the wrong name, nor override the skill.
            assert not (shared.parent / "owner__repo-MIT.txt").exists()


@pytest.mark.parametrize("content", ["All rights reserved. Proprietary.", ""])
def test_unknown_skill_license_does_not_fall_back(tmp_path, content):
    from license_files import resolve_license

    d = Path(tmp_path) / "skill"
    d.mkdir()
    (d / "LICENSE").write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match="unsupported or ambiguous"):
        resolve_license(tmp_path, d / "SKILL.md", "MIT")
