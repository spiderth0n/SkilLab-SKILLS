---
name: author-game-foley
description: Design and integrate short, synchronized gameplay sound effects for actions such as building, harvesting and mining. Use for cue briefs, recorded or synthesized variations, and in-engine playback and mixing.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/author-game-foley
  source_license: MIT
  source_author: 2026 Meng To
---

# Author Game Foley

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/author-game-foley) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for cue briefs, recorded or synthesized variations, and in-engine playback and mixing.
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

### Game sound effects

Choose one action and find the frame when the world changes. For a pick swing, the useful cues are the head striking rock and a chip breaking loose. The button press can precede both. Write the event name, emitting object, material and intended perspective before sourcing the sound.

##### Make a small cue family

For an Earshot workflow, give the installed skill a concrete brief such as “one wooden peg tapped into cedar, heard from a few steps away, dry attack, short tail, several separate takes.” Use its actual interface to render or select takes. Trim leading silence against the transient and audition the tail against the next action. Store a stable cue ID with the variants or clip ranges so game code can refer to the event by name.

##### Schedule what the player sees

Emit an event when the animation or simulation crosses the contact marker. Detect a crossing over the previous and current simulation times so a dropped frame still plays the hit. Track the action instance and marker to prevent the same impact playing twice. When work is interrupted before contact, cancel any queued hit for that action.

For browser audio, start or resume the audio context from a user gesture, decode a bank once and use a fresh source per one-shot. Share gain buses for effects, ambience and music. Give important events room when several residents work at once. Alternate takes, set a bounded voice count and fade the tail of an interrupted loop.

##### Listen in context

Loop one slow action and compare contact against the onset on the waveform. Then play several workers, the river and the score together at normal volume. Verify that mute, tab suspension and resume do not replay old events. Test one sound with the music off and again with it on.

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

Adapted from MengTo/Skills, file agent-skills/game-development/author-game-foley/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
