---
name: study-pack
description: Use when a student asks Tintero for a full study pack from their notes (a summary, a glossary, practice tests and spaced review reminders on the agenda) for one topic or a whole syllabus. Triggers on 'help me study this', 'make me a study pack', 'prepare me for the exam on', 'set up reviews for these notes'. For ongoing review scheduling with results and rescheduling, use spaced-repetition.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/study-pack
  source_license: MIT
  source_author: Tintero
---

# Study Pack

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/experimental/study-pack) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when a student asks Tintero for a full study pack from their notes (a summary, a glossary, practice tests and spaced review reminders on the agenda) for one topic or a whole syllabus.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Study pack

Example request: "Biology exam on unit 2 in ten days. Build me what I need to study it."
One request, four pieces made in the project from the student's own notes: a summary, a glossary, one or more practice tests, and spaced review reminders. The notes are the only source.

#### 1. Scope

1. `get_writing_guidelines`: it may set the format of summaries, glossaries and tests; it wins over this skill.
2. `memory_get_all`: earlier packs you made (key `study.packs`), so you do not duplicate them.
3. Find the notes with `list_docs` or `list_files` (or `find_document` if the student names them) and read only the topics in scope.

If the scope is unclear (which topics, which exam), ask once before making anything.

#### 2. Make the pack

Create each piece as a new item in the project, next to the notes:

1. Summary: follow `summaries` (study-summary level): a new document with `create_doc`, faithful to the notes.
2. Glossary: a new document with `create_doc`, term and definition, terms in the order they appear in the notes.
3. Practice test: follow `practice-exams`, one per topic, or one for the whole scope when it is small.
4. If the student also wants a visual outline of a topic, use `outlines-and-flowmaps`.

The quality criteria live in those skills; this one only decides what the pack contains and schedules the reviews.

Creating new documents leaves the notes untouched and needs no permission. Never edit the notes themselves; if you spot an error in them, point it out in the chat.

#### 3. Spaced reviews

Offer reminders at 1, 3, 7 and 14 days from today, shortened so the last one lands before the exam if the exam is closer. Each reminder names the topic and what to do ("Retake the topic 5 test", "Read the glossary and the summary"), and is linked to the test or summary document.

Confirm before creating them, with `ask_author` if the student is not in the chat. With a yes, create each one with `create_agenda_entry` as a reminder. Check `list_agenda_entries` first so you do not double up with reviews already scheduled.

#### 4. Close

1. In the chat: the names of what you created and where they are, and the review dates. No copy of the content.
2. Save with `memory_set` under `study.packs` the topic, the ids of the documents and test, and the review dates, so a later `review` or `session-briefing` can follow up.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from fnadalrod/tintero-skills, file experimental/study-pack/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
