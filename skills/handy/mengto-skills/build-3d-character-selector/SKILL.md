---
name: build-3d-character-selector
description: Make an original 3D cast from identity and full-body references, prepare textured GLBs for the browser, and build a full-body character selection screen with rotation, material lighting and animated swaps. Use for character generation, a casting room, a wardrobe or a playable roster.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-3d-character-selector
  source_license: MIT
  source_author: 2026 Meng To
---

# Build 3d Character Selector

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-3d-character-selector) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for character generation, a casting room, a wardrobe or a playable roster.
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

### Build a 3D character selector

Use the generation recipe when creating new people or explaining how the driving game's four characters were made. If the project already has approved models, start with their own assets. The full-body stage reference shows the balance between the controls, floor and figure.

Watch the four-character demo or compare a reference with its model. The left panel holds the approved full-body generation input while the right panel shows the textured mesh in the game selector.

#### Prepare each runtime character

- Keep a high-detail master. Make a browser copy with a measured triangle and texture budget. Inspect the face, hands, ears, boots and garment silhouettes before and after decimation. Keep UVs and normals intact, and verify the mapping of materials on every visible primitive.
- Establish one canonical rest transform per model. Correct facing direction using a rendered front and profile, compute bounds after transforming all body parts, center horizontally and place the soles on one floor. Keep meaningful height differences if characters share an in-world scale.
- Import the base color as sRGB. Sample normals, roughness, metallic and occlusion as linear data. In glTF's metallic-roughness texture, green is roughness and blue is metalness. Preserve alpha mode and double-sided flags for hair and sheer clothing. Compare fabric and metal under a moving light before tuning exposure.
- Give each entry a stable ID, name, role, portrait, preview fallback, asset reference and optional facing correction. Keep the selected ID separate from the last confirmed player ID. Reuse the project's existing asset loader and save format. Supply a valid default for old or unknown IDs.

#### Compose the stage

Fit the full body into the free portion of the viewport after measuring the controls. In a side-by-side layout, aim the camera at the figure's center and use an off-axis projection or a separate stage viewport to keep it in the free area. Check both the figure's height and the width of its turning silhouette. On short and narrow screens, reflow the controls into a compact panel and refit the camera. Retain headroom and visible soles.

Use one broad warm key to reveal the face, a soft cool fill for the shadow cheek, and a narrow grazing light for hair, seams and implants. Give the feet a contact shadow. Place smoke and shafts behind the character. Keep their brightest values away from the eyes. When requested, let the floor dots move in shallow waves and keep their motion slow enough for fabric detail to read.

Keep the roster, rotate controls and one confirm action visible. Use the host UI's type system. The driving game used JetBrains Mono at 11 CSS pixels or larger. For a Retina request, scale the drawing buffer independently of the CSS layout and camera framing. Test the actual maximum drawing-buffer size on the target device.

#### Make selection reliable

1. Open on the confirmed character in full-body view. Start a gentle idle turn, with direct drag, touch and keyboard rotation. Yield to input from the current displayed angle so grabbing the model never snaps it back.
2. On a roster change, increment a request token. Keep the current character drawn while the selected asset decodes. On success, check the token and that the selector is open before committing. Release obsolete loads through the asset cache. On failure, keep a usable preview and let the user retry or choose someone else.
3. Once both bodies are ready, sweep dots and wireframe across their real topology. The companion skill `build-point-cloud-scan` gives the mask, cage builder and draw order. Use a direct replacement under reduced motion. Keep the selected row, announced name and preview consistent. Allow focus, arrow selection and confirmation by keyboard.
4. At confirm time, commit exactly the selected, available character ID through the same path the game uses on load. Prevent double entry while launching. On exit, cancel stage updates and release temporary render targets, geometry and textures according to who owns them.

#### Verify the roster

Inspect front, quarter-turn, profile and rear for each character. Cycle A → B → C quickly while B is still loading, then leave and reopen the selector. Test a failed asset load, reload after confirmation, and verify the chosen ID at gameplay entry. Check portrait phone, short landscape and desktop at 1× and 2× pixel density. Capture the same character at rest and midway through a swap so lighting, silhouette and texture detail can be compared.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-3d-character-selector/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
