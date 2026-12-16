---
name: design-an-environmental-mystery
description: Design and implement a fair exploration puzzle whose physical clues lead to a deduction, a final input and an optional Easter egg. Use for escape rooms, interactive portfolios and first-person adventure scenes.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/design-an-environmental-mystery
  source_license: MIT
  source_author: 2026 Meng To
---

# Design An Environmental Mystery

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/design-an-environmental-mystery) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for escape rooms, interactive portfolios and first-person adventure scenes.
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

### Design an environmental mystery

Work backward from one deduction the visitor can articulate. Write down what they should infer, which objects support that inference and where they can act on it. Keep the actual solution out of public descriptions and previews.

#### Lay a trail through the room

Give the first clue an ordinary reason to be visible. A repair log can mention a slip jammed in the door. The next object should reward that observation physically. Wedge one paper edge behind the hinge and expose a corner when the door opens. Let the player inspect it from the side where the gap exists. A desk note pointing toward the window can expose a different clue through a different action.

Make a small evidence table while designing. For each clue record its ID, location, prerequisite, observable evidence, interpretation and persistent reward. Trace the prerequisites from a fresh visit. Give each gated clue a reachable hint on the accessible side of its gate. Signal meaningful actions with shape, sound or text as well as colour.

#### Separate discoveries from guesses

Assign IDs to individual collectibles and tokens. Two scraps carrying the same printed letter still need distinct IDs. Collecting a clue adds it once. Inspecting it again opens the same evidence. Store the inventory order independently so rearranging scraps never changes ownership. On restore, discard unknown IDs, remove duplicates and append owned tokens missing from an older save.

A sketch, receipt or repeated phrase can tell players how to combine the evidence. Let them revisit every necessary clue after a wrong attempt. Give useful feedback about what is missing while leaving the inference to the player. Put optional endings or bonus material after the solution and load heavy rewards only when opened.

#### Play both sides of every gate

Start from an empty save. Solve in the intended order, then find independent clues in reverse order. Try duplicate pickups, an incorrect guess, reload after moving an object, and reload halfway through reordering the inventory. Test the action on the visible object and on its accessible control. Finish by reaching the reward on a fresh run using only information a visitor can discover in the room.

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

Adapted from MengTo/Skills, file agent-skills/game-development/design-an-environmental-mystery/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
