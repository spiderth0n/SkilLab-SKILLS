---
name: literature-review-talentos-ai
description: Use when you need a systematic literature search or review on a research topic (finding papers, snowballing, building a review matrix) before choosing a topic or writing related work.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/literature-review
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Literature Review Talentos AI

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/literature-review) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when you need a systematic literature search or review on a research topic (finding papers, snowballing, building a review matrix) before choosing a topic or writing related work.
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

### Literature search & systematic review
1. Write the protocol first: research question, inclusion/exclusion criteria, years, venues (e.g. ACL/EMNLP/NAACL + field journals), 3-6 query strings. Save as protocol.md.
2. Query several sources (they cover different things). Log each query, date and hit count:
   - OpenAlex (journals + conferences): `curl -s "https://api.openalex.org/works?search=QUERY&per-page=50&select=id,doi,title,publication_year,primary_location,cited_by_count"` (add `&mailto=you@x`; no key means a small shared daily budget).
   - Semantic Scholar: `curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=QUERY&limit=50&fields=title,year,venue,externalIds,citationCount"`. Often returns 429 without a key; wait and retry with backoff.
   - arXiv preprints: `curl -s --max-time 60 "http://export.arxiv.org/api/query?search_query=all:QUERY&max_results=50"` (Atom XML; can be slow, use a timeout and retry).
   - ACL Anthology: search https://aclanthology.org or `pip install acl-anthology` (in a venv) for offline metadata.
   - Crossref for journals: `curl -s "https://api.crossref.org/works?query=QUERY&rows=50"`.
3. Remove duplicates by DOI, then arXiv id, then normalized title. Screen titles and abstracts against the criteria, and record the reason for every exclusion.
4. Snowball 1-2 rounds on the core papers: backward via `.../paper/{id}/references`, forward via `.../paper/{id}/citations` (Semantic Scholar) or OpenAlex `filter=cites:W...`.
5. Build review_matrix.csv with columns: id,doi,title,year,venue,task,data,method,metrics,key_result,limitations,relevance(1-3),verified. Read the full text for every relevance-3 paper.
6. Synthesize: group papers by theme, write a gap table (what exists / what is missing / evidence), and report PRISMA-style counts (found, screened, included).
7. Run the citation-verification skill on every paper you cite. Never cite a paper from memory.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/literature-review/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
