---
name: render-eyewear-and-lens-distortion
description: Build and animate first-person spectacles, refractive glass and peripheral vision effects. Use when putting on glasses should visibly change the view through the lenses.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/render-eyewear-and-lens-distortion
  source_license: MIT
  source_author: 2026 Meng To
---

# Render Eyewear And Lens Distortion

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/render-eyewear-and-lens-distortion) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when putting on glasses should visibly change the view through the lenses.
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

### Render eyewear and lens distortion

Treat a pair of glasses as a held object with two apertures. Give the frame a bridge, hinges, thin rims, open temples and a lens on each side. Shape the front and back of the lens separately, join them at the edge and keep physical dimensions consistent with the wearer's hand. A reflection along one bevel can communicate more glass than a large global warp.

#### Put the glasses on

1. Compose the starting pose so the right thumb and index already hold the near hinge and the viewer can read the bridge. Move the grip and frame together. For one quick take at 24 fps, hold for roughly two frames, then bring the right lens toward the eye over the next sixteen. Retune this timing to the performance.
2. Keep the lens center close to the eye's eventual optical axis. As the distance closes, the bridge and rims enlarge and leave the image. The hand releases beside the head. To stage removal, reverse the ownership and visibility beats as well as the travel.
3. Restrict refraction and any subtle red/blue separation to rays passing through the glass. Make a clean image and a through-lens image for a plate composite, or sample the lit scene behind the physical lens. In either case, foreground fingers and opaque rims must occlude what lies behind them. Use a small near plane or a dedicated close-up pass if a rim vanishes mid-travel.
4. Tune against a straight mullion in the background. Start with a small bend near the outer rim and a quiet center. Let the bend settle as the lens seats. Keep the image bright enough to see the edge cross the view without creating a white flash. For rendering through two layers of glass, check what the renderer actually includes in its transmission buffer.

#### Review the approach

Inspect one frame with the background line half inside a lens. The line should shift at the crossing and stay registered elsewhere. Then play the first second at normal speed. If the frame appears to fly in by itself, fix the initial grip and the timing of release. If a second right arm still holds the background prop, clear that performance from the underlying plate or re-render the shot.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/render-eyewear-and-lens-distortion/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
