---
name: leeway-worldbuilding
description: Worldbuilding capability for setting, geography, institutions, cultures, economics, technology/magic rules, history, language/terminology and consistency. Use when the user needs a worldbuilding capability for setting, geography, institutions, cultures, economics, technology/magic rules, history, language/terminology and consistency.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/4citeB4U/LeeWay-Agent-Skills/tree/28d5a68e456123c4d9bca9d8c9eefbc6e3dd4bda/skills/writing/worldbuilding
  source_license: MIT
  source_author: Leeway Industries
---

# Leeway worldbuilding

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**DO THE TASK:** write the actual world sheet for the setting, not advice about worldbuilding.
**REPLY TEMPLATE (copy this shape exactly, changing only the content):** write exactly these parts, in this order, and nothing else:

Summary: <one sentence>
Draft:
Setting: <one line>
Geography: <one line>
Institutions: <one line>
Cultures: <one line>
Economy: <one line>
Technology or magic rules: <one line>
History: <one line>
Language and terms: <one line>
Consistency notes: <one line>
Assumptions: <one sentence>
Next options:
1. <option>
2. <option>
3. <option>

Write exactly these 9 labelled lines, one line each. Keep each line short. Plain text only: no code fences, no headings, no bold.

Example Draft:
Setting: A desert kingdom built around seven oasis cities.
Geography: Endless dunes, salt flats and one great river in the north.
Institutions: A council of water-keepers governs each city.
Cultures: Nomad clans trade songs and water rights at yearly gatherings.
Economy: Water, dates and dyed cloth are the main goods.
Technology or magic rules: Magic works only where water flows.
History: The river changed course a century ago and three cities fell.
Language and terms: "Sefa" means a shared well; "dunir" means a water debt.
Consistency notes: Cities far from water cannot use magic, which shapes their politics.


> Storytelling and creative writing skill, imported from [4citeB4U/LeeWay-Agent-Skills](https://github.com/4citeB4U/LeeWay-Agent-Skills/tree/28d5a68e456123c4d9bca9d8c9eefbc6e3dd4bda/skills/writing/worldbuilding) (MIT, by Leeway Industries) and normalised for SkilLab.

## When to use

- Use when the user needs a worldbuilding capability for setting, geography, institutions, cultures, economics, technology/magic rules, history, language/terminology and consistency.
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

### LeeWay Worldbuilding
Build only what serves the work while maintaining deeper causal coherence. Track physical/social rules, geography, institutions, the upstream file economics, technology/magic constraints, history, culture and terminology. Feed canon/continuity; avoid exposition dumps merely because world detail exists.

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

Adapted from 4citeB4U/LeeWay-Agent-Skills, file skills/writing/worldbuilding/SKILL.md, at commit 28d5a68e4561. Licence: MIT. Copyright Leeway Industries. See LICENSE.txt or the repo's licenses/ folder.
