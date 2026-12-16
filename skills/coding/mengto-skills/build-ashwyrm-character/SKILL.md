---
name: build-ashwyrm-character
description: Build or repair an Ashwyrm-style modular fantasy character from approved art, separate Tripo meshes and a HumGen or Rigify bind. Use for Ashwyrm, Ivory Knight II, a new cast member sharing the same skeleton and movement library, or a character with broken shoulders, proportions, attachment seams or missing original parts.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/build-ashwyrm-character
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Ashwyrm Character

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/build-ashwyrm-character) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for Ashwyrm, Ivory Knight II, a new cast member sharing the same skeleton and movement library, or a character with broken shoulders, proportions, attachment seams or missing original parts.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Build the Ashwyrm character

Keep the approved portrait, costume and silhouette. The full figure establishes the measurements. Each visible piece must be traceable to its own master. Work in a copy until the assembled model has passed both Blender and export checks.

#### Find the starting point

- For a change to an existing character, inventory the current Blender scenes, GLBs, motion sources, registration figure, part masters, texture hashes and demo. Read the project build notes and movement credits. Start from the most recent accepted version. Keep a path back to that version.
- For a new character, first agree on the design. Show distinct candidates only if a design is still open. Freeze one full-body reference before generating angles. Keep an approved likeness when replacing the costume.
- Reuse existing paid assets and valid cached views. Before new paid jobs, confirm the specified provider, privacy setting, count, quote and authorized spend. Separate per-part generation from the cost of the fitting figure. Record which settings the service actually returned.

#### Make the sheet and the parts

1. Establish height, eye line, neutral palms, shoulder angle, heel position and the character's left and right. Use a relaxed A-pose with gaps at the wrists and thighs. Hold lens, light, expression, stance and scale fixed. Render front, both profiles and back as **individual** images. Add diagonal, top or underside views where the construction is unclear.
2. Derive the head without hair, hair alone and separate pieces in the same orientation. Match overlap boundaries on adjacent cuts. Distinguish each asymmetrical part from one that can safely be mirrored. Keep the unobstructed originals in addition to the assembled reference sheet.
3. Follow the part map and fitting sequence. Ashwyrm used one private H3.5 job per master with a five-million-triangle target and Detailed 4K maps. Inspect actual dimensions, material maps, handedness, reversed faces, duplicate faces on the back of the head, holes and fused areas before accepting each master. A target is not an observed result.
4. Record input hashes, mesh identity, material image hashes and the resulting triangle counts. Save each original unchanged. Make UV-aware working meshes separately. Preserve hard edges and both sides of UV seams. Allocate more triangles to faces, fingertips, thin folds and curved silhouettes. Compare the simplification at the closest intended camera.

#### Fit and bind in Blender

Use the native character bind in metres. Fit the feet, pelvis, rib cage and eyes before the smaller parts. Inspect a transparent overlay at front, side, back and three-quarter views in Blender. Register each part once and apply its transform before binding. Keep the high-resolution portrait separate. Preserve real limb lengths. Reposition the pivot or redistribute weights if a contact misses.

Use one deform skeleton shared by the modules. Preserve the source joint rest axes, parent space and inverse bind matrices. Attach editable Rigify controls separately. Keep the fitted neutral state unchanged with the override off. Check shoulder elevation, arm crossing, deep hip flexion, high knee lift, finger closure and ankle roll before approving the fit.

For animation, follow **animate-ashwyrm-moves**. Use **simulate-character-cloth** for the free scarf and sash. Resolve fit and timing in Blender before making a runtime build.

#### Deliver and verify

- Save the packed action scene and a separate editable posing copy. Open both in a fresh background process. Activate a real control on each side, verify its intended part follows, then check the neutral return. Leave the pose copy in a reproducible neutral state.
- Select only the visible meshes and the deformation rig for the GLB. Exclude the registration model, internal fitting body, diagnostic markers, cameras, lights and control shapes. Review the actual exported action list. Validate with a glTF validator and reimport into an empty Blender scene.
- From this skill directory run `python3 the upstream file audit_parts.py "/path/to/full.glb" --ashwyrm` for the exact Ashwyrm profile. Omit the flag for another single-skin modular character. Use the uncompressed Blender export with embedded PNG or JPEG maps. This checks the active scene, node membership, referenced image headers and reported geometry counts. Verify source hashes separately against the originals. Metadata alone cannot prove a mesh came from a given asset.
- Compare deformed vertices and local frames in the reimport against Blender at neutral, maximum leverage, landing and handoffs. Compare triangle winding, UVs, joint indices, weights, tangents, animation times and morph targets after web compression. Test the actual character picker, action selection, camera, scrub, pause, wind and return to a previous character. Confirm that the intended GLB was served.
- Review matched before and after images with identical pose, lens and lighting. Inspect 480p at 24 fps during iteration. For this workflow, render final review films at native 3840 × 2160, check decoded frames, and give working links with scope and remaining defects. Keep originals and rollback files until cleanup is approved.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/3d/build-ashwyrm-character/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
