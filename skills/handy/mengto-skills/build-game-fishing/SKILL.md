---
name: build-game-fishing
description: Build or improve fishing in a video game. Use for shore casting, believable bites, fish species, rod upgrades, catch journals, keep or release choices, and handing a catch to a cooking system.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-fishing
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Game Fishing

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-fishing) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for shore casting, believable bites, fish species, rod upgrades, catch journals, keep or release choices, and handing a catch to a cooking system.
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

### Fishing

Start with one bank, two fish and one decision worth making. Let the player spot a fish, follow it to the float, land it and understand what they earned.

#### Make the river playable

1. Locate the water surface, navigation, save clock, inventory and input handlers. Trace a cast through them. Give each swimmer a stable ID separate from its render instance.
2. Pick a reachable standing point and a water hit inside casting range. Reject dry ground and blocked banks before moving the character. Recheck the spot on arrival. Allow touch players to cancel a misplaced cast.
3. Give one controller the sequence `idle → approach → cast → wait → bite → land → decide`. Reserve one eligible swimmer. Keep its identity through the reward screen. Clear the lock, line and prompt on a miss or cancellation.
4. Sample wave height at the float. Draw the line from the animated rod tip to the float. Relax it during the wait and pull it taut on the bite. Turn the fish, dip the float once, make a small ring and expose **Reel in** with a sound and a visible cue.
5. Measure the response window in active play seconds. Freeze it during pause and keep it independent of village fast-forward. Offer auto-reel for a relaxed mode.

#### Make gear and species matter

These starting values come from Bellwater. Keep them in data shared by the shop, river and journal.

| Choice | Effect |
| --- | --- |
| Bamboo pole → ash rod → brass reel | 9 → 11 → 13 seconds to reel in |
| River carp | Available year-round, worth 5 food |
| Ayu | Available in summer and fall, worth 3 food and 2 gold |

Show the next upgrade’s actual change beside its cost. Give each rod a different silhouette. Let players recognize a species by its proportions and swimming pattern before reading its name. When a species leaves for the season, suggest an available alternative.

#### Settle a catch once

Record species, length and personal best on landing. Save the pending basket even if the panel closes. Preview **Keep**, **Release** and **Cook**. Keeping pays the listed reward. Releasing lets the fish return after a rest. Cooking transfers it to the kitchen. If the kitchen is full, leave the decision open.

Commit the basket, swimmer cooldown, journal and rewards together. Use a fresh catch ID each time a swimmer returns so a stale button cannot consume the next fish.

Catch example implements the reel deadline and basket transaction. Run `node --test the upstream file fishing.test.mjs` from this folder. The example hands cooking a raw fish in a reserved slot. Adapt that slot to the game's inventory. Call the deadline check on each tick even without input.

#### Check in play

Cast by a bank and under a bridge. Compare the first and final rods with the same fish. Miss a bite, pause during another, reload with a full basket and press Keep twice. Check the visible swimmer, best length, rewards and kitchen against the saved state.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-game-fishing/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
