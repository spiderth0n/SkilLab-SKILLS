---
name: scroll-mesh-survey
description: Scrub a narrow topology scan across a visible 3D object and its companion editorial figures. Use when a scroll gesture should disclose surface structure in both directions.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/scroll-mesh-survey
  source_license: MIT
  source_author: 2026 Meng To
---

# Scroll Mesh Survey

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/scroll-mesh-survey) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a scroll gesture should disclose surface structure in both directions.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Scroll Mesh Survey

Keep a legible solid silhouette at rest. Put a line mesh made from the same geometry under the same transformed parent as the shaded surface. For an already-visible object, alpha-blend just the lines at the wavefront. Reuse the geometry across passes and share any deformation uniforms so swaying tips stay registered.

Drive the front with section position. A practical progress value is `clamp((viewportHeight - sectionTop) / (viewportHeight + sectionHeight), 0, 1)`. Work in one coordinate system for both meshes. Project the vertex onto a normalized scan axis, then compare its coordinate with a front interpolated between the measured extremes. A radial version compares distance to an off-center origin. Use a soft band around that distance and let the line intensity settle after scrolling stops.

For an image-only companion figure, reveal the registered contour drawing through the same moving band. For editable prices and text, keep the original text node accessible and place any outline copy in an aria-hidden overlay. Reserve the bright response for the edges of the object.

Test by scrolling halfway, reversing, dwelling, and resizing. The outline should retrace the same surface without a flash, an opaque wipe, or rays crossing empty space. Reduced motion leaves the complete solid visible.

Open the interactive study to inspect the technique.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/web-design/scroll-mesh-survey/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
