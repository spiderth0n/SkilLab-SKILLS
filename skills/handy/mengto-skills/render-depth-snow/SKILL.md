---
name: render-depth-snow
description: Build small, windblown Three.js snow with optical depth, irregular translucent ice, bokeh and shutter trails. Use for snowfall that looks flat, oversized, round or streaky.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/render-depth-snow
  source_license: MIT
  source_author: 2026 Meng To
---

# Render Depth Snow

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/render-depth-snow) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for snowfall that looks flat, oversized, round or streaky.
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

### Render Depth Snow

!Fine ice in focus, translucent flakes near the camera and trails that follow the wind.

Start with the subject in focus. Most flakes should be fine enough that the eye follows their movement before recognizing their shape.

#### Build the field

Use snow.mjs with an orthographic camera whose near and far planes enclose depths 4–13. The module accepts the existing Three.js namespace. For a different world scale, rescale the depth interval and both focus falloffs together.

```js
const storm = addSnow(THREE, scene)
const pixels = new THREE.Vector2()
renderer.getDrawingBufferSize(pixels)
storm.step(dtSeconds, pixels.x, pixels.y, { focus: 6.5, wind: 0.6, amount: 1 })
```

Call step before drawing. Use the dimensions of the actual render target when rendering offscreen. Supply focus as positive view-space distance to the subject. With perspective, multiply clip-space XY by projected.w and retain projected.zw. Use the scene depth buffer so distant crystals disappear behind the subject.

- Seed instanced quads once. Vary radius, spin, depth and opacity independently. Start near 0.06–0.17% of frame height for the ice radius. Skew toward small grains.
- Rotate overlapping faceted plates. Widen the aperture near the camera and lower alpha as blur grows. Keep distant haze narrower. Tune brightness in the target's color space, especially at night.
- Integrate wind in seconds. Differentiate the continuous path before wrapping. Sweep nine weighted samples over 36 ms, cap length near six radii and expand the quad to include blur and travel. Reduce the sample count before increasing flake size on weaker devices.
- Pass zero delta for reduced motion. Set amount to zero when clear and call dispose on teardown.

#### Check

Scrub one flake across the wrap boundary at 30 and 60 fps. It should never draw a line across the screen. Hold a dark subject against a pale sky, shift focus and watch nearby flakes soften and fade. Check for square clipping at the fastest gust.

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

Adapted from MengTo/Skills, file agent-skills/web-design/render-depth-snow/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
