"""Find MIT-licensed GitHub repos that hold agent skill files, and dedupe them against the current catalog.

Search (GitHub REST search API, per-run GITHUB_TOKEN):
  code search   filename:SKILL.md license:mit | filename:skill.json license:mit | filename:SKILL.yaml license:mit
  repo search   license:mit topic:agent-skills | topic:claude-skills | topic:claude-code-skills
Every repo's licence is confirmed again from GET /repos/{owner}/{repo} (license.spdx_id == MIT); anything else is dropped.
Skill files: SKILL.md, SKILL.yaml/SKILL.yml, and skill.json when it is an agent skill (has name + description/
instructions and is not an Alexa skill manifest). Summaries come from the skill frontmatter/description or the repo
description. No LLM is used.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml
from catalog import ROOT, Catalog, norm_hash
from github import GitHub, GitHubError

CODE_QUERIES = ["filename:SKILL.md license:mit", "filename:skill.json license:mit", "filename:SKILL.yaml license:mit"]
REPO_QUERIES = ["license:mit topic:agent-skills", "license:mit topic:claude-skills", "license:mit topic:claude-code-skills"]
SKILL_NAMES = {"skill.md", "skill.yaml", "skill.yml", "skill.json"}
FM = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)
OURS = {"spiderth0n/skillab", "spiderth0n/skillab-skills", "spiderth0n/skillab-router", "spiderth0n/skillab-hub",
        "spiderth0n/skillab-test", "spiderth0n/skillab-malskill", "spiderth0n/skillab-firebox",
        "spiderth0n/skillab-firecracker"}


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")[:64].strip("-")


def split_fm(text: str) -> tuple[dict, str]:
    text = text.replace("\r\n", "\n")
    m = FM.match(text)
    if not m:
        return {}, text
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        data = {"__invalid__": True}
    return (data if isinstance(data, dict) else {"__invalid__": True}), text[m.end():]


def one_line(text: str, limit: int = 160) -> str:
    t = " ".join(str(text or "").split())
    return t if len(t) <= limit else t[: limit - 1].rsplit(" ", 1)[0] + "…"


def read_skill_file(path: Path) -> dict | None:
    """Normalise one skill file to {name, description, body, text, kind}; None when it is not an agent skill."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    kind = path.name.lower()
    if kind == "skill.json":
        try:
            data = json.loads(text)
        except ValueError:
            return {"name": path.parent.name, "description": "", "body": "", "text": text, "kind": kind,
                    "invalid": "skill.json is not valid JSON"}
        if not isinstance(data, dict) or "publishingInformation" in data or "manifest" in data:
            return None  # Alexa skill manifest or something else
        if not (data.get("description") or data.get("instructions")):
            return None
        body = data.get("instructions") or data.get("prompt") or ""
        if isinstance(body, list):
            body = "\n".join(str(x) for x in body)
        return {"name": str(data.get("name") or path.parent.name), "description": str(data.get("description") or ""),
                "body": str(body), "text": text, "kind": kind, "meta": data}
    fm, body = split_fm(text)
    name = str(fm.get("name") or (path.parent.name if kind == "skill.md" else path.stem))
    return {"name": name, "description": str(fm.get("description") or ""), "body": body, "text": text, "kind": kind,
            "meta": fm, "invalid": "frontmatter is not valid YAML" if fm.get("__invalid__") else ""}


def find_skill_files(clone: Path) -> list[Path]:
    out = []
    for p in sorted(clone.rglob("*")):
        if not p.is_file() or p.name.lower() not in SKILL_NAMES:
            continue
        rel = p.relative_to(clone).parts
        if any(part in (".git", "node_modules", "vendor") for part in rel):
            continue
        out.append(p)
    # a folder with both SKILL.md and skill.json/yaml counts once, by SKILL.md
    md_dirs = {p.parent for p in out if p.name.lower() == "skill.md"}
    return [p for p in out if p.name.lower() == "skill.md" or p.parent not in md_dirs]


MAX_FILE_BYTES = 1024 * 1024          # bigger single files (videos, datasets) are not fetched
ROOT_EXTRAS = ("license", "licence", "copying", "readme.md")


def _git(args: list[str], cwd: Path | None = None, stdin: str | None = None) -> str:
    res = subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, timeout=600, input=stdin)
    return res.stdout


def clone_repo(full_name: str, dest: Path) -> str:
    """Shallow, sparse, blobless clone over public HTTPS (no credentials): only the commit and the file tree.
    Files are fetched later by fetch_paths(). Returns the HEAD commit."""
    _git(["clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", "https://github.com/%s.git" % full_name,
          str(dest)])
    return _git(["rev-parse", "HEAD"], cwd=dest).strip()


def list_tree(dest: Path) -> list[tuple[str, int]]:
    """(path, size) of every blob at HEAD, from the tree only (no file contents downloaded).

    No -l: in a blobless partial clone, asking for blob sizes makes git fetch every blob (the whole repo).
    Sizes are 0 here; MAX_FILE_BYTES is enforced after fetching, by drop_large_files().
    """
    out = []
    for line in _git(["ls-tree", "-r", "HEAD"], cwd=dest).splitlines():
        meta, _, path = line.partition("\t")
        parts = meta.split()
        if len(parts) >= 2 and parts[1] == "blob":
            out.append((path, 0))
    return out


def skill_paths(tree: list[tuple[str, int]]) -> list[str]:
    paths = [p for p, _ in tree if p.rsplit("/", 1)[-1].lower() in SKILL_NAMES
             and not any(part in ("node_modules", "vendor") for part in p.split("/"))]
    md_dirs = {p.rsplit("/", 1)[0] if "/" in p else "" for p in paths if p.rsplit("/", 1)[-1].lower() == "skill.md"}
    return sorted(p for p in paths if p.rsplit("/", 1)[-1].lower() == "skill.md"
                  or (p.rsplit("/", 1)[0] if "/" in p else "") not in md_dirs)


def root_extras(tree: list[tuple[str, int]]) -> list[str]:
    return [p for p, s in tree if "/" not in p and p.lower().startswith(ROOT_EXTRAS) and s <= MAX_FILE_BYTES]


def _pattern(path: str) -> str:
    """A literal sparse-checkout (gitignore-style) pattern for one path."""
    return "/" + re.sub(r"([\\*?\[\] ])", lambda m: "\\" + m.group(1), path)


def fetch_paths(dest: Path, paths: list[str]) -> int:
    """Sparse-checkout exactly these files (cone mode off). Returns the bytes now on disk outside .git."""
    if paths:
        _git(["sparse-checkout", "set", "--no-cone", "--stdin"], cwd=dest,
             stdin="".join(_pattern(p) + "\n" for p in sorted(set(paths))))
        _git(["checkout", "-q"], cwd=dest)
    drop_large_files(dest)
    total = 0
    for f in dest.rglob("*"):
        if ".git" not in f.relative_to(dest).parts and f.is_file():
            total += f.stat().st_size
    return total


def drop_large_files(dest: Path) -> None:
    """Remove fetched files bigger than MAX_FILE_BYTES (videos, datasets) to keep disk use small."""
    for f in dest.rglob("*"):
        if ".git" in f.relative_to(dest).parts or not f.is_file():
            continue
        if f.stat().st_size > MAX_FILE_BYTES:
            f.unlink()


def skill_folder_paths(tree: list[tuple[str, int]], skill_path: str) -> list[str]:
    """Every file of one skill's folder (the folder holding its skill file), skipping very large files.
    A skill file at the repo root owns only itself."""
    if "/" not in skill_path:
        return [skill_path]
    folder = skill_path.rsplit("/", 1)[0] + "/"
    return [p for p, s in tree if p.startswith(folder) and s <= MAX_FILE_BYTES]


def license_file(clone: Path) -> Path | None:
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "COPYING"):
        if (clone / name).is_file():
            return clone / name
    return None


def copyright_holder(clone: Path, fallback: str) -> str:
    lf = license_file(clone)
    if lf:
        m = re.search(r"Copyright\s*(?:\(c\)|©)?\s*(?:\d{4}(?:\s*[-,]\s*\d{4})?\s*)?([^\n]+)", lf.read_text(encoding="utf-8", errors="replace"), re.I)
        if m and m.group(1).strip():
            return m.group(1).strip().rstrip(".")[:120]
    return fallback


def search_repos(gh: GitHub) -> tuple[list[str], list[str]]:
    names: list[str] = []
    errors: list[str] = []
    for q in CODE_QUERIES:
        try:
            for item in gh.search_code(q):
                n = (item.get("repository") or {}).get("full_name")
                if n and n not in names:
                    names.append(n)
        except GitHubError as exc:
            errors.append("code search %r failed: %s" % (q, exc))
    for q in REPO_QUERIES:
        try:
            for item in gh.search_repos(q):
                n = item.get("full_name")
                if n and n not in names:
                    names.append(n)
        except GitHubError as exc:
            errors.append("repo search %r failed: %s" % (q, exc))
    return names, errors


def inspect_repo(full_name: str, clone: Path, cat: Catalog, info: dict, paths: list[str],
                 seen: dict[str, str] | None = None) -> dict:
    """Skill files of one repo (already fetched into the sparse checkout), split into new and duplicate skills."""
    skills, dups = [], []
    seen = {} if seen is None else seen
    for rel in paths:
        p = clone / rel
        if not p.is_file():
            continue
        s = read_skill_file(p)
        if s is None:
            continue
        h = norm_hash(s["text"])
        why = cat.duplicate(s["text"], full_name, rel)
        if not why and h in seen:
            why = "same content as %s in this run" % seen[h]
        if why:
            dups.append({"path": rel, "reason": why})
            continue
        seen[h] = "%s/%s" % (full_name, rel)
        skills.append({"path": rel, "dir": rel.rsplit("/", 1)[0] if "/" in rel else "", "name": s["name"],
                       "description": s["description"], "kind": s["kind"], "sha256": h})
    summary = one_line(info.get("description") or next((s["description"] for s in skills if s["description"]), ""))
    lic = (info.get("license") or {}).get("spdx_id") or "none"
    return {"repo": full_name, "url": "https://github.com/" + full_name, "license": lic,
            "license_confirmed": lic == "MIT", "skill_count": len(skills), "duplicates": len(dups),
            "duplicate_details": dups, "summary": summary, "skills": skills,
            "known_source": cat.known_repo(full_name), "default_branch": info.get("default_branch") or "main"}


def dir_bytes(path: Path) -> int:
    total = 0
    for f in path.rglob("*"):
        try:
            if f.is_file():
                total += f.stat().st_size
        except OSError:
            pass
    return total


def run(max_repos: int = 40, include_known: bool = False, gh: GitHub | None = None, cat: Catalog | None = None,
        workdir: Path | None = None, max_bytes: int = 1024**3, visit=None, rotate: int = 0) -> dict:
    """Search, confirm MIT, sparse-clone, dedupe. Each clone is deleted as soon as it has been inspected.

    Caps: at most max_repos repos cloned, and at most max_bytes of clone data fetched in the run.
    visit(candidate, clone, tree) is called for every candidate repo while its clone still exists (nightly uses it
    to run the filter chain); files it fetches count toward max_bytes.
    rotate shifts the repo order so later nights start where earlier nights stopped (day number).
    """
    gh = gh or GitHub()
    cat = cat or Catalog()
    names, errors = search_repos(gh)
    if names and rotate:
        k = rotate % len(names)
        names = names[k:] + names[:k]
    base = ROOT / ".discovery-tmp"
    if not workdir:
        base.mkdir(exist_ok=True)
    tmp = Path(workdir) if workdir else Path(tempfile.mkdtemp(prefix="skillab-discovery-", dir=str(base)))
    tmp.mkdir(parents=True, exist_ok=True)
    out = {"catalog_skills": cat.count, "repos_seen": len(names), "repos_cloned": 0, "bytes_fetched": 0,
           "candidates": [], "known_sources": [], "not_mit": [], "no_new_skills": [], "errors": errors,
           "stopped": ""}
    seen: dict[str, str] = {}
    try:
        for full in names:
            if out["repos_cloned"] >= max_repos:
                out["stopped"] = "repo cap reached (%d)" % max_repos
                break
            if out["bytes_fetched"] >= max_bytes:
                out["stopped"] = "size cap reached (%d MB)" % (max_bytes // 1024**2)
                break
            if shutil.disk_usage(tmp).free < 2 * 1024**3:
                out["stopped"] = "less than 2 GB free disk"
                break
            if full.lower() in OURS:
                continue
            try:
                info = gh.repo_info(full)
            except GitHubError as exc:
                out["errors"].append("%s: %s" % (full, exc))
                continue
            lic = (info.get("license") or {}).get("spdx_id")
            if lic != "MIT":
                out["not_mit"].append({"repo": full, "license": lic or "none"})
                continue
            known = cat.known_repo(full)
            if known and not include_known:
                out["known_sources"].append(full)
                continue
            dest = tmp / full.replace("/", "__")
            out["repos_cloned"] += 1
            try:
                shutil.rmtree(dest, ignore_errors=True)
                sha = clone_repo(full, dest)
                tree = list_tree(dest)
                sp = skill_paths(tree)
                sizes = dict(tree)
                want = [p for p in sp if sizes.get(p, 0) <= MAX_FILE_BYTES] + root_extras(tree)
                fetch_paths(dest, want)
                fetched = dir_bytes(dest)
                out["bytes_fetched"] += fetched
                c = inspect_repo(full, dest, cat, info, sp, seen)
                c["commit"] = sha
                if c["skill_count"] == 0:
                    out["no_new_skills"].append({"repo": full, "duplicates": c["duplicates"]})
                elif known:
                    out["known_sources"].append(c)
                else:
                    out["candidates"].append(c)
                    if visit is not None:
                        visit(c, dest, tree)
                        out["bytes_fetched"] += dir_bytes(dest) - fetched
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
                err = getattr(exc, "stderr", b"") or b""
                err = err.decode("utf-8", "replace") if isinstance(err, bytes) else str(err)
                out["errors"].append("%s: clone failed (%s) %s" % (full, type(exc).__name__, " ".join(err.split())[:200]))
            finally:
                shutil.rmtree(dest, ignore_errors=True)  # delete each clone as soon as it has been inspected
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        if not workdir:
            try:
                base.rmdir()
            except OSError:
                pass
    return out


def table(res: dict) -> str:
    lines = ["Catalog: %d skills. Repos seen on GitHub: %d. Candidates: %d." % (
        res["catalog_skills"], res["repos_seen"], len(res["candidates"])), ""]
    for c in res["candidates"]:
        lines.append("- %s  (%d new skills, licence %s%s)  %s" % (
            c["url"], c["skill_count"], c["license"], ", confirmed MIT" if c["license_confirmed"] else "", c["summary"]))
    lines += ["", "Repos cloned: %d, fetched %.1f MB. Already imported source repos skipped: %d. Not MIT: %d. No new skills: %d.%s" % (
        res["repos_cloned"], res["bytes_fetched"] / 1024**2, len(res["known_sources"]), len(res["not_mit"]),
        len(res["no_new_skills"]), (" Stopped: " + res["stopped"] + ".") if res["stopped"] else "")]
    for e in res["errors"]:
        lines.append("  error: " + e)
    lines += ["", "Next options: run python -m tools.discovery nightly --dry-run, inspect a candidate repo, or rerun with --include-known."]
    return "\n".join(lines)


if __name__ == "__main__":  # pragma: no cover
    print(table(run()))

ROOT = ROOT  # re-export for callers
