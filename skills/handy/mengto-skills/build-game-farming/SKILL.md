---
name: build-game-farming
description: Build or improve farming in a village builder or life simulation game. Use for crop selection, vegetable plots, rice paddies, orchards, watering, seasonal growth, worker assignments, partial harvests and pantry yields.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-farming
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Game Farming

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-game-farming) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for crop selection, vegetable plots, rice paddies, orchards, watering, seasonal growth, worker assignments, partial harvests and pantry yields.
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

### Farming

Give the player a reason to choose what to grow. Build a short route from seed selection to a visible harvest and then to a meal. Find the existing placement grid, game clock, worker jobs, inventory and save format first.

#### Make the choice visible

Offer a fast crop, a high-yield crop and a recurring fruit tree. Preview the first harvest, yield, water needs and a recipe at planting time. Adapt these Bellwater examples to the game's day length.

| Crop | Base cycle | Yield | Read it from gameplay distance |
| --- | ---: | ---: | --- |
| Daikon | 42 s | 7 food | White shoulders emerge above broad leaves |
| Cabbage | 55 s | 10 food | Outer leaves cup around a dense heart |
| Strawberries | 38 s | 6 food | Pale blossoms give way to low red fruit |
| Pear tree | 84 s after establishment | 8 food | Branches persist after the pears are picked |

Arrange several beds with a walkable lane between them. Put fruit trees at the back of the default view. Seed rotation, spacing and leaf tint by plot and cell so plants stay put after reload. Instance repeated growth stages. Update only the cells that changed.

#### Use one growth clock

- Persist a plot ID, sowing revision, crop key, planted time, base duration, watering time and harvested cells. Read the same progress for the mesh, countdown, harvest button and worker scheduler.
- For ordinary beds, let one watering speed up the remaining work by 25%. A 55-second cabbage watered at second 15 takes another 32 seconds and ripens at 47. Its visible size stays continuous at watering.
- Treat a rice paddy separately. Level the water within its berm and show transplanted shoots, grain heads and cut stubble. Exclude it from the dry-bed watering action.
- Give orchards a permanent trunk, an establishment date and a repeatable fruit cycle. Use a half-open picking window. In a 16-day year starting at day zero, pears can ripen from day 7 up to day 10. If growth ends at day 10, show day 7 of the next year. Keep the tree after harvest.

#### Make each pick count

Reserve an accessible cell before a worker walks over. At hand contact, recheck the plot, revision, cell, ripeness and inventory capacity. In one change, mark the cell, credit its ingredient and clear its visible produce. Let a manual pick use that same command. A late worker should find another cell.

Keep the ripe state through partial harvest. Load the picked cells before drawing the bed. On replant, issue a new revision and clear watering and picks. When the last pear is picked, start the next fruit cycle without resetting tree age. Show the pantry change and surface a recipe that just became available.

Plot example uses one yield unit per cell and a separate orchard calendar helper. Run `node --test the upstream file farming.test.mjs` from this folder.

Check watering halfway, pausing, skipping a season, picking two cells, saving and loading, then racing a worker for the final cell. Watch the hand, plant and pantry on the same frame. Verify the next sowing starts dry.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-game-farming/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
