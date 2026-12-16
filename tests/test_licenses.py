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
