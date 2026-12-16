---
name: design-motion-for-shot-transitions
description: Design motion graphics and shot transitions driven by a prop, reflection, silhouette or gesture. Use for match cuts, directional blur and chromatic aberration in an edited film.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/design-motion-for-shot-transitions
  source_license: MIT
  source_author: 2026 Meng To
---

# Design Motion For Shot Transitions

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/design-motion-for-shot-transitions) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for match cuts, directional blur and chromatic aberration in an edited film.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Design motion for shot transitions

Find a visible reason for the scene to change. Write a pair of cues, one per shot. A piano lid can reflect the carriage lights that fill the next frame. A quick push toward a meter can land on the contact point of a probe. Stage a different cue when the following shot changes in another cut.

#### Shape the handoff

1. Mark the last clear outgoing pose, the moment of maximum speed or coverage, and the first clear incoming pose. Work in frames. At 24 fps, try a 6–12-frame handoff for a snap. Give a reflection or picture within a picture enough earlier screen time to register before the snap.
2. Track the visible surface. For a framed print, register four corners inside the bevel. For piano lacquer, mask the lid, project the incoming image into its plane, soften its contrast, and keep the rim and foreground hand in front. Let the reflected lights move in the same screen direction as the incoming carriage.
3. Expose the move over a short shutter interval. Sample several subframe camera transforms around the output frame and average in linear light. Keep samples inside the active shot unless the edit explicitly blends the two. For a faster 2D pass, accumulate radially warped samples around the registered target and give the edges enough overscan.
4. Drive color separation from zoom speed and distance from the optical axis. Keep the axis on the subject, taper the separation to zero as the camera settles, and inspect a high-contrast rim at export size. Color edges lingering on a stationary face usually mean the effect follows zoom amount instead of its rate.

#### Inspect the seam

Make a short loop starting before the cue and ending after the landing. Step through the seam for flipped screen direction, duplicated frames, a ghost hand, exposed black edges or a one-frame jump in target scale. Watch the same loop with the effect disabled. If the unblurred geometry jumps, correct the registration or the move before tuning the shutter.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from MengTo/Skills, file agent-skills/procedural-film/design-motion-for-shot-transitions/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
