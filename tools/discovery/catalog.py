"""The real current catalog, read from the checkout: content hashes, source repos and skill ids.

Content dedupe uses three fingerprints, because imported SKILL.md files are rewritten into the SKILLS format:
  1. SHA-256 of the upstream SKILL.md (line endings normalised, whitespace collapsed), as recorded by the batch
     importer in licenses/PROVENANCE-batch2.json;
  2. the same hash of every SKILL.md in the library as it is now;
  3. content lines: a candidate whose substantial lines (>= 25 chars, Markdown markers removed) are mostly (>= 60 %)
     found inside one library skill counts as the same content. This catches mirrors and the earlier imports that
     have no recorded upstream hash.
Source dedupe: repo + upstream path already recorded in a skill.yaml `source` block, and the set of source repos.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
sys.path.insert(0, str(ROOT / "tools"))


def norm_hash(text: str) -> str:
    """Same as tools/importers/import_batch2.norm_hash."""
    return hashlib.sha256(re.sub(r"\s+", " ", text.replace("\r\n", "\n")).strip().encode("utf-8")).hexdigest()


def content_lines(text: str) -> set[str]:
    text = text.replace("\r\n", "\n")
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, flags=re.S)
    out = set()
    for line in text.split("\n"):
        line = re.sub(r"^\s*(#+|[-*+]|\d+[.)])\s*", "", line)
        line = re.sub(r"[`*_]", "", line)
        line = re.sub(r"\s+", " ", line).strip().lower()
        if len(line) >= 25:
            out.add(line)
    return out


def skill_dirs() -> list[Path]:
    from skilllib import skill_dirs as _dirs

    return _dirs()


class Catalog:
    def __init__(self, root: Path = ROOT, line_threshold: float = 0.6) -> None:
        self.root = root
        self.line_threshold = line_threshold
        self.ids: set[str] = set()
        self.hashes: set[str] = set()
        self.source_repos: set[str] = set()      # lower-case owner/repo
        self.source_paths: set[tuple[str, str]] = set()  # (lower repo, path)
        self.lines: dict[str, set[str]] = {}      # skill id -> content lines
        self.index: dict[str, set[str]] = {}      # line -> skill ids
        self.count = 0
        self._load()

    def _load(self) -> None:
        skills = self.root / "skills"
        for md in sorted(skills.rglob("SKILL.md")):
            rel = md.relative_to(skills).parts
            if any(p.startswith(("_", ".")) for p in rel):
                continue
            d = md.parent
            self.count += 1
            self.ids.add(d.name)
            text = md.read_text(encoding="utf-8", errors="replace")
            self.hashes.add(norm_hash(text))
            ls = content_lines(text)
            for f in d.rglob("*.md"):
                if f.name != "SKILL.md":
                    ls |= content_lines(f.read_text(encoding="utf-8", errors="replace"))
            self.lines[d.name] = ls
            sy = d / "skill.yaml"
            if sy.is_file():
                try:
                    src = (yaml.safe_load(sy.read_text(encoding="utf-8")) or {}).get("source") or {}
                except yaml.YAMLError:
                    src = {}
                if src.get("repo"):
                    repo = str(src["repo"]).lower()
                    self.source_repos.add(repo)
                    if src.get("path"):
                        self.source_paths.add((repo, str(src["path"])))
        prov = self.root / "licenses" / "PROVENANCE-batch2.json"
        if prov.is_file():
            for e in json.loads(prov.read_text(encoding="utf-8")).get("imported", []):
                if e.get("sha256_upstream"):
                    self.hashes.add(e["sha256_upstream"])
        for sid, ls in self.lines.items():
            for line in ls:
                self.index.setdefault(line, set()).add(sid)

    # ------------------------------------------------------------------ queries
    def known_repo(self, repo: str) -> bool:
        return repo.lower() in self.source_repos

    def duplicate(self, text: str, repo: str = "", path: str = "") -> str | None:
        """Why this upstream skill is already in the catalog, or None."""
        if repo and path and (repo.lower(), path) in self.source_paths:
            return "same source repo and path"
        if norm_hash(text) in self.hashes:
            return "same content hash"
        ls = content_lines(text)
        if len(ls) >= 3:
            hits: dict[str, int] = {}
            for line in ls:
                for sid in self.index.get(line, ()):
                    hits[sid] = hits.get(sid, 0) + 1
            if hits:
                sid, n = max(hits.items(), key=lambda kv: kv[1])
                if n / len(ls) >= self.line_threshold:
                    return "same content as %s (%d%% of lines)" % (sid, round(100 * n / len(ls)))
        return None

    def unique_id(self, sid: str, repo: str, taken: set[str]) -> str:
        sid = sid[:61].rstrip("-") or "skill"
        if sid not in self.ids and sid not in taken:
            return sid
        owner = re.sub(r"[^a-z0-9]+", "-", repo.split("/")[0].lower()).strip("-")
        base = sid[: 63 - len(owner)].rstrip("-") + "-" + owner
        cand, n = base, 2
        while cand in self.ids or cand in taken:
            cand, n = "%s-%d" % (base, n), n + 1
        return cand
