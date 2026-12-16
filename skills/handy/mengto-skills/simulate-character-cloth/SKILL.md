---
name: simulate-character-cloth
description: Make a character's sash, scarf, cape or layered clothing feel like fabric in Blender and in a GLB viewer. Use for Ashwyrm cloth, plastic folds, stiff collars, moving clips, grounded drapes, wind controls, animated shape keys, garment collision or a wind gust that works while playback is paused.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/simulate-character-cloth
  source_license: MIT
  source_author: 2026 Meng To
---

# Simulate Character Cloth

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/simulate-character-cloth) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for Ashwyrm cloth, plastic folds, stiff collars, moving clips, grounded drapes, wind controls, animated shape keys, garment collision or a wind gust that works while playback is paused.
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

### Simulate character cloth

Preserve the visible garment, UVs and approved silhouette. Match three independent readings of real fabric. It hangs under its own weight, settles after the body stops and shows soft directional highlights at the folds.

#### Diagnose first

Compare the same frame with the cloth isolated, the actor fully dressed and the original master. Inspect front, side, rear, underside and a close-up of the fastening. Separate a material issue from rigid skinning, missing action channels, an unbaked solve or a player that overwrites an animated property. Check animation with the wind off first.

#### Fit the simulation

1. **Mark the zones.** Keep the waistband and chest brooch fixed in their local frames. Allow a short transition below them. Give the front pleats, rear panel, split tails, rolled collar, two lapels and nape different freedoms. Connect vertices across UV splits by physical identity. Exclude disconnected accessories and avoid welding coincident layers of folded fabric together.
2. **Set the anchors.** The moving body provides a guide. Anchor the belt to the pelvis. Recover one rigid transform for the clasp from a stable patch of its fabric. Blend the scarf between upper spine and neck. Attach the brooch separately. Keep the face and hair on their own rig.
3. **Solve the large motion.** Use native Blender cloth on a well-conditioned proxy or a constrained garment graph evaluated during the Blender build. Ashwyrm used a 114-node XPBD graph with four 192 Hz substeps per 48 Hz sample and nine constraint iterations per substep. Drive from real body transforms and recovered travel. Include gravity, airflow, stretch, bending, moving limb contact and the floor. Recover local rotations as well as translations. Use the simulation recipe.
4. **Settle the cuts.** Warm a repeating cycle before sampling. Bake a seated and a reclining hold. Join the nearby actions to the correct end of those holds, including shape keys. Check motion between frames. When the character is lying on the cloth, suppress wind in the supported areas. Let the scarf keep responding when only the sash is pinned.
5. **Dress the surface.** Use nonmetallic response on cloth. Keep the broad colour variation and the original normal folds. Add a fine directional weave, small roughness variation and restrained grazing sheen. Derive the thread direction from the UV chart. Put rigid fittings on their own material. Compare the material at grazing incidence, full-body scale and the closest camera. Look for aliasing in motion.
6. **Bake and expose controls.** Store body-driven secondary motion in the ordinary actions. Author the free-edge shapes in Blender. Store separate pressure curves for Breeze, Crosswind, Gale and an impulse. Provide Still air to isolate the original body motion. Keep the pose clock and the air clock independent. A viewer can read those controls without changing the skeleton.

#### Verify on the delivered file

- Compare the exact same paused pose in still air, sustained wind and a short gust. Check the fixed fastener, the two free rims and the far tip. Look for a delay between folds, a change in curvature and a return to rest. A large tip displacement alone is not a quality criterion.
- Use `python3 the upstream file check_wind.py "/path/to/actor.glb"` with NumPy on an uncompressed Ashwyrm v2 wind export. The script reads the embedded curves and dense or sparse target vectors. It checks the 25 exposure timelines, loop boundaries, pins and actual peak displacements in **bind space**. The anchor coordinates are specific to Ashwyrm's glTF frame. Adapt them and the object names to another costume. It does not simulate or test collisions.
- In the posed replay check the hem against both greaves, boots, gauntlets, bracers and any visible shield. Check hair and head against the scarf and both shoulder plates. Sample still air, intermediate loads and the simultaneous pressure limit. Evaluate individual presets and the combined gust at intervals where hands pass close. Retest the first and last frames, landing, turn, roll, seated loop and the whole rise. Inspect the floor using the actual posed and morphed vertices.
- Verify pause, scrub, speed change, repeated gust, return to Still air and a character switch. Compare the loaded model hash and action names. Show the user the working scarf and sash views. Explain which response is baked, which control is live, and which collision cases have actually been tested.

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

Adapted from MengTo/Skills, file agent-skills/3d/simulate-character-cloth/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
