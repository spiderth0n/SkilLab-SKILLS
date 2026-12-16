---
name: animate-ink-landscapes
description: Reveal a landscape drawing in irregular brush passes on scroll, then settle into the finished wash. Use for illustrated hero and footer backgrounds.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/animate-ink-landscapes
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate Ink Landscapes

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/animate-ink-landscapes) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for illustrated hero and footer backgrounds.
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

### Animated drawing backgrounds

Compose the finished scene first. In Folvra the bridge sits below the headline, the ferry anchors the lower right, and most of the sky is open paper. Pick one landmark you can keep in view at both desktop and phone sizes.

#### Prepare the drawing and wash

Create a landscape plate with empty space reserved for live type. Seedream 5.0 Pro can make the composition. Export the paper separately when the illustration needs to sit under a heading. Derive the ink proof from the finished plate or trace it on the same artboard. Overlay the two at half opacity and align a specific detail, such as the ferry mast. Give both layers the same aspect ratio, crop and focal point at every breakpoint.

#### Give the brush a path

Use a fixed arrival map in which each pixel records when the brush reaches it. Lay out a few broad, overlapping strokes and break their advancing edges into fine bristles. The paper is visible from the start. Reveal the ink contours first, then send the softer wash through a little later. Leave enough time to recognize the line drawing. A single fade makes both impressions appear everywhere at once.

For a one-time reveal, start when the illustrated area enters view. Decode the images and brush mask before hiding the finished plate. Stop the animation after the last stroke and discard the masks so the final drawing stays sharp. Keep all movement inside the illustration. Offer the finished scene immediately with reduced motion or when an asset fails. If a scroll-scrubbed reveal is requested, map the same brush progress to scroll distance in both directions.

#### Working example

Open the ferry landing and use **Replay brushwork** to inspect the line and wash passes. The small mask atlas stores the shape of each brush pass. Swap the registered plates to reuse it. On a narrow screen, check the ferry, the title and the point where the water meets the paper at the same time.

!Preview of Animated drawing backgrounds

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

Adapted from MengTo/Skills, file agent-skills/web-design/animate-ink-landscapes/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
