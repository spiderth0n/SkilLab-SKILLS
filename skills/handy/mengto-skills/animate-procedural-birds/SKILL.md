---
name: animate-procedural-birds
description: Build and animate a small bird in Three.js with a recognizable species silhouette, folding wings, independent head and tail motion, grounded toes and a shadow that holds up in close shots. Use for perching, takeoff, flight and landing in wildlife scenes.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-procedural-birds
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate Procedural Birds

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-procedural-birds) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for perching, takeoff, flight and landing in wildlife scenes.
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

### Animate procedural birds

Pick a species and a world scale before you animate it. A Japanese wagtail reads from the length of its tail, the dark bib, the white brow and the pale bars across its folded wings. Test its silhouette against light water and a dark bank. For a different species change the body, bill, feet and timing together.

#### Build the rig

1. Put the bird origin between its feet. Group the breast, neck, head, shoulders and tail. Keep the lower bill on a separate hinge when calls are visible. Put actual eye sockets on the moving head so the camera has a focus target.
2. Form each wing from two overlapping feather tracts. Narrow the outer primaries towards the tips. Lay the broader coverts across their roots. Give a feather a midrib and an asymmetric blade with thickness from a gently curved cross-section. Use the same feather geometry in the folded and open poses. For a full flight rig, add an elbow and wrist to each wing and fan the primaries as the wrist opens.
3. Give the legs a fixed contact point on the perch. Project each toe base onto the rock, orient the toes to its tangent and tuck the claws around it. Let weight shifts move the breast and hips. Keep the planted feet fixed until takeoff. The supplied study assumes a level perch. A curved rock needs a surface hit for each foot.
4. Animate settling, tail flicks and head turns on separate phases. Drive a hop by compressing the legs, launching the root, tucking the feet during flight and extending them just before contact. Ease a short recovery after touchdown. Keep time in seconds so the bird visits the same poses at 30 and 60 fps.
5. For close-ups, fit a small directional shadow camera around the bird, including the perch as a receiver. Match the depth pose to the visible feather pose. Grow the bias from the depth texel size and projection slope. Apply directional occlusion only to the sun contribution. Check for duplicate silhouettes when handing back to the coarse scene shadow.

#### Try the rig

Open the perch study and switch between Perch and Flight. The reusable rig accepts your existing Three.js namespace. Add `makeWagtail(THREE).bird` to the scene, then call the returned `pose(seconds, flightWeight)` each frame. The weight ranges from folded (0) to open (1). The returned `eyes` are child objects in the animated head space.

Pause with the wings half open. Inspect the layering from both sides, then watch where the feet meet the stone during a landing. Back the camera out until the silhouette is small. The long tail and pale wing bars should still identify the wagtail. Compare to the wide and perched shots in [Momiji Creek](https://threeui.com/momiji-creek).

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

Adapted from MengTo/Skills, file agent-skills/3d/animate-procedural-birds/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
