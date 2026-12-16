---
name: semantic-scholar
description: Use when searching published journal/conference papers via Semantic Scholar with citation counts and venue metadata, or looking up a paper by DOI while doing a literature review.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/semantic-scholar
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Semantic Scholar

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/semantic-scholar) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when searching published journal/conference papers via Semantic Scholar with citation counts and venue metadata, or looking up a paper by DOI while doing a literature review.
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

### Semantic Scholar Search

Use when searching published venue papers (journals/conferences) with citation counts, venue metadata, and TLDR.

#### Setup (portable)

- Public API: `https://api.semanticscholar.org/graph/v1` (docs: https://api.semanticscholar.org/).
- Optional: `SEMANTIC_SCHOLAR_API_KEY` (free key form on Semantic Scholar) — send as header `x-api-key` if 429 without a key.
- Fallback: Crossref + OpenAlex DOI lookup. Do not invent metadata.

#### Workflow

1. Parse query or DOI / S2 paper id / `ARXIV:` id.
2. Search (for **management / OB / MBA** topics use broad fields — Business, Psychology, Economics — or omit CS-only filters):
```bash
# Relevance search
curl -sG "https://api.semanticscholar.org/graph/v1/paper/search" \
  --data-urlencode "query=QUERY" \
  --data-urlencode "limit=10" \
  --data-urlencode "year=2015-" \
  --data-urlencode "fields=paperId,title,year,venue,externalIds,citationCount,abstract,tldr,authors" \
  ${SEMANTIC_SCHOLAR_API_KEY:+-H "x-api-key: $SEMANTIC_SCHOLAR_API_KEY"}

# Single paper by DOI / S2 id / ARXIV:…
curl -sG "https://api.semanticscholar.org/graph/v1/paper/DOI:10.xxxx/...." \
  --data-urlencode "fields=paperId,title,year,venue,externalIds,citationCount,abstract,tldr,authors" \
  ${SEMANTIC_SCHOLAR_API_KEY:+-H "x-api-key: $SEMANTIC_SCHOLAR_API_KEY"}
```
3. Show title, venue, year, citationCount, DOI, TLDR/abstract snippet.
4. On 429: backoff/retry with the API key; else Crossref + OpenAlex DOI lookup.
5. Feed verified hits into `review_matrix.csv` (theme, design_implication, verified).

#### Provenance

Adapted from [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `the upstream file semantic-scholar` (MIT, Copyright 2026 wanshuiyin). Public export uses direct Semantic Scholar HTTP instead of a box-local helper.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/semantic-scholar/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
