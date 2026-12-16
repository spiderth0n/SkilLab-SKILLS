---
name: character-turnaround-sheet
description: Design an original game or web character and make the pictures a 3D model is built from - a written brief, a mood board made from words, a few concepts, a clean turnaround sheet (front, three-quarter, side, back in one A-pose) and the single front and back views that image-to-3D tools such as Tripo, Meshy or Hi3D need. Covers where to find references without copying anyone, the exact prompt shape that gives consistent angles, which image models hold a pose and a face across views, the checks before any 3D spend, and pricing every run first. Use whenever someone wants a character sheet, a turnaround, model sheet, 'front side back views', 'different angles of my character', a reference for Tripo or Meshy, a character concept for a three.js game or landing page, or says 'design a character', even if they never say 'turnaround'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/character-turnaround-sheet
  source_license: MIT
  source_author: 2026 Meng To
---

# Character Turnaround Sheet

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/character-turnaround-sheet) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when someone wants a character sheet, a turnaround, model sheet, "front side back views", "different angles of my character", a reference for Tripo or Meshy, a character concept for a three.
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

### Character turnaround sheet

!Wren: a mood board made from words, the picked concept, the front and back views for Tripo, and the same sheet prompt on three models

Image-to-3D copies the picture it gets: its light, its pose, its mistakes. A good sheet is the cheapest place to fix a character. A 3D run costs several times a picture, so every problem caught here saves money later.

The path: **brief → mood board → concepts → turnaround sheet → front and back views → check**. Each step feeds the next as a reference image, so the face and outfit stay the same.

Scale the path to the ask. If the person already has a design (a concept, a drawing, a clear description) and only wants the sheet and the views for 3D, skip the mood board and concepts: write the brief, then go straight to the sheet. Say what you skipped and what it would cost to add.

#### 1. References and the brief

Look widely, then write down what you like **in words**. Never feed someone else's art into a model, and never ask for an existing character, studio look or brand by name. Words keep you inspired, not copying.

Where to look (for your own eyes only): photos of real clothes, gear and materials; your own phone photos (fabric, boots, tools); museums and old catalogues; boards on Pinterest or ArtStation for mood. A board app such as PureRef keeps them in one place.

Write a brief with these headings (template in `the upstream file brief-template.md`):

- **Who**: name, age, job, two or three personality words. One line of story.
- **Shape and proportions**: the main silhouette (a bell coat, a wide helmet), round or sharp shapes, head-to-height ratio (stylized ≈ 1:5, realistic ≈ 1:7.5).
- **Face and hair**: short hair or hair tied back rigs better; nothing crossing the face.
- **Outfit**: each piece with its colour and material.
- **Palette**: 3 to 5 colours. **Materials**: 3 to 5.
- **For 3D**: A-pose, empty hands, nothing floating free of the body (loose straps, flying scarf ends, capes off the shoulders, held props are trouble for the mesh and the rig).

#### 2. Mood board from words (one picture)

Ask the image model for a 3×3 grid of tiles from the brief: material close-ups, a prop, the place they live, colour squares, silhouette sketches, a face sketch. No text. It costs one picture and gives you your own reference, made from your own words. Template: `the upstream file prompts.md` › Mood board.

#### 3. Concepts (four at once)

Ask for 4 full-body concepts from the brief in one run (2:3, plain light grey background, soft even light). Pick one and say why in a line. Small changes (a satchel on the wrong hip) are fine if you like the result: update the brief so later views agree with the pick, not with the old words.

#### 4. The turnaround sheet

Wire the picked concept in as the reference. Use `the upstream file prompts.md` › Turnaround. What makes it work:

- **Name every view and its direction**, left to right: front; three-quarter turned to her left; side profile facing right; back. Models often draw both profiles facing the same way unless told.
- **Same scale, same pose, one shared baseline, clear space between views.**
- **A-pose spelled out**: arms about 30° from the body, a clear gap between arms and torso, empty hands with fingers apart, feet a little apart. Arms that touch the body fuse into it and can't be rigged.
- **Keep the design exactly**, listing face, hair, each garment with colour and material, and where each item sits (which hip, which shoulder).
- **Flat, even, diffuse front light, plain light grey ground, no cast shadows, matte materials, no rim light.** Light in the picture gets painted onto the model.
- **No text, labels, colour swatches, close-ups or extra figures.** They end up fused into the model or confuse the views.

16:9. 2K is enough for the sheet (its job is to agree with itself; the single views carry the detail); 4K roughly doubles the price on some models (GPT Image 2.6 at 4K high was quoted 41 Fil credits against 23 at 2K).

##### Which model (tested 29 Nov 2026 on one stylized character, same prompt and reference)

See `the upstream file model-notes.md` for the scores and faults. In short: try two models on the same prompt and keep the better sheet; the cost is small next to a 3D run.

#### 5. Front and back views for 3D

A sheet's views are small (a 16:9 sheet gives each view about a quarter of the width). Make each view on its own at 2:3, wired from the sheet and the concept:

- **Front**: one full-body figure filling the frame top to bottom, centred, A-pose, face clear and in sharp focus, eyes to the viewer, calm expression, hair away from the face. Template: `the upstream file prompts.md` › Front view.
- **Back**: same pose and proportions from directly behind, naming what the back shows (hair, straps, hood). Image-to-3D with a back view follows the design on the back instead of guessing.

#### 6. Check before any 3D spend

Look at the front view at full size and go through `the upstream file checklist.md`. Better: have a second model (a fresh subagent that didn't write the prompts) check it against the checklist and say READY or NOT READY with a fix prompt. Ask it to keep detail: don't simplify the design unless a part would break the mesh or the rig. Remake until READY.

Common faults and fixes:

| Fault | Fix in the prompt |
|---|---|
| Arms hang against the body | "arms about 30 degrees away from the body with a clear gap between the arms and the jacket" |
| Both profiles face the same way | name each view's facing: "side profile facing right" |
| Shadow on the ground or under the arms | "flat even diffuse light from the front, no cast shadows" |
| Shiny skin or hair, rim light | "matte skin, hair and fabric, no glossy highlights, no rim light" |
| Hair over the face | "hair tucked behind the ears so no hair crosses the face" |
| Item on the wrong side between views | name the side in every prompt ("satchel at her left hip") |
| Text or swatches on the sheet | "No text, labels, colour swatches, close-ups or extra figures" |

#### Running it

Any image model that takes reference images works. Price every run before it runs and say the price; wait for a yes when the user's own rule asks for one.

- **Fil (MCP)**: `generate` with `kind: image`, `model`, `aspect_ratio`, `resolution`, `inputs` (the concept or sheet node), `max_credits: 0` first for the price, then again with the price. `check_node` with `wait` for the result; download outputs at once (links last an hour). To feed one of several outputs forward, `add_file` with its `asset_id`.
- **Higgsfield (MCP)**: `generate_image` with reference media; it has its own character-sheet preset.

Save every prompt word for word next to its result, and the price each run really cost. That is what makes the work teachable and repeatable.

#### Hand-off

The front view (and back view) go to image-to-3D. The `image-to-rigged-character` skill takes them from there; for a game runtime copy with a grounded idle, see `image-to-3d-character`.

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

Adapted from MengTo/Skills, file agent-skills/game-development/character-turnaround-sheet/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
