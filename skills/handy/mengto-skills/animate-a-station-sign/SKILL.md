---
name: animate-a-station-sign
description: Build an illuminated station sign in a Three.js room with a Japanese title, sweeping text changes, cached weather and air quality. Use for the lightbox or room moniker above a door or bed.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-a-station-sign
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate A Station Sign

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/animate-a-station-sign) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for the lightbox or room moniker above a door or bed.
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

### Animate a station sign

!The sign over the bed switches to a Tokyo temperature

At the doorway, the viewer should be able to read a complete line before it changes. In Room 07 the sign above the bed establishes the location, then shows a temperature and an air quality reading.

#### Paint the messages once

1. Fit an opaque back, a recessed luminous panel, a narrow metal return and a dusty glass cover. Leave a dark margin around the text. Keep the brightest part inside the letters.
2. Wait for the fonts to load. Give the Japanese title its own texture so its tracking stays consistent. Check that all four glyphs render. Set the Latin lines on a 1536 × 300 canvas per row. Sum the measured glyph widths plus tracking, then center the result within the middle 80 percent.
3. Pack the rows into one atlas. In the shader, clamp row UVs inside half a texel and isolate the padding when sampling blur. Fade the dot grid to its average coverage when a pixel spans more than one cell. Test this while moving backward.

#### Let the fixture stay lit

Use sign.mjs with elapsed seconds and a cached observation. The returned mix drives the transition from the title to the active caption. Paint new rows only when the observation changes. Send the chosen row and mix as uniforms. Change between the two data rows with a short wipe. Offset the wipe slightly per row of lamps. Keep the emission floor above zero, even when the caption changes.

Add a tight halo and warm spill on the wall immediately below the housing. Mask spill at the metal rim. In reduced motion, hold a complete line and change it without a sweep. If a puzzle takes control, pin its caption until the puzzle releases it.

#### Keep the data honest

For daily readings, have a server fetch and store a timestamp, temperature in °C, condition and AQI with a known scale. Read the same record on the sign and laptop. Use the last valid record through a brief outage. Room 07 drops weather after 28 hours and falls back to a two-part message. Test zero degrees, AQI zero, a long condition, an invalid date and a disconnected browser.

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

Adapted from MengTo/Skills, file agent-skills/3d/animate-a-station-sign/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
