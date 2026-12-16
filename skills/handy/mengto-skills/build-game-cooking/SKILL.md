---
name: build-game-cooking
description: Build a cooking system for a village builder, survival game or RPG. Use for campfires, hanging pots, ovens, recipes, ingredient costs, timed batches, serving food and temporary character bonuses.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-cooking
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Game Cooking

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-cooking) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for campfires, hanging pots, ovens, recipes, ingredient costs, timed batches, serving food and temporary character bonuses.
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

### Cooking

Build one complete meal first. Catch two fish, grill them, feed one villager and show their next fishing job finish sooner. Connect to the existing inventory, job scheduler and save clock before expanding the menu.

#### Give each station a reason to exist

Define recipes as data. Drive the menu, costs, world props, countdown, servings and effects from the same row. These examples use Bellwater’s balance.

| Station and recipe | Ingredients | Time | Servings | Effect for one diner |
| --- | --- | ---: | ---: | --- |
| Campfire · grilled fish | 2 fish | 8 s | 3 | 25% faster fishing |
| Hanging pot · fish stew | 2 fish, 1 cabbage | 14 s | 5 | 25% faster mining |
| Earthen oven · roast cabbage | 2 cabbages | 12 s | 3 | 25% faster harvesting |

Open the station on its available dishes. Show owned and required amounts, cooking time, servings, effect and duration together. When a recipe is blocked, explain the exact gap, such as **Need 1 more cabbage**. Let the player go to the source.

#### Run a single batch

1. Anchor the station, approach point, working side, vessel, heat source and serving point in local space. Reserve a clear route for the cook. Test the rotated model near a wall.
2. Use `cold → heating → available → cooking → ready → empty`. Skip heating if the game has no fuel system. Show remaining burn time and define whether the heat must last through the batch. The example requires enough heat upfront.
3. On Start, validate the station ID, heat, free slot and every ingredient in one transaction. Save the debit alongside a unique batch ID, recipe, start time, ready time and portion count. Never charge when reopening the menu or replaying a stirring animation.
4. Pose the cook at the work point. Solve the spoon from the grip to a target inside the rim. Check the full arc against the tripod, handle and sleeve. Sync flame, steam, browning and the ready cue to batch progress. Restore the correct stage silently after loading.
5. On Serve, recheck the batch and diner. Spend one portion and attach the effect to that diner together. Keep leftovers available. If storing food, transfer the remaining count and clear the station in the same save.

#### Prove the bonus changes play

Use a single active meal per diner. Reject a repeat while active and preview replacement before changing meals. A 25% speed bonus turns 10 seconds of work into 8 seconds. For a tick crossing expiry, multiply only the overlapping seconds. Apply this once in the job scheduler and derive the UI estimate from that same rate.

Kitchen example uses 120-second meals and absolute simulation times. Run `node --test the upstream file cooking.test.mjs` from this folder.

Check a missing ingredient, insufficient fuel, simultaneous Start commands, a save halfway through, the last portion and a stale Serve command. Compare two workers on identical jobs and watch the bonus expire during fast-forward.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-game-cooking/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
