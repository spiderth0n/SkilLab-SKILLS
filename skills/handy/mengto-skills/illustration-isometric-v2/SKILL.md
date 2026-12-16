---
name: illustration-isometric-v2
description: Draw original isometric technical cutaways of real mechanisms for articles, documentation and product explainers. Use precise fine lines, opaque shaded parts and a single working control tied to a physical quantity. Use when the user needs a draw original isometric technical cutaways of real mechanisms for articles, documentation and product explainers.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/illustration/illustration-isometric-v2
  source_license: MIT
  source_author: 2026 Meng To
---

# Illustration Isometric V2

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/illustration/illustration-isometric-v2) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a draw original isometric technical cutaways of real mechanisms for articles, documentation and product explainers.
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

### Isometric v2 · Instrument cutaways

Draw a mechanism the reader can operate. In the receiver example, a tuning control moves a ferrite slug through a coil and carries the dial needle along its scale.

#### Construct the figure

1. Pick one physical relationship and sketch its two limits. For a tuning coil, show how far the core can travel and leave enough free shaft for both positions.
2. Project world coordinates through the same axes for every part. In this specimen, screen X is proportional to x minus y and screen Y to half the sum of x and y minus height. Circles on the deck become ellipses under the same projection.
3. Paint feet, rear structure, deck, instruments and front fittings in depth order. Give the top and two visible sides distinct values. Use opaque faces so lines behind the case disappear.
4. Put thin marks where a part earns them. Space the winding turns along the shaft, seat fasteners inside the mounting flange, and give major scale divisions a longer stroke.
5. Drive the control, needle and numeric readout from one normalized value. Keep the moving part visible between its stops. Offer a labeled slider with keyboard input. A static export should show a useful mid-travel position.

#### Worked specimen

Open the tuning bench and move the slider. Check both limits and the midpoint. Trace the mechanical path from the slug to the winding, then compare the needle with the printed scale. The static plate can be used in a book or a reduced-motion layout.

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

Adapted from MengTo/Skills, file agent-skills/illustration/illustration-isometric-v2/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
