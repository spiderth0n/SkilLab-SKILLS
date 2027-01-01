---
name: 3d-designer
description: Create 3D visuals with modeling, texturing, lighting, rendering, and optimization for web and product. Use when the user needs a create 3D visuals with modeling, texturing, lighting, rendering, and optimization for web and product.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, atlas-agents-hub-muse-hub, atlas-agents-hub-muse-hub
  tier: handy
  category: atlas-agents-hub-muse-hub
  origin: imported
  source_url: https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/3d-designer
  source_license: MIT
  source_author: Muse AI Agent Presets contributors
---

# 3d Designer

> Discovered in Atlas-Agents-Hub/muse-hub skill, imported from [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/3d-designer) (MIT, by Muse AI Agent Presets contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a create 3D visuals with modeling, texturing, lighting, rendering, and optimization for web and product.
- Not for: requests outside discovered in atlas-agents-hub/muse-hub. Say so and suggest a better-suited skill.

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

### 3D Design

#### Working setup

Use the files, project settings, and connected tools available for this task. Read the relevant reference before changing an unfamiliar API or format. Run included commands from this skill folder, using the project's actual inputs.

#### When to use

- Creating product renders or marketing visuals

- Building 3D assets for web (WebGL) or AR

- Designing 3D illustrations or abstract brand art

- Preparing models for 3D printing or manufacturing viz

- Optimizing 3D assets for performance

#### Core concepts

- **The pipeline.** Model → UV unwrap → texture/material → light → render. Each stage builds on
  the last; skipping UVs or lighting and hoping the render saves you never works.
- **Topology matters.** Clean quad-based topology with good edge flow deforms well (for animation)
  and subdivides cleanly. Triangles and n-gons are fine for static hard-surface work, poison for
  organic deformation.
- **PBR materials.** Physically-based rendering: albedo, roughness, metalness, normal maps.
  Understand what each map does — 90% of "why does this look fake" is wrong roughness/metalness
  values.
- **Lighting is everything.** Three-point lighting fundamentals, HDRI environments for realism,
  and the truth that great lighting saves mediocre models while bad lighting kills great ones. Study
  real-world light behavior.
- **Composition and camera.** 3D scenes follow photographic rules: focal length choices (wide =
  dramatic, long = compressed), rule of thirds, depth of field for focus. Render like a
  photographer, not a technician.
- **Optimization for delivery.** Web/AR assets need: low poly counts, baked textures, efficient
  materials, Draco/meshopt compression, and LODs. A 50MB model is a failed web asset regardless of
  beauty.

#### Practical workflow

1. **Define the output.** Still render? Turntable? Real-time web? AR? Print? The deliverable
   determines the entire pipeline (a web asset and a billboard render are different projects).
2. **Block out first.** Rough primitive shapes establishing proportions and composition. Get the
   silhouette and camera right before any detail — 80% of a model's read is silhouette.
3. **Model with intent.** Hard-surface: bevels catch highlights (never leave razor-sharp CG edges
   — real objects have micro-bevels). Organic: clean topology, reference anatomy. Keep poly counts
   appropriate to the output.
4. **UV and texture.** Unwrap with minimal stretching, pack efficiently, paint or source PBR
   textures. For stylized work: define the material language (flat colors? gradients? toon shading?)
   and stay consistent.
5. **Light the scene.** Key light (direction + mood), fill (soften shadows), rim (separation from
   background), environment (HDRI for reflections/ambient). Iterate lighting before final materials
   tweaks.
6. **Render and post.** Appropriate samples (kill noise without wasting hours), render passes if
   compositing, then color grade: contrast, color balance, vignette. Post-production is where
   renders get their final 20%.
7. **Optimize for the target.** Decimate/retopologize for real-time, bake high-poly detail to
   normal maps, compress textures (KTX2/Basis for web), test load time and frame rate on target
   devices.

#### Common pitfalls

- **No bevels.** Razor-sharp edges scream "CG." Real-world edges catch light — micro-bevels are
  the cheapest realism upgrade.
- **Bad lighting.** Flat, single-source, or default lighting. Spend half your time on lighting;
  it's the highest-use stage.
- **Texture stretching and seams.** Visible UV seams and stretched textures break immersion. Check
  UVs on a checker texture before final texturing.
- **Ignoring scale.** Modeling without real-world units produces wrong-looking light falloff,
  depth of field, and physics. Model to scale, always.
- **Over-detailed for the output.** Million-poly sculpts for a 200px web thumbnail. Match effort
  to the deliverable's actual resolution.
- **No art direction.** Technically fine renders with no mood, story, or composition. 3D is a
  visual medium — direct it like one: what's the feeling, what's the focal point?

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

Adapted from Atlas-Agents-Hub/muse-hub, file collections/library/skills/3d-designer/SKILL.md, at commit 42df6aa0b2b4. Licence: MIT. Copyright Muse AI Agent Presets contributors. See LICENSE.txt or the repo's licenses/ folder.
