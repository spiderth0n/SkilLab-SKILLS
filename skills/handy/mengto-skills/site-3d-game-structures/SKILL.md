---
name: site-3d-game-structures
description: Build placeable houses, castles, walls and bridges for a 3D game. Use for a modular building kit, terrain fitting, upgrades or a structure whose visual footprint needs to match its walkable space.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/site-3d-game-structures
  source_license: MIT
  source_author: 2026 Meng To
---

# Site 3d Game Structures

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/site-3d-game-structures) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for a modular building kit, terrain fitting, upgrades or a structure whose visual footprint needs to match its walkable space.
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

### 3D game structures

Start with one structure and one action that has to work, such as a villager walking through a gate. Set the game camera, unit scale, character height and doorway clearance before adding surface detail.

##### Fit the structure to the site

- Keep the saved placement in a stable local frame. Express the footprint, entrance, steps and connection points in that frame. Apply translation, yaw and any elevation change to all of them together.
- On a slope, sample several points around the footprint. Keep the floor level and let the plinth meet the ground. Check the threshold and both ends of the steps. A foundation that looks solid can still strand the resident who lives there.
- Give a bridge two surveyed endpoints and a continuous walking surface. Snap a wall to a gate’s jambs so the visible opening stays clear. Use the same opening when cutting the navigation obstacle.

##### Give the kit a silhouette

Block out the plinth, occupied volume and roof at gameplay zoom. A storehouse can have one broad eave, a watchtower an open gallery, and a keep a stepped skyline. Give each upgrade one change a player can recognize from the camera. Keep the door location stable when the design allows it.

When importing a Tripo or artist-made model, inspect its axes, ground pivot and real extent next to a resident. Define simple collision shapes for movement. Reserve the detailed mesh for rendering and selection where appropriate.

##### Prove the placement

Place the same building flat, rotated and on uneven terrain. Walk an actor from the street to the entrance. Upgrade it beside an existing building, reload the save and walk the route again. If an upgrade blocks a doorway, show the conflict during its preview.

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

Adapted from MengTo/Skills, file agent-skills/game-development/site-3d-game-structures/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
