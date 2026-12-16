"""Regenerate the original skills (flagships, lean gap-fillers and the Sentinel tier) from their specs.

    python tools/importers/build_originals.py

Needs skillab-test installed (its word-overlap function keeps the offline cases honest).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import write_skill  # noqa: E402
from flagships import FLAGSHIPS  # noqa: E402
from originals_lean import LEAN  # noqa: E402
from sentinel import all_specs  # noqa: E402


def main() -> int:
    specs = FLAGSHIPS + LEAN + all_specs()
    ids = [s["id"] for s in specs]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        raise SystemExit("duplicate ids: %s" % sorted(dupes))
    for s in specs:
        write_skill(s)
    print("wrote %d original skills (%d flagships)" % (len(specs), sum(1 for s in specs if s.get("flagship"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
