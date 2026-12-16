---
name: animate-ashwyrm-moves
description: Retarget, bake and audit the 25-action Ashwyrm or Ivory Knight motion library on another HumGen character in Blender. Use for reversed knees, sliding feet, stiff gait, drifting hand contacts, broken seated hips, sleep transitions, root motion, gesture timing and animation errors in a GLB or Three.js character switcher.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-ashwyrm-moves
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate Ashwyrm Moves

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-ashwyrm-moves) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for reversed knees, sliding feet, stiff gait, drifting hand contacts, broken seated hips, sleep transitions, root motion, gesture timing and animation errors in a GLB or Three.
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

### Animate Ashwyrm

Preserve the character's identity, approved skeleton, motion sources and names. Fix contacts, weighting and motion in Blender. Let a player load the resulting skeleton, curves, morphs and visibility records.

#### Establish the contract

1. Read the accepted donor GLB and each motion's source and credit record. Preserve the exact file, revision, licence notes, duration, root displacement and loop policy for each action. Ashwyrm inherits **the adapted Ivory Knight performances**. The original project's motion credits identify Quaternius, Flare, 0 A.D. and CMU motion data, with the Blender Rokoko retargeter in the earlier pipeline. Recover those records before substituting or sharing a take. A retargeter does not supply a performance.
2. Inspect the target HumGen bind and editable Rigify scene. Compare the neutral pose, arms, knee planes, heels and shoulder landmarks against the approved model. For an unassembled actor, first follow **build-ashwyrm-character**. Use the target's bone lengths, offsets and rest axes. Do not switch the visible model to a convenient reference body.
3. Create an isolated candidate. Record hashes before edits and save reproducible matched poses. Check the 25-take ledger and failure tests before making changes. Preserve unaffected clips.

#### Build an action

- Sample the donor on a common clock. In Ashwyrm the source frame is 1 + 24t, keys are at 48 Hz and comparison samples are at 144 Hz. Preserve the loop seam when resampling. Keep subframe timing on short motion accents.
- In one orthonormal coordinate system, compute the source joint's world rotation relative to its rest frame, then apply that change to the aligned target rest frame. For column vectors and a source-to-target basis C, use `D = C Rpose Rrestᵀ Cᵀ`. Convert the resulting target rotations to parent space. Reconstruct joint centres from target rest offsets. Flip antipodal quaternions for continuous interpolation. Transfer travel separately.
- Recover a leg bending plane from each captured side and keep it consistent through straight poses. For a planted interval use the moving sole to set the ankle target. Adjust the pelvis and both legs together. Preserve actual takeoff, contact exchange and toe roll. Don't pin an entire foot to a static ankle when its heel is rolling.
- Review the clavicle, shoulder, elbow, wrist and hand as a chain. Preserve the approved hand poses. Use a common animated attachment frame and mesh-specific corrective shapes for props. Test both hands independently against that same frame in the decoded file. Verify the open shape returns on other takes.
- Make deep hip and shoulder changes across a representative set of poses. For the seat and rise use the original pelvis, two hip helpers and a continuous trouser panel. Check the unoccluded surface as well as the dressed character. Bake secondary movement only after body timing is stable. Use **simulate-character-cloth** for wind and draping.
- Verify each action in Blender. Export the selected actor with force-sampled deformation, morph names and per-action metadata. If a dense track needs subframe detail, preserve those channels in the export and confirm the actual decoded sample count.

#### Prove the result

Run `python3 the upstream file check_moves.py "/path/to/actor.glb" --cloth` with NumPy installed. The input is a full, uncompressed GLB using the exact 25 names and a single skinned character. Omit `--cloth` only for the older library without animated scarf weights. The report checks channels, finite values, key order, unit rotations and six **local** rest boundaries. Translation errors are in millimetres, angles in degrees, and scale and weight errors are dimensionless. A very large rotation step is a review flag. This does not measure skinned foot slide or prove world-space contact.

Perform independent checks on the **dressed surfaces**. Reimport to Blender. Replay a second time in the actual web loader, including the motion between keys. Use the tests in MOVES.md. Compare before and after with identical frames, camera and light. Never describe passing sampled contacts as proof that every frame or every pair is perfect.

In the demo, switch to another character and back. Test normal speed, half speed, pause, scrubbing, a rest entry and both exits. Confirm the export really changed by digest. Deliver the Blender scene, GLB, playable local link, review media and a report of tests and unresolved artifacts.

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

Adapted from MengTo/Skills, file agent-skills/3d/animate-ashwyrm-moves/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
