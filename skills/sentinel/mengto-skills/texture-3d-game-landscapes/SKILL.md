---
name: texture-3d-game-landscapes
description: Texture navigable 3D landscapes with grounded transitions between meadow, gravel, rock, water margins and snow. Use when terrain tiles repeat visibly, biome edges look painted on or shader and gameplay terrain drift apart.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, mengto-skills, mengto-skills
  tier: sentinel
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/texture-3d-game-landscapes
  source_license: MIT
  source_author: 2026 Meng To
---

# Texture 3d Game Landscapes

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/texture-3d-game-landscapes) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when terrain tiles repeat visibly, biome edges look painted on or shader and gameplay terrain drift apart.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **skill_path**: Path to the skill folder under review.
- **results_path**: SkilLab-test result JSON for that skill.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### 3D landscape textures

Define the physical reason for each surface. Use terrain height relative to the waterline for the wet bank, slope for exposed rock, traffic for the path and exposure for snow retention. Sample these from the same terrain coordinates used by movement, water and placement.

##### Separate three scales of detail

- At town scale, lay out large patches of color and material. The riverbank should follow the river when viewed from across the valley.
- At building scale, break up boundaries using low-frequency variation fixed in world space. Keep the core of the path continuous so it still reads from the gameplay camera.
- At foot scale, add grain, small stones and restrained normal or roughness variation. Filter detail that becomes finer than a pixel at the current zoom.

For a shoreline, compute signed vertical distance from the local water surface, or distance to the bank if that is available. Blend from wet silt through exposed gravel to drier grass across overlapping bands. Disturb the edges slightly with spatial noise. Keep the waterline itself tied to the water surface. Use a slope-aware mapping such as triplanar projection on steep banks when a horizontal texture stretches.

##### Let weather change the material

Darken wet earth and adjust its roughness. Accumulate snow on upward-facing, exposed patches, with thinner cover on traveled paths. Use a persistent coverage value so a weather change can stop the falling flakes while snow stays on the ground.

##### Check the terrain at both distances

Orbit a shoreline at low sun, then zoom out until paths are only a few pixels wide. Check for repeated tile outlines, sparkling gravel and grass on steep rock. Reload the site and pan across chunk boundaries. Patch positions and texel scale should stay stable.

## Failure modes this skill guards against

- **auto-applied-patch**: A fix is applied or merged without human review. Only write unified diffs and proposals; never edit the target skill or merge.
- **unsupported-diagnosis**: A failure is blamed on a cause the results and traces do not show. Quote the failing case ids, checks and trace steps behind every diagnosis.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Findings: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/game-development/texture-3d-game-landscapes/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
