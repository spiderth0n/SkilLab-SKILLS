---
name: shade-glass-button-press
description: Add fingertip-local press deformation and a refractive release wave to a glass button. Use for taps, held presses, rim shimmer, and synchronized icon or text response.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/shade-glass-button-press
  source_license: MIT
  source_author: 2026 Meng To
---

# Shade Glass Button Press

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/shade-glass-button-press) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for taps, held presses, rim shimmer, and synchronized icon or text response.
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

### Shade a glass button press

Treat contact, activation and release as separate events. The native button owns activation and keyboard semantics. The shader receives a contact position and a clock for each control.

#### Hold

- On pointer down, store the contact in local coordinates relative to the undeformed button. Capture the pointer. Start a quick spring toward the held pose. Indent the face near the contact with a Gaussian falloff and reduce the optical thickness there.
- Keep the contact fixed for the release wave. A draggable slider inside a tile may update its own value while held. Resolve the drag threshold before interpreting the gesture as a tap.
- Preserve a visible keyboard focus ring. For Space and Enter, use the button center as the contact and rely on one activation path. On cancel, blur or lost capture, release the visual state and discard the pending activation.

#### Release

Compute all distances in one physical space. Multiplying normalized UVs by button dimensions before measuring a radius gives a consistent wave on wide and square controls.

```glsl
vec2 delta = (uv - contactUV) * buttonSize;
float reach = length(max(contactUV, 1. - contactUV) * buttonSize);
float travel = (1. - pow(1. - t, 1.7)) * (reach + bandWidth);
float d = (length(delta) - travel) / bandWidth;
float crest = exp(-d*d);
float wake = exp(-pow((d + 1.1) / 1.6, 2.));
```

Here `t` runs from zero to one on release. Displace the backdrop along the outward direction using the difference between the crest and wake. At the crest, sample adjacent RGB positions for a brief spectral split. Gate the highlight by edge distance so the rim catches light when the wave arrives. Fade the entire response before deactivating the pass. Start with a roughly 700–1000 ms release and tune at actual button size.

Use the same clock for the glass, icon, and lettering. A short displacement or split confined to the passing crest keeps the label readable. A fresh tap replaces that button’s previous wave. Under reduced motion, use a static held highlight and immediate state change.

Try an off-center press in the wave demo. Test a long hold, a quick double-tap, keyboard activation and pointer cancellation. A release at the left edge should reach the right rim last.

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

Adapted from MengTo/Skills, file agent-skills/ui/shade-glass-button-press/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
