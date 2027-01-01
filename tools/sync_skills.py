#!/usr/bin/env python3
"""Sync master skills from main into every active SkilLab-SKILLS branch via PRs.

- Never force-pushes and never auto-merges.
- Skips main, sync/* branches, and branches belonging to closed/merged PRs.
- Preserves proposed extra skills on discovery/*, discover/*, promote/*, sentinel/* branches.
- Regenerates manifest, CATALOG, README tables, and doc counts in the same pass.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEEP_EXTRAS_PREFIXES = ("discovery/", "discover/", "promote/", "sentinel/")


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=check)


def skill_dirs(ref: str) -> dict[str, str]:
    out = run(["git", "ls-tree", "-r", "--name-only", ref, "skills/"]).stdout
    dirs: dict[str, str] = {}
    for line in out.splitlines():
        if line.endswith("/SKILL.md"):
            d = line[: -len("/SKILL.md")]
            dirs[d.split("/")[-1]] = d
    return dirs


def closed_pr_branches() -> set[str]:
    res = run(["gh", "pr", "list", "--state", "closed", "--json", "headRefName", "--limit", "200"], check=False)
    if res.returncode != 0:
        return set()
    try:
        return {item["headRefName"] for item in json.loads(res.stdout) if item.get("headRefName")}
    except json.JSONDecodeError:
        return set()


def remote_branches() -> list[str]:
    out = run(["git", "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/"]).stdout
    out_branches: list[str] = []
    for line in out.splitlines():
        name = line.removeprefix("origin/")
        if not name or name == "HEAD" or name == "main" or name.startswith("sync/"):
            continue
        out_branches.append(name)
    return sorted(out_branches)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", help="Sync only this specific branch (e.g. on branch create event)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    run(["git", "fetch", "origin", "--prune"])
    master = skill_dirs("origin/main")
    rubrics = set(run(["git", "ls-tree", "-r", "--name-only", "origin/main", "evals/rubrics/"]).stdout.splitlines())
    skip_closed = closed_pr_branches()

    branches = [args.target] if args.target else remote_branches()
    synced = 0
    for br in branches:
        if br == "main" or br.startswith("sync/") or br in skip_closed:
            continue
        br_skills = skill_dirs(f"origin/{br}")
        missing = sorted(set(master) - set(br_skills))
        if not missing:
            continue
        print(f"{br}: missing {len(missing)} master skill(s)")
        if args.dry_run:
            synced += 1
            continue
        sync_br = f"sync/auto-{br.replace('/', '-')}"
        run(["git", "checkout", "-B", sync_br, f"origin/{br}"])
        paths = [master[sid] for sid in missing]
        rubric_paths = [
            p for sid in missing
            for p in (f"evals/rubrics/{sid}.yaml", f"evals/rubrics/{sid}-more.yaml")
            if p in rubrics
        ]
        run(["git", "checkout", "origin/main", "--", *paths, *rubric_paths, "licenses/", "tools/importers/categories.py"])
        run([sys.executable, "tools/build_manifest.py"])
        run([sys.executable, "tools/sync_doc_counts.py"])
        if not run(["git", "status", "--porcelain"]).stdout.strip():
            continue
        run(["git", "add", "-A"])
        run(["git", "commit", "-m", f"Auto-sync {len(missing)} missing master skill(s) from main into {br}"])
        run(["git", "push", "-u", "origin", sync_br])
        existing = run(["gh", "pr", "list", "--head", sync_br, "--base", br, "--state", "open", "--json", "number"], check=False)
        if existing.returncode == 0 and json.loads(existing.stdout or "[]"):
            print(f"Updated existing sync PR for {br}")
        else:
            keep_note = " (proposed extras preserved)" if br.startswith(KEEP_EXTRAS_PREFIXES) else ""
            run([
                "gh", "pr", "create",
                "--base", br, "--head", sync_br,
                "--title", f"Auto-sync: add {len(missing)} missing master skill(s) to {br}",
                "--body", f"Automated skill sync from main ({len(master)} master skills){keep_note}. Rebuilt manifest, CATALOG, and doc counts. Review and merge manually.",
            ])
        synced += 1
    print(f"Done: {synced} branch(es) synced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
