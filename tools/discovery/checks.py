"""The three filters, in strict order: (a) MalSkill, (b) sanity, (c) build and test.

MalSkill flagged (verdict malicious) stops the skill at (a). Sanity failures are reported and never built.
Build writes the skill in the SKILLS format through tools/importers/common.write_skill(), which itself runs the
mandatory MalSkill pre-import gate. The suite (validate, manifest, ruff, pytest, hub lint + fake model, QG)
then runs on the built skills.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml
from catalog import ROOT
from discover import read_skill_file, slug
from license_files import folder_license_files, resolve_license

sys.path.insert(0, str(ROOT / "tools" / "importers"))
sys.path.insert(0, str(ROOT / "tools"))

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
PLACEHOLDER_RE = re.compile(r"^\s*(TODO|TBD|FIXME|XXX)\b|lorem ipsum", re.I)
DISCOVERY_BEGIN, DISCOVERY_END = "    # BEGIN GENERATED: discovery categories\n", "    # END GENERATED: discovery categories\n"
LABELS = {"handy": "Result", "coding": "Code", "architecture": "Design", "sentinel": "Findings"}
TIER_ORDER = ["coding", "architecture", "sentinel"]


# ------------------------------------------------------------------------------ (a) MalSkill
def malskill_scan(path: Path) -> dict:
    import skillab_malskill

    rep = skillab_malskill.scan(path, dynamic=True) if path.is_dir() else skillab_malskill.scan(path)
    return {"verdict": rep.verdict, "score": rep.score, "reason": rep.reason, "sha256": rep.sha256,
            "findings": [f.to_dict() for f in rep.findings[:8]]}


# ------------------------------------------------------------------------------ (b) sanity
def _frontmatter_ok(text: str) -> bool:
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", text.replace("\r\n", "\n"), re.S)
    if not m:
        return True
    try:
        yaml.safe_load(m.group(1))
        return True
    except yaml.YAMLError:
        return False


def broken_references(skill_file: Path, text: str, repo_root: Path) -> list[str]:
    """Relative links in the skill file that point nowhere. Links inside the skill folder are checked on disk; links
    that leave the folder (other folders of the repo, not fetched by the sparse checkout) are checked against the tree."""
    bad = []
    tree = getattr(broken_references, "tree", None)
    for target in LINK_RE.findall(text):
        t = unquote(target.strip("<>"))
        if re.match(r"^[a-z][a-z0-9+.-]*:", t, re.I) or t.startswith(("#", "//", "/")) or "{" in t or "<" in t:
            continue
        t = t.split("#", 1)[0]
        if not t:
            continue
        dest = (skill_file.parent / t).resolve()
        try:
            dest.relative_to(repo_root.resolve())
        except ValueError:
            continue
        if dest.exists():
            continue
        if tree is not None:
            rel = dest.relative_to(repo_root.resolve()).as_posix()
            if rel in tree or any(p.startswith(rel.rstrip("/") + "/") for p in tree):
                continue
        bad.append(t)
    return bad


def sanity_upstream(skill_file: Path, repo_root: Path, tree_paths: set[str] | None = None) -> list[str]:
    """Structure, valid metadata, coherent purpose and no broken references, on the upstream skill file."""
    errs = []
    s = read_skill_file(skill_file)
    if s is None:
        return ["not an agent skill file"]
    text = s["text"]
    if not text.strip():
        return ["skill file is empty"]
    if s.get("invalid"):
        errs.append(s["invalid"])
    if s["kind"] != "skill.json" and not _frontmatter_ok(text):
        errs.append("frontmatter is not valid YAML")
    if s["kind"] == "skill.md" and not text.lstrip().startswith("---"):
        errs.append("SKILL.md has no YAML frontmatter")
    name = str(s.get("name") or "").strip()
    if not name:
        errs.append("no skill name")
    desc = " ".join(str(s.get("description") or "").split())
    if not desc:
        errs.append("no description (metadata)")
    elif len(desc) < 20 or len(re.findall(r"[A-Za-z]{2,}", desc)) < 3:
        errs.append("description does not state a coherent purpose")
    elif PLACEHOLDER_RE.search(desc):
        errs.append("description is a placeholder")
    body = s.get("body") or ""
    if len(body.strip()) < 80:
        errs.append("instructions are missing or too short")
    broken_references.tree = tree_paths
    bad = broken_references(skill_file, text, repo_root)
    if bad:
        errs.append("broken references: " + ", ".join(bad[:5]))
    return errs


def sanity_library(skill_dir: Path) -> list[str]:
    """Sanity of a skill already in the library: the repo validator plus broken relative links."""
    import validate

    errs = list(validate.validate_skill(skill_dir))
    md = skill_dir / "SKILL.md"
    if md.is_file():
        bad = broken_references(md, md.read_text(encoding="utf-8", errors="replace"), ROOT)
        if bad:
            errs.append("broken references: " + ", ".join(bad[:5]))
    return errs


# ------------------------------------------------------------------------------ (c) build
def tier_for(text: str) -> str:
    """Tier from the Router's tier_cues() when SkilLab-Router is installed (as in the batch import), else handy."""
    try:
        from skillab_router.classify import tier_cues
    except ImportError:
        return "handy"
    cues = tier_cues(text)
    if not cues:
        return "handy"
    # sentinel is the curated healer set: discovered skills never join it (tests pin the sentinel count),
    # so they map to handy, coding or architecture only.
    tiers = [x for x in TIER_ORDER if x != "sentinel"] + ["handy"]
    tier = max(tiers, key=lambda x: (cues.get(x, 0), -tiers.index(x)))
    if tier == "handy" and cues.get("sentinel", 0) > max(cues.get("coding", 0), cues.get("architecture", 0)) \
            and cues.get("sentinel", 0) > 0:
        tier = "coding" if cues.get("coding", 0) >= cues.get("architecture", 0) else "architecture"
    return tier


def category_of(repo: str) -> str:
    return slug(repo.replace("/", "-"))


def register_category(tier: str, category: str, repo: str) -> None:
    """Make sure tier/category exists in tools/importers/categories.py (discovery block) and in memory."""
    import categories
    import common

    key = tier + "/" + category
    if key in categories.CATEGORIES:
        return
    path = ROOT / "tools" / "importers" / "categories.py"
    text = path.read_text(encoding="utf-8")
    line = '    "%s": {"title": "Discovered in %s", "label": "%s"},\n' % (key, repo, LABELS[tier])
    if DISCOVERY_BEGIN in text:
        text = text.replace(DISCOVERY_END, line + DISCOVERY_END, 1)
    else:
        anchor = "    # END GENERATED: batch2 categories\n"
        block = DISCOVERY_BEGIN + line + DISCOVERY_END
        if anchor in text:
            text = text.replace(anchor, anchor + block, 1)
        else:
            text = text.rstrip("\n") + "\n" + block
    path.write_text(text, encoding="utf-8", newline="\n")
    entry = {"title": "Discovered in %s" % repo, "label": LABELS[tier]}
    categories.CATEGORIES[key] = entry
    common.CATEGORIES[key] = entry


def build_skill(clone: Path, tree: list[tuple[str, int]], cand: dict, skill: dict, sid: str) -> Path:
    """Build one discovered skill into skills/<tier>/<source-repo>/<id>/ with write_skill(); returns the folder."""
    import common
    from discover import copyright_holder, license_file, skill_folder_paths
    from import_sources import agent_to_skill_body, describe, sanitize, title_of

    src_file = clone / skill["path"]
    s = read_skill_file(src_file)
    repo = cand["repo"]
    lic, own_license = resolve_license(clone, src_file, "MIT")
    desc = " ".join(str(s["description"]).split())
    tier = tier_for("%s %s %s" % (s["name"], Path(skill["path"]).parent.name.replace("-", " "), desc))
    category = category_of(repo)
    register_category(tier, category, repo)
    use = common.use_from_description(desc) if desc else "the user needs %s" % title_of(sid).lower()
    holder = copyright_holder(clone, repo.split("/")[0])
    sha = cand.get("commit", "")
    folder = skill["dir"]
    url = "https://github.com/%s/tree/%s/%s" % (repo, sha, folder) if folder else "https://github.com/%s/blob/%s/%s" % (
        repo, sha, skill["path"])
    spec = {"id": sid, "tier": tier, "category": category, "title": title_of(sid),
            "description": desc or describe(use), "use": use,
            "guidance": agent_to_skill_body(sanitize(s["body"] or desc)),
            "origin": "imported", "license": lic,
            "source": {"repo": repo, "url": url, "path": skill["path"], "commit": sha[:12], "license": lic,
                       "author": holder},
            "tags": [category]}
    dest = common.write_skill(spec)
    # sibling files of the skill (references, scripts) travel with it, except other skills' files and huge files
    for rel in skill_folder_paths(tree, skill["path"]):
        if rel == skill["path"] or rel.rsplit("/", 1)[-1].lower() in ("skill.md",):
            continue
        sub = Path(rel).relative_to(folder) if folder else Path(rel)
        if any(part.startswith(".") for part in sub.parts):
            continue
        target = dest / sub
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(clone / rel, target)  # keeps the executable bit (hub lint W105)
        try:
            with open(target, "rb") as fh:
                if fh.read(2) == b"#!":  # hub lint W105: a shebang script must be executable
                    target.chmod(target.stat().st_mode | 0o111)
        except OSError:
            pass
    for own in folder_license_files(own_license.parent) if own_license else []:
        target = dest / own.name
        if not target.exists():
            shutil.copyfile(own, target)
    lf = own_license or license_file(clone)
    lic_dir = ROOT / "licenses"
    lic_dir.mkdir(exist_ok=True)
    lic_path = lic_dir / ("%s-%s.txt" % (repo.replace("/", "__"), lic))
    if lf and not lic_path.exists():
        lic_path.write_text(lf.read_text(encoding="utf-8", errors="replace"), encoding="utf-8", newline="\n")
    rubric = ROOT / "evals" / "rubrics" / (sid + ".yaml")
    if not rubric.exists():
        try:
            from skillab_test.golden import scaffold_rubric

            rubric.parent.mkdir(parents=True, exist_ok=True)
            rubric.write_text(scaffold_rubric(dest), encoding="utf-8", newline="\n")
        except ImportError:
            pass
    return dest


def remove_built(dest: Path) -> None:
    sid = dest.name
    shutil.rmtree(dest, ignore_errors=True)
    rubric = ROOT / "evals" / "rubrics" / (sid + ".yaml")
    if rubric.exists():
        rubric.unlink()


# ------------------------------------------------------------------------------ (c) suite
def run_cmd(args: list[str], cwd: Path = ROOT, timeout: int = 3600, env: dict | None = None) -> tuple[int, str]:
    res = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                         env={**os.environ, **(env or {})})
    return res.returncode, (res.stdout + res.stderr)


def run_suite(new_ids: list[str], golden: bool = True, python: str = sys.executable) -> dict:
    """Full suite on the working tree: manifest rebuild, validate, ruff, pytest, hub lint + fake model, QG."""
    bindir = str(Path(python).parent)
    steps: dict[str, dict] = {}

    def step(name: str, args: list[str], timeout: int = 3600) -> bool:
        code, out = run_cmd(args, timeout=timeout)
        steps[name] = {"ok": code == 0, "tail": "\n".join(out.strip().splitlines()[-25:])}
        return code == 0

    step("manifest", [python, "tools/build_manifest.py"])
    step("validate", [python, "tools/validate.py"])
    step("manifest-check", [python, "tools/build_manifest.py", "--check"])
    step("ruff", [python, "-m", "ruff", "check", "tools", "tests"])
    step("pytest", [python, "-m", "pytest", "-q", "-p", "no:cacheprovider"])
    try:
        import skillab_hub  # noqa: F401

        step("hub-lint-and-fake-model", [python, "tools/ecosystem_check.py", "--strict"])
    except ImportError:
        steps["hub-lint-and-fake-model"] = {"ok": True, "tail": "skipped: SkilLab-hub not installed"}
    golden_failed: dict[str, str] = {}
    if golden and new_ids:
        args = [str(Path(bindir) / "skillab-test") if (Path(bindir) / "skillab-test").exists() else "skillab-test", "golden", "validate"]
        for sid in new_ids:
            args += ["--skill", sid]
        if step("golden-validate", args):
            args = [str(Path(bindir) / "skillab-test") if (Path(bindir) / "skillab-test").exists() else "skillab-test", "qg"]
            for sid in new_ids:
                args += ["--skill", sid]
            out_file = ROOT / "qg-discovery.json"
            ok = step("qg", args + ["--model", "ollama:qwen2.5:1.5b", "--out", str(out_file)], timeout=7200)
            if out_file.is_file():
                data = json.loads(out_file.read_text(encoding="utf-8"))
                for v in (data.get("gate") or {}).get("skills", []):
                    if not v.get("passed", True):
                        golden_failed[v["skill"]] = "; ".join(v.get("reasons") or []) or "below the threshold"
                out_file.unlink()
            if not ok and not golden_failed:
                golden_failed["*"] = steps["qg"]["tail"][-400:]
        else:
            golden_failed["*"] = "rubric validation failed"
    ok = all(s["ok"] for s in steps.values())
    return {"ok": ok, "steps": steps, "golden_failed": golden_failed}
