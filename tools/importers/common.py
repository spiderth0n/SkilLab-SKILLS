"""Shared writer: turns a normalised skill spec into SKILL.md + skill.yaml + cases.yaml."""

from __future__ import annotations

import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

import yaml
from categories import (
    ADVICE_FAILURE,
    BASE_FAILURES,
    CATEGORIES,
    DISCLAIMERS,
    INPUT_EXTRAS,
    OUTPUT_EXTRAS,
    SECURITY_FAILURE,
    SPEECH,
    TIER_FAILURES,
)

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
SCHEMA_URL = "https://json-schema.org/draft/2020-12/schema"

VAGUE_FIX = [
    (r"\bhelps with\b", "supports"), (r"\bhelp with\b", "support"), (r"\bvarious\b", "multiple"),
    (r"\bstuff\b", "material"), (r"\bthings\b", "items"), (r",?\s*etc\.?", ""), (r"\bmisc(ellaneous)?\b", "assorted"),
    (r"\bgeneral[- ]purpose\b", "broad"), (r"\busefull?\b", "practical"), (r"\banything\b", "any request"),
    (r"\beverything\b", "the full scope"), (r",?\s*and more\b", ""), (r"\ba tool for\b", "a skill for"),
    (r"\bdeals with\b", "handles"),
]
NEG_POOL = [
    "What's the capital of France?",
    "Write a haiku about the monsoon",
    "Tell me a joke about penguins",
    "Convert 30 degrees Celsius to Fahrenheit",
    "Who won the football world cup in 2014?",
    "Recommend a good sci-fi novel for the weekend",
]

try:  # use SkilLab-test's own word-overlap so offline fake-model cases are guaranteed to behave
    from skillab_test.textutil import overlap as _overlap
except ImportError:  # pragma: no cover
    _overlap = None


def overlap(a: str, b: str) -> int:
    if _overlap is None:
        raise SystemExit("install skillab-test (pip install -e ../SkilLab-test) before generating")
    return _overlap(a, b)


def clean_description(desc: str, use: str, title: str) -> str:
    d = " ".join(str(desc or "").replace('"', "'").split())
    d = re.sub(r"\buse (this agent )?proactively\b[^.]*\.?", "", d, flags=re.I).strip()
    d = agent_to_skill(d)
    d = re.sub(r"<example>.*", "", d, flags=re.I | re.S).strip()
    for pat, rep in VAGUE_FIX:
        d = re.sub(pat, rep, d, flags=re.I)
    d = re.sub(r"\b(I|I'm|I'll)\b", "the assistant", d)
    d = re.sub(r"\s+", " ", d).strip(" ,;")
    if not d:
        d = "%s skill." % title
    if not d.endswith("."):
        d += "."
    if not re.search(r"\buse (this|it|when|whenever|for|if|to)\b|\bwhen (the )?(user|you|asked|working|someone)\b|\bwhenever\b", d, re.I):
        d += " " + when_sentence(use if use else "the user asks for %s work" % title.lower())
    if len(d) > 1000:
        d = d[:990].rsplit(" ", 1)[0].rstrip(",;") + "."
    return d


AGENT_FIXES = [
    (r"\b[Uu]se (?:this|the) (?:sub)?agent\b", "Use this skill"), (r"\b[Tt]his (?:sub)?agent\b", "This skill"),
    (r"\b[Ii]nvoke (?:this|the) (?:sub)?agent\b", "Use this skill"), (r"\b[Aa]n? (?:specialist |expert )?(?:sub)?agent (that|which|for|to)\b", r"A skill \1"),
    (r"\b[Ss]pecialist (?:sub)?agent\b", "specialist skill"), (r"\b[Ee]xpert (?:sub)?agent\b", "expert skill"),
    (r"\b[Yy]ou are (an?)\b", r"Act as \1"),
]
CONNECTORS = ("before", "after", "during", "to", "for", "if", "whenever", "on", "while", "once")


def agent_to_skill(text: str) -> str:
    text = re.sub(r"\bLoad (whenever|when)\b", r"Use \1", text)
    text = re.sub(r"\b([Uu]se) (before|after|during|while|once|on)\b", r"\1 it \2", text)
    for pat, rep in AGENT_FIXES:
        text = re.sub(pat, rep, text)
    return text


def use_from_description(desc: str) -> str:
    """The 'when' clause of a description, without a leading 'Use ...' verb, ready for 'Use when/before/... <clause>'."""
    d = agent_to_skill(desc)
    m = re.search(r"\buse (?:this skill |it )?(?:when(?:ever)?|if)\s+([^.]{8,220})", d, re.I)
    if m:
        return m.group(1).strip()
    m = re.search(r"\buse (?:this skill |it )?((?:before|after|during|for|to|on|while|once)\s+[^.]{8,220})", d, re.I)
    if m:
        return m.group(1).strip()
    m = re.search(r"\bwhen\s+([^.]{8,220})", d, re.I)
    if m:
        return m.group(1).strip()
    first = re.split(r"(?<=[.!?])\s", d.strip())[0].rstrip(".")
    first = re.sub(r"^(Acts as an?|Expert|Senior|Specialist)\s+", "", first, flags=re.I)
    return "the user needs a " + first[0].lower() + first[1:]


def when_sentence(use: str) -> str:
    u = use.strip().rstrip(".")
    u = re.sub(r"^use (?:this skill |it )?(?:when(?:ever)? )?", "", u, flags=re.I)
    first = u.split(" ", 1)[0].lower()
    if first in ("for", "to", "if", "whenever"):
        return "Use %s." % u
    if first in CONNECTORS:
        return "Use it %s." % u
    return "Use when %s." % u


def first_person(use: str) -> str:
    u = re.sub(r"^use (?:this skill |it )?(?:when(?:ever)? )?", "", use.strip().rstrip("."), flags=re.I)
    m = re.match(r"(?:the )?user (?:is )?(\w+)(.*)", u, re.I)
    if m:
        verb, rest = m.group(1), m.group(2)
        if verb.lower() == "is":
            return "I am" + rest
        if verb.lower() == "needs":
            return "I need" + rest
        if re.search(r"(ch|sh|x|ss)es$", verb):
            verb = verb[:-2]
        elif verb.endswith("ies"):
            verb = verb[:-3] + "y"
        elif verb.endswith("s") and not verb.endswith("ss"):
            verb = verb[:-1]
        return "I " + verb + rest
    first = u.split(" ", 1)[0].lower()
    if first == "to":
        return "I need " + u
    if first == "for":
        return "I need help with " + u[4:]
    if first in CONNECTORS:
        return "I need help " + u
    return "I need help with " + u


ROLE_RE = re.compile(r"(er|or|ist|expert|pro|architect|advisor|coach|manager|specialist|analyst|tutor|teacher|writer|"
                     r"designer|officer|owner|counselor|interviewer|planner|assistant|director|master|strategist|"
                     r"responder|commander|admin|reviewer|auditor|detective|engineer|developer|head|mentor|consultant)$", re.I)


def shorten(text: str, limit: int = 150) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    for sep in (", or ", ", ", " or ", " and ", " "):
        if sep in cut[40:]:
            return cut[: cut.rindex(sep)].rstrip(" ,;")
    return cut


def build_triggers(spec: dict, text: str) -> tuple[list[str], list[str]]:
    title = spec["title"]
    ask = ("Act as my %s and take a look at this." % title) if ROLE_RE.search(title.split()[-1]) else \
        ("Can you do a %s for me?" % title)
    pos = [shorten(first_person(spec["use"])) + ".", ask, "Use the %s skill on my request." % spec["id"]]
    pos += spec.get("extra_positive", [])
    neg = [p for p in NEG_POOL if overlap(p, text) < 2][:3]
    if spec.get("near_miss"):
        neg.append(spec["near_miss"])
    return pos, neg


def failure_modes(spec: dict) -> list[dict]:
    cat = CATEGORIES[spec["tier"] + "/" + spec["category"]]
    out = list(spec.get("failures") or [])
    seen = {f[0] for f in out}
    pool = []
    if cat.get("advice"):
        pool.append(ADVICE_FAILURE[cat["advice"]])
    if cat.get("security"):
        pool.append(SECURITY_FAILURE)
    pool += TIER_FAILURES.get(spec["tier"], []) + BASE_FAILURES
    for f in pool:
        if f[0] not in seen and len(out) < 6:
            out.append(f)
            seen.add(f[0])
    return [{"id": a, "description": b, "mitigation": c} for a, b, c in out]


def schemas(spec: dict) -> tuple[dict, dict]:
    tier = spec["tier"]
    cat = CATEGORIES[tier + "/" + spec["category"]]
    inp = {
        "$schema": SCHEMA_URL, "type": "object", "required": ["request"],
        "properties": {
            "request": {"type": "string", "minLength": 1, "description": "What the user wants, in their own words."},
            "context": {"type": "string", "description": "Background, pasted material or prior conversation."},
            "constraints": {"type": "array", "items": {"type": "string"}, "description": "Limits to respect."},
            **INPUT_EXTRAS.get(tier, {}), **spec.get("input_extra", {}),
        },
        "additionalProperties": True,
    }
    out_props = {
        "summary": {"type": "string", "description": "One or two speech-ready sentences."},
        "response": {"type": "string", "description": "The main deliverable, in Markdown."},
        "assumptions": {"type": "array", "items": {"type": "string"}},
        "next_options": {"type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 4},
        **OUTPUT_EXTRAS.get(tier, {}), **spec.get("output_extra", {}),
    }
    req = ["summary", "response", "next_options"]
    if cat.get("advice"):
        out_props["disclaimer"] = {"type": "string", "description": DISCLAIMERS[cat["advice"]]}
        req.append("disclaimer")
    return inp, {"$schema": SCHEMA_URL, "type": "object", "required": req, "properties": out_props, "additionalProperties": True}


def default_example(spec: dict) -> tuple[str, list[str]]:
    cat = CATEGORIES[spec["tier"] + "/" + spec["category"]]
    label = cat["label"]
    lines = [
        "Summary: <one or two speech-ready sentences that answer the request>",
        "%s: <the main deliverable, following the workflow above>" % label,
        "Assumptions: <anything inferred that the user should confirm>",
    ]
    if cat.get("advice"):
        lines.append("Disclaimer: " + DISCLAIMERS[cat["advice"]])
    lines += ["Next options:", "1. <refine or extend this result>", "2. <a related follow-up task>",
              "3. <hand off to a neighbouring SkilLab skill>"]
    return "\n".join(lines), ["Summary:", label + ":", "Next options:"]


def next_options(spec: dict) -> list[str]:
    return spec.get("next_options") or [
        "Refine the result (shorter, more detailed, different tone or format).",
        "Apply the same approach to the next item.",
        "Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.",
    ]


def prompt_template(spec: dict) -> dict:
    tier = spec["tier"]
    extra_vars = list(INPUT_EXTRAS.get(tier, {})) + list(spec.get("input_extra", {}))
    lines = ["You are working as: %s (SkilLab %s/%s)." % (spec["title"], tier, spec["category"]),
             "Follow the instructions in SKILL.md for this skill.", "", "Request: {{request}}", "Context: {{context}}",
             "Constraints: {{constraints}}"]
    lines += ["%s: {{%s}}" % (v.replace("_", " ").capitalize(), v) for v in extra_vars]
    lines += ["", "Return the output in the documented shape, mark assumptions, and end with 2-3 next options."]
    variables = [{"name": "request", "required": True, "description": "The user's request."},
                 {"name": "context", "required": False, "description": "Background or pasted material."},
                 {"name": "constraints", "required": False, "description": "Limits to respect."}]
    variables += [{"name": v, "required": False, "description": (INPUT_EXTRAS.get(tier, {}) | spec.get("input_extra", {}))[v]["description"]}
                  for v in extra_vars]
    return {"template": "\n".join(lines) + "\n", "variables": variables}


def _scope(title: str) -> str:
    """Category title as it reads after "requests outside". Titles like "Imported from owner/repo" (or
    "Discovered in owner/repo") used to give "requests outside imported from owner/repo"."""
    low = title.lower()
    for prefix in ("imported from ", "discovered in "):
        if low.startswith(prefix):
            return low[len(prefix):] + "'s skills"
    return low


def _write_skill_unchecked(spec: dict) -> Path:
    tier, cat_key = spec["tier"], spec["category"]
    cat = CATEGORIES[tier + "/" + cat_key]
    dest = SKILLS / tier / cat_key / spec["id"]
    if dest.exists():
        shutil.rmtree(dest)
    if spec.get("copy_dir"):
        shutil.copytree(spec["copy_dir"], dest, ignore=shutil.ignore_patterns("SKILL.md", "__pycache__"))
    dest.mkdir(parents=True, exist_ok=True)

    description = clean_description(spec["description"], spec["use"], spec["title"])
    example, contains = (spec["example"], spec["example_contains"]) if spec.get("example") else default_example(spec)
    fmodes = failure_modes(spec)
    inp, outp = schemas(spec)
    text_for_overlap = description + " " + spec["id"].replace("-", " ")
    pos, neg = build_triggers(spec, text_for_overlap)
    pos = [p for p in pos if overlap(p, text_for_overlap) >= 2] or [p for p in pos]
    if overlap(pos[0], text_for_overlap) < 2:
        pos.insert(0, "%s: %s" % (spec["title"], description.split(". Use when")[0][:160]))
    friendly, hints = SPEECH[tier]
    hints = spec.get("speech_hints", hints)
    src = spec.get("source")
    version = spec.get("version", "1.0.0")

    # Keep each tag once, in order. The batch importers pass the source-repo category as a tag too,
    # which used to write it twice ("coding, mblode-agent-skills, mblode-agent-skills").
    tags = list(dict.fromkeys([tier, cat_key] + list(spec.get("tags", []))))
    meta = {"version": version, "tags": ", ".join(tags), "tier": tier,
            "category": cat_key, "origin": spec["origin"]}
    if src:
        meta.update({"source_url": src["url"], "source_license": src["license"], "source_author": src["author"]})
    fm = {"name": spec["id"], "description": description, "license": spec["license"], "metadata": meta}

    body = ["# %s" % spec["title"], ""]
    if src:
        # Categories named after a source repo have the title "Imported from <repo>" (or "Discovered in <repo>"
        # for nightly discovery), which used to give "> Imported from <repo> skill, imported from [<repo>]".
        attribution = ("> %s [%s](%s)" % (cat["title"][:cat["title"].rfind(" ")], src["repo"], src["url"])
                       if cat["title"].lower() in ("imported from " + src["repo"].lower(), "discovered in " + src["repo"].lower())
                       else "> %s skill, imported from [%s](%s)" % (cat["title"], src["repo"], src["url"]))
        body += [attribution + " (%s, by %s) and normalised for SkilLab." % (src["license"], src["author"]), ""]
    else:
        body += ["> %s skill. Original work in SkilLab-SKILLS, MIT licence.%s" % (
            cat["title"], " Flagship template: copy its structure when writing new skills." if spec.get("flagship") else ""), ""]
    body += ["## When to use", "", "- " + when_sentence(spec["use"]),
             "- Not for: " + (spec.get("not_for") or "requests outside %s. Say so and suggest a better-suited skill." % _scope(cat["title"])), ""]
    body += ["## Inputs", ""]
    for k, v in inp["properties"].items():
        body.append("- **%s**%s: %s" % (k, " (required)" if k in inp["required"] else "", v["description"]))
    body += ["", "## How to work", ""]
    steps = spec.get("steps") or [
        "Restate the goal in one line. If a required input is missing, ask one targeted question first.",
        "Apply the expert guidance below to the user's material.",
        "Keep facts grounded in what the user gave you, and list assumptions separately.",
        "Return the result in the shape shown under Example output.",
        "Close with two or three next options the user can pick from.",
    ]
    body += ["%d. %s" % (i, s) for i, s in enumerate(steps, 1)]
    if cat.get("advice"):
        body += ["", "**Disclaimer to include:** " + DISCLAIMERS[cat["advice"]]]
    if spec.get("guidance"):
        g = spec["guidance"].strip("\n")
        if g.count("\n") > 300:
            (dest / "references").mkdir(exist_ok=True)
            (dest / "references" / "expert-guidance.md").write_text(
                "# %s: expert guidance\n\n%s\n" % (spec["title"], g), encoding="utf-8", newline="\n")
            body += ["", "## Expert guidance", "",
                     "The full guidance is long, so it lives in [references/expert-guidance.md](references/expert-guidance.md). "
                     "Read it before starting substantial work."]
        else:
            body += ["", "## Expert guidance", "", g]
    body += ["", "## Failure modes this skill guards against", ""]
    body += ["- **%s**: %s %s" % (f["id"], f["description"], f["mitigation"]) for f in fmodes]
    body += ["", "## Example output", "", "The response follows this shape:", "", "~~~text", example, "~~~", ""]
    body += ["## Next options", "", "End most replies by offering choices like these:", ""]
    body += ["- " + o for o in next_options(spec)]
    if not src:
        body += ["", "## Licence", "", "Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence."]
    if src:
        body += ["", "## Source and licence", "",
                 "Adapted from %s, file %s, at commit %s. Licence: %s. Copyright %s. See LICENSE.txt or the repo's licenses/ folder." % (
                     src["repo"], src["path"], src["commit"], src["license"], src["author"])]
    md = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=10_000) + "---\n\n" + "\n".join(body).rstrip() + "\n"
    (dest / "SKILL.md").write_text(md, encoding="utf-8", newline="\n")

    sy = {
        "id": spec["id"], "name": spec["title"], "version": version, "tier": tier, "category": cat_key,
        "description": description, "flagship": bool(spec.get("flagship")), "origin": spec["origin"], "license": spec["license"],
        "triggers": {"positive": pos, "negative": neg},
        "input_schema": inp, "output_schema": outp, "failure_modes": fmodes,
        "prompt_template": prompt_template(spec),
        "speech": {"friendly": friendly, "hints": hints},
        "next_options": next_options(spec),
        "source": ({k: src[k] for k in ("repo", "url", "path", "commit", "license", "author")} if src else None),
    }
    (dest / "skill.yaml").write_text(yaml.safe_dump(sy, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8", newline="\n")

    cases = {
        "defaults": {"models": ["fake"], "runs": 1, "judge": "fake"},
        "cases": [
            {"id": "core-request", "prompt": pos[0], "expect": {"uses_skill": True, "output_contains": contains},
             "expect_not": {"output_contains": ["Traceback"]}},
            {"id": "off-topic", "prompt": neg[0], "expect": {"uses_skill": False}},
        ] + list(spec.get("extra_cases", [])),
        "triggers": [{"id": "positive-%d" % i, "prompt": p, "expect_skill": True}
                     for i, p in enumerate(pos[1:3], 1) if overlap(p, text_for_overlap) >= 2]
                    + [{"id": "negative-%d" % i, "prompt": p, "expect_skill": None} for i, p in enumerate(neg[1:3], 1)
                       if overlap(p, text_for_overlap) < 2] + list(spec.get("extra_triggers", [])),
    }
    header = ("# SkilLab-test cases for %s. They pass offline with the fake model;\n"
              "# run e.g. skillab-test test %s --model claude --judge claude for a real check.\n") % (
                  spec["id"], dest.relative_to(ROOT).as_posix())
    (dest / "cases.yaml").write_text(header + yaml.safe_dump(cases, sort_keys=False, allow_unicode=True, width=120),
                                     encoding="utf-8", newline="\n")
    return dest


# --- MalSkill pre-import gate (mandatory) ---------------------------------------------------------------------------
MALSKILL_INSTALL = 'pip install "skillab-malskill @ https://github.com/spiderth0n/SkilLab-MalSkill/archive/refs/heads/main.zip"'


class MalSkillBlocked(RuntimeError):
    """A skill failed the MalSkill gate during import. It was not written (any earlier version was restored)."""

    def __init__(self, skill_id: str, report) -> None:
        super().__init__("MalSkill blocked %s (%s, risk %d/100): %s" % (skill_id, report.verdict, report.score, report.reason))
        self.skill_id, self.report = skill_id, report


def malskill_fail_on() -> set[str]:
    """Verdicts that stop an import: malicious by default; MALSKILL_IMPORT_FAIL_ON=suspicious also stops suspicious."""
    return {"suspicious", "malicious"} if os.environ.get("MALSKILL_IMPORT_FAIL_ON", "").lower() == "suspicious" else {"malicious"}


def _malskill():
    try:
        import skillab_malskill
    except ImportError as exc:  # the gate is mandatory: no MalSkill, no import
        raise SystemExit("MalSkill is the mandatory pre-import gate and is not installed. Install it: " + MALSKILL_INSTALL) from exc
    return skillab_malskill


def write_skill(spec: dict) -> Path:
    """Write a skill, then gate it with MalSkill. A skill that fails is rolled back and MalSkillBlocked is raised."""
    ms = _malskill()
    dest = SKILLS / spec["tier"] / spec["category"] / spec["id"]
    tmp = Path(tempfile.mkdtemp(prefix="malskill-import-"))
    backup = tmp / "previous"
    try:
        if dest.exists():
            shutil.copytree(dest, backup)
        out = _write_skill_unchecked(spec)
        rep = ms.scan(out)
        if rep.verdict in malskill_fail_on():
            shutil.rmtree(out)
            if backup.exists():
                shutil.copytree(backup, dest)
            raise MalSkillBlocked(spec["id"], rep)
        if rep.verdict != "safe":
            print("MalSkill: %s imported but %s (risk %d/100): %s" % (spec["id"], rep.verdict, rep.score, rep.reason), file=sys.stderr)
        return out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
