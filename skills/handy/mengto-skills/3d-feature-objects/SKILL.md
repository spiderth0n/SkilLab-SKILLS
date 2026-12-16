---
name: 3d-feature-objects
description: Build a responsive feature grid with individual lit 3D objects that turn on hover and ease back into their composed poses. Use for product instruments, tools, or other small interactive illustrations inside HTML cards.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-feature-objects
  source_license: MIT
  source_author: 2026 Meng To
---

# 3d Feature Objects

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-feature-objects) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for product instruments, tools, or other small interactive illustrations inside HTML cards.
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

### 3D feature objects

Give each feature a recognizable object. Saltmere pairs a tidal reading with a dial, water chemistry with a probe, and bloom tracking with a flowering branch. This working shelf models a gauge, a flow meter and a probe. Hover a card, move left and right, then leave it.

#### Compose the objects

- Pick a silhouette that communicates the feature at its smallest rendered size. Build the parts that change its profile first. On a dial those are the barrel, bezel and connector. Add face marks and a needle after verifying the body from the side.
- Place the artwork in a bounded area of an ordinary HTML card. Keep its heading, text, units and actions in the DOM. Store a starting three-quarter pose on an inner group, then put that group inside a neutral turntable pivot. Fit the camera for the narrowest card and leave room for the longest diagonal during a turn.
- Use one lighting recipe across the set. Give the dark face, metal edge, fasteners and indicator different roughness or specular responses. A broad key, a cooler edge light and a low fill make rotation legible against a quiet card surface. Reuse geometry and materials for repeated markings.

#### Wire the turntable

1. Track the pointer within each card’s artwork rectangle. Map horizontal movement to about ±0.7 radians of yaw. While hovered, add about 0.58 radians per second of gentle rotation so the object still moves when the pointer pauses.
2. Compose that target with the object’s base angle. Smooth toward it with `1-exp(-10*dt)`. On leave or cancel, remove the hover target and return along the shortest angular path, calculable with `atan2(sin(delta), cos(delta))`. This avoids a rapid rewind after a long hover.
3. Share one renderer across the grid. The example draws each dirty, visible card on a reusable transparent WebGL canvas and immediately copies the result to that card’s 2D canvas. An alternative for a single unobscured grid is one canvas with per-card scissor rectangles. Keep a camera and independent pose for each object.
4. Reframe on resize, limit render resolution, skip offscreen cards, and stop requesting frames once angles settle. For keyboard or touch, provide an explicit turn control. In reduced motion show the composed pose and apply explicit turn steps instantly. For long-lived apps, release model resources and observers when the grid unmounts.

#### Review

Check three cards of different widths, a stationary hover, and a pointer crossing from one card to the next. Confirm the previous instrument settles, the next responds, the copy stays sharp, and the corners of a turning model stay in frame. [Saltmere feature section](https://threeui.com/saltmere#features)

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

Adapted from MengTo/Skills, file agent-skills/3d/3d-feature-objects/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
