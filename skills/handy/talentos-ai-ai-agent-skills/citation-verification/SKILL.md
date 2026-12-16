---
name: citation-verification
description: Use it before sharing any reference list, related-work section or BibTeX file, to resolve every citation against an authoritative source and flag the ones that cannot be verified.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/citation-verification
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Citation Verification

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/citation-verification) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use it before sharing any reference list, related-work section or BibTeX file, to resolve every citation against an authoritative source and flag the ones that cannot be verified.
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Citation verification
Why it matters: venues now desk-reject papers that contain fabricated references (ACL-family policies treat hallucinated citations as grounds for rejection), so every entry must resolve.
1. Pull every reference out into a list: title, authors, year, and DOI/arXiv/Anthology id if known.
2. Resolve each one, in this order:
   - DOI: `curl -sL -H "Accept: application/x-bibtex" https://doi.org/DOI` (returns official BibTeX). Metadata: `curl -s https://api.crossref.org/works/DOI`.
   - ACL Anthology: `https://aclanthology.org/ID.bib` (e.g. 2020.acl-main.1); Anthology DOIs are 10.18653/v1/ID.
   - arXiv: `curl -s --max-time 60 "http://export.arxiv.org/api/query?id_list=ARXIVID"`. If a published version exists, cite that instead.
   - No id: search Crossref `https://api.crossref.org/works?query.bibliographic=TITLE&rows=3` or OpenAlex, and accept only an exact title match (case and punctuation insensitive) with a matching first author and year.
3. Check that the title, all authors, year and venue match. Fix any field that drifted.
4. Label each entry VERIFIED (with its source URL), CORRECTED (list what changed) or UNVERIFIABLE. Remove UNVERIFIABLE entries or ask the author about them. Never invent fields.
5. Build refs.bib only from the fetched BibTeX, with consistent keys. Optional lint: install pybtex in a venv (system pip may be blocked by PEP 668) and run `python3 -c "import pybtex.database as d;d.parse_file('refs.bib')"`.
6. Check that every claim attributed to a paper actually appears in that paper (open the PDF or abstract).

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from TalentOS-AI/ai-agent-skills, file skills/citation-verification/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
