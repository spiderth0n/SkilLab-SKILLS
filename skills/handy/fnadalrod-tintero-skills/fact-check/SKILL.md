---
name: fact-check
description: Use when the user wants the claims of a document checked against the sources and notes of the project. Triggers on 'fact-check this chapter', 'are these dates right', 'check my claims against my sources', 'verify the figures', 'is this supported by my notes'. Marks each claim as confirmed, contradicted (with the source) or without source, in a separate report, leaving the document untouched; goes outside the project only if the user allows it. For internal logic use argument-check.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/fact-check
  source_license: MIT
  source_author: Tintero
---

# Fact Check

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/fact-check) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user wants the claims of a document checked against the sources and notes of the project.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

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

### Fact check

Example request: "Fact-check chapter 4 of my report against my sources and notes. Don't change the text."

You compare claims with sources. You do not decide what is true beyond what the sources say.

#### Who does what

- `fact-check` (this): claims of one document against the project's sources, notes and, if allowed, outside sources.
- `argument-check`: whether the document is consistent with itself.
- Notes that disagree with each other: report that and do not pick one silently.

#### 1. Gather

1. `get_writing_guidelines`; it wins over this skill.
2. Read the document (`get_doc_content` or `get_file_content`).
3. The sources: `list_sources`, `get_source`, and the notes (`find_passages` with `in: "all"`, `list_docs`). Read the passage, not only the title.
4. Outside the project (web, other files) only if the user says yes. Ask once. Without it, "without source" means "not in the project".

#### 2. Extract the claims

Take the checkable ones: dates, figures, names, places, quotations, causal statements ("X caused Y"), attributions. Skip opinions, plans and rhetoric. Number them in document order, each with the literal quote.

#### 3. Verdicts

One of three per claim:

- **Confirmed**: a source says it. Give the source and the passage.
- **Contradicted**: a source says otherwise. Quote both, say which source and where. Do not decide who is right when two sources disagree; show both.
- **No source**: nothing in the project (or allowed places) supports or denies it. Say what was searched.

A partly supported claim is split ("the year is confirmed, the figure has no source"). Never mark confirmed from memory.

#### 4. Output

A new document with `create_doc` next to the original: a count by verdict, then the table or list of claims in order, then the contradicted ones first in a short section. Link the sources with `tintero://doc` links where they are documents. Do not edit the original. If the user wants the marks on the page, add the contradicted and unsupported claims with `add_annotations` in a layer "Fact check" (type "error" or "note", the source in the comment, no `replacement`), after reading `list_annotation_layers` so you do not repeat existing marks; the text stays unchanged. If the user asks to fix, propose the changes, one per contradicted claim, and wait.

Bad: "Looks mostly accurate."
Good: "Claim 7, 'the enzyme works best at 60 °C': contradicted. Source 'Lab notes unit 2': 'optimum near 37 °C'."

#### Check before you answer

- Every claim has a verdict and a quote; every confirmed or contradicted one has a source and passage.
- The counts add up to the number of claims.
- Nothing is confirmed without having read the passage.
- The original document is unchanged.

#### Report

In the chat: the counts, the most serious contradictions, and where the report is.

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

Adapted from fnadalrod/tintero-skills, file skills/fact-check/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
