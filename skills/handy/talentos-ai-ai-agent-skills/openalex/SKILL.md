---
name: openalex
description: Use when searching academic literature via OpenAlex for citation data, DOI metadata, affiliations, or funding—especially while building or verifying a review matrix.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/openalex
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Openalex

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/openalex) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when searching academic literature via OpenAlex for citation data, DOI metadata, affiliations, or funding—especially while building or verifying a review matrix.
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

### OpenAlex Academic Search

Use when searching academic literature via OpenAlex (citation graph, affiliations, funding, DOI metadata).

#### Setup (portable)

- Public API: `https://api.openalex.org` (docs: https://developers.openalex.org/).
- Optional env vars for higher limits / polite pool:
  - `OPENALEX_API_KEY` (free at openalex.org)
  - `OPENALEX_EMAIL` (mailto in User-Agent for polite pool)
- Fallback if OpenAlex returns 429 / budget exhausted: Crossref `https://api.crossref.org/works?query.bibliographic=...`. Do not invent metadata.

#### Workflow

1. Parse query + optional filters: max, year (`2023` / `2020-2023`), type, open-access, min-citations, sort.
2. Search works (URL-encode QUERY; add mailto when `OPENALEX_EMAIL` is set):
```bash
# Search
curl -sG "https://api.openalex.org/works" \
  --data-urlencode "search=QUERY" \
  --data-urlencode "per-page=10" \
  --data-urlencode "select=id,doi,title,publication_year,primary_location,cited_by_count,open_access,authorships" \
  ${OPENALEX_EMAIL:+--data-urlencode "mailto=$OPENALEX_EMAIL"} \
  ${OPENALEX_API_KEY:+-H "Authorization: Bearer $OPENALEX_API_KEY"}

# By DOI (also accepts OpenAlex work id W…)
curl -sG "https://api.openalex.org/works/https://doi.org/10.xxxx/...." \
  ${OPENALEX_EMAIL:+--data-urlencode "mailto=$OPENALEX_EMAIL"}
```
3. Present a table: title, venue, year, citations, OA, DOI; note design implication if building a review matrix.
4. For management / OB / MBA topics, do **not** filter to Computer Science only.
5. On 429: switch to Crossref or the `semantic-scholar` skill; do not invent metadata.

#### Provenance

Adapted from [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `the upstream file openalex` (MIT, Copyright 2026 wanshuiyin). Public export uses direct OpenAlex/Crossref HTTP instead of a box-local helper.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/openalex/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
