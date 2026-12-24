---
name: spaced-repetition
description: Use when the user wants spaced repetition scheduled and followed from their notes, or reports a review done or a test result. Triggers on 'plan my reviews', 'spaced repetition for these notes', 'the assistant reviewed topic 4', 'the assistant got 6 out of 10 on the test', 'what do the assistant review today', 'reschedule my reviews'. Builds a review plan in the agenda with growing intervals (1, 3, 7, 14, 30 days, fitted to the exam date), reschedules by Leitner boxes after each result, and keeps the state in project memory without duplicating reminders.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/spaced-repetition
  source_license: MIT
  source_author: Tintero
---

# Spaced Repetition

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/spaced-repetition) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user wants spaced repetition scheduled and followed from their notes, or reports a review done or a test result.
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

### Spaced repetition

Example request: "Exam on 20 March. Plan reviews for topics 1 to 5, and tell me what to review today."

This skill keeps the schedule alive: it plans, records results and moves each topic between Leitner boxes. State lives in `memory_*` and in the agenda.

#### State (project memory)

Keys, all prefixed `sr.`:

- `sr.plan`: JSON with `examDate` (or null) and the topics: `{ topic, docId, box, nextDue, history: [{date, result}] }`.
- `sr.agendaIds`: ids of the agenda entries this skill created, so it can update them instead of adding more.

Read `memory_get_all` first. Boxes and intervals: box 1 = 1 day, 2 = 3, 3 = 7, 4 = 14, 5 = 30.

#### 1. Plan

1. `get_writing_guidelines`; it wins over this skill.
2. Topics: the ones the user names, each linked to its notes (`list_docs`, `find_document`). Ask once for the exam date if there is one.
3. Starting box 1 for new topics. With an exam date, drop intervals that land after it and add one review the day before; never schedule on or after the exam.
4. Show the table (topic, date, what to do) and confirm before writing, with `ask_author` if the user is away.
5. Check `list_agenda_entries` and `sr.agendaIds`: if a review of that topic exists on that day, do not add another.
6. `create_agenda_entry` as `reminder`, text like "Review topic 4: retake the test", with `fileId` of the notes. Save ids and the plan with `memory_set`.

#### 2. Record a result

A result is "reviewed" or a score. Rules:

- Score of 80% or more, or "easy": move up one box (max 5).
- Between 50% and 79%, or "ok": same box.
- Below 50%, or "forgot": back to box 1.
- Set `nextDue` = today + the interval of the new box, capped before the exam date.
- Mark today's entry done with `update_agenda_entry` (`done: true`), move or create the next one, and append to `history`. Update `sr.plan`.

If the result is a test from `create_practice_test`, correct and explain it with `practice-exams` first, then record the score here.

#### 3. Today

`list_agenda_entries` for today and overdue, cross with `sr.plan`: list topics due, oldest first, with the document to open. Overdue topics go to the next free day, not all to today.

#### Check before you answer

- No topic has two pending entries on the same day.
- No entry falls after the exam date.
- `sr.plan` and the agenda agree on each `nextDue`.

#### Report

The topics moved and their new dates, in a short table. Do not paste the memory.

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

Adapted from fnadalrod/tintero-skills, file skills/spaced-repetition/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
