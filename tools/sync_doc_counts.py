#!/usr/bin/env python3
"""Refresh exact SkilLab skill counts across documentation and manifest files.

Reads the authoritative total from skills.manifest.json (or --count N) and updates
exact count mentions (e.g. "1,371 skills", "1336 skills", '"skill_count": 1336') in target
files without touching approximate phrases like "1,300+ skills".
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_FILES = (
    "README.md",
    "index.html",
    "docs/CATALOG.md",
    "replin.manifest.json",
    "src/skillab_router/web/index.html",
)

EXACT_SKILLS_RE = re.compile(r"\b([1-9],\d{3}|[1-9]\d{3})(?!\+)(\s+skills\b)", re.IGNORECASE)
JSON_COUNT_RE = re.compile(r'("(?:skill_count|skills_count|total_skills)"\s*:\s*)(\d{3,5})\b')


def read_master_count(root: Path) -> int:
    manifest = root / "skills.manifest.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    return int(data["counts"]["total"])


def format_count(n: int, had_comma: bool) -> str:
    return f"{n:,}" if had_comma else str(n)


def rewrite_text(text: str, count: int) -> str:
    def _sub_prose(m: re.Match[str]) -> str:
        raw = m.group(1)
        val = int(raw.replace(",", ""))
        if val < 1000 or 2020 <= val <= 2035:
            return m.group(0)
        return format_count(count, "," in raw) + m.group(2)

    out = EXACT_SKILLS_RE.sub(_sub_prose, text)
    out = JSON_COUNT_RE.sub(lambda m: f"{m.group(1)}{count}", out)
    return out


def sync_repo(root: Path, count: int, check: bool = False) -> list[Path]:
    changed: list[Path] = []
    for rel in DEFAULT_FILES:
        p = root / rel
        if not p.is_file():
            continue
        orig = p.read_text(encoding="utf-8")
        updated = rewrite_text(orig, count)
        if updated != orig:
            changed.append(p)
            if not check:
                p.write_text(updated, encoding="utf-8")
    return changed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--count", type=int, default=None)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    count = args.count if args.count is not None else read_master_count(args.root)
    changed = sync_repo(args.root, count, check=args.check)
    if args.check:
        if changed:
            print(f"stale skill counts (expected {count}): " + ", ".join(str(p) for p in changed))
            return 1
        print(f"doc skill counts up to date ({count})")
        return 0
    print(f"synced doc skill counts to {count}: {len(changed)} file(s) updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
