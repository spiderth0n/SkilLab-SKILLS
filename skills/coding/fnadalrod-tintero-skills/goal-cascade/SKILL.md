---
name: goal-cascade
description: Use when the author states a long-term objective with a deadline in Tintero (finish the draft by June, pass the exam in May, document the API this quarter) and wants it broken down into milestones on the agenda and writing goals. Triggers on 'help me plan', 'the assistant want to finish X by Y', 'break this down', 'make me a schedule'. For a thesis or long report with chapters and bibliography, use thesis-planner.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/goal-cascade
  source_license: MIT
  source_author: Tintero
---

# Goal Cascade

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/goal-cascade) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the author states a long-term objective with a deadline in Tintero (finish the draft by June, pass the exam in May, document the API this quarter) and wants it broken down into milestones on the agenda and writing goals.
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

### Goal cascade

Example request: "I want to finish the first draft by the end of June. Help me plan it."

Turn one objective into a plan the author can see in Tintero: dated milestones on the agenda and, where it fits, a writing goal that measures the daily or weekly effort. Nothing is created until the author approves the whole plan.

#### 1. Understand the starting point

1. `get_writing_guidelines` and `memory_get_all`: constraints the author already stated (days they cannot write, pace they like).
2. The size of the work: `list_files` (chapters and word counts) or `list_docs` (notes, topics, pages), depending on the objective.
3. The real pace: `get_word_count_log` and `get_writing_minutes_log` over the last weeks. Plan on what the author has been doing, not on an ideal.
4. What already exists: `get_writing_goals` and `list_agenda_entries` up to the deadline, so you do not duplicate goals or stack milestones on busy days.

If the objective, the deadline or what "done" means is unclear, ask before planning. One question, with options when possible.

#### 2. Draft the cascade

- Objective: one line, with the date.
- Milestones: three to eight, each a checkable result with a date ("chapters 1 to 8 drafted", "topics 1 to 4 reviewed", "endpoints for auth documented"). Space them by the remaining work and the measured pace; leave a buffer before the deadline.
- Effort goal: at most one or two writing goals that measure the steady work (words a day, minutes a week, chapters a month). Skip it if an existing goal already covers it.

If the measured pace cannot reach the deadline, say so with the numbers and offer two options: a later date or more effort per week.

#### 3. Confirm before creating

Show the plan in the chat as a short list. Then confirm with `ask_author` (options such as "Create it all", "Only the milestones", "Let me change it"). Only an `answered` reply counts; if the dialog is dismissed or expires, create nothing and leave the plan in the chat.

#### 4. Create

1. Goals first with `create_writing_goal`, so milestones can be tied to them.
2. Each milestone with `create_agenda_entry` as a reminder on its date, its text naming the objective, linked to the goal and to the chapter or document when there is one.
3. Report what was created, with dates, in a few lines.

#### 5. Remember

Save the objective, the deadline and the ids of what you created with `memory_set` under `goals.cascade`, so a later review or briefing can check progress and adjust instead of starting over.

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

Adapted from fnadalrod/tintero-skills, file skills/goal-cascade/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
