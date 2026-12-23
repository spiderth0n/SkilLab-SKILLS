"""Shared helpers for validate.py, build_manifest.py, the MCP server and the tests. Needs PyYAML."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TIER_ORDER = ["handy", "coding", "architecture", "sentinel"]
FM_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)

# Ugly but it works, don't refactor: skilllib reaches into tools/importers through sys.path to get the category
# map, instead of being a proper package. validate, build_manifest and discovery all import it this way.
sys.path.insert(0, str(Path(__file__).parent / "importers"))
from categories import CATEGORIES, TIERS  # noqa: E402, F401  (TIERS is re-exported)


@dataclass
class SkillRecord:
    path: Path
    frontmatter: dict
    body: str
    data: dict

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def parse_skill_md(text: str) -> tuple[dict, str]:
    text = text.replace("\r\n", "\n")
    m = FM_RE.match(text)
    if not m:
        return {}, text
    data = yaml.safe_load(m.group(1)) or {}
    return (data if isinstance(data, dict) else {}), text[m.end():]


def skill_dirs(root: Path = SKILLS) -> list[Path]:
    out = []
    for md in root.rglob("SKILL.md"):
        rel = md.relative_to(root).parts
        if any(p.startswith("_") or p.startswith(".") for p in rel):
            continue
        out.append(md.parent)
    return sorted(out, key=sort_key)


def sort_key(p: Path) -> tuple:
    parts = p.relative_to(SKILLS).parts if p.is_relative_to(SKILLS) else p.parts
    tier = parts[0] if parts else ""
    return (TIER_ORDER.index(tier) if tier in TIER_ORDER else 99,) + tuple(parts[1:])


def load(path: Path) -> SkillRecord:
    fm, body = parse_skill_md((path / "SKILL.md").read_text(encoding="utf-8"))
    data = yaml.safe_load((path / "skill.yaml").read_text(encoding="utf-8")) if (path / "skill.yaml").is_file() else {}
    return SkillRecord(path=path, frontmatter=fm, body=body, data=data or {})


def load_all() -> list[SkillRecord]:
    return [load(p) for p in skill_dirs()]


def category_title(tier: str, category: str) -> str:
    return CATEGORIES.get(tier + "/" + category, {}).get("title", category)


def categories_for(tier: str) -> list[str]:
    return [k.split("/", 1)[1] for k in CATEGORIES if k.startswith(tier + "/")]
