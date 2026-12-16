---
name: refract-rain-glass
description: Build liquid glass buttons and panels over a moving scene with wet edges, chromatic refraction, press response and legible HTML labels. Use when the glass must distort real background detail.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/refract-rain-glass
  source_license: MIT
  source_author: 2026 Meng To
---

# Refract Rain Glass

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/refract-rain-glass) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the glass must distort real background detail.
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

### Refract Rain Glass

!A live scene bends through a beveled edge under a moving film of water.

Use a clean copy of the live scene as the optical source. Keep labels, keyboard focus and hit areas in the DOM above the optical pass.

#### Assemble the material

- Render the scene to a texture. Read it from a separate full-screen pass. Never sample a framebuffer while writing to it. Include any atmospheric streaks that should bend behind the lens.
- Include lens.glsl. Its uniforms use CSS pixels, bottom-left origin, center XY and half-size ZW. Set glassViewport to the CSS surface size. Fill glassRects with the four capsules. Zero unused slots. A positive pickerRect width enables the optional eight-tile panel. Use pickerReveal = 1 for a settled panel.
- Update glassContact with local 0–1 UV, one-based control index and press weight. Invert pointer Y. Reset on leave, cancel or lost capture. Re-measure on font load, resize and during transforms. Have the lens respond to a press while the label stays sharp.
- Sample the returned UV for the green channel. Offset red and blue slightly in opposite directions along the distortion. Suppress separation on the flat face. The helper bends a virtual lip with IOR 1.46 and computes an opposed pair of narrow highlight strips. Avoid adding a heavy continuous CSS border.

```glsl
float face, rim;
vec2 reflection, light;
vec2 q = glassRay(uv, vec4(0.), 0., face, rim, reflection, light);
vec2 d = (q - uv) * .045;
vec3 rgb = vec3(texture2D(sceneTex, clamp(q+d,0.,1.)).r,
                texture2D(sceneTex,q).g, texture2D(sceneTex,clamp(q-d,0.,1.)).b);
rgb = mix(rgb, texture2D(sceneTex,reflection).rgb, rim);
```

Apply scene tone mapping once. Darken the return band with light.y and lift the key with light.x. Add water.glsl with `uniform float clock;` and `uniform vec4 seasonMix;`. Call `glassShower(uv * glassViewport, rgb)` in display space. Use original screen coordinates here so a moving highlight cannot pull a drop off the rim. Ease seasonMix.x from zero to one for rain.

#### Check

Move a striped image behind the control. The stripe should bend near the lip, stay recognizable through the center and leave the label sharp. Compare dry and wet frames at 1× and 2×. Tab through controls, then disable WebGL and retain keyboard access with a translucent CSS fill.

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

Adapted from MengTo/Skills, file agent-skills/web-design/refract-rain-glass/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
