---
name: animate-chrome-wordmarks
description: Animate a retro liquid-chrome logo or game trailer end card with shaders. Use when a supplied transparent wordmark should grow from beads of metal, resolve into its exact lettering and hold for a readable finish.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/animate-chrome-wordmarks
  source_license: MIT
  source_author: 2026 Meng To
---

# Animate Chrome Wordmarks

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/procedural-film/animate-chrome-wordmarks) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when a supplied transparent wordmark should grow from beads of metal, resolve into its exact lettering and hold for a readable finish.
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

### Animate a liquid-chrome wordmark

!The finished Tideworks chrome wordmark above the night skyline

Keep the supplied lettering as the final silhouette. In the Tideworks trailer three pools of mercury join, the letter counters open, a reflection sweeps across the bevel, and the finished mark holds over the skyline. The original was rendered in Metal. The portable WebGL 2 preview uses the same distance-field technique on a sample wordmark.

#### Run the working example

From this skill's directory, run `python3 -m http.server 8000 --bind 127.0.0.1` and open `http://127.0.0.1:8000/the upstream file preview.html`. Click **Replay**. The preview shows the finished mark initially when reduced motion is enabled.

To use your own artwork, export an RGBA PNG with transparent space around the letters and real holes in the counters. Choose a resolution that captures the thinnest stroke. Rebuild the sample atlas with the supplied baker and reload the preview.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install pillow numpy scipy
.venv/bin/python the upstream file bake_field.py your-transparent-logo.png the upstream file field.png
```

#### Shape the reveal

1. Derive a signed distance from the alpha mask. Positive values lie inside the letters. Bake a second field from a lightly blurred mask. This gives the liquid a softened edge while it settles into the original artwork. Give the field padding so bevels can extend around the first and last letters.
2. Draw a sweep through the main gesture of the wordmark. Store each pixel's distance to that curve and its nearest position in cumulative arc length. Place three beads at different positions along it. Increase radius and arc coverage until they touch. The example uses a double bend. Change the curve in the baker for a tall crest or sharply angled script.
3. Blend the ribbon distance into the rounded letter field, then settle onto the exact field. Fade in small secondary type as a separate layer once the main letters can be read. A thin subtitle usually loses its counters if included in the mercury pass.

| Time in the Tideworks end card | Action |
| --- | --- |
| 0.08–1.59 s | The beads grow and begin to touch. |
| 0.94–3.16 s | Liquid travels through the bends. Rounded strokes settle into the original letter edges. |
| About 3.1–4.1 s | The subtitle arrives and highlights pass across the face. |
| About 4.1–6.7 s | Hold the finished title long enough to read it. |
| 6.68–7.18 s | Fade the plate into the final cut. |

#### Light the metal

The fragment shader estimates a bevel normal from neighboring distance samples. Use the reflected direction to sample a studio environment or bands representing the sky, a dark horizon and a warm ground. Set the darkest horizon **between** two bright bands so the stroke reads as metal. Move the reflection a little during the hold. Mask the glint to the letters to keep the counters open.

The preview's RGB atlas has two equal-height panels. The upper stores exact signed distance, softened signed distance and unsigned ribbon distance. The lower red channel stores normalized arc length. Read it as linear **data**, with bilinear filtering and clamped UVs. The shader decodes signed distances over ±32% of the unstacked field height. Keep the preview's top-left UV convention or flip the upload and UV together. If fine strokes band in a 4K master, bake the same fields in half-float and match the decoder.

For the film's wet finish, render the dry chrome first. Place a few beads just inside the strokes, anchored in logo coordinates. Use a small droplet height field to refract the dry pass and detach drops at actual lower edges. Keep the maximum distortion smaller than the thinnest readable stroke.

#### Review at delivery size

Inspect a bead before merging, the frame where a counter first opens, the final mark alongside the source alpha and a mobile-size still during the hold. Check aspect ratio, transparent edges over light and dark backdrops, and that replay starts cleanly. For a film export, drive time from frame index divided by frame rate so repeated renders land on the same cut.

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

Adapted from MengTo/Skills, file agent-skills/procedural-film/animate-chrome-wordmarks/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
