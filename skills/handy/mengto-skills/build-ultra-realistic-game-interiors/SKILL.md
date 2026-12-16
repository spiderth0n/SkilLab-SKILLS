---
name: build-ultra-realistic-game-interiors
description: Build or refine photoreal, walkable first-person interiors in Three.js. Use for the worn cyberpunk look of Nocturne Hotel, for rooms that lose realism when the camera moves, or for a reference-matched 9/10 pass on room lighting, materials and in-game interactions.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-ultra-realistic-game-interiors
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Ultra Realistic Game Interiors

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-ultra-realistic-game-interiors) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for the worn cyberpunk look of Nocturne Hotel, for rooms that lose realism when the camera moves, or for a reference-matched 9/10 pass on room lighting, materials and in-game interactions.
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

### Ultra-realistic game interiors

Start at the player's eye. Pick one doorway where you can see a light source, the patch it lights, an object touching the floor and a second room beyond. Take two steps sideways. That small move reveals four common problems at once: a flat backdrop, a floating prop, a reflection sliding along the wall and fog painted onto the camera.

!Four in-engine views from Nocturne Hotel showing the amber service hall, green washroom, red velvet suite and broadcast den

These are captures of a playable Three.js floor. Use them to study how four rooms can belong to one building and still be recognizable through a doorway. The hotel’s original visual brief drew on [Fenyr’s four Cyberpunk 2077 views](https://x.com/Fenyr_0nx/status/2120882976997458335). For a new project, lock its own references.

#### Build the look in this order

1. **Lock a comparison view.** Save eye position, yaw, pitch, vertical FOV, viewport, render scale and HUD state. Match a doorway, horizon and large prop before tuning surfaces. For an existing scene, hold onto the best playable revision and the user's protected views. A request to retract a held object generally needs a local pose edit.
2. **Walk the blockout.** Use metres and a shared floor plan for collision, navigation and the map. Enter and leave each room on foot. Nocturne used a roughly 3.9 × 24 m hall and a 61° vertical FOV. Match your reference proportions before borrowing those numbers.
3. **Give the room a practical light source.** Start with a fixture visible from the saved view. Shape the spill around its housing and add enough reflected light to reveal the unlit side of nearby objects. In the hotel, the amber hall leads to a green sink, a quilt beneath a red ceiling disc and a desk lit by broadcast equipment. That sequence gives the player directions without adding signs.
4. **Work from shape to surface to air.** Bevel the edge that catches light, vary the finish where people touch it, then add deposits where moisture or wear would collect. Check the surface under grazing light. Add depth-tested shafts, sparse drifting dust and localized haze after the room already reads with the air effects off. Rendering and material recipes
5. **Make one event hold up in motion.** Choose an interaction the player will actually see. A glass leaves the hand and rests on a counter. A mirror cracks at the point of contact. A shadow crosses the louvers before something offscreen strikes. Drive the pose, contact, material response and sound from the same event. Add character, equipment or HUD work when the brief calls for it. Characters, interaction, sound and HUD
6. **Review the running build.** Capture the same view, a short strafe and the relevant action. Score composition /3, lighting /3, materials /3 and detail /1 against the fixed target. Name the most visible discrepancy, change one cause and replay. Keep separate scores for the empty room and first-person view. For a 9/10 request, report the actual result and any remaining defect. Keep the best version if a later pass scores lower. Prompt sequence, review sheet and capture workflow

A useful handoff is the playable build, a matched comparison and a short account of what held up while moving. A still can establish composition. A moving camera, a complete gesture or a real retry establishes behavior.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-ultra-realistic-game-interiors/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
