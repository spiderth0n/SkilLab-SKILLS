---
name: technical-wireframe-info-layout
description: Create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and precise dark diagnostic framing. Use when the user needs a create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and precise dark diagnostic framing.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/technical-wireframe-info-layout
  source_license: MIT
  source_author: 2026 Meng To
---

# Technical Wireframe Info Layout

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/technical-wireframe-info-layout) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and precise dark diagnostic framing.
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

### Technical Wireframe Info Layout Skill

#### Use When
- Create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and precise dark diagnostic framing.

#### Workflow

#### Scope
- Apply this as a full design-system direction across layout, typography, info labels, widgets, background structure, and the central visualization area.
- Use it when the interface should feel like a dark technical diagnostic view, product teardown, systems dashboard, or wireframe specification screen.
- This is not generic sci-fi decoration. The wireframe object, annotations, labels, and supporting UI should all feel like one coherent information layout.

#### Visual target
- Build the page on a near-black monochrome foundation with subtle texture, low-contrast patterning, and very restrained tonal shifts.
- Use an exploded or layered wireframe object as the main visual anchor, positioned like a structural diagram rather than a decorative hero mesh.
- Pair that object with floating information labels, dashed or routed connector lines, and sparse metric callouts so the page reads like an annotated system view.
- Keep the palette almost entirely neutral: black, charcoal, zinc, white, and gray. Emphasis should come from brightness, line weight, and spatial placement instead of strong color.
- Let typography stay compact and technical, with small labels, utility copy, metric text, and only one or two larger heading moments.

#### Implementation guidance
- Prefer a wide sparse layout with lots of open space around the wireframe object so the annotations and structure remain legible.
- Use real WebGL, Three.js, SVG, or canvas linework when possible for the wireframe centerpiece instead of flat screenshots or filled 3D renders.
- Build the object from outlined geometry, edges, torus/cylinder/cap layers, or modular parts that can separate slightly to suggest a system exploded into readable components.
- Add floating info pills or small rounded labels near meaningful object regions, then connect them with thin routed lines or dashed paths.
- Supporting UI should feel diagnostic and minimal: slim metric widgets, neutral progress bars, legend dots, timeline bars, or memory allocation readouts.
- Motion should stay subtle and analytical: slow rotation, slight drift, staged label appearance, and gentle connector updates are appropriate.

#### Recommended patterns
- Large right- or center-weighted wireframe object with heading and explanatory copy offset into a quiet corner.
- Left-side or edge-anchored diagnostic tags with tiny status dots, metadata strings, and smooth connector paths to the main object.
- Monochrome widget card at the bottom or side showing system allocation, legend rows, or timeline slices with low-contrast bars.
- Halftone, dither, or faint technical pattern overlay that enriches the dark surface without overpowering the linework.
- Sparse masked heading reveals and quiet typography that support the analytical mood.

#### Tuning knobs
- Object complexity: add or reduce wireframe layers and exploded parts depending on how technical the model should feel.
- Annotation density: keep enough labels to explain the structure, but avoid cluttering the composition with too many tags.
- Contrast: push labels and key edges bright enough to read while preserving the dark subdued background.
- Motion tempo: keep rotation and reveal timing calm so the interface feels precise rather than flashy.
- Diagram clarity: use connector paths and spatial separation to make the structure intelligible at a glance.

#### Avoid
- Filled glossy 3D renders that replace the wireframe diagnostic look.
- Bright accent colors that break the monochrome engineering aesthetic.
- Dense dashboard cards or marketing sections that compete with the annotated object.
- Overloading the page with too many labels, lines, or widgets until the diagram becomes noisy.
- Treating the wireframe centerpiece as unrelated background art instead of the core information structure.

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

Adapted from MengTo/Skills, file agent-skills/web-design/technical-wireframe-info-layout/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
