"""Topic-driven skill discovery: find, vet, convert, pre-screen, tune and propose skills for one topic.

Stages, in order, for every candidate:
  1. search     multi-query GitHub code search for SKILL.md files matching the topic's queries
                (or a saved candidate list, so a search can be replayed offline)
  2. dedupe     against the catalog by id, source repo+path, content hash and content lines (catalog.Catalog),
                plus name similarity and description similarity (token cosine)
  3. licence    the skill folder's own LICENSE wins over the repo licence; MIT, Apache-2.0 and CC0-1.0 are
                imported with attribution. Licence is NOT a rejection gate: a non-permissive or unknown licence
                sends the candidate to the clean-room path, which writes a NEW original SkilLab skill (MIT,
                origin original, author spiderth0n / SkilLab) from the candidate's capability only. A similarity
                check (word 5-grams and longest common substring) rejects near-copies of the source. The new
                skill carries no reference to the source.
  4. MalSkill   scan of the skill folder; a malicious verdict stops the skill and opens its own issue assigned to
                spiderth0n (issues.IssueTracker); suspicious verdicts are reported
  5. convert    tools/importers/common.write_skill into skills/<tier>/<category>/<id>; hub lint must be clean
                (no errors, no warnings), plus the repo validator
  6. pre-screen QG (ollama qwen2.5:1.5b, temperature 0, seeds 42/43/44) alone; candidates ranked by score
  7. tune       deterministic rewrites of the skill text (output contract, length budget, do-the-task rule),
                guided by SkilLab skills; the rubric is written once and never changed; a skill is dropped after
                PLATEAU (6) iterations without a new best score, unless it reaches 100 alone AND chained
  8. PR         passing skills, at most 50, go to one pull request into the base branch; never merged here

Token policy: only GITHUB_TOKEN (or GH_TOKEN) from the environment, through github.GitHub. Nothing is auto-merged.
"""

from __future__ import annotations

import base64
import difflib
import json
import math
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(HERE), str(ROOT / "tools"), str(ROOT / "tools" / "importers")):
    if p not in sys.path:
        sys.path.insert(0, p)

import yaml  # noqa: E402
from github import GitHub, GitHubError  # noqa: E402

PERMISSIVE = {"MIT", "Apache-2.0", "CC0-1.0", "BSD-2-Clause", "BSD-3-Clause", "CC-BY-4.0"}
MODEL = "ollama:qwen2.5:1.5b"
PLATEAU = 6
MAX_PR_SKILLS = 50
DEFAULT_THRESHOLD = 100.0   # QG pass threshold; a topic spec or --qg-threshold may lower it
DEFAULT_MAX_TOKENS = 768
# Per-category generation limit. Only raised (e.g. creative-writing: 2048) when outputs are cut off at 768.
CATEGORY_MAX_TOKENS: dict[str, int] = {}
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING")
BT = chr(96)


def slug(text: str) -> str:  # noqa: F811
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")[:64].strip("-")


def load_topic(path: Path) -> dict:
    spec = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    spec.setdefault("topic", Path(path).stem)
    spec.setdefault("queries", [spec["topic"]])
    spec.setdefault("tier", "handy")
    spec.setdefault("category", slug(spec["topic"]))
    spec.setdefault("category_title", spec["topic"].replace("-", " ").capitalize())
    spec.setdefault("skills", {})
    spec.setdefault("candidates", [])
    spec.setdefault("chain_with", "pii-scrubber")
    spec.setdefault("qg_threshold", DEFAULT_THRESHOLD)
    spec.setdefault("category_max_tokens", {})
    return spec


# ------------------------------------------------------------------------------ 1. search
def topic_queries(spec: dict) -> list[str]:
    out = []
    for q in spec["queries"]:
        q = str(q).strip()
        out.append(q if "filename:" in q else q + " filename:SKILL.md")
    return list(dict.fromkeys(out))


def search_topic(spec: dict, gh: GitHub, per_query: int = 40) -> list[dict]:
    """Multi-query code search. Returns [{repo, path, queries:[...]}] deduplicated by repo+path."""
    found: dict[tuple[str, str], dict] = {}
    for q in topic_queries(spec):
        try:
            items = gh.search_code(q, pages=max(1, math.ceil(per_query / 100)))
        except GitHubError as exc:
            print("search failed for %r: %s" % (q, exc), file=sys.stderr)
            continue
        for it in items[:per_query]:
            repo = (it.get("repository") or {}).get("full_name", "")
            path = it.get("path", "")
            if not repo or not path or repo.lower().startswith("spiderth0n/"):
                continue
            e = found.setdefault((repo, path), {"repo": repo, "path": path, "queries": []})
            e["queries"].append(q)
    return list(found.values())


class Fetcher:
    """Reads public upstream files pinned to a commit, through the GitHub API (GITHUB_TOKEN when present)."""

    def __init__(self, gh: GitHub) -> None:
        self.gh = gh
        self._head: dict[str, str] = {}
        self._repo: dict[str, dict] = {}

    def repo(self, full: str) -> dict:
        if full not in self._repo:
            try:
                self._repo[full] = self.gh.repo_info(full)
            except GitHubError:
                self._repo[full] = {}
        return self._repo[full]

    def head(self, full: str) -> str:
        if full not in self._head:
            branch = self.repo(full).get("default_branch") or "HEAD"
            try:
                c = self.gh.request("GET", "/repos/%s/commits/%s" % (full, branch)) or {}
                self._head[full] = c.get("sha", branch)
            except GitHubError:
                self._head[full] = branch
        return self._head[full]

    def file(self, full: str, path: str, ref: str) -> bytes | None:
        from urllib.parse import quote
        try:
            res = self.gh.request("GET", "/repos/%s/contents/%s" % (full, quote(path)), {"ref": ref})
        except GitHubError:
            return None
        if isinstance(res, dict) and res.get("encoding") == "base64":
            return base64.b64decode(res.get("content") or "")
        return None


# ------------------------------------------------------------------------------ 2. dedupe
STOP = set("a an the and or of to for in on with by from as at is are be it its this that use when user users skill "
           "you your their them they can any all into using used via not no do does each other more most than then "
           "also if so such about which who whom what how".split())


def tokens(text: str) -> Counter:
    words = re.findall(r"[a-z][a-z0-9]+", str(text).lower().replace("-", " "))
    return Counter(w[:-1] if len(w) > 4 and w.endswith("s") else w for w in words if w not in STOP and len(w) > 2)


def cosine(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def skill_description(text: str) -> str:
    m = re.search(r"^description:\s*(.*(?:\n[ \t]+.*)*)$", text, re.M)
    return " ".join(m.group(1).split()).strip("'\"|> ") if m else ""


class SimilarityIndex:
    """Name and description similarity against every catalog skill (and earlier candidates of the same run)."""

    def __init__(self, root: Path = ROOT, name_threshold: float = 0.88, desc_threshold: float = 0.75) -> None:
        self.name_threshold = name_threshold
        self.desc_threshold = desc_threshold
        self.entries: list[tuple[str, str, Counter]] = []
        base = root / "skills"
        for md in sorted(base.rglob("SKILL.md")):
            if any(p.startswith(("_", ".")) for p in md.relative_to(base).parts):
                continue
            desc = skill_description(md.read_text(encoding="utf-8", errors="replace"))
            self.entries.append((md.parent.name, slug(md.parent.name), tokens(desc)))

    def add(self, sid: str, desc: str) -> None:
        self.entries.append((sid, slug(sid), tokens(desc)))

    def similar(self, name: str, desc: str) -> str | None:
        s = slug(name)
        tv = tokens(desc)
        for sid, other, ov in self.entries:
            if s and s == other:
                return "same name as %s" % sid
            ratio = difflib.SequenceMatcher(None, s, other).ratio() if s and other else 0.0
            if ratio >= self.name_threshold:
                return "name similar to %s (%.2f)" % (sid, ratio)
            c = cosine(tv, ov)
            if desc and c >= self.desc_threshold:
                return "description similar to %s (%.2f)" % (sid, c)
        return None


# ------------------------------------------------------------------------------ 3. licence

SHORT = {"mit": "MIT", "mit license": "MIT", "apache-2.0": "Apache-2.0", "apache 2.0": "Apache-2.0",
         "cc0-1.0": "CC0-1.0", "cc0 1.0 universal": "CC0-1.0"}


def _detect_license(text: str) -> str | None:
    """SPDX id of a supported licence text, or None when unknown or ambiguous (same rules as V2 tools/license_files.py)."""
    t = " ".join(text.lstrip("\ufeff").lower().split())
    short = SHORT.get(t.strip("# "))
    if short:
        return short
    found = set()
    if re.search(r"apache license,?\s+version 2\.0", t):
        found.add("Apache-2.0")
    if "permission is hereby granted, free of charge" in t and "the software is provided" in t:
        found.add("MIT")
    if "cc0 1.0 universal" in t:
        found.add("CC0-1.0")
    if re.search(r"gnu (?:affero |lesser )?general public license", t):
        return None
    return found.pop() if len(found) == 1 else None


def spdx_from_text(text: str) -> str | None:
    detect_license = _detect_license

    lic = detect_license(text)
    if lic:
        return lic
    t = " ".join(text.lower().split())
    if "redistribution and use in source and binary forms" in t:
        return "BSD-3-Clause" if "neither the name" in t else "BSD-2-Clause"
    if "sharealike" in t or "share alike" in t:
        return "CC-BY-SA"
    if "noncommercial" in t or "non-commercial" in t:
        return "CC-NC"
    if "noderiv" in t:
        return "CC-ND"
    if "attribution 4.0 international" in t:
        return "CC-BY-4.0"
    if "general public license" in t:
        return "GPL"
    return None


def frontmatter(text: str) -> dict:
    text = text.replace("\r\n", "\n")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            try:
                d = yaml.safe_load(parts[1]) or {}
                return d if isinstance(d, dict) else {}
            except yaml.YAMLError:
                return {}
    return {}


def resolve_candidate_license(skill_text: str, folder_licenses: dict[str, str], repo_spdx: str,
                              repo_license_text: str | None) -> dict:
    """Per-skill LICENSE file first, then a licence named in the skill frontmatter, then the repository licence.
    Returns the licence, where it was found, and the route: 'import' (permissive) or 'clean-room'."""
    if folder_licenses:
        found = {spdx_from_text(t) for t in folder_licenses.values()}
        lic = found.pop() if len(found) == 1 else None
        basis = "skill licence file"
    else:
        fm = frontmatter(skill_text)
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        declared = fm.get("license") or meta.get("license")
        if declared:
            lic = spdx_from_text(str(declared)) or str(declared).strip()
            basis = "skill frontmatter"
        else:
            lic = repo_spdx if repo_spdx and repo_spdx != "NOASSERTION" else (
                spdx_from_text(repo_license_text) if repo_license_text else None)
            basis = "repository licence"
    permissive = lic in PERMISSIVE
    return {"license": lic or "unknown", "basis": basis, "permissive": permissive,
            "route": "import" if permissive else "clean-room"}


def copyright_holder(text: str | None, fallback: str) -> str:
    if text:
        for line in text.splitlines():
            low = line.lower()
            if "copyright owner" in low or "copyright and related" in low or "copyright notice" in low:
                continue
            # only a real copyright line: "Copyright (c) 2024 Name", "Copyright 2024 Name" or "Copyright © Name"
            m = re.search(r"^\s*Copyright\s*(?:(?:\(c\)|©)\s*(?:\d{4}(?:\s*[-,]\s*\d{4})?,?\s*)?"
                          r"|\d{4}(?:\s*[-,]\s*\d{4})?,?\s*)(.+)", line, re.I)
            if m:
                holder = m.group(1).strip().rstrip(".")
                if holder and len(holder) < 80 and holder.lower() not in ("and", "or") and not holder.lower().startswith(
                        ("license", "holder", "owner")):
                    return holder
    return fallback


# ------------------------------------------------------------------------------ clean-room rewrite
def clean_room_guidance(title: str, capability: str, use: str, sections: list[str] | None = None) -> str:
    """Original SkilLab guidance for a capability, written from a short capability summary only."""
    cap = " ".join(capability.split()).rstrip(".")
    lines = [
        "### %s" % title,
        "",
        "This skill covers one capability: %s." % cap,
        "",
        "#### Method",
        "",
        "1. Read the request and note the goal, the audience and every limit the user gave.",
        "2. Plan the result before writing it: list the parts it needs, in the order the reader meets them.",
        "3. Write the result itself, not advice about how to produce it. Tie every part to the request.",
        "4. Review the draft against the request: does it do what was asked, in the tone and length asked for?",
        "5. Repair whatever fails the review, then return the result in the output shape below.",
    ]
    if sections:
        lines += ["", "#### What the result contains", ""]
        lines += ["- %s" % s for s in sections]
    lines += [
        "",
        "#### Quality checks",
        "",
        "- The result answers the request the user actually made: %s." % " ".join(use.split()).rstrip("."),
        "- Names, places and details stay consistent from start to end.",
        "- Nothing is padded with repeated sentences.",
        "- Assumptions are listed separately instead of being hidden in the result.",
    ]
    return "\n".join(lines)


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def ngram_overlap(a: str, b: str, n: int = 5) -> float:
    """Share of the n-grams of a that also appear in b."""
    wa, wb = _words(a), _words(b)
    ga = {tuple(wa[i:i + n]) for i in range(len(wa) - n + 1)}
    gb = {tuple(wb[i:i + n]) for i in range(len(wb) - n + 1)}
    return len(ga & gb) / len(ga) if ga else 0.0


def lcs_ratio(a: str, b: str) -> tuple[int, float]:
    """Longest common substring of a and b in characters, and its length divided by the length of a."""
    na, nb = " ".join(_words(a)), " ".join(_words(b))
    if not na or not nb:
        return 0, 0.0
    m = difflib.SequenceMatcher(None, na, nb, autojunk=False).find_longest_match(0, len(na), 0, len(nb))
    return m.size, m.size / len(na)


def near_copy(rewrite: str, source: str, ngram_limit: float = 0.10, lcs_chars: int = 120) -> dict:
    """A rewrite is a near-copy when too many of its 5-grams occur in the source, or it shares a long passage."""
    overlap = ngram_overlap(rewrite, source)
    size, ratio = lcs_ratio(rewrite, source)
    return {"ngram_overlap": round(overlap, 4), "lcs_chars": size, "lcs_ratio": round(ratio, 4),
            "near_copy": overlap > ngram_limit or size > lcs_chars}


# ------------------------------------------------------------------------------ 5. convert
def ensure_category(tier: str, category: str, title: str) -> None:
    import common

    key = tier + "/" + category
    if key in common.CATEGORIES:
        return
    path = ROOT / "tools" / "importers" / "categories.py"
    text = path.read_text(encoding="utf-8")
    anchor = '    "handy/writing": {"title": "Writing and editing", "label": "Draft"},\n'
    line = '    "%s": {"title": "%s", "label": "Draft"},\n' % (key, title)
    if anchor in text:
        text = text.replace(anchor, anchor + line, 1)
    else:
        text = text.replace("CATEGORIES: dict[str, dict] = {\n", "CATEGORIES: dict[str, dict] = {\n" + line, 1)
    path.write_text(text, encoding="utf-8", newline="\n")
    entry = {"title": title, "label": "Draft"}
    common.CATEGORIES[key] = entry
    try:
        import categories
        categories.CATEGORIES[key] = entry
    except ImportError:
        pass


def strip_frontmatter(text: str) -> str:
    text = text.replace("\r\n", "\n")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2]
    return text


def convert(cand: dict, spec: dict, sid: str) -> Path:
    """Write the skill in SkilLab format. Clean-room candidates become original MIT skills with no source reference."""
    import common
    from import_sources import agent_to_skill_body, sanitize

    meta = spec["skills"].get(cand["key"], {})
    desc = meta.get("description") or cand.get("description") or ""
    use = meta.get("use") or common.use_from_description(desc)
    title = meta.get("title") or sid.replace("-", " ").capitalize()
    tier, category = spec["tier"], spec["category"]
    ensure_category(tier, category, spec["category_title"])
    if cand["route"] == "clean-room":
        guidance = meta.get("clean_room") or clean_room_guidance(title, meta.get("capability") or desc, use,
                                                                meta.get("sections"))
        s = {"id": sid, "tier": tier, "category": category, "title": title, "description": desc, "use": use,
             "guidance": guidance, "origin": "original", "license": "MIT", "tags": [category]}
        return common.write_skill(s)
    body = cand["body"] if cand.get("body") is not None else strip_frontmatter(cand["text"])
    s = {"id": sid, "tier": tier, "category": category, "title": title, "description": desc, "use": use,
         "guidance": agent_to_skill_body(sanitize(body)), "origin": "imported", "license": cand["license"],
         "source": cand["source"], "tags": [category]}
    return common.write_skill(s)


def lint_clean(skill_dir: Path) -> list[str]:
    problems = []
    try:
        from skillab_hub.lint import lint_path
        _, issues = lint_path(skill_dir)
        problems += ["%s %s %s" % (i.code, i.severity, i.message) for i in issues if i.severity in ("error", "warning")]
    except ImportError:
        problems.append("skillab-hub not installed")
    import validate
    problems += list(validate.validate_skill(skill_dir))
    return problems


# ------------------------------------------------------------------------------ 6/7. QG
def gen_settings(category: str | None = None, overrides: dict | None = None) -> dict:
    """QG generation settings: qwen2.5:1.5b defaults, temperature 0, seeds 42/43/44, max_tokens 768 unless the
    category has its own limit (topic spec `category_max_tokens`, e.g. {creative-writing: 2048})."""
    gen = {"temperature": 0.0, "seed": 42, "samples": 3, "num_ctx": 8192, "max_tokens": DEFAULT_MAX_TOKENS}
    table = dict(CATEGORY_MAX_TOKENS)
    table.update(overrides or {})
    if category and category in table:
        gen["max_tokens"] = int(table[category])
    return gen


def _skill_dir(skill_id: str) -> Path | None:
    return next((p.parent for p in (ROOT / "skills").rglob(skill_id + "/SKILL.md")), None)


def _result_scores(res: dict) -> dict:
    samples, fails, lengths = [], [], []
    for inp in res.get("inputs", []):
        for smp in inp.get("samples", [inp]):
            samples.append(smp.get("score"))
            fails += [c["id"] for c in smp.get("checks", []) if not c.get("passed")]
            lengths.append(len((smp.get("output") or "").split()))
    scores = [x for x in samples if x is not None]
    score = round(sum(scores) / len(scores), 2) if scores else 0.0
    return {"score": score, "samples": samples, "fails": sorted(set(fails)), "max_words": max(lengths or [0])}


def qg_score(skill_id: str, out: Path, gen: dict | None = None) -> dict:
    """QG of one skill alone, same protocol as `skillab-test qg` (golden generation settings)."""
    from skillab_test import golden as g

    folder = _skill_dir(skill_id)
    rubric = ROOT / "evals" / "rubrics" / (skill_id + ".yaml")
    if folder is None or not rubric.is_file():
        return {"score": 0.0, "samples": [], "fails": ["skill or rubric not found"], "max_words": 0}
    if gen is None:
        golden = g.load_golden(g.resolve_golden_path(None))
        gen = {**g.DEFAULT_GEN, **(golden.get("generation") or {})}
    model = g.make_model(MODEL)
    res = g.run_skill(g.load_rubric(rubric), folder, model, g.make_judge(None, model, gen), gen)
    r = _result_scores(res)
    r["max_tokens"] = gen.get("max_tokens")
    out.write_text(json.dumps({"skill": skill_id, "generation": gen, **r}, indent=1), encoding="utf-8")
    return r


def read_scores(out: Path) -> dict:
    if not out.is_file():
        return {"score": 0.0, "samples": [], "fails": ["no QG output"]}
    d = json.loads(out.read_text(encoding="utf-8"))
    samples, fails = [], []
    for s in d.get("skills", []):
        for inp in s.get("inputs", []):
            for smp in inp.get("samples", [inp]):
                samples.append(smp.get("score"))
                fails += [c["id"] for c in smp.get("checks", []) if not c.get("passed")]
    score = (d.get("summary") or {}).get("score", 0.0)
    return {"score": float(score), "samples": samples, "fails": sorted(set(fails))}


def chain_score(skill_dir: Path, rubric: Path, partner: str, out: Path, gen: dict | None = None) -> dict:
    """QG of the skill chained after a partner skill, scored with the skill's own rubric."""
    from skillab_test import golden as g

    partner_md = next((ROOT / "skills").rglob(partner + "/SKILL.md"), None)
    if partner_md is None:
        return {"score": 0.0, "samples": [], "fails": ["partner %s not found" % partner]}
    first = partner_md.read_text(encoding="utf-8").split("---", 2)[2].strip()
    parts = (skill_dir / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
    head, body = parts[1], parts[2].strip()
    wrapper = ("You run two skills in order on the user's request. Step 1, %s: apply the first skill below; if the "
               "request has nothing for it to change, keep the request as it is. Step 2, %s: apply the second skill "
               "to the result of step 1 and write the final answer in the second skill's output shape.\n\n"
               "--- STEP 1: %s ---\n\n%s\n\n--- STEP 2: %s ---\n\n%s\n")
    model = g.make_model(MODEL)
    gen = dict(gen or gen_settings())
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / skill_dir.name
        folder.mkdir()
        (folder / "SKILL.md").write_text("---" + head + "---\n" + wrapper % (
            partner, skill_dir.name, partner, first, skill_dir.name, body), encoding="utf-8")
        res = g.run_skill(g.load_rubric(rubric), folder, model, g.make_judge(None, model, gen), gen)
    r = _result_scores(res)
    r["max_tokens"] = gen.get("max_tokens")
    out.write_text(json.dumps({"skill": skill_dir.name, "partner": partner, **r}, indent=1), encoding="utf-8")
    return r


CONTRACT_MARK = "<!-- topic-tuning: output contract -->"


def tune_variants(words: int = 260) -> list[tuple[str, str]]:
    """Ordered rewrites inserted right after the H1 title. The rubric is never touched."""
    q = BT
    base = (CONTRACT_MARK + "\n**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning " + q +
            "Summary:" + q + ". Then write the deliverable after a line beginning " + q + "Draft:" + q +
            ". Then write a line beginning " + q + "Assumptions:" + q + ". End the reply with a line " + q +
            "Next options:" + q + " followed by three numbered options. Never stop to ask a question: "
            "if a detail is missing, choose a sensible option and name it under Assumptions.\n")
    short = base + ("**LENGTH:** keep the Draft under %d words and never repeat a sentence or a phrase, so the " % words +
                    q + "Next options:" + q + " lines always fit in the reply.\n")
    answer = short + ("**DO THE TASK:** write the actual story, outline, scene, poem, world sheet or revision the user "
                      "asked for, not advice about how to write it and not a plan.\n")
    plain = "**FORMAT:** write the four labels exactly as shown, without bold or heading marks.\n"
    w2, w3 = max(120, words - 80), max(90, words - 140)
    return [("contract", base),
            ("contract+length", short),
            ("contract+length+do-task", answer),
            ("length-%d" % w2, answer.replace("under %d words" % words, "under %d words" % w2)),
            ("length-%d" % w3, answer.replace("under %d words" % words, "under %d words" % w3)),
            ("plain-labels", answer + plain),
            ("plain-labels-short", answer.replace("under %d words" % words, "under %d words" % w3) + plain)]


def apply_variant(original: str, block: str) -> str:
    m = re.search(r"^# .+$", original, re.M)
    if not m:
        return block + "\n" + original
    return original[: m.end()] + "\n\n" + block + original[m.end():]


def looks_truncated(res: dict, max_tokens: int) -> bool:
    """Rough check: an output near the generation limit (about 0.75 words per token) was probably cut off."""
    return res.get("max_words", 0) >= 0.75 * max_tokens


def tune(skill_dir: Path, rubric: Path, partner: str, work: Path, plateau: int = PLATEAU, log=print,
         scorer=None, chain_scorer=None, threshold: float = DEFAULT_THRESHOLD, gen: dict | None = None) -> dict:
    """Rewrite the skill text until QG is at least `threshold` alone and chained, or stop after `plateau`
    iterations with no new best score. Stops as soon as the threshold is met (no extra iterations)."""
    sid = skill_dir.name
    md = skill_dir / "SKILL.md"
    original = md.read_text(encoding="utf-8")
    score_alone = scorer or (lambda i: qg_score(sid, work / ("%s-alone-%d.json" % (sid, i)), gen))
    score_chain = chain_scorer or (lambda i: chain_score(skill_dir, rubric, partner, work / ("%s-chain-%d.json" % (sid, i)), gen))

    def ok(a: dict, c: dict) -> bool:
        return a["score"] >= threshold and c["score"] >= threshold

    history = []
    alone, chained = score_alone(0), score_chain(0)
    history.append({"iteration": 0, "variant": "original", "alone": alone["score"], "chained": chained["score"],
                    "fails": sorted(set(alone["fails"] + chained["fails"]))})
    best = {"score": min(alone["score"], chained["score"]), "text": original, "alone": alone, "chained": chained,
            "variant": "original"}
    since_best, it = 0, 0
    for name, block in tune_variants():
        if ok(best["alone"], best["chained"]):
            break
        if since_best >= plateau:
            break
        it += 1
        md.write_text(apply_variant(original, block), encoding="utf-8", newline="\n")
        alone, chained = score_alone(it), score_chain(it)
        cur = min(alone["score"], chained["score"])
        history.append({"iteration": it, "variant": name, "alone": alone["score"], "chained": chained["score"],
                        "fails": sorted(set(alone["fails"] + chained["fails"]))})
        log("  %s iter %d %s: alone %.1f chained %.1f" % (sid, it, name, alone["score"], chained["score"]))
        if cur > best["score"]:
            best = {"score": cur, "text": md.read_text(encoding="utf-8"), "alone": alone, "chained": chained,
                    "variant": name}
            since_best = 0
        else:
            since_best += 1
    md.write_text(best["text"], encoding="utf-8", newline="\n")
    passed = ok(best["alone"], best["chained"])
    limit = (gen or {}).get("max_tokens", DEFAULT_MAX_TOKENS)
    return {"id": sid, "passed": passed, "threshold": threshold, "variant": best["variant"], "alone": best["alone"],
            "chained": best["chained"], "history": history, "iterations": it,
            "plateaued": (not passed) and since_best >= plateau,
            "truncated": (not passed) and (looks_truncated(best["alone"], limit) or looks_truncated(best["chained"], limit)),
            "max_tokens": limit}
