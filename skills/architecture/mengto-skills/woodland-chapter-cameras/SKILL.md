---
name: woodland-chapter-cameras
description: Stage a live Three.js valley with a creek, instanced trees and layered fog across a hero, story chapter and footer using distinct scroll-driven camera poses. Use when the user needs a stage a live Three.js valley with a creek, instanced trees and layered fog across a hero, story chapter and footer using distinct scroll-driven camera poses.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/woodland-chapter-cameras
  source_license: MIT
  source_author: 2026 Meng To
---

# Woodland Chapter Cameras

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/woodland-chapter-cameras) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a stage a live Three.js valley with a creek, instanced trees and layered fog across a hero, story chapter and footer using distinct scroll-driven camera poses.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Woodland Chapter Cameras

Build the terrain around a winding creek centerline. Sample that same height field when placing tree roots, boulders, grass clumps and camera rails. Give the near banks recognizable branch silhouettes. Use grouped tree instances farther away, varied by crown ratio, lean and spacing. Keep a distant ridge behind an unplanted gap so the fog has an interval to reveal.

Use one seeded world and renderer. Define an eye position, target and lens for each chapter. Look across the water in the opening, across a clearing for the story and above the trees for the closing wordmark. Drive the active pose with section progress. Damp the target in seconds and snap to the intended pose on a deep link. If two views must coexist, use clipped viewports or retain the outgoing frame during the handoff.

Let depth and elevation control the light in the valley. Keep the near branch sharp. Shore contact, a darker creek bed, a changing Fresnel term and a displaced reflection establish water depth. Render reflections at a smaller resolution when GPU time is tight. Where pricing calls for blur, cache just its background.

Measure frame intervals through chapter boundaries, with an entrance directly at the footer as well as from the top. Share geometry and decoded textures. Stop hidden views and support a deliberately composed still pose for reduced motion.

Open the interactive study to inspect the technique.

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

Adapted from MengTo/Skills, file agent-skills/3d/woodland-chapter-cameras/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
