---
name: relight-layers-in-blender
description: Light and animate camera-projected scene layers in Blender with a moving raking key, mouse-driven cast shadows, wet reflections and a matching clay or dotted-scan breakdown. Use it after a scene has registered materials and depth geometry.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/relight-layers-in-blender
  source_license: MIT
  source_author: 2026 Meng To
---

# Relight Layers In Blender

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/relight-layers-in-blender) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use it after a scene has registered materials and depth geometry.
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

### Relight layers in Blender

Choose one event the viewer can follow. In Slipstream, the light crosses the mecha's chest plates, picks out a worn edge, then catches the wet road beneath it. Compare two positions of the light. Show that event in the fully textured scene and repeat it in clay from the same camera.

#### Install a working rig

The Blender script adds a warm area key, a broad cool fill, a focus target and an animated orbit across the current timeline. It sizes the rig to the selected subject. Its operators can also steer the same physical light interactively.

```sh
blender shot.blend --background --python-exit-code 1 --python the upstream file lighting.py -- --target Rider --output lit.blend
blender lit.blend --python the upstream file lighting.py
```

In a rendered 3D View, press F3 and choose **Hover Layered Light**. Point at the rider, armor and road, press **S** to compare shadows, then **Esc** to return to the authored orbit. In an existing scene you can run the script in Blender's Text Editor, select a subject mesh, then use **Add Layered Lighting Rig** once. The orbit and lights persist in the saved file. Load the script in each session that needs the interactive operators.

The picker tests actual surface depth and skips transparent texels for grid layers with a grayscale image node labeled `Coverage` using the active UV set. For a cropped atlas, apply the material's UV transform before sampling. For a different transparency network, connect the picker to the actual opacity source.

#### Tune the photographic pass

- Scrub the key over a beveled panel or seam, then across a rough joint. If both light up together, inspect the normal convention and material-specific roughness. Keep painted alloy, bare chips, pressure knit, wet lane markings and asphalt distinct. A moving bright patch without a responding surface reads as a screen overlay.
- Cast the key onto a ground receiver and verify foot contact, railing occlusion and shadow direction. Shape the shadow with light size and distance. A weak photographic emission mix can preserve the source exposure; keep enough Principled response for the light to change the image.
- Put rain in near, middle and distant bands. Catch a few streaks in the beam. Use a bounded low-density volume near a motivated light and keep air clear around the face. Anchor moving traffic lights and rippled reflections to the street.
- Keep the hero's visor steady through the camera arc. Check the scene at both extremes for sliding feet, halos, exposed holes and detached reflections. A wider change of viewpoint can use a separately projected camera angle.

#### Show the construction

Keep geometry, camera, coverage and normals identical across looks. For clay, swap base color to neutral gray, suppress texture emission and preserve the raking key. For a dotted scan, distribute points on visible surfaces in object or UV space, add sparse mesh edges and drive a short emissive band across them. Keep gaps between the rider, bicycle and background open.

A breakdown can open with nine seconds of clean film, then cut to Blender at the same camera angle. Show the moving light, source and distance, normals and object IDs, material roughness, layer assembly, clay, and scan. Play the final export at display size. Toggle shadows to confirm a moving cast shadow, scrub across the cut, and verify that the highlighted edge in clay also catches light in color.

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

Adapted from MengTo/Skills, file agent-skills/3d/relight-layers-in-blender/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
