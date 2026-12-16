---
name: citation-audit
description: Use it before sharing any reference list, related-work section, or proposal bibliography to verify every entry is real, correctly attributed, and supports the claim; complements citation-verification.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/citation-audit
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Citation Audit

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/citation-audit) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use it before sharing any reference list, related-work section, or proposal bibliography to verify every entry is real, correctly attributed, and supports the claim; complements citation-verification.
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

### Citation audit (MBA-friendly)

Use it before sharing any reference list, related-work section, or proposal bibliography: verify every entry is real, correctly attributed, and supports the claim. Complements the `citation-verification` skill.

#### Zero-context rule

Do not trust titles/authors/years from memory or from an unverified draft. Resolve each item.

#### Resolve order

1. DOI → `curl -sL -H "Accept: application/x-bibtex" https://doi.org/DOI` and Crossref `https://api.crossref.org/works/DOI`
2. No DOI → Crossref `query.bibliographic=TITLE` — accept only exact title + matching first author + year
3. Optional enrichment: OpenAlex (`https://api.openalex.org/works/...`) or Semantic Scholar (`https://api.semanticscholar.org/graph/v1/paper/...`); see `openalex` and `semantic-scholar` skills. Optional env: `OPENALEX_API_KEY`, `OPENALEX_EMAIL`, `SEMANTIC_SCHOLAR_API_KEY`.
4. Label: **VERIFIED** (with source URL) / **CORRECTED** (list changes) / **UNVERIFIABLE** (remove or ask user)

#### MBA / Chinese journal notes

- Chinese CSSCI items may lack Crossref DOI: keep title/author/year/journal; mark UNVERIFIABLE or PENDING until CNKI/official page confirmed; never invent volume/pages.
- Working papers (e.g. NBER): cite working-paper status honestly if not yet journal-published.
- Every claim that cites a number (e.g. g=−0.23, +14%) must appear in that paper — open PDF/abstract to check.

#### Output

Update `review_matrix.csv` `verified` column; write a short verification report with counts and CORRECTED/UNVERIFIABLE lists.

#### Provenance

Adapted from [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `the upstream file citation-audit` (MIT, Copyright 2026 wanshuiyin); shortened for agent + management/MBA workflow. Public export uses DOI/Crossref/OpenAlex/S2 HTTP only (no box-local helpers).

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/citation-audit/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
