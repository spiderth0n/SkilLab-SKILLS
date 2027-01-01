from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from sync_doc_counts import rewrite_text


def test_rewrites_exact_counts_and_keeps_approximate():
    src = "1,371 skills in four tiers, 1336 skills on V1, 1,300+ skills approx, Copyright 2026 skills."
    out = rewrite_text(src, 1384)
    assert "1,384 skills in four tiers" in out
    assert "1384 skills on V1" in out
    assert "1,300+ skills approx" in out
    assert "2026 skills" in out
