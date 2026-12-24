---
name: continuity-review
description: Use when the user asks for a continuity or consistency review of a novel or long story beyond what the sheets say. Triggers on 'continuity review', 'does anyone know something before they should', 'check ages and dates', 'does the scar appear and disappear', 'did the name or eye colour change', 'plot holes in the timeline'. Goes on top of the continuity_check prompt, covering what it does not see (knowledge before learning, ages and dates against the timeline and story calendar, objects and wounds, renames and trait drift). Each finding has two quotes and chapters; report goes in a separate document or annotations; never rewrites. For style or scene quality, use manuscript-review.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: coding
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/continuity-review
  source_license: MIT
  source_author: Tintero
---

# Continuity Review

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/continuity-review) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks for a continuity or consistency review of a novel or long story beyond what the sheets say.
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

### Continuity review

Example request: "Do a continuity review of the whole novel. Focus on who knows what and when."

`continuity_check` compares character sheets, family ties and timelines with the prose: age, looks, kinship, dates. Run it first (or read its result) and do not repeat its findings. This skill looks for what lives only in the prose.

#### 1. Set up

1. `get_writing_guidelines`; it wins over this skill.
2. Use the `continuity_check` prompt of the server (its steps, or its result if the user already ran it) and keep its findings out of your report except to say they exist.
3. Read the layers already on each chapter (`list_annotation_layers`, `get_annotations`) so you do not repeat what the AI teacher or a plugin marked.
4. Build the reference: `list_characters` and `get_character_profile` for the cast, `list_timelines`, `list_story_calendars`, `get_story_calendar`, `list_story_dates`. `describe_story_date` turns a date into the story calendar; do not do calendar arithmetic by hand.

#### 2. What to look for (not covered by the prompt)

- Knowledge: a character acts on, mentions or hides a fact before the scene where they learn it, or after they should have forgotten it. Build a table per important secret: who learns it, in which chapter, and every chapter where someone refers to it.
- Ages and dates in the prose against the timeline and calendar: "three years later", weekdays, seasons, a character older than their parent.
- Objects and wounds: appear, are used, are lost or healed without a scene; a weapon not picked up that is fired; a broken arm used two chapters later.
- Names and traits in the text itself: a place or person renamed, eye or hair colour, handedness, that drift between chapters, including in the sheets of minor characters.
- Place and travel: a route that takes longer or shorter than the story says elsewhere.

Use `search_prose` (the name and its aliases) to find every mention, `analyze_prose` in entity_mentions mode for who appears where, then read only those passages (`get_chapter_text`). Do not read the whole book for one fact.

#### 3. Findings

Each finding needs: type, severity (breaks the story / noticeable / minor), chapter A with a verbatim quote, chapter B with a verbatim quote, and in one sentence what clashes. If you cannot quote both sides, it is a suspicion, not a finding: list it apart.

#### 4. Where it goes

A new document "Continuity review" with `create_doc`, findings grouped by character or thread. If the user prefers marks on the page, `add_annotations` on each chapter with `layer` "Continuity review" and the quote anchored, without `replacement` (a continuity fix is the author's decision). Nothing in the chapters changes.

#### Check before you answer

- Both quotes of every finding are verbatim and chapters are named.
- No finding repeats one of `continuity_check`.
- Where the sheet and the prose disagree, you say so and do not choose.
- You proposed no rewrite; fixes are offered as options and only applied if the user asks, using `propose_edit`.

Good: "Ch 4 'Marta had never told anyone' / ch 2 'Marta told Iván about the fire'." Bad: "Marta seems inconsistent."

#### Report

Counts by severity, the three that break the story, and where the document is.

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

Adapted from fnadalrod/tintero-skills, file skills/continuity-review/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
