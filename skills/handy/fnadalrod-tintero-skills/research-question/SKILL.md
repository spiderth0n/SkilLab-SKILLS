---
name: research-question
description: Use when the user asks Tintero to investigate a question, find out what is known about a topic, or compare what their notes say with the outside world. Triggers on 'research this for me', 'what do the assistant have on X and what is missing', 'look this up and write it up', 'do the assistant have this right', 'find sources for this claim'. Searches the notes first, goes outside only if allowed or asked, and writes a synthesis note that separates notes from new findings, cites each external claim, and lists what stays open. For answering only from the notes with no new note, just answer and cite them.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/research-question
  source_license: MIT
  source_author: Tintero
---

# Research Question

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/research-question) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero to investigate a question, find out what is known about a topic, or compare what their notes say with the outside world.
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

### Research question

Example request: "What do we know about remote work and productivity? Check my notes and look for evidence."

Different from a plain answer from the notes, which writes nothing. This produces a synthesis note in the project, with external evidence kept apart and cited.

#### 1. Frame

1. `get_writing_guidelines`; it wins over this skill.
2. Restate the question in one sentence and the scope (period, field). Ask once if it is ambiguous.
3. Outside search: use it if the user asked for it or allowed it. If they did not say, ask once. Without permission, stay in the notes and say the note is notes-only.

#### 2. The notes first

`find_passages` with `in: "all"` on the key terms, plus `list_docs` and `list_sources`. Read the best matches, not only the snippets. Write down for each: document, and what it claims.

#### 3. Outside, if allowed

Search and read the pages or papers yourself; prefer primary sources (the paper, the dataset, the official page) over summaries. For each source you will use, follow `capture-source` to create it with `create_source`, with only the data it shows. A claim you cannot trace to a source you read does not go in.

#### 4. The synthesis note

A new document with `create_doc`. Fixed sections:

1. Question and scope.
2. What your notes say: each point links its note `[title](tintero://doc/<id>)`.
3. What the sources add: one claim per bullet, each with a citation. Open the note with `open_in_editor`, put the cursor after the claim (`get_cursor_context`) and call `insert_citation` with the `locator`. If the cursor cannot be placed, write `[Author year, p. X]` as a visible placeholder and tell the author to replace it.
4. Where they agree and where they conflict, with both sides named.
5. Still open: what neither the notes nor the sources settle, and what would settle it.

#### Check before you answer

- No sentence in section 3 lacks a citation or a placeholder.
- Nothing from outside appears in section 2, and nothing from the notes appears in section 3.
- Conflicts are shown, not smoothed over; no "studies show" without saying which.
- Dates and figures match the source.

Good: "Remote teams reported fewer interruptions (Lee, 2021, p. 8); your note on meetings says the opposite for new hires." Bad: "Research shows remote work is better."

#### Report

In the chat: the note and where it is, how many sources were added, the one conflict or open point that matters most. Do not paste the note.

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

Adapted from fnadalrod/tintero-skills, file skills/research-question/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
