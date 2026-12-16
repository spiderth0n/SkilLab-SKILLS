---
name: project-scan-ui
description: Animate a laser-like optical scan from a Three.js subject into a glass UI, with a shared reveal edge, directional motion blur, timed words and rules, and a usable held state. Use when the user needs a animate a laser-like optical scan from a Three.js subject into a glass UI, with a shared reveal edge, directional motion blur, timed words and rules, and a usable held state.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/project-scan-ui
  source_license: MIT
  source_author: 2026 Meng To
---

# Project Scan UI

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/project-scan-ui) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a animate a laser-like optical scan from a Three.js subject into a glass UI, with a shared reveal edge, directional motion blur, timed words and rules, and a usable held state.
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

### Project Scan UI

!A moving light reveals a panel with a measured stop, timed lettering and directional blur.

Use one clock for the subject's gaze, the light, the panel mask and its lettering. A second CSS timer can leave a bright line floating beyond a finished panel.

#### Choreograph the reveal

- Start with scan.mjs. Call scanCycle once and tick with elapsed seconds, blocked, reducedMotion and held. A null pose means hidden. Block during competing interactions. For a menu click use pickerPose with elapsed time from that click. Hold the open state on hover, focus or captured drag. Release on cancel as well as pointerup.
- Project the moving emitter after updating world matrices. Convert NDC to bottom-left CSS pixels. Reject offscreen or behind-camera positions. Measure the real target every time layout changes. scanBounds expects a bottom-left button origin and full size. Its output is panel center and full size.
- Start the glance first. In the longer cycle the light brightens at 0.54 s, width opens around 0.92 s and reveal travels from 1.26 to 2.54 s. Let the light reach zero on the exact frame reveal reaches one. Keep the top edge fixed. For downward growth the beam ends at `top - height * reveal`. Derive the visible rectangle, edge and endpoints from that same scalar.
- Use projection.glsl for the scan pass. Bind scanEyes as two projected XY points, scanShape as beam, width, reveal and alpha, scanBox as center and full size, and scanDetail as the lettering progress. Supply transparent scanInk and scanModel textures for the two layers. Call `projectStudy(pixelXY, rgb)` in CSS pixels. Leave pickerRect zero for the automatic study. For a picker use center and half size, with pickerReveal following pose.reveal. The model texture stores line intensity in red, motion encoded around 128/255 in green and blue, and coverage in alpha. Use transparent black for empty pixels.
- Compute scanExposure from consecutive normalized width and height deltas. Reset it after a cut, pause or hidden frame. Its 38 ms shutter is capped at 9.6% of the span. Sample along the signed travel only. Keep the emitter and settled labels sharp.
- Reveal words at 70–105 ms intervals on measured baselines. Grow a rule beneath the first phrase, then draw tick marks from the middle outward. Keep actual controls accessible. For reduced motion open a settled panel on request without sweeping.

#### Check

Step across the final two frames at 30, 60 and 120 fps. Beam intensity and static blur must both settle at zero. Resize during a sweep, hold the panel during its exit, drag outside and release, then cancel into a menu. Only one panel should own pointer input.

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

Adapted from MengTo/Skills, file agent-skills/web-design/project-scan-ui/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
