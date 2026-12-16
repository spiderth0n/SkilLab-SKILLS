#!/usr/bin/env python3
"""Generate skills.manifest.json, per-tier and per-category index.json files, docs/CATALOG.md and the README tables.

    python tools/build_manifest.py           # write everything
    python tools/build_manifest.py --check   # exit 1 if any generated file is out of date (CI drift check)

Output is deterministic (sorted, no timestamps) so the drift check is reliable on every OS.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from skilllib import ROOT, SKILLS, TIER_ORDER, TIERS, categories_for, category_title, load_all  # noqa: E402

MANIFEST_VERSION = "1.0.0"
REPO = "https://github.com/spiderth0n/SkilLab-SKILLS"
README_START, README_END = "<!-- BEGIN GENERATED: tiers -->", "<!-- END GENERATED: tiers -->"


def entry(rec) -> dict:
    d = rec.data
    src = d.get("source")
    return {
        "id": d["id"], "name": d["name"], "tier": d["tier"], "category": d["category"], "version": d["version"],
        "path": rec.rel, "description": d["description"], "flagship": d["flagship"], "origin": d["origin"], "license": d["license"],
        "triggers": d["triggers"], "input_schema": d["input_schema"], "output_schema": d["output_schema"],
        "failure_modes": d["failure_modes"],
        "entry_prompt": {"file": "SKILL.md", "template": d["prompt_template"]["template"], "variables": d["prompt_template"]["variables"]},
        "speech": d["speech"], "next_options": d["next_options"], "cases_file": rec.rel + "/cases.yaml",
        "source": ({k: src[k] for k in ("repo", "url", "license", "author")} if src else None),
    }


def short(e: dict) -> dict:
    return {k: e[k] for k in ("id", "name", "category", "version", "path", "description", "flagship", "origin", "license")} | {
        "triggers": e["triggers"]["positive"], "speech_friendly": e["speech"]["friendly"]}


def dumps(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def dumps_manifest(m: dict) -> str:
    """Pretty top level, one skill per line: compact on disk, readable in diffs."""
    head = {k: v for k, v in m.items() if k != "skills"}
    body = json.dumps(head, indent=2, ensure_ascii=False)[:-2]
    rows = ",\n".join("    " + json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in m["skills"])
    return body + ',\n  "skills": [\n' + rows + "\n  ]\n}\n"


def build() -> dict[Path, str]:
    recs = load_all()
    entries = [entry(r) for r in recs]
    by_tier = Counter(e["tier"] for e in entries)
    by_cat = Counter("%s/%s" % (e["tier"], e["category"]) for e in entries)
    tiers = []
    for t in TIER_ORDER:
        cats = [{"id": c, "title": category_title(t, c), "count": by_cat["%s/%s" % (t, c)]} for c in categories_for(t) if by_cat["%s/%s" % (t, c)]]
        tiers.append({"id": t, "description": TIERS[t], "count": by_tier[t], "categories": cats})
    manifest = {
        "$schema": "./schemas/manifest.schema.json", "manifest_version": MANIFEST_VERSION, "name": "SkilLab-SKILLS", "repo": REPO,
        "generator": "tools/build_manifest.py",
        "counts": {"total": len(entries), "by_tier": {t: by_tier[t] for t in TIER_ORDER},
                   "by_category": {k: by_cat[k] for k in sorted(by_cat, key=lambda k: (TIER_ORDER.index(k.split("/")[0]), k))},
                   "flagships": sum(e["flagship"] for e in entries), "imported": sum(e["origin"] == "imported" for e in entries),
                   "original": sum(e["origin"] == "original" for e in entries)},
        "tiers": tiers, "skills": entries,
    }
    out: dict[Path, str] = {ROOT / "skills.manifest.json": dumps_manifest(manifest)}
    for t in tiers:
        tier_entries = [e for e in entries if e["tier"] == t["id"]]
        out[SKILLS / t["id"] / "index.json"] = dumps({"tier": t["id"], "description": t["description"], "count": t["count"],
                                                     "categories": t["categories"], "skills": [short(e) for e in tier_entries]})
        for c in t["categories"]:
            ce = [e for e in tier_entries if e["category"] == c["id"]]
            out[SKILLS / t["id"] / c["id"] / "index.json"] = dumps({"tier": t["id"], "category": c["id"], "title": c["title"],
                                                                    "count": len(ce), "skills": [short(e) for e in ce]})
    out[ROOT / "docs" / "CATALOG.md"] = catalog(manifest)
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if README_START in text and README_END in text:
            new = text.split(README_START)[0] + README_START + "\n" + tier_tables(manifest) + README_END + text.split(README_END, 1)[1]
            out[readme] = new
    return out


def esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def tier_tables(m: dict) -> str:
    c = m["counts"]
    lines = ["", "**%d skills**: %s. %d flagship templates, %d original, %d imported with attribution." % (
        c["total"], ", ".join("%s %d" % (t, n) for t, n in c["by_tier"].items()), c["flagships"], c["original"], c["imported"]), ""]
    for t in m["tiers"]:
        lines += ["### %s (%d)" % (t["id"].capitalize(), t["count"]), "", t["description"], "", "| Category | Skills | Examples |", "| --- | ---: | --- |"]
        for cat in t["categories"]:
            names = [e for e in m["skills"] if e["tier"] == t["id"] and e["category"] == cat["id"]]
            flag = [e["id"] for e in names if e["flagship"]]
            sample = flag + [e["id"] for e in names if not e["flagship"]][: max(0, 4 - len(flag))]
            lines.append("| [%s](skills/%s/%s/) | %d | %s |" % (cat["title"], t["id"], cat["id"], cat["count"],
                                                              ", ".join(("**%s**" % s) if s in flag else s for s in sample)))
        lines.append("")
    lines += ["**Bold** = flagship template. Full list with descriptions: [docs/CATALOG.md](docs/CATALOG.md).", ""]
    return "\n".join(lines)


def catalog(m: dict) -> str:
    lines = ["# SkilLab-SKILLS catalog", "", "Generated by tools/build_manifest.py from every skill.yaml. Do not edit by hand.", "",
             "%d skills. Flagship templates are marked with a star." % m["counts"]["total"], ""]
    for t in m["tiers"]:
        lines += ["## %s (%d)" % (t["id"].capitalize(), t["count"]), ""]
        for cat in t["categories"]:
            lines += ["### %s (%d)" % (cat["title"], cat["count"]), "", "| Skill | Description | Origin |", "| --- | --- | --- |"]
            for e in m["skills"]:
                if e["tier"] == t["id"] and e["category"] == cat["id"]:
                    origin = "original" if e["origin"] == "original" else "[%s](%s) (%s)" % (e["source"]["repo"], e["source"]["url"], e["license"])
                    lines.append("| %s[%s](../%s/SKILL.md) | %s | %s |" % ("&#9733; " if e["flagship"] else "", e["id"], e["path"],
                                                                         esc(re.sub(r"\s+", " ", e["description"]))[:300], origin))
            lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if generated files are stale")
    a = ap.parse_args(argv)
    files = build()
    stale = []
    for path, text in files.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != text:
            stale.append(path.relative_to(ROOT).as_posix())
            if not a.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")
    expected = {p for p in files if p.name == "index.json"}
    for idx in SKILLS.rglob("index.json"):
        if idx not in expected and "_proposals" not in idx.parts:
            stale.append(idx.relative_to(ROOT).as_posix() + " (orphan)")
            if not a.check:
                idx.unlink()
    if a.check:
        if stale:
            print("manifest drift: %d generated file(s) out of date:" % len(stale))
            for s in stale[:30]:
                print("  " + s)
            print("Run: python tools/build_manifest.py")
            return 1
        print("manifest up to date (%d generated files)" % len(files))
        return 0
    print("wrote %d file(s); %d changed" % (len(files), len(stale)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
