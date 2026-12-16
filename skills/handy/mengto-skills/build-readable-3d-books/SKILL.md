---
name: build-readable-3d-books
description: Build an interactive bookshelf in a 3D scene. Use when a visitor should be able to lift a physical book, read illustrated spreads, turn leaves, switch volumes and return it to the shelf.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/build-readable-3d-books
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Readable 3d Books

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/build-readable-3d-books) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a visitor should be able to lift a physical book, read illustrated spreads, turn leaves, switch volumes and return it to the shelf.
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

### Build readable 3D books

Start with one book, two genuinely different spreads and a fixed shelf slot. Finish a complete pickup, turn and return before adding the rest of the library.

#### Make a binding that can open

Give each binding a spine, two cover boards, endpapers and two page blocks. Put each board’s pivot at its hinge. Store the closed book’s parent and local transform. Pull it along the shelf normal until the boards clear their neighbours, then carry it toward the lens. When changing parents, preserve its world transform for that frame. Reverse the motion on close and restore the saved shelf slot exactly.

Model one flexible turning leaf with subdivisions across its width. Pin its inner edge along the gutter, curl the free edge forward and give the reverse its own printed face. During a forward turn, keep the old left and new right pages underneath. Print the old right on the leaf’s front and the new left on its back. Reverse those roles when turning backward. Adjust page-block thickness as the bookmark advances.

#### Print only the spread being read

Give each volume and entry a stable ID. Pair each left-page picture with the actual right-page topic. Bake each spread to a high-resolution sRGB print texture after fonts and its artwork are available. A missing picture can offer retry while the current spread stays readable. Shelf geometry and spine art belong to the room’s arrival assets. Fetch the book index on open, then fetch and decode the selected spread's artwork. Release superseded print textures when the turn finishes.

Track the displayed and requested spread separately. Advance toward the requested index when a turn completes. Give each volume selection a revision so a slow image from an earlier selection cannot repaint a different book. Save the accepted bookmark per volume.

#### Check it in hand

Look for mirrored type, a crease that slides away from the spine and light leaking through the reverse side. Frame the full spread on desktop and let a narrow viewport enlarge one page. Provide named previous, next, close and volume controls, arrow keys and Escape. Give reduced-motion users the same final pose and page. Test a rapid double turn, a volume switch during an image fetch, and closing halfway through a turn. On return, the same book should be back in its slot with its bookmark intact.

#### Try the Room 07 page turn

!A printed spread held open against the defocused room

Use turnLeaf on a Three.js PlaneGeometry with 40 horizontal segments. Put the origin at the spine. Advance the turn from 0 to 1 over about 650 ms. The function integrates the direction of each strip so the paper keeps its width through the bend. For the reverse, run the same path backwards. Give the reverse print its own UVs so its type reads correctly.

Separate the spread being read from the spread requested in the contents menu. Increment a selection number before starting each fetch. If a slower request finishes after a newer one, discard its result. Evict failed promises from the cache so reopening the book can retry. Test a rapid volume change mid-load, closing during a turn and reopening the original book.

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

Adapted from MengTo/Skills, file agent-skills/3d/build-readable-3d-books/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
