---
name: scroll-3d-scene-tour
description: Turn any Three.js 3D scene into an editorial scroll-driven multi-chapter tour where scrolling smoothly glides the camera through distinct parts of the scene with per-chapter focal lengths, shallow-focus depth-of-field, continuous time-of-day mood morphing, alternating frosted glass cards, vertical chapter rail, and instant Free Orbit handoff. Use when the user asks to scroll through different parts of a 3D site, add scrollytelling camera chapters to a 3D scene, or shift lighting/time-of-day as you scroll.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/scroll-3d-scene-tour
  source_license: MIT
  source_author: 2026 Meng To
---

# Scroll 3d Scene Tour

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/scroll-3d-scene-tour) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user asks to scroll through different parts of a 3D site, add scrollytelling camera chapters to a 3D scene, or shift lighting/time-of-day as you scroll.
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

### Scroll 3D Scene Tour

Transform a 3D Three.js canvas into a guided, cinema-paced scroll tour where every section highlights a different spatial focal point, focal length, and atmosphere while allowing seamless switching to interactive Free Orbit.

#### Reference Modules

Read only the reference files needed for your task:

| Area | Reference |
| :--- | :--- |
| `SCROLL_KEYFRAMES` schema, Catmull-Rom + hermite blended camera path, interior wall clamping, hover micro-orbit & Free Orbit toggle | camera-choreography.md |
| Continuous scroll-linked Time-of-Day mood blending (`applyMoodBlend`), pre-warmed PMREM cache, half-res DoF depth cache & 60 fps scroll rules | mood-and-dof-transitions.md |
| Sticky canvas + full-viewport chapter DOM, alternating glass cards (`backdrop-filter` safe animation), vertical chapter rail & keyboard UX | chapters-and-ui.md |

#### Architecture Overview

1. **Fixed WebGL Canvas + Native Document Scroll**
   - Keep the Three.js `<canvas>` locked at `position: fixed; inset: 0;`.
   - Stack `N` full-viewport `<section class="sw-chapter">` elements (`min-height: 100vh–120vh`) in normal document flow on top (`pointer-events: none` on wrappers, `pointer-events: auto` only on interactive cards/buttons).
   - Map `window.scrollY` across exact chapter DOM centers (`getChapterScrollCenter(i)`) into normalized `scrollProgress ∈ [0, 1]`. Native scrolling gives real macOS momentum, trackpad inertia, scrollbar/anchor navigation, and accessibility for free.
2. **Authored Waypoints + Organic Curved Transitions (`SCROLL_KEYFRAMES`)**
   - Define `5–7` authored camera compositions (`pos`, `target`, `fov`, `aperture`, `focusOffset`) framing distinct highlights of the 3D scene (e.g., wide establishing hero → tight `55mm` tabletop hero detail → wall artwork/window → focal alcove → botanical/material detail → elevated `35mm` panorama).
   - Blend a centripetal `THREE.CatmullRomCurve3` with hermite-eased segment interpolation (`arcWeight = Math.sin(lt * Math.PI) * 0.65`) so transitions arc cinematically through the room while landing **exact** on every authored chapter shot.
   - Smoothly damp (`1 - Math.exp(-dt * 6.8)`) with an instant `snap = true` option for programmatic jumps and deterministic video capture.
3. **Continuous Time-of-Day / Atmosphere Morphing on Scroll**
   - Map chapter intervals along `scrollProgress` to smoothly interpolate lighting, sun vector, sky/fog, window translucency, lantern glow, rain/weather, and post-processing color grade via `applyMoodBlend(moodA, moodB, u)` (e.g., Afternoon → Golden Hour → Sunset → Moonlit Night → Rainstorm → Sunrise).
   - If the user manually picks a mood in the Atmosphere control, set `userLockedMood = true` so their choice sticks until reset.
4. **Shallow-Focus Camera Lens & Seamless Free Orbit**
   - Interpolate `fov`, `aperture`, and `focusOffset` between chapters so close-up chapters naturally gain soft circular foreground/background bokeh while wide panoramas stay deep and expansive.
   - Offer an instant **Free Orbit** toggle (`OrbitControls` enabled, chapters hidden, interior bounding box clamped so the user never clips outside walls) and a **Return to Scroll Tour** toggle.

#### Workflow

1. **Map scene focal points**
   - Pick 5–6 distinct zones inside the 3D scene, verify sightlines from every `pos → target` so foreground lamps, columns, or walls never obstruct the subject, and author `SCROLL_KEYFRAMES` following camera-choreography.md.
2. **Build chapter DOM, rail & glass cards**
   - Follow chapters-and-ui.md to alternate card alignment (`align-tl`, `align-br`, `align-bl`, `align-tl`, finale) opposite each chapter's 3D subject, wire `#sw-rail` jump buttons, and keep top-left cards padded clear of the fixed top navbar.
3. **Wire smooth time-of-day blending & DoF**
   - Follow mood-and-dof-transitions.md: pre-warm all mood PMREM envMaps off the critical load path, avoid per-frame `scene.traverse()` and per-frame shadow-map rebakes on scroll, and guard `renderer.shadowMap.enabled = false` during the DoF depth prepass.
4. **Visual & 60 fps audit**
   - Scroll to every chapter center (`01` through `06`) and visually inspect screenshots for:
     - Zero navbar/card collisions (especially `align-tl` cards).
     - Zero dangling foreground objects cropping across camera lenses.
     - Crisp legibility of glass cards across both bright daylight and dark night moods.
     - Smooth 60 fps scroll with zero PMREM/shadow-map stalls and zero console errors.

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

Adapted from MengTo/Skills, file agent-skills/3d/scroll-3d-scene-tour/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
