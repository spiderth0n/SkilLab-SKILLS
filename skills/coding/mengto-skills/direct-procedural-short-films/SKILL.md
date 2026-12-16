---
name: direct-procedural-short-films
description: Plan and edit a code-rendered 3D short around character intent, visual motifs, shot order and sound. Use when individually convincing shots need to tell one story.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/direct-procedural-short-films
  source_license: MIT
  source_author: 2026 Meng To
---

# Direct Procedural Short Films

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/direct-procedural-short-films) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when individually convincing shots need to tell one story.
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

### Direct a procedural short film

Start by writing the change the audience should notice in the character. Make it observable. A mechanical hand can measure an apple early in a film and later open, without prompting, to catch a falling seed. A reflection has emotional weight once the audience has seen what those fingers can do.

#### Build the cut before polishing a room

1. For each beat, record the character's verb, the object of attention, the visible change and the frame at which it happens. “She hesitates before putting on the glasses” gives the animator a hold, a grip and a release. “She feels human” gives them no timing.
2. Cut inexpensive frames with the intended soundtrack at the delivery frame rate. Assign stable shot IDs and integer frame counts. Keep the recap, reaction and payoff only if each adds information the previous shot could not give.
3. Separate source actions from editorial order. A shot owns its local time, camera and performance. The cut owns its position and duration. A music cue can belong to the global clock, while key contact and felt return belong to the pianist's local clock. For a reordered cut, check both.
4. Give each repeated image a different job. A photograph can establish who someone misses. Returning to the same face on an easel can reveal what they do with that memory. When using a reference film, identify the scenes being restaged, credit the filmmaker, and design an original change in the character across those scenes.

#### Screen the result

Play the rough cut once with sound muted. Can a viewer say what the hand wanted, what it did, and what changed? If they miss a beat, first try trimming the previous shot or holding the completed action. Then listen without picture for clipped tails, repeated cues or a musical cadence arriving before the gesture. For alternate cuts, check the actual exports against each cut’s own shot and cue list.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/direct-procedural-short-films/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
