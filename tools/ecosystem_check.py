#!/usr/bin/env python3
"""Check every skill with the sibling tools: SkilLab-hub lint and SkilLab-test's offline fake model.

    pip install "skillab-hub @ git+https://github.com/spiderth0n/SkilLab-hub" \
                "skillab-test @ git+https://github.com/spiderth0n/SkilLab-test"
    python tools/ecosystem_check.py            # lint (errors fail, warnings reported) + fake-model cases
    python tools/ecosystem_check.py --strict   # warnings fail too
    python tools/ecosystem_check.py --lint-only

Exit code 1 when any check fails. Nothing here calls a real model or the network.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def skill_dirs(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "skills").rglob("SKILL.md") if "_proposals" not in p.parts)


def run_lint(dirs: list[Path], strict: bool) -> tuple[int, int, list[str]]:
    from skillab_hub.lint import lint_path

    errors = warnings = 0
    problems = []
    for d in dirs:
        _, issues = lint_path(d)
        for i in issues:
            if i.severity == "error" or (i.severity == "warning"):
                rel = d.relative_to(ROOT).as_posix()
                problems.append("%s: %s %s %s" % (rel, i.code, i.severity, i.message))
                errors += i.severity == "error"
                warnings += i.severity == "warning"
    return errors, warnings, problems


def run_fake(dirs: list[Path]) -> tuple[int, int, list[str]]:
    from skillab_test.runner import run_tests

    passed = total = 0
    problems = []
    for d in dirs:
        res = run_tests(d, models=["fake"], judge="fake", execute=True)
        for e in res.get("cases", []) + res.get("triggers", []):
            total += 1
            if e["pass_rate"] >= 1.0:
                passed += 1
            else:
                problems.append("%s: %s failed" % (d.relative_to(ROOT).as_posix(), e["id"]))
    return passed, total, problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--strict", action="store_true", help="fail on hub lint warnings too")
    ap.add_argument("--lint-only", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("paths", nargs="*", help="limit to these skill folders")
    a = ap.parse_args(argv)
    dirs = [Path(p).resolve() for p in a.paths] or skill_dirs(ROOT)
    err, warn, lint_problems = run_lint(dirs, a.strict)
    report = {"skills": len(dirs), "lint_errors": err, "lint_warnings": warn, "lint_problems": lint_problems}
    ok = err == 0 and (not a.strict or warn == 0)
    if not a.lint_only:
        passed, total, fake_problems = run_fake(dirs)
        report.update({"fake_passed": passed, "fake_total": total, "fake_problems": fake_problems})
        ok = ok and passed == total
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print("skills: %d" % len(dirs))
        print("SkilLab-hub lint: %d errors, %d warnings" % (err, warn))
        for p in lint_problems[:50]:
            print("  " + p)
        if not a.lint_only:
            print("SkilLab-test fake model: %d/%d cases and triggers pass" % (report["fake_passed"], report["fake_total"]))
            for p in report["fake_problems"][:50]:
                print("  " + p)
        print("OK" if ok else "FAILED")
        print("Next options: fix the first problem listed, rerun with --strict, or run one skill on a real model "
              "with skillab-test test <skill> --model claude.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
