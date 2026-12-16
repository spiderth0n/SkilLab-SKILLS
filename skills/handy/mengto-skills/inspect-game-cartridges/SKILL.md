---
name: inspect-game-cartridges
description: Build a collectible game cartridge in Three.js that lifts from a shelf, turns through 360 degrees and returns to its slot. Use for molded cases, gold finishes, printed labels and drag inspection.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/inspect-game-cartridges
  source_license: MIT
  source_author: 2026 Meng To
---

# Inspect Game Cartridges

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/inspect-game-cartridges) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for molded cases, gold finishes, printed labels and drag inspection.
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

### Inspect a game cartridge

!The gold finish under the window light in Room 07

Start with a case you can recognize from its edge. Give the back and connector as much attention as the label. A visitor will turn it over.

#### Mold two halves

1. Draw a stepped outline in local XY. The tall Room 07 case measures 120 × 133 mm. The wide case measures 134 × 86 mm. Center each around its full silhouette, including the bottom connector.
2. Extrude two 6.7 mm shells, bevel the rims by about 0.7 mm and face their backs together. Sink a dark separator between them. Cut the grip into the silhouette and repeat rounded ribs across it.
3. Leave a channel between two lips at the foot. Set a dark board and evenly spaced contact pads inside. Check the underside almost edge-on. The pads should disappear behind the near lip.
4. Fit the front and back prints to separate recessed panels. Leave a hairline gap around the paper, align the artwork with its reading direction and use original or supplied art.

#### Make reflections move

Give the gold coat a broad cool window, a thin amber strip and a dark wall to reflect. Keep these fixed as the case rotates. Start near 0.85 metalness and 0.30 roughness for a plated finish. Add fine roughness variation in physical units. Let worn corners expose duller material. Keep paper dielectric with a softer highlight. Rotate the case 15 degrees and check that the highlight crosses the grip and face while the ink stays put.

#### Pick up and return

Use inspect.mjs with the real case, an inspection group and the viewer element. The helper assumes a centered case and uniformly scaled ancestors. Ease the group into view over about 0.4 seconds, then reverse the move before calling the returned cleanup function. A 31° vertical field of view works well. Fit the bounding sphere to the narrower screen dimension. Keep world-space room lighting out of the inspection pass.

Check a full turn, pointer cancellation, arrow keys, Home, Escape and a second pickup. Compare the parent and local matrix before and after. Leave no copy on the shelf.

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

Adapted from MengTo/Skills, file agent-skills/3d/inspect-game-cartridges/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
