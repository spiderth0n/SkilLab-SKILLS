"""CLI: python -m tools.discovery <command>

  discover   on demand: list new MIT skill repos on GitHub (deduped against the catalog), no writes to GitHub
  nightly    the 2 AM IST run: discovery + three-filter chain + one pull request + full-library sweep + issues
  sweep      the full-library sweep only (sanity + MalSkill on every skill)
  topic      topic-driven discovery pipeline (search, dedupe, licence routing, MalSkill, convert, QG, tune)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m tools.discovery", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("discover", help="list candidate MIT skill repos (on demand)")
    d.add_argument("--json", action="store_true", help="print JSON instead of a table")
    d.add_argument("--out", type=Path, help="also write the candidate list as JSON to this file")
    d.add_argument("--max-repos", type=int, default=40, help="inspect at most this many repos (default 40)")
    d.add_argument("--include-known", action="store_true",
                   help="also list repos already imported, showing only their skills that are new to the catalog")

    n = sub.add_parser("nightly", help="discovery + filter chain + PR + full-library sweep + report")
    n.add_argument("--dry-run", action="store_true",
                   help="do everything locally but push no branch and open, comment on or assign no issue or PR")
    n.add_argument("--max-repos", type=int, default=40)
    n.add_argument("--max-skills", type=int, default=25, help="build and test at most this many new skills per run")
    n.add_argument("--no-golden", action="store_true", help="skip QG (local debugging only)")
    n.add_argument("--report-out", type=Path, help="write the report Markdown here")
    n.add_argument("--result-out", type=Path, help="write the machine-readable result JSON here")

    s = sub.add_parser("sweep", help="sanity + MalSkill on every skill in the library")
    s.add_argument("--json", action="store_true")

    t = sub.add_parser("topic", help="topic-driven discovery: search, dedupe, licence routing, MalSkill, convert, QG pre-screen, tune")
    t.add_argument("--topic", type=Path, required=True, help="topic spec YAML")
    t.add_argument("--work", type=Path, default=Path("topic-work"), help="cache, QG outputs and topic-result.json")
    t.add_argument("--stage", choices=["search", "dedupe", "licence", "malskill", "convert", "prescreen", "tune"],
                   default="tune", help="stop after this stage (default: tune)")
    t.add_argument("--max-candidates", type=int, default=60)
    t.add_argument("--qg-threshold", type=float, default=None,
                   help="QG pass threshold, alone and chained (default: the topic spec's qg_threshold, else 100)")
    t.add_argument("--json", action="store_true", help="print the report as JSON")
    t.add_argument("--open-pr", action="store_true", help="after tuning, push --pr-branch and open ONE review PR into main")
    t.add_argument("--pr-branch", default=None, help="branch for the skills pull request (default discover/<topic>-skills)")

    a = ap.parse_args(argv)
    if a.cmd == "discover":
        import discover

        res = discover.run(max_repos=a.max_repos, include_known=a.include_known)
        text = json.dumps(res, indent=2, ensure_ascii=False) if a.json else discover.table(res)
        print(text)
        if a.out:
            a.out.write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if a.cmd == "topic":
        import topic_pipeline

        res = topic_pipeline.run_pipeline(a.topic, a.work, stage=a.stage, max_candidates=a.max_candidates,
                                          qg_threshold=a.qg_threshold)
        if a.json:
            print(json.dumps(res, indent=2, ensure_ascii=False, default=str))
        else:
            for k, v in res["stages"].items():
                print("%s: %s" % (k, json.dumps(v, ensure_ascii=False, default=str)[:3000]))
        if a.open_pr and a.stage == "tune":
            branch = a.pr_branch or "discover/%s-skills" % res["topic"]
            print("pr:", topic_pipeline.open_pr(res, branch))
        return 0
    if a.cmd == "sweep":
        import nightly

        res = nightly.sweep()
        print(json.dumps(res, indent=2, ensure_ascii=False) if a.json else nightly.sweep_text(res))
        return 0
    import nightly

    return nightly.run(dry_run=a.dry_run, max_repos=a.max_repos, max_skills=a.max_skills, golden=not a.no_golden,
                       report_out=a.report_out, result_out=a.result_out)


if __name__ == "__main__":
    raise SystemExit(main())
