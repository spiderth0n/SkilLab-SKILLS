#!/usr/bin/env python3
"""List skills changed since a git base, for the golden-set ship gate.

A skill counts as changed when any file under skills/<tier>/<category>/<id>/ is added or modified, or when its rubric
evals/rubrics/<id>.yaml changes. Deleted skills and the Sentinel proposal queue (skills/sentinel/_proposals) are ignored.

  python tools/changed_skills.py --base origin/main          # ids, one per line
  python tools/changed_skills.py --base <sha> --github-output # also writes skills=<space separated> to $GITHUB_OUTPUT
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def changed_files(base: str) -> list[str]:
    out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AMR", f"{base}...HEAD"], cwd=ROOT, capture_output=True, text=True)
    if out.returncode != 0:  # e.g. no merge base: fall back to a two-dot diff
        out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AMR", base, "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True)
    return [line.strip() for line in out.stdout.splitlines() if line.strip()]


def skills_from(files: list[str]) -> list[str]:
    ids: set[str] = set()
    for f in files:
        parts = Path(f).parts
        if len(parts) >= 5 and parts[0] == "skills" and not any(p.startswith("_") for p in parts[:4]):
            d = ROOT.joinpath(*parts[:4])
            if (d / "SKILL.md").is_file():
                ids.add(parts[3])
        elif len(parts) == 3 and parts[:2] == ("evals", "rubrics") and f.endswith(".yaml"):
            ids.add(Path(f).stem.removesuffix("-more"))  # <id>-more.yaml is a second rubric for the same skill
    return sorted(ids)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--github-output", action="store_true")
    a = ap.parse_args(argv)
    ids = [] if set(a.base) <= {"0"} else skills_from(changed_files(a.base))
    print("\n".join(ids) if ids else "(no skills changed)")
    if a.github_output and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"skills={' '.join(ids)}\ncount={len(ids)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
