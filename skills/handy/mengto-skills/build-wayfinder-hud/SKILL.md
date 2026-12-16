---
name: build-wayfinder-hud
description: Design and implement a responsive fantasy game HUD with a compass minimap, character portrait and vitals, equipped skill icons and a transparent game logo. Use for Three.js gameplay overlays and their expanded maps.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-wayfinder-hud
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Wayfinder Hud

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-wayfinder-hud) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a design and implement a responsive fantasy game HUD with a compass minimap, character portrait and vitals, equipped skill icons and a transparent game logo.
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

### Build a Wayfinder HUD

Lay out the interface on two real gameplay frames, one with dark trees and one with bright sky. Mark the center aiming area and the area swept by the hands. Measure every cluster from the safe edge of the viewport. A still concept establishes the finishes. Playable state establishes what actually belongs on screen.

#### Build four pieces

| Piece | Default placement | Behavior |
| --- | --- | --- |
| Compass and map | Upper right | Register the illustrated terrain to the level, draw the player's heading and active objective, and open the full map on activation. If time or weather controls are part of the game, put them on the rim or in the expanded map. |
| Portrait and vitals | Lower left | Crop the face to its medallion. Give health, mana and stamina separate tracks or nonoverlapping arcs. Put XP and provisions in their own row. Move secondary stats into the character sheet when space gets tight. |
| Skills | Lower right | Bind selection, key or touch hint, resource cost and cooldown to the equipped actions. Use distinct silhouettes for blade, guard, flame, frost and lightning. Keep one feedback location for an unavailable cast. |
| Game logo | Loading screen and a compact gameplay slot | Export a clean alpha wordmark and a simplified mark for small sizes. Size from the visible artwork bounds. Keep quest text and interactive controls outside its box. |

Use one family of metal edges, a shared highlight direction and restrained ornament. Request separate transparent PNGs for the portrait surround, skill frames, icons and logo when generating art. Inspect alpha on white, black and forest imagery at final size. Trim excess transparent padding consistently across an icon set. Keep labels, values, cooldowns and map markers live so the interface can respond to play.

#### Register the map once

Pick three widely spaced, non-collinear landmarks that appear on both the level and the illustrated map. Save world ground coordinates and their corresponding normalized image positions, with V increasing downward. The map registration example builds the forward and inverse transforms. Use the forward transform for every marker and the inverse for full-map waypoint placement. Verify with a **fourth** landmark away from the other three. A hand-painted map with local distortion may need a separate registration per district.

For a north-up map, transform the player's forward direction through the same basis before rotating the arrow. In heading-up mode rotate the map and markers about the player together, leaving the player arrow upright. Use the same crop, pan and zoom transform when converting pointer coordinates back to map UVs. Clamp visual edge indicators after projection. Preserve the original waypoint.

#### Fit the HUD to play

- Give each cluster a single layout owner. Reserve its full measured rectangle, including level tags, quantity badges and keycaps. On narrow screens collapse secondary text, then move optional controls into the expanded panel. Keep health, current action and objective direction legible.
- Anchor in CSS pixels or an orthographic HUD camera expressed in logical pixels. Size the drawing buffer at the chosen render ratio separately. At 200% Retina scale the HUD should occupy the same screen area with sharper art. Update the viewport, safe-area insets and pointer hit mapping together on resize.
- Render game art straight to the HUD pass after world postprocessing. Keep semantic buttons and keyboard focus for interactive compass, map and skill slots. Opening a fullscreen panel suspends look and combat input. Closing it restores control cleanly. Reflect real remapped inputs and show touch actions on touch devices.
- Drive all values from the same game snapshot. Derive arc fills and displayed numbers from the same current and maximum values. Surface a cooldown's remaining time from the simulation clock so pausing or reopening the map gives the correct value.

#### Review the moving frame

Walk through the village, turn at a mapped landmark, take damage, spend mana and finish a cooldown. Open the map, place a waypoint and return to the compass. Verify heading and marker placement in both views. Repeat with a long objective, full and nearly empty vitals, touch controls, and the smallest supported viewport. Check for intersecting control hitboxes as well as overlapping pixels. Inspect the final gameplay recording against bright sky, fire and dark foliage.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-wayfinder-hud/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
