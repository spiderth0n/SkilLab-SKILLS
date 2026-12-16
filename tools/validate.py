#!/usr/bin/env python3
"""Validate every skill in skills/<tier>/<category>/<skill-id>/ against the repo's schemas and rules.

    python tools/validate.py          # human summary, exit 1 on any error
    python tools/validate.py --json

Checks: folder layout, SKILL.md frontmatter, skill.yaml against schemas/skill.schema.json, the embedded
input/output JSON Schemas, cases.yaml in the SkilLab-test format (with at least one positive and one
negative case), licence and attribution for imported skills, unique ids, and no empty or TODO fields.
Everything runs offline. skills/sentinel/_proposals/ is ignored on purpose: proposals are not active.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).parent))
from skilllib import CATEGORIES, ROOT, SKILLS, TIERS, load, skill_dirs  # noqa: E402

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TRIGGER_RE = re.compile(r"\b(use (this|it|when|whenever|for|if|to)|when (the )?(user|you|asked|working|someone)|whenever|"
                        r"if (the )?user|trigger(s|ed)?|invoke when)\b", re.I)
PLACEHOLDER_RE = re.compile(r"^\s*(TODO|TBD|FIXME|XXX)\b|\bTODO:|\bTBD\b|lorem ipsum", re.I)
CHECK_KEYS = {"uses_skill", "calls_script", "reads_resource", "asks_confirmation", "output_contains", "output_matches", "max_steps", "judge"}
DEFAULT_KEYS = {"models", "runs", "judge", "max_steps", "user_reply"}
ALLOWED_LICENSES = {"MIT", "Apache-2.0", "CC0-1.0", "CC-BY-4.0", "BSD-2-Clause", "BSD-3-Clause"}
SKILL_SCHEMA = json.loads((ROOT / "schemas" / "skill.schema.json").read_text(encoding="utf-8"))


def walk_strings(value, where=""):
    if isinstance(value, dict):
        for k, v in value.items():
            yield from walk_strings(v, "%s.%s" % (where, k) if where else str(k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from walk_strings(v, "%s[%d]" % (where, i))
    elif isinstance(value, str):
        yield where, value


def check_cases(path: Path) -> list[str]:
    errs = []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        return ["cases.yaml: invalid YAML: %s" % exc]
    if not isinstance(data, dict):
        return ["cases.yaml must be a mapping"]
    unknown = set(data.get("defaults") or {}) - DEFAULT_KEYS
    if unknown:
        errs.append("cases.yaml defaults: unknown keys %s" % sorted(unknown))
    cases = data.get("cases") or []
    if len(cases) < 2:
        errs.append("cases.yaml needs at least 2 cases (found %d)" % len(cases))
    seen, pos, neg = set(), 0, 0
    for i, c in enumerate(cases, 1):
        if not isinstance(c, dict) or not str(c.get("prompt") or "").strip():
            errs.append("case #%d needs a prompt" % i)
            continue
        cid = str(c.get("id") or "case-%d" % i)
        if cid in seen:
            errs.append("duplicate case id %s" % cid)
        seen.add(cid)
        exp, exn = c.get("expect") or {}, c.get("expect_not") or {}
        if not exp and not exn:
            errs.append("case %s has no checks" % cid)
        for block, label in ((exp, "expect"), (exn, "expect_not")):
            bad = set(block) - CHECK_KEYS
            if bad:
                errs.append("case %s %s: unknown checks %s" % (cid, label, sorted(bad)))
        if exn.keys() & {"max_steps", "judge"}:
            errs.append("case %s: max_steps/judge not allowed in expect_not" % cid)
        pos += exp.get("uses_skill") is True
        neg += exp.get("uses_skill") is False
    if not pos:
        errs.append("cases.yaml needs a positive case (expect.uses_skill: true)")
    if not neg:
        errs.append("cases.yaml needs a negative case (expect.uses_skill: false)")
    for i, t in enumerate(data.get("triggers") or [], 1):
        if not isinstance(t, dict) or "expect_skill" not in t or not str(t.get("prompt") or "").strip():
            errs.append("trigger #%d needs prompt and expect_skill" % i)
    try:  # cross-check with SkilLab-test's own parser when it is installed
        from skillab_test.cases import CaseError, parse_cases
        try:
            parse_cases(data, path)
        except CaseError as exc:
            errs.append("SkilLab-test rejects cases.yaml: %s" % exc)
    except ImportError:
        pass
    return errs


def validate_skill(path: Path) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(SKILLS).parts
    if len(rel) != 3:
        return ["skill must live at skills/<tier>/<category>/<skill-id>/ (got %s)" % "/".join(rel)]
    tier, category, sid = rel
    for f in ("SKILL.md", "skill.yaml", "cases.yaml"):
        if not (path / f).is_file():
            errs.append("missing %s" % f)
    if errs:
        return errs
    try:
        rec = load(path)
    except yaml.YAMLError as exc:
        return ["YAML error: %s" % exc]
    fm, data = rec.frontmatter, rec.data
    if tier not in TIERS:
        errs.append("unknown tier %s" % tier)
    if tier + "/" + category not in CATEGORIES:
        errs.append("unknown category %s/%s (register it in tools/importers/categories.py)" % (tier, category))
    errs += ["skill.yaml %s: %s" % ("/".join(str(p) for p in e.path) or "<root>", e.message)
             for e in Draft202012Validator(SKILL_SCHEMA).iter_errors(data)]
    for key in ("input_schema", "output_schema"):
        if isinstance(data.get(key), dict):
            try:
                Draft202012Validator.check_schema(data[key])
            except Exception as exc:  # noqa: BLE001
                errs.append("%s is not a valid JSON Schema: %s" % (key, str(exc).splitlines()[0]))
    if data.get("id") != sid:
        errs.append("skill.yaml id %r != folder %r" % (data.get("id"), sid))
    if data.get("tier") != tier or data.get("category") != category:
        errs.append("skill.yaml tier/category do not match the folder")
    if fm.get("name") != sid or not NAME_RE.match(str(fm.get("name", ""))):
        errs.append("SKILL.md name %r must equal the folder name" % fm.get("name"))
    desc = str(fm.get("description") or "")
    if desc != data.get("description"):
        errs.append("SKILL.md description differs from skill.yaml")
    if not TRIGGER_RE.search(desc):
        errs.append("description must say when to use the skill ('Use when ...')")
    if re.search(r"\bUse when Use\b|\buse this (sub)?agent\b", desc, re.I):
        errs.append("description has agent-voice or doubled 'Use when Use' wording")
    meta = fm.get("metadata") or {}
    if str(meta.get("version")) != str(data.get("version")):
        errs.append("SKILL.md metadata.version differs from skill.yaml version")
    for k in ("tier", "category", "origin"):
        if meta.get(k) != data.get(k):
            errs.append("SKILL.md metadata.%s differs from skill.yaml" % k)
    if fm.get("license") != data.get("license"):
        errs.append("SKILL.md license differs from skill.yaml")
    if len(rec.body.strip()) < 200:
        errs.append("SKILL.md body is too short")
    if "## Example output" not in rec.body or "## Next options" not in rec.body:
        errs.append("SKILL.md needs '## Example output' and '## Next options' sections")
    for line in rec.body.splitlines():
        if re.match(r"^\s*(TODO|TBD)\b", line):
            errs.append("SKILL.md has a placeholder line: %s" % line.strip()[:60])
    for where, s in walk_strings(data):
        if not s.strip():
            errs.append("skill.yaml %s is empty" % where)
        elif PLACEHOLDER_RE.search(s) and not where.startswith(("input_schema", "output_schema")):
            errs.append("skill.yaml %s looks like a placeholder" % where)
    if data.get("origin") == "imported":
        src = data.get("source") or {}
        if not src:
            errs.append("imported skill needs a source block")
        elif src.get("license") not in ALLOWED_LICENSES:
            errs.append("source licence %r is not redistributable" % src.get("license"))
        else:
            lic = ROOT / "licenses" / ("%s-%s.txt" % (src["repo"].replace("/", "__"), src["license"]))
            if not lic.is_file():
                errs.append("missing licence text %s" % lic.relative_to(ROOT).as_posix())
            for k in ("source_url", "source_license", "source_author"):
                if not meta.get(k):
                    errs.append("SKILL.md metadata.%s is required for imported skills" % k)
    elif data.get("source") is not None:
        errs.append("original skills must have source: null")
    errs += check_cases(path / "cases.yaml")
    return errs


def validate_all() -> dict:
    dirs = skill_dirs()
    report = {"skills": len(dirs), "errors": {}, "ids": {}}
    for d in dirs:
        errs = validate_skill(d)
        if errs:
            report["errors"][d.relative_to(ROOT).as_posix()] = errs
        report["ids"].setdefault(d.name, []).append(d.relative_to(ROOT).as_posix())
    for sid, paths in report["ids"].items():
        if len(paths) > 1:
            report["errors"].setdefault(paths[0], []).append("duplicate id %s also at %s" % (sid, ", ".join(paths[1:])))
    stray = [p.relative_to(ROOT).as_posix() for p in SKILLS.rglob("*") if p.is_dir() and p.parent.parent.parent == SKILLS
             and not (p / "SKILL.md").exists() and not any(x.startswith("_") for x in p.relative_to(SKILLS).parts)]
    for s in stray:
        report["errors"].setdefault(s, []).append("folder at skill depth without SKILL.md")
    report["ok"] = not report["errors"]
    del report["ids"]
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    report = validate_all()
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print("validated %d skills: %s" % (report["skills"], "OK" if report["ok"] else "%d with errors" % len(report["errors"])))
        for path, errs in list(report["errors"].items())[:40]:
            for e in errs:
                print("  %s: %s" % (path, e))
        if report["ok"]:
            print("Next options: run python tools/build_manifest.py, run make test, or add a skill.")
        else:
            print("Next options: fix the errors above, then rerun python tools/validate.py.")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
