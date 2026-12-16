---
name: build-retrofuturistic-3d-worlds
description: Build a realistic retrofuturistic Three.js district from code, from reference and road layout to period architecture, wet materials, lighting, cockpit presentation and repeatable gameplay review. Use when the user needs a build a realistic retrofuturistic Three.js district from code, from reference and road layout to period architecture, wet materials, lighting, cockpit presentation and repeatable gameplay review.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-retrofuturistic-3d-worlds
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Retrofuturistic 3d Worlds

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-retrofuturistic-3d-worlds) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a build a realistic retrofuturistic Three.js district from code, from reference and road layout to period architecture, wet materials, lighting, cockpit presentation and repeatable gameplay review.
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

### Retro 3D worlds

Treat retrofuturism as a design brief for a place people use. Tideworks is a working port. Sloped concrete, market awnings, hoist cables, analog instruments and old service vehicles establish its era. New optics, communications gear and the fleet's electric light signatures carry the futuristic part. Set the district's job, construction era and one later retrofit before choosing its colors.

!A wet road in the playable Relay Ward district

#### Match the drive first

Pick a reference view and record where the driver is, what direction they face, lens, camera height, road grade, weather and time of day. Block in the horizon, nearest edge of road, vehicle footprint and the landmark that explains the next turn. Check the road from chase view **and** the cockpit. A gate that reads well from above can hide the exit behind its crosspiece from a driver's seat.

Lay out the route in metres. Give the road surface, colliders, curbs, buildings and landmarks one shared station system. The coastal route module is the game's survey adapted to import Three.js directly. In a project with `three` installed, copy it next to your scene and use:

```js
import { at, carriageway, coastline, nearest } from './coastal-route.mjs';

const gate = at(coastline.marketLock, 12, 0);
const tireContact = carriageway(coastline.marketLock, 0);
const closest = nearest(tireContact.x, tireContact.z);
```

`at` locates a fixture from a survey station and scaled lateral offset. `carriageway` includes the pavement crown. `nearest` projects X/Z onto the centerline. A station runs from 0 to 1 around the loop. At the lock, the center contact is approximately (−11.720, 1.727, 63.930) m, 57 mm above the uncrowned centerline. Add the loaded radius along the local surface normal to get the hub. Within the inner 14 survey units, divide a desired physical lateral distance by `roadScale(u)` before passing it to either placement function. The sample preserves the original survey through a realignment so adjacent buildings keep their addresses. Use your own survey points for another place.

#### Give the environment construction and wear

- **Street and shore.** Give the foreground barrier an actual footprint, interlocking units, top caps, uneven chips and debris at its base. Make repeated castings share tooling and vary their damage. An oversized scratch texture cannot correct a wall that occupies half the intended silhouette.
- **Buildings and interiors.** Model the parapet thickness, window reveals, service access and awning supports that read from a moving car. Put objects just inside visible shop windows. Keep a few large differences between blocks so navigation works in silhouette.
- **Wet materials.** Put aggregate, repairs, drain channels and wheel tracks in surface coordinates. Make the road crown feed water toward gutters and depressions. Wetness changes the width and strength of reflections while raised aggregate still catches grazing light. Match the broad reflection first, then tune the fine normals at driving distance.
- **Light and water.** Put lamps where a fixture can cast the observed light. Use sky and nearby geometry for broad reflections, local probes for the sheltered streets, and reflection updates where motion is visible. A long bright stripe can come from the inspection lamp's beam shape. Isolate the lamp before repainting the pavement. If the far sea breaks into dark flecks, isolate the contact-shadow pass and check the projected water footprint against its sampling radius.
- **Dashboard and sound.** Use an instrument vocabulary that belongs to the vehicle. Let neutral glass panels pick up the world behind them, with one continuous rounded edge and a readable interior over bright sky. Ground the drive in original music, engine load, wet-tire noise and short radio exchanges. Keep source rights with any recordings used.

#### Close the reference loop

Save one fixed route station, camera, watch and simulation time. Capture the playable scene and compare it with the reference at the same crop. Rank the largest visible differences in framing, lighting, materials and detail. Change the cause of the first mismatch, then repeat the fixed view **and** drive past it. Keep a second angle to catch fixes that only work in the target frame.

For Tideworks, the review started on character and vehicle choice, moved into a drive, switched to the dashboard and kept the car moving through the operator call. For a 4K60 delivery, check native drawing-buffer size, the encoded resolution and frame cadence, forward progress and the sound mix. Separately profile interactive frame time on the target device. A fixed-step 60 fps export can look smooth even when a player's device misses frames.

On release, inventory runtime bytes by category. Procedural geometry still uses textures, baked lighting, reflection data, character assets and audio. Measure the packaged artifact and identify any bundled older cast or LODs with no runtime users before removing them.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-retrofuturistic-3d-worlds/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
