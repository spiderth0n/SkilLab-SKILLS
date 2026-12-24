---
name: character-and-world-sheets
description: Use when the user asks Tintero to create or complete a character sheet or a worldbuilding element (a place, faction, object, culture, event) from what the novel or the notes say. Triggers on 'update the profile of', 'make me a sheet for this character', 'add the island to the world', 'what do we know about this place', 'fill in the profile'.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: architecture
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/character-and-world-sheets
  source_license: MIT
  source_author: Tintero
---

# Character And World Sheets

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/character-and-world-sheets) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the user asks Tintero to create or complete a character sheet or a worldbuilding element (a place, faction, object, culture, event) from what the novel or the notes say.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Character and worldbuilding sheets

Example request: "Fill in the sheet for the lighthouse keeper with what the novel says."
`get_writing_guidelines` first; it wins over this skill. What you build goes into the project; the chat only says which sheet and what changed.

#### 1. Find out what exists

1. `list_characters` or `list_worldbuilding` before creating anything: the author may have the person or place under another name or alias. Complete the existing sheet; never make a second one.
2. Read the sheet and everything the text says. Use `find_passages` with the name and its aliases across all chapters, including late and long chapters; a character may appear in a scene without a label.
3. Read each scene where the subject appears, not only the first mention.

#### 2. Fill it

- **Everything is traceable.** Each trait, goal or relationship must be pointed to in a chapter. An inference is allowed only if a concrete scene supports it, and it is worded as such ("threatens Marta in chapter 12"). Empty fields stay empty: do not invent history, age, appearance or motives to fill them.
- **Complete, not thin.** Look for appearance (clothes, marks), trade, goals, fears, and above all relationships with the other characters and what binds them (a debt, an errand, a promise), each with the chapter where it happens.
- **Never delete or rewrite what the author wrote.** If the text contradicts a field, leave the field and say so in the chat, with the chapter. Add to a field only by extending it.
- **Style asked by the author** (their own headings, short or long voice) comes from the guide; follow it when present.
- Use names and spellings exactly as in the text.

#### 3. Places and other elements

- Use a `type` that already exists in the project (`list_worldbuilding` shows them).
- Link, do not mention: a new place sits inside the one that contains it through `parentLocationId`, and lists what it contains. A lighthouse on an island is its own element inside the island, not a sentence in the island description.
- Do not duplicate an element that exists under another name; extend it.
- Fill only what the text says: where it is, what it looks like, what happens there and who goes. Anything missing is left blank or written as a question for the author in the chat.

#### 4. Report

One or two lines: the sheet updated or created, the fields you filled, what you left empty because the text does not say, and any contradiction with what was already there.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from fnadalrod/tintero-skills, file skills/character-and-world-sheets/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
