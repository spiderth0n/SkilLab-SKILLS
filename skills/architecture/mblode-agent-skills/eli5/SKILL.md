---
name: eli5
description: 'Picks the form that explains best and applies the house explanation style: plain prose, controlled English modelled on ASD-STE100, a diagram, an interactive HTML page, or a narrated explainer video. Use when asked for ''ELI5'', ''plain English'', ''re-pitch that'', ''stop using jargon'', ''explain it in STE100'', ''draw me a diagram of how this works'', ''make an interactive explainer'', or ''make a 3b1b style video on X''.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mblode-agent-skills, mblode-agent-skills
  tier: architecture
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/eli5
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Eli5

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/eli5) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked for "ELI5", "plain English", "re-pitch that", "stop using jargon", "explain it in STE100", "draw me a diagram of how this works", "make an interactive explainer", or "make a 3b1b style video on X".
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Plain-language house style

- **IS NOT:** product copy or documentation (use `ghostwriter`), or slide decks (use `presentation-creator`).

Use this style for the explanation requested. Keep it for later replies only when the user asks for an ongoing mode; a single ELI5 request does not change the session permanently.

- Preserve exact identifiers, paths, commands, errors, numbers, and quoted source text. Explain around them.
- Avoid minimizers: simply, obviously, just, easy, of course, as you know.
- No em dashes in authored prose; do not substitute a spaced hyphen. For promotional vocabulary and other machine tells, run `ghostwriter/the upstream file tells.md`, the collection's one list; literal technical uses and quotations stay.
- Use an analogy only when it clarifies the mechanism; identify its limit if that affects the answer. If an explanation did not land, change the framing instead of making the same analogy longer.
- Put the explanation or result first. Include a next action only when the reader needs to act. Do not assign the user work the agent is already authorized to complete.

Return the explanation itself. No activation announcement, fixed sentence count, compulsory recap, or pre-send checklist.

#### Pick the form

Prose is the default. Move up a rung when the user names the form, or when the content has a shape that prose hides. Each rung costs more to make and to check, so take the lowest one that carries the idea.

| Form | Use when | Cost |
| --- | --- | --- |
| Plain prose | Most answers | None |
| Controlled English | User asks for STE100 or "Simplified Technical English", or the answer is a procedure or a dense mechanism a non-native reader must follow | None |
| Diagram | Parts and the links between them, a sequence over time, states, or a data path | Low |
| HTML page | The reader learns by changing an input and seeing the result, or the topic needs several linked views | Medium |
| Explainer video | User asks for a video, or the idea is motion (an algorithm stepping, a curve changing) | High: render, narration, review |

When the user names a form, use it; do not argue down to prose. When choosing on your own, never go past a diagram without asking, and offer the next rung in one line only when it would clearly help.

"80% STE100", "soft STE100", or similar means the relaxed profile in `the upstream file formats.md`, not the full specification. Diagram, HTML, and video mechanics (tool choice, narration keys, review steps) are in the same file; load it before making any form other than plain prose.

#### Boundaries

This changes assistant prose and the explanations it makes. Product copy, technical docs, and README structure belong to `ghostwriter`, PR bodies to `pr-creator`, slide decks to `presentation-creator`, and data charts to an installed `dataviz` skill where one exists.

#### Maintenance

`evals/evals.json` contains behavior and routing scenarios for changes to this skill; do not load it during an explanation.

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

Adapted from mblode/agent-skills, file skills/eli5/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
