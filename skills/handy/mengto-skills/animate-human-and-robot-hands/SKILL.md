---
name: animate-human-and-robot-hands
description: Rig and repair believable first-person human, gloved and mechanical hand performances. Use for grip contact, thumb opposition, excess finger length and wrist-to-cuff continuity.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/animate-human-and-robot-hands
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate Human And Robot Hands

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/animate-human-and-robot-hands) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for grip contact, thumb opposition, excess finger length and wrist-to-cuff continuity.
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

### Animate human and robot hands

Give each hand a job in every beat. For putting on glasses, the right thumb and index start on the right temple while the left hand supports the photograph. The grip travels with the frame until the lenses seat. The right hand releases and can then return to the photograph. Check that the background plate also follows this blocking.

#### Fit the grip

- Check the undeformed hand at the prop's physical scale. The four fingers have three phalanges each. The thumb has two phalanges and a mobile metacarpal. Locate the thumb saddle at the side of the palm, below the knuckle line. Separate an overlong bone from stretched skin weights, an extended cuff or two silhouettes visible through motion blur.
- Pose the object first. Mark opposing contact points on the object and on the skin or glove pads. Curl from the base through the middle and distal joints, then oppose the thumb across the palm. Let the unused fingers relax in a staggered curl.
- Seat the dominant pad using the difference between target and deformed pad in the same coordinate system. For a hand group under a transformed parent, convert **both points** with the parent's world-to-local transform before subtracting. Use the second contact to correct finger flexion or wrist rotation. Translating the whole hand to fix the second contact would unseat the first.
- For a robot, keep rigid plates attached to their intended segment and give adjacent plates clearance through the bend. Seat the forearm collar on the wrist axis. Flex the gasket or cable over the joint while the metal keeps its thickness. For a glove, inspect the thumb web and palm heel where multiple skin weights meet.
- During ownership changes, keep a single transform driving the carried prop. On release, preserve its world transform as its parent changes. Begin the empty hand's return with the fingers opening before they close on the next object.

#### Examine contact in motion

Inspect approach, first touch, loaded grip, fastest movement and release. Look from the film camera and temporarily from the side. A fingertip can project onto the hinge while sitting several millimetres behind it. Test the final pose after skinning and any cloth corrections. Step through the encoded shot for a sliding pad, a doubled index finger or an elbow that detaches when the hand leaves the frame.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/animate-human-and-robot-hands/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
