---
name: build-elemental-spells
description: Implement fireballs, chain lightning and frost bolts that hit enemies and react to the world. Use when a playable spell needs targeting, travel, contact, elemental effects and synchronized damage in a real-time 3D game.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-combat/build-elemental-spells
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Elemental Spells

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-combat/build-elemental-spells) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a playable spell needs targeting, travel, contact, elemental effects and synchronized damage in a real-time 3D game.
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

### Build elemental spells

Start with a moving enemy, a second enemy behind a column, and a patch of ground. Cast from both sides of the column. The impact, damage, sound and visible obstacle should agree on what the spell hit.

#### Resolve one cast

1. Give the cast an ID, element, release marker, reach and effect lifetime. Commit cost and cooldown at the game's chosen action point. Consume release once. Clear pending markers on cancellation, death and scene change.
2. Resolve aim from the player's sight line, then test the path from the physical casting origin. For a moving projectile, sweep its radius from its previous to next simulation position and take the earliest solid hit. Include moving hurt volumes where targets can cross its path between ticks. An impact on a wall ends the projectile there.
3. Publish a contact event carrying the cast ID, target or surface, position, normal and simulation time. Damage, surface reaction, hit sound and VFX consume that event. Track direct hits per target per cast. Give ongoing burns their own bounded tick schedule.
4. Drive the visuals through charge, release, travel, contact and decay. Orient the impact to the surface normal. Keep the release anchored to the palm until it leaves, then let it travel in world space as the camera turns.

#### Give each element a different silhouette

| Element | What travels | What the hit leaves |
| --- | --- | --- |
| Fire | A compact hot core with a torn orange shell. Shed slower embers behind it and let the tail lag through changes of direction. A short-range light catches the hand on release. | Flatten the first flame against the struck surface. Let smoke and flame rise against gravity. Ignite materials tagged as fuel and taper the local light as the flame dies. |
| Lightning | Join actual contact anchors with a thin white filament and a softer blue corona. Seed the bends once per discharge. Use short, tapered side forks and a delayed restrike along the same main path. | Flare at each reached anchor in hop order. Briefly light nearby bark or armor. End the arc at the last valid target and let the eye recover between discharges. |
| Frost | A narrow, faceted shard with a bright leading edge, a darker blue core and a short wake of cold air. Align the long axis to velocity. | Split into outward splinters and let frost spread across the struck surface. Keep the strongest contrast at the origin. Drive slow or freeze duration from the gameplay effect. |

For chain lightning, select the first contact along the cast. Search for each following target from the **previous hit**, allow a bounded jump radius, test line of sight and record visited IDs. Decorative branches deal no damage. The chain planner takes a first target, candidates, and a visibility callback. Feed its ordered targets to both the damage scheduler and the renderer. For delayed hops, recheck life, range and obstruction at discharge time if the game allows a target to escape.

#### Keep the fight readable

Check sunrise and night with the same seed and enemy spacing. Preserve a distinct core through bloom and smoke. Depth-test the bolt and its opaque contacts against the scene. Cap active local lights and pooled particles. Reduced-effects mode can drop forks, embers, shake and pulse intensity while retaining the main trajectory and contact cue. Return lights, decals and pooled effects when their lifetime ends or the encounter restarts.

Check a long shot at a moving target, a close wall, a miss, and two enemies on opposite sides of cover. With three visible enemies, inspect the ordered target IDs and count the damage events. Repeat with overlapping targets, an interrupted wind-up and a frame hitch. Watch the same moments at normal speed with audio to judge whether each element reads before its HUD label appears.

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

Adapted from MengTo/Skills, file agent-skills/game-combat/build-elemental-spells/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
