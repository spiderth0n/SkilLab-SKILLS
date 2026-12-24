---
name: thesis-planner
description: Use when the user is writing a thesis, final degree project (TFG, TFM), dissertation or long report and needs the structure, the schedule or the bibliography set up. Triggers on 'plan my thesis', 'the assistant have to hand in my TFG on', 'chapter structure for my dissertation', 'schedule backwards from the deadline', 'set up my references'. Builds chapter structure, a schedule toward the deadline (goals and agenda, timeline if it fits), the bibliography in the configured citation style, and review milestones. For one objective with milestones and no document structure, use goal-cascade.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/thesis-planner
  source_license: MIT
  source_author: Tintero
---

# Thesis Planner

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/thesis-planner) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user is writing a thesis, final degree project (TFG, TFM), dissertation or long report and needs the structure, the schedule or the bibliography set up.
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

### Thesis planner

Example request: "My TFG is due on 15 June, 12,000 words, on urban heat islands. Set it up."

Plan first, create after approval. A long document fails by schedule more often than by content.

#### 1. Gather

1. `get_writing_guidelines`; it wins over this skill (also for chapter names and style).
2. Ask once for what you cannot find: deadline, target length, field and level, required structure (university template), supervisor review dates.
3. Read what exists: `get_project_info`, `list_files`, `list_docs`, `list_sources`, `get_writing_goals`, `get_citation_settings`. Do not recreate what is there.

#### 2. Structure

Propose chapters with a word budget that adds up to the target (within 5%), and one line each saying what the chapter must prove. Follow the university template if there is one; otherwise typical: introduction, background, method, results, discussion, conclusions. Show the plan; create after the user approves, with `create_file` per chapter and `set_chapter_synopsis` with the line.

#### 3. Schedule backwards

From the deadline, fix in this order:

1. Last week: formatting, bibliography check, final read. Nothing new.
2. Revision milestones: after the first complete draft, one full-length read, and the supervisor dates. Each one a dated agenda entry.
3. Drafting: split the word budget over the weeks left, as `create_writing_goal` (weekly words) and one agenda entry per chapter deadline with `fileId`.
4. A buffer of at least 10% of the time before the deadline.

Compute the daily or weekly words and show the arithmetic; if it exceeds what the user's history in `get_word_count_log` supports, say so and offer a shorter scope or a later start of drafting. If a visual helps, a timeline of milestones with `create_timeline` and `add_timeline_milestone`.

#### 4. Bibliography

`get_citation_settings` gives the style; do not change it without asking. Missing sources are added by `capture-source`. When chapters are drafted, `generate_bibliography` writes the bibliography chapter; it rewrites an existing one, so tell the user first.

#### Check before you answer

- Chapter budgets add up to the target.
- Every dated item is before the deadline; the last 10% holds no drafting.
- Each chapter has a deadline and a synopsis.
- Nothing was created before approval.

#### Report

The plan as a table (chapter, words, deadline), the weekly pace, and the milestones created. Offer `review` for weekly follow-up.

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

Adapted from fnadalrod/tintero-skills, file skills/thesis-planner/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
