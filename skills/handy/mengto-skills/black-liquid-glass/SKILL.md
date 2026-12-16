---
name: black-liquid-glass
description: Build near-black, scene-refracting buttons and popovers over a live WebGL hero. Use for white-label glass controls with locally lit borders and viscous ink that collects, merges and drips from their rims.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/black-liquid-glass
  source_license: MIT
  source_author: 2026 Meng To
---

# Black Liquid Glass

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/black-liquid-glass) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for white-label glass controls with locally lit borders and viscous ink that collects, merges and drips from their rims.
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

### Black Liquid Glass

!The time-of-day popover and segmented control over the Cinder Flight scene

Look at the selected row and the lower-left curve. The label holds steady while leaves bend at the glass edge. Moving from the canopy to the dark hood changes the rim color. A small black bead needs only a reflected highlight to read against the black control.

#### Build the glass and the control together

1. Use real HTML buttons and menu items for labels, focus rings and hit testing. Anchor the popover to its trigger. Measure bounding rectangles and corner radii in CSS pixels relative to the scene canvas. Update after resize and while the panel opens. Use equal insets on all four sides of a selected segment.
2. Render the scene into a texture before drawing the glass. For each control, derive its bevel normal from the signed distance to a rounded rectangle. The included control lens shader takes the control center, half extents and corner radius. Supply the CSS viewport, a bottom-left pixel coordinate and a display-encoded, clamp-to-edge scene texture. Compose to a different target and apply the display transfer once. In GLSL 3 replace `texture2D` with `texture`.
3. Start near 70% black in the flat center. Bend the sharp background through the bevel and split the red and blue samples by a few CSS pixels only at grazing angles. Sample beyond each edge along its normal and tangent to tint the one-pixel rim. A brightness floor keeps it visible at night, and a rolloff tames the white sunrise. For deeper frost, sample a softly filtered scene in the center and retain the sharp scene for refraction.
4. Animate the panel from the trigger-side corner. Drive the shader rectangle, its opacity and the HTML content from the same progress value. Keep the closing panel alive until the final frame. Support arrow keys, Escape, return focus and reduced motion. Use the same near-black fill, white labels and a fine border as the CSS fallback.

#### Let ink collect on the top lip

Use the rim simulation for each independently shaped control. It uses CSS pixels, a centered origin, positive Y downward and a fixed 90 Hz step. Give it half extents and clamp the corner radius to the smaller half extent. Resize the collider when layout changes. Use the visual scale during a popover transition to project the liquid with its panel.

```js
import { rimPhysics } from 'the upstream file rim-physics.mjs';
const rain = rimPhysics(0);
rain.fit(rect.width / 2, rect.height / 2, Math.min(radius, rect.width / 2, rect.height / 2));
rain.advance(deltaSeconds, null); // Or { x, y, vx, vy, down } in local coordinates.
// On a press, rain.press(localX, localY).
```

Draw active `rain.drops` and positive-radius `rain.splashes` above the lens and below the text. Blend neighboring bead silhouettes with a smooth minimum. Draw a narrow neck from the rim anchor `ax, ay` as a hanging drop stretches. The simulation merges by volume, pulls along the corner tangent, then releases the drop under gravity. Keep a small margin around each control for free-falling drops. Carry the same wet highlight across the join so a bridge is visible before two beads become one.

**Check in motion.** Move bright foliage behind a stationary pill, press near each rounded corner and open the menu with the keyboard. The branches should bend, the label should stay crisp, and detached ink should fall past the boundary. Watch the panel over both white sky and a dark coat.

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

Adapted from MengTo/Skills, file agent-skills/ui/black-liquid-glass/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
