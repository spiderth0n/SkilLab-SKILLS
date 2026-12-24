---
name: review
description: Use when the author asks for a daily, weekly or monthly review of their work in Tintero (a book, documentation, a syllabus or research), covering how much they wrote, how goals and agenda went and what they touched, and wants a proposed next step. Triggers on 'weekly review', 'how did this month go', 'review my day', 'am the assistant on track'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/review
  source_license: MIT
  source_author: Tintero
---

# Review

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/review) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the author asks for a daily, weekly or monthly review of their work in Tintero (a book, documentation, a syllabus or research), covering how much they wrote, how goals and agenda went and what they touched, and wants a p.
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

### Review (daily, weekly, monthly)

Example request: "Do my weekly review: how did the week go and what should I focus on next?"

A review looks back over a period, compares it with what the author aimed for, and ends with one concrete next step. It works the same for a novel, a documentation project or a study syllabus.

#### 1. Fix the period

Daily: today (or yesterday if the day has barely started). Weekly: the last seven days. Monthly: the last calendar month, or the last thirty days if the author says "this month" near its end. If the request is ambiguous, pick the most likely and state it in the first line of the review.

#### 2. Gather, in this order

1. `get_writing_guidelines`: format and language of what you write.
2. `memory_get_all`: earlier reviews you noted (key `review.last`) and anything the author said they wanted to track.
3. `get_word_count_log` and `get_writing_minutes_log`: keep only the days in the period. Add up words and minutes, count active days, and compare with the previous period of the same length.
4. `get_writing_goals`: for each active goal, how the period measures against its target and cadence.
5. `list_agenda_entries` with the period as the window: reminders done, reminders still `overdue`, and what falls in the next period.
6. `list_files` and `list_docs` with `since` set to the start of the period: the documents the author actually worked on. For a past period, also drop the items whose `lastModified` is after its end.

#### 3. Write the review

Short, in the chat unless the author asks to keep it in the project:

- Period and totals: words, minutes, active days, and the change against the previous period.
- Goals: met, behind, or ahead, each in one line with the numbers.
- Agenda: done, overdue, coming up.
- Worked on: the documents touched, grouped if there are many.
- One next step, specific and small enough for the next session (for example "finish the draft of chapter 12" or "review topics 3 and 4 before Thursday"). If something is overdue, the step usually deals with it.

Report numbers as they are. A slow week is information, not a failure; do not pad it with encouragement.

#### 4. Offer to schedule

Ask whether to add the next step to the agenda (use `ask_author` if the author is not in the chat). Only with a yes, create it with `create_agenda_entry` as a reminder on the day they choose, tied to the goal or document if there is one.

#### 5. Remember

Save with `memory_set` under `review.last` the date, the period and the one-line verdict, so the next review can compare against it.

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

Adapted from fnadalrod/tintero-skills, file skills/review/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
