---
name: paint-ink-on-scroll
description: Animate a transparent background drawing as it first enters the viewport. Use a subject-specific brush path, irregular bristles and wet-to-dry ink for maps, architecture and illustrations on scroll. Use when the user needs a animate a transparent background drawing as it first enters the viewport.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/paint-ink-on-scroll
  source_license: MIT
  source_author: 2026 Meng To
---

# Paint Ink On Scroll

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/paint-ink-on-scroll) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a animate a transparent background drawing as it first enters the viewport.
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

### Paint Ink on Scroll

Give each inked pixel an arrival time that follows the drawing. Vary the advancing brush edge with stable grain. Let the dark outlines appear first, then fine marks, then the final dry impression.

#### Prepare one transparent drawing

Use a same-origin RGBA illustration with the paper removed and the original line density in alpha. Put it inside a positioned `.ink-drawing` wrapper. Keep the image in normal flow to establish its aspect ratio. Overlay a temporary canvas with the same bounds. Apply transforms, opacity and blend mode to the wrapper so the final handoff cannot jump. Keep foreground text and links separate.

See painted-drawings.js for two brush paths. For independent watercolor and contour layers, schedule each layer separately. This example works with a single flattened ink plate.

#### Choreograph the mark

1. Sketch the drawing order in normalized top-left coordinates. In the atlas, circle the compass from its center, follow Japan southwest and let the ink spread sideways. In the railway, draw overhead wires and uprights before the receding rails. For a new drawing, replace `atlas` or `railway` with its own path. For a winding river, use distance along the nearest segment for time and distance across it for the wash.
2. Compute a small timing field once at 720–864 pixels wide. Add low-frequency drift, two directional bristle waves and a little seeded noise. Keep randomness fixed across frames. Map the result to steps 2–192 on a 255-step clock.
3. Read source RGBA once. Skip empty pixels. Cache alpha offsets, original coverage and arrival steps in typed arrays. Delay each mark by `round(24 × exp(−.024 × alpha))` using the original 8-bit alpha. Dense contours lead faint hatching.
4. After arrival, ease coverage up over nine steps, briefly overshoot, then decay to the original value by step 39. Write only alpha. Reuse the same frame and skip duplicate steps. For oversized art, downsample the temporary canvas to the maximum display size before allocating arrays.

#### Trigger and finish

Prepare the plate within 500 pixels of the viewport. Start when the actual drawing crosses an inset of 18% of viewport height, capped at 168 pixels. Wait for both intersection and image decoding. Use elapsed time for a 2.32 s railway or 2.59 s map. On completion restore the source image, remove the canvas and disconnect observers. A return scroll keeps the dry result. The example has a separate Replay ink control for inspection.

Check slow entry, a fast jump past the drawing, reverse scrolling and a mid-animation resize. Compare the finished linework with the original image. A sudden rectangular edge means the path needs more lateral variation. If the image flashes, prepare earlier and keep both layers aligned. Show the original immediately on reduced motion, missing canvas support or decode failure.

#### Run the example

From this skill folder, run `python3 -m http.server 4173 --bind 127.0.0.1 -d demo` and open [the local demo](http://127.0.0.1:4173/). The demo runs without a build or remote assets. See the preview and recreation prompts.

Adapted from the Stillhertz landing page. Keep the host project's typography, subject and layout. Bring over only the relevant technique. The sample is a single page. For a routed application, cancel animation frames, remove listeners, disconnect observers and dispose GPU resources on unmount.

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

Adapted from MengTo/Skills, file agent-skills/web-design/paint-ink-on-scroll/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
