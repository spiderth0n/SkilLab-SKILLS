---
name: number-details
description: Add decorative 01, 02, 03 numeric detail markers. Use when the user needs a add decorative 01, 02, 03 numeric detail markers.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/number-details
  source_license: MIT
  source_author: 2026 Meng To
---

# Number Details

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/number-details) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a add decorative 01, 02, 03 numeric detail markers.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Number Details Skill

#### Use When
- A section needs subtle 01, 02, 03 markers for process steps, feature groups, cards, or editorial rhythm.

#### Workflow
1. Add numeric markers as secondary visual structure, not primary content.
2. Use two-digit numbers such as 01, 02, 03 for consistency.
3. Place markers in predictable positions: card corners, section gutters, timeline rails, or beside headings.
4. Use mono or narrow uppercase typography with low contrast so the detail feels architectural.
5. Keep spacing and alignment consistent across all numbered elements.

#### Guardrails
- Do not let decorative numbers compete with headings or CTAs.
- Do not mix numbering styles in the same section.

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

Adapted from MengTo/Skills, file agent-skills/web-design/number-details/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
