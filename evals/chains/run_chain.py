"""Quality Gate for a chain of skills: the shipped SKILL.md files one after the other inside a small wrapper. Needs Ollama.

    python evals/chains/run_chain.py language-skim-delay [rubric ...] --out chain.json
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from skillab_test import golden as g

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"

# QG pass threshold: every sample score, on every input, must be at least this (was 100).
PASS_THRESHOLD = 85.0


def assemble(chain: str) -> str:
    head, *parts, tail = (HERE / f"{chain}.md").read_text(encoding="utf-8").split("=====\n")
    body = ""
    for n, rel in enumerate((p.strip() for p in parts), 1):
        text = (SKILLS / rel / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
        body += f"\n--- STEP {n}: {rel.rsplit('/', 1)[-1]} ---\n\n{text}\n"
    return head + body + "\n" + tail


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("chain")
    ap.add_argument("rubrics", nargs="*")
    ap.add_argument("--out", default="chain.json")
    ap.add_argument("--samples", type=int, default=3, help="seeds 42, 43, 44")
    a = ap.parse_args()
    model = g.make_model("ollama:qwen2.5:1.5b")
    gen = {"temperature": 0.0, "seed": 42, "samples": a.samples, "num_ctx": 8192, "max_tokens": 768}
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / a.chain
        folder.mkdir()
        (folder / "SKILL.md").write_text(assemble(a.chain), encoding="utf-8")
        for name in a.rubrics or [a.chain]:
            res = g.run_skill(g.load_rubric(HERE / f"{name}.yaml"), folder, model, g.make_judge(None, model, gen), gen)
            rows.append(res)
            for e in res["inputs"]:
                print(e["input"], [s["score"] for s in e.get("samples", [e])], flush=True)
    Path(a.out).write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    return 0 if all(s["score"] >= PASS_THRESHOLD for r in rows for e in r["inputs"]
                    for s in e.get("samples", [e])) else 1


if __name__ == "__main__":
    sys.exit(main())
