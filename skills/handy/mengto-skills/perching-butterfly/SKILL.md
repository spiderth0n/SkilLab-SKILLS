---
name: perching-butterfly
description: Animate a small 3D butterfly that banks in flight, approaches an actual plant surface, settles with hinged wings and takes off when disturbed. Use when disturbed.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/perching-butterfly
  source_license: MIT
  source_author: 2026 Meng To
---

# Perching Butterfly

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/perching-butterfly) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when disturbed.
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

### Perching Butterfly

Parent the thorax and four wing surfaces to a body group. Place wing pivots at the thorax and mirror their local flapping axes. Shape the leading and trailing edges separately. Bend the hindwings slightly later than the forewings. Keep a leg or underside reference point for contact.

Store the perch in the plant's local coordinates. Calculate it from an upward face or branch sample, offset along the surface normal to clear the moss, and update its world pose after any plant transform. When landed, bring the feet to that anchor and preserve a readable dorsal angle. Blend orientations with quaternions and a time-based damping factor.

Move the butterfly through four states. Cruise between nearby waypoints, approach on a shallow curve, settle with smaller wing beats, then take off on a short upward arc. Derive banking from turn rate. Allow the pointer near the perched insect to trigger one takeoff, with hysteresis or a cooldown. A brief landing timeout should steer the insect home without causing a position jump.

Force a landing during review. Orbit past a side view and check for floating feet, backwards approach, crossed wing hinges, and penetration on takeoff. Under reduced motion present the butterfly perched with open wings.

Open the interactive study to inspect the technique.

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

Adapted from MengTo/Skills, file agent-skills/3d/perching-butterfly/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
