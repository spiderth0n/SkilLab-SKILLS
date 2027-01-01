---
name: leeway-screenplay
description: Feature/short screenplay craft covering visual storytelling, scene headings, action, dialogue, transitions, page-time awareness and production-readable script structure. Use when the user needs a feature/short screenplay craft covering visual storytelling, scene headings, action, dialogue, transitions, page-time awareness and production-readable script structure.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/4citeB4U/LeeWay-Agent-Skills/tree/28d5a68e456123c4d9bca9d8c9eefbc6e3dd4bda/skills/writing/screenplay
  source_license: MIT
  source_author: Leeway Industries
---

# Leeway screenplay

> Storytelling and creative writing skill, imported from [4citeB4U/LeeWay-Agent-Skills](https://github.com/4citeB4U/LeeWay-Agent-Skills/tree/28d5a68e456123c4d9bca9d8c9eefbc6e3dd4bda/skills/writing/screenplay) (MIT, by Leeway Industries) and normalised for SkilLab.

## When to use

- Use when the user needs a feature/short screenplay craft covering visual storytelling, scene headings, action, dialogue, transitions, page-time awareness and production-readable script structure.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### LeeWay Screenplay
Write visually playable action, scene headings, character/dialogue and necessary parentheticals/transitions using the requested professional format. Avoid directing every shot unless the project requires it. Track page/scene economy and production clarity. Structure targets are genre/project profiles, not universal percentages.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from 4citeB4U/LeeWay-Agent-Skills, file skills/writing/screenplay/SKILL.md, at commit 28d5a68e4561. Licence: MIT. Copyright Leeway Industries. See LICENSE.txt or the repo's licenses/ folder.
