---
name: build-custom-car-garages
description: Build an in-game garage with real-time car customization. Use for per-car paint finishes, interchangeable wheels and fitted accessories, a lit vehicle preview, and saving the same build for driving.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-custom-car-garages
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Custom Car Garages

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-custom-car-garages) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for per-car paint finishes, interchangeable wheels and fitted accessories, a lit vehicle preview, and saving the same build for driving.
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

### Build a custom car garage

!A Tideworks car in the paint bay with its customization controls

Start with one car, its factory finish and two visibly different wheel designs. Ship the round trip first. Enter the garage from driving, make a change, apply it, drive out, reload and return to that car.

#### Fit parts once

- Give each car sockets for four wheel centers and any supported roof, rear or bumper accessories. Record axle track, tire radius, rim diameter and available wheel-well depth in model units. Put alternate parts in the same local frame.
- Parent each tire and rim to its spinning hub. A brake caliper follows steering and suspension but stays fixed relative to the axle as the wheel spins. Rotate the left and right assemblies around their actual axle. Test full steering lock on both sides.
- Swapping rim design should preserve ride height. When the diameter changes, adjust tire sidewall height to keep the specified rolling radius, or explicitly update suspension, tire contact and speed calibration together.
- Tag painted panels, glass, rubber, brightwork and lamp lenses separately. Clone a paint material for the active car if it shares the stock material with another car. Reuse the same fitting and material functions in the bay and on the road.

#### Make finishes readable in a still frame

Use a broad overhead strip to describe the roof-to-shoulder curve, a vertical reflection near the fender and a dim neutral fill for dark tires. Position the light shapes where glossy paint can reflect them. Keep exposure fixed while comparing two swatches. Rotate the real car or orbit its camera slowly, and leave a way to stop the turntable.

Give solid paint a colored base and a clearcoat lobe. Add fine filtered metallic flake only where it survives normal viewing distance. Satin broadens the highlight. A pearl finish can shift hue at grazing angles. Check all three in the same view and again under street lighting. Fit the entire vehicle and contact patch in the normal garage frame. Aim the wheel inspector at the selected axle, then restore the prior view when it closes.

#### Connect the menu to the vehicle

Use stable option IDs and a catalogue per model. Show only compatible wheels or accessories. Stage a draft on entry and apply each preview to the visible vehicle. **Cancel** restores the saved loadout. **Apply** validates, persists and applies it to the driving car. **Factory** replaces the draft with the model defaults, so a player can preview the reset before saving it.

garage-loadout.mjs implements those storage semantics with one versioned key per car. Each options array begins with that model's factory choice. Wire the following to the game's existing controls and preview lifecycle.

```js
import { openGarage } from "the upstream file garage-loadout.mjs";

const garage = openGarage(localStorage, "service-coupe", {
  paint: ["factory-blue", "oxide-red", "pearl"],
  wheels: ["pressed-steel", "five-spoke"],
  roof: ["bare", "rack"]
});
preview.apply(garage.value());
preview.apply(garage.select("wheels", "five-spoke"));
drivingCar.apply(garage.save());
```

When a mesh loads asynchronously, attach it only if its car, slot and requested option still match the current draft. A stale completion can otherwise undo a newer choice. If saving fails, keep the working draft visible and let the player retry. If the game sells a handling upgrade, drive the vehicle simulation from the installed part's data and test it on a repeatable stretch of road.

#### Prove the handoff

1. Compare two finishes under the same strip light. Compare two rims while stationary and rolling.
2. Change car A, switch to car B, then return. Confirm that B's factory setup and A's saved choices are distinct.
3. Cancel a preview, apply a second preview, reload, and preview a factory reset. Try an old save containing a retired wheel ID. Only the retired option should fall back.
4. Drive over a crest and steer at full lock. Look for detached tires, rotating calipers, fender clipping and accessories floating above the roof. Compare the garage and street versions of the same car from a similar angle.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-custom-car-garages/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
