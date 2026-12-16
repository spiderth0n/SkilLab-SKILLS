---
name: forest-floor-specimen
description: Model an animated 3D botanical study with fern fronds, folded pinnae, a moss cushion and grounded stones for a light editorial Journey section. Use when the user needs a model an animated 3D botanical study with fern fronds, folded pinnae, a moss cushion and grounded stones for a light editorial Journey section.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/forest-floor-specimen
  source_license: MIT
  source_author: 2026 Meng To
---

# Forest Floor Specimen

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/forest-floor-specimen) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a model an animated 3D botanical study with fern fronds, folded pinnae, a moss cushion and grounded stones for a light editorial Journey section.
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

### Forest Floor Specimen

Give the specimen a closed, irregular soil core. Sink stones partially into the surface and leave exposed soil between moss cushions. Place every stem from sampled terrain height. Model a rising rachis, grow paired pinnae along its length, then add tapered leaflets. Reduce the spread toward the tip and vary the heights and rotations of neighboring fronds.

For a pinna, triangulate a narrow folded ribbon with a raised midrib. Give the upper and lower sides a slight color difference. Duplicate repeated leaflets using instancing or merge them by material. Drive wind with local stem height or a base-to-tip weight so the base remains pinned while the tip moves. Share a coherent gust per plant and add a smaller phase difference between fronds.

Use an orthographic camera for the editorial plate. Fit both width and height including the bend at maximum wind. Leave room for registration marks and a caption. Let scroll turn the group gently so thickness and overlap are visible. If an accordion switches studies, couple the mesh change, name and accessible expanded state.

Inspect from the side and below. Check the fern silhouette at phone scale, restore a still pose under reduced motion, and wake the renderer only while the specimen is visible or its selected stage has changed.

Open the interactive study to inspect the technique.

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

Adapted from MengTo/Skills, file agent-skills/3d/forest-floor-specimen/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
