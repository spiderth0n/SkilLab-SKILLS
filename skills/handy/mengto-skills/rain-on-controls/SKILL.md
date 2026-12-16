---
name: rain-on-controls
description: Make rain visibly hit buttons, pills and navigation, gather on curved edges and release as moving drops. Use for contact with UI geometry, including opaque controls.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/rain-on-controls
  source_license: MIT
  source_author: 2026 Meng To
---

# Rain On Controls

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/rain-on-controls) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for contact with UI geometry, including opaque controls.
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

### Rain on Controls

!Streaks meet the curved rim, then collect, run down the face and drop away.

Make each streak supply the water that appears on the control. A separate random splash emitter breaks the illusion when the control moves.

#### Attach the rain

1. Measure visible controls relative to the render surface after layout, font loading and resize. Track transformed bounds during hover or drag. Use CSS pixels throughout. For a bottom-up shader the rectangle is `[rect.left - view.left + rect.width/2, view.bottom - rect.bottom + rect.height/2, rect.width/2, rect.height/2]`.
2. Use impacts.glsl inside a fragment shader. Supply `uniform vec4 glassRects[4], seasonMix;` and `uniform float clock;`. Zero unused rectangles. Call `glassShower(uv * viewportCSS, color)` on display-referred RGB before drawing labels. Rain intensity is seasonMix.x in 0–1. The four slots assume horizontal capsules. For a rounded card add halfHeight minus cornerRadius to rimHeight and use halfWidth minus cornerRadius for the straight run.
3. For each lane pick the next impact position once per cycle. Trace the incoming streak back from that point. Exclude the underside and stop the streak on contact. If the scene already has rain, reserve these last few pixels for the contact pass to avoid double streaks.
4. Let a short pressure wave spread along the rim. Throw a few small beads on ballistic arcs, integrate their velocity over approximately 11 ms, then let the same pool thin as the rivulet forms. Carry its lateral offset to the underside. Pin the top of the hanging drop until its neck thins.
5. Vary cycles between about 1.8 and 2.7 seconds. Keep the resting film under a pixel. Reject distant fragments before looping. Skip the pass when dry and freeze time or show a static film under reduced motion.

#### Check

Slow playback around impact, release and the next cycle. Follow a single bead on a rounded end. Look for an air gap, a second splash before impact, bright water crossing text, or a row of simultaneous drips. Resize while hovering and switch to clear midway through a fall. The UI must remain clickable.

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

Adapted from MengTo/Skills, file agent-skills/web-design/rain-on-controls/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
