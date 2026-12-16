---
name: build-first-person-spellblade
description: Build or repair first-person sword and spell controls in a Three.js game. Use for mouse look, camera-relative arms, a stable weapon grip, an off-hand cast, or a parry that connects on the visible frame.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-first-person-spellblade
  source_license: MIT
  source_author: 2026 Meng To
---

# Build First Person Spellblade

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-first-person-spellblade) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for mouse look, camera-relative arms, a stable weapon grip, an off-hand cast, or a parry that connects on the visible frame.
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

### Build a first-person spellblade

Start with one playable encounter. Walk from open ground to a doorway, raise the blade, parry a moving opponent, then cast past the doorframe. This short route exposes most camera, wrist and aiming errors before a whole move set exists.

#### Set up the camera and hands

- Give the player a grounded movement root, yaw, and clamped pitch. Move along the ground-plane projection of the view direction. Consume mouse movement without holding a button. Suspend look input when the map opens, release held actions on blur, and discard the first pointer delta on return.
- Keep a world-space pose for gameplay. A separate hand camera is useful for composition. Render the world first, clear depth before the hands pass, and preserve the color buffer. Match light direction, exposure and fog color at the player. Retract the weapon near solid surfaces so the presentation pass respects walls.
- Calibrate the hand on the actual model. Mark the heel of the palm, index knuckle, little-finger knuckle and thumb web. Place a grip socket between the palm pads. Seat the hilt, curl the fingers around its radius, and oppose the thumb. Save the hand-to-hilt transform once. Rotate the assembled grip through a slash so the handle stays seated during recoil.
- Measure shoulder-to-elbow and elbow-to-wrist lengths in the bind pose. Solve in the same coordinate space at runtime. The two-bone reach example returns reachable elbow and wrist positions for Three.js vectors. Use a separate solver per arm and a pole point on the natural elbow side. Aim each bone using its measured local rest axis, distribute twist through the forearm, and retain the rig's authored scales. Check skinning at the cuff if the bones stay in place but the silhouette stretches.

#### Give each hand an action

| Action | Weapon hand | Support hand | Gameplay event |
| --- | --- | --- | --- |
| Walk or sprint | Carry the hilt with small stride-driven motion | Counter-swing low in frame | Footfall from ground contact |
| Slash | Chamber, cross the aim line, finish past it, recover | Counterbalance or briefly brace the pommel | Sweep the blade from its previous pose through the active interval |
| Guard or parry | Present the edge, then recoil on contact | Brace against the force | Compare incoming contact time with the guard window |
| Cast | Keep the sword clear of the target | Gather, extend, release, relax | Emit one release from the updated palm socket |

Give each hand one pose owner per action. A two-handed cut reserves both hands until its release marker. Consume an animation marker when simulation time crosses it, including when a frame spans the entire marker. A cancelled wind-up produces no projectile. Tie sparks, sound and recoil to the confirmed contact point.

#### Aim from the palm

Raycast from the gameplay camera through the reticle to find the intended point, using a finite range on a miss. After updating animation and world matrices, sweep from the physical hand socket toward that point. Resolve a nearby wall first. If the viewmodel uses a different field of view, align the first visual samples with the rendered palm and converge onto the world trajectory over the first short stretch. Use the world trajectory for collision throughout.

#### Check it in play

Record the same route at the narrowest and widest supported aspect ratios. Step through the grip at full extension, the parry contact frame and the first frame of the cast. Use a temporary side view to catch a hand that only appears to touch the hilt from the player camera. Check bone lengths, thumb contact, wall clearance, a single hit per swing per target and a single release per cast. Repeat a turn while sprinting and an interrupted cast at a low frame rate.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-first-person-spellblade/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
