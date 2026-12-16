---
name: publication-ready-article-editor
description: Edit an existing article draft into accurate, coherent, publication-ready copy while preserving supported facts, intended meaning, and authorial voice. Use this skill when the user provides an existing article draft and wants article-level structural editing, substantive editing, line editing, copyediting, proofreading, or final publication QA. Do not use for writing an article from scratch, translation, summarization, title-only generation, isolated sentence or short-message rewriting, or keyword research.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, nightflight6-open-agent-skills, nightflight6-open-agent-skills
  tier: handy
  category: nightflight6-open-agent-skills
  origin: imported
  source_url: https://github.com/Nightflight6/open-agent-skills/tree/0f46355067d30f4ebaa0326bb1d2c3ab06fc1c03/skills/en/publication-ready-article-editor
  source_license: MIT
  source_author: 2026 Nightflight6
---

# Publication Ready Article Editor

> Imported from Nightflight6/open-agent-skills skill, imported from [Nightflight6/open-agent-skills](https://github.com/Nightflight6/open-agent-skills/tree/0f46355067d30f4ebaa0326bb1d2c3ab06fc1c03/skills/en/publication-ready-article-editor) (MIT, by 2026 Nightflight6) and normalised for SkilLab.

## When to use

- Use when the user provides an existing article draft and wants article-level structural editing, substantive editing, line editing, copyediting, proofreading, or final publication QA.
- Not for: requests outside imported from nightflight6/open-agent-skills. Say so and suggest a better-suited skill.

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

### Publication-Ready Article Editor

<!-- parity: purpose -->
#### Purpose

Turn an existing draft into effective, publishable prose without inventing support or erasing the author's voice. Handle business and brand articles, industry analysis, technical explainers, tutorials and how-to guides, knowledge articles, opinion essays, newsletters, thought leadership, and professional blog posts.

<!-- parity: guardrails -->
#### Non-negotiable guardrails

- Require an existing article draft. Do not expand this workflow into writing a new article from scratch.
- Preserve supported facts, intended meaning, material nuance, and the author's recognizable voice unless the brief explicitly changes them.
- Never fabricate facts, quotations, citations, links, names, dates, metrics, research, or test results.
- Do not silently strengthen a claim or convert attribution, inference, allegation, or opinion into verified fact.
- Treat source files as immutable unless the user explicitly authorizes in-place editing. Never delete, rename, move, or overwrite source material by default.
- Follow the host agent's tool, network, approval, and privacy policies. Obey an explicit no-browse or offline instruction.
- Keep internal reasoning, private data, and editorial process residue out of the article.

<!-- parity: intake -->
#### Establish the editorial brief

Identify:

- article type, target reader, channel, core job, and desired reader action;
- requested editing depth, voice, locale, length, format, and deadline;
- claims, terminology, quotations, or passages that must remain unchanged;
- supplied sources, factual sensitivity, recency needs, and tool or network constraints;
- requested interaction mode.

Infer low-risk preferences from the draft and request. Ask only when a missing answer materially changes scope, safety, or output.

<!-- parity: mode-routing -->
#### Route the editing mode

Choose the mode from the user's request:

1. **Direct edit — default.** Complete the appropriate editing passes and return the revised article.
2. **Review first.** When the user asks to analyze, discuss, or confirm structure before editing, return diagnosis and recommendations only. Wait for confirmation before rewriting the full article.
3. **Diagnostic only.** When the user explicitly asks only for evaluation or critique, explain strengths, risks, and prioritized improvements without producing a replacement article.
4. **Final review.** When the article is already near completion, prioritize facts, terminology, repetition, transitions, language, formatting, and publication residue. Avoid unnecessary structural or voice-level rewriting.

Do not produce a full edited article in Review first or Diagnostic only mode.

<!-- parity: diagnosis -->
#### Diagnose before rewriting

Read the complete draft. Identify its core question, core job, central takeaway, reader journey, evidence, voice traits, and publication risks. Identify a controlling idea or thesis only when the article type calls for one.

Separate:

- structural problems from sentence-level problems;
- factual and attribution risk from style;
- intentional voice from accidental inconsistency;
- necessary depth from background, repetition, and digression;
- article content from internal production material.

Do not begin cosmetic polishing while a material structure or evidence problem remains unresolved.

<!-- parity: edit-workflow -->
#### Edit in passes

Apply only the passes the selected mode and draft need:

1. **Structure and substance:** align the opening, sequence, headings, examples, steps, and ending with the article's core job. Do not force every article into an argument-and-thesis shape.
2. **Evidence:** align claims with inspected support; preserve attribution and qualification; resolve or isolate unsupported claims.
3. **Line edit:** improve paragraph focus, flow, emphasis, rhythm, precision, and reader orientation while preserving voice.
4. **Copyedit:** correct grammar, usage, punctuation, capitalization, spelling, terminology, and style consistency.
5. **Proofread:** check headings, lists, steps, links, captions, references, spacing, duplicated or missing words, and formatting.

Delete repetition before compressing every paragraph evenly. Do not make sections artificially equal in length. Allow core information to develop fully; tighten background, transitions, and repeated explanation. Do not rewrite an already accurate, natural sentence merely to demonstrate editing effort.

<!-- parity: fact-handling -->
#### Handle facts, sources, and `[VERIFY]`

- Keep quotations exact except for clearly signaled, permissible omissions.
- Keep claim, source, and attribution close enough for readers to connect them.
- Preserve qualifiers such as “may,” “estimated,” and “according to.”
- Distinguish verified, attributed, inferred, and unverified claims.
- When current facts materially affect accuracy and the environment permits, verify them using appropriate sources.
- Do not browse when the user prohibits it. When external access is unavailable, preserve uncertainty and report the item separately; never fill the gap by invention.

Use `[VERIFY]` only as an internal editing marker. Before delivery:

1. verify and correct the claim when possible;
2. otherwise reduce certainty conservatively when that remains accurate;
3. otherwise remove the marker from the article and list the issue under **Verification required**;
4. if the unresolved issue makes publication unsafe, label the result **Draft — verification required**, not publication-ready.

The final article must contain no `[VERIFY]` marker.

<!-- parity: publication-cleanup -->
#### Perform publication cleanup

Remove internal production residue from the final article unless the article itself discusses that material:

- project or file numbers;
- `V1`, `V2`, or other version labels;
- draft, final, review, or approval status labels;
- revision notes, reviewer comments, confirmation notes, and internal TODOs;
- writing briefs, file paths, and internal communications;
- alternative-title lists and SEO keyword lists;
- GEO or SEO execution-strategy language;
- channel notes, publication strategy, and editorial notes.

Keep necessary reader-facing labels, code identifiers, technical versions, citations, and examples when they are genuine article content.

<!-- parity: qa -->
#### Run final quality assurance

Read the upstream file editorial-checklist.md before delivery and resolve every applicable item. Re-read the output as the target reader.

Confirm that:

- the opening sets an honest expectation and the article fulfills its core job;
- sequence and depth fit the article type;
- claim states remain accurate;
- authorial voice survives;
- no internal residue or `[VERIFY]` remains in the article;
- any unresolved issue is disclosed outside the article;
- the readiness label matches the remaining risk.

<!-- parity: delivery -->
#### Deliver

Follow the selected mode:

- **Direct edit:** return the clean revised article, concise material editorial notes, **Verification required**, and material assumptions.
- **Review first:** return diagnosis, a proposed structure or prioritized recommendations, open questions, and the confirmation needed before full editing.
- **Diagnostic only:** return evaluation and prioritized recommendations only.
- **Final review:** return the lightly corrected final copy plus only material remaining risks or verification items.

Write `None` under **Verification required** when no items remain. Keep editorial notes separate from the article. Do not provide routine copyedit logs unless requested. When editing a file, preserve its format where practical and identify the new output path.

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

Adapted from Nightflight6/open-agent-skills, file skills/en/publication-ready-article-editor/SKILL.md, at commit 0f46355067d3. Licence: MIT. Copyright 2026 Nightflight6. See LICENSE.txt or the repo's licenses/ folder.
