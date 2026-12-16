---
name: light-photorealistic-threejs-sets
description: Bring a Three.js film set toward photographic realism through scale, geometry, material wear, grounding and lighting. Use when props or background surfaces look synthetic in the final camera.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/light-photorealistic-threejs-sets
  source_license: MIT
  source_author: 2026 Meng To
---

# Light Photorealistic Threejs Sets

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/light-photorealistic-threejs-sets) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when props or background surfaces look synthetic in the final camera.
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

### Light and finish photorealistic 3D sets

Pick a representative film frame, then name the first physical detail that breaks the illusion. Keep a locked-camera baseline. Fix silhouette and support first, material response second, and signs of use third. This order matters when a tiny chair leg or a blank wall takes up only a few dozen pixels in the export.

#### Work from construction and use

- **Scale and joints.** Establish one known dimension such as seat height or tube diameter. Trace each leg to its attachment under the seat. Give tubular metal a continuous bend, a weld or fastener where it joins, plausible wall thickness at exposed ends, and a rubber foot where it meets the floor. Check that each visible foot actually bears weight.
- **Material response.** Start with one broad light source that can reflect along the tube. Tune the highlight's width with roughness. Bare metal, chipped paint revealing metal, and a rubber foot require different metalness and roughness. Look at the result from the final camera before increasing texture resolution.
- **Wear.** Put abrasion where objects meet. Hands polish the top of an armrest, feet scuff the outer chair legs, and dust gathers in protected seams. Give those masks separate scales and vary them across adjacent chairs. Inspect the normal and roughness passes individually if grime looks painted on.
- **Walls and light.** Define the plane and paint finish first. Add restrained plaster variation, a reveal at adjoining panels, and localized wear near fixtures. Let real occluders and bounced light explain the darker upper corners. On a neutral wall, large tonal changes should have a cause you can point to.
- **Render and finish.** Assign color textures their authored color space and keep roughness, normal and metalness maps as data. Set exposure using a neutral diffuse surface before grading. If contact shadows look heavy, inspect light size, shadow bias and actual separation at the feet.

For the final check, capture the locked frame plus a short move through the shot. Look for a highlight traveling around the curved leg, contact that stays put through the move, and repeated scratches or crawling wall grain. Judge background wear against the foreground action at delivery size. Keep the variation that survives the encode and supports the scene.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/light-photorealistic-threejs-sets/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
