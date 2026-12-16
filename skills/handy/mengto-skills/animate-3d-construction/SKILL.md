---
name: animate-3d-construction
description: Animate the assembly of placeable structures and upgrades in a 3D game. Use for construction sequences, scaffolding, staged mesh reveals and time-lapses that must finish in the exact playable model state.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/animate-3d-construction
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate 3d Construction

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/animate-3d-construction) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for construction sequences, scaffolding, staged mesh reveals and time-lapses that must finish in the exact playable model state.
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

### 3D build animation

Choose the piece that visibly supports the next one. For a timber house, seat the foundation, stand the posts, connect the beams, fill the walls and lay the roof. For a small bridge, seat the abutments and span the gap with beams before laying the deck. Stage the sequence from the actual gameplay camera so the order is readable.

##### Pick the reveal method from the asset

For a model with named parts, group meshes by assembly stage and animate each group in its local frame. A post can settle into a socket, while a roof panel can slide along the rafters. Keep the part’s final authored transform as the source of truth.

For merged, indexed geometry, group complete triangles by construction stage. Within a stage, use a local height or distance along the build to order the reveal. Precompute cumulative index counts once and advance the visible draw range. Preserve material groups and clone shared geometry before changing its index or range. For an instanced row of roof tiles, reveal instances in laying order.

##### Make progress reversible

Drive every stage from one normalized build clock. Seeking directly to a given time should produce the same arrangement as playing to it. Play impact sounds only when time crosses a placement marker in forward playback. Keep scaffolding and dust temporary, and remove them when construction finishes or is canceled. On upgrade, retain the existing structure until the replacement pieces seat.

##### Verify the handoff

Pause at a quarter, halfway and one frame before completion. Look for floating roof sections or beams that pass through a wall. Compare the final frame with a normally loaded completed building, including shadows, picking and its walkable entrance. Repeat at a different frame rate, with reduced motion and after an interrupted build. In a time-lapse, speed up the construction clock while preserving the dependency order.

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

Adapted from MengTo/Skills, file agent-skills/game-development/animate-3d-construction/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
