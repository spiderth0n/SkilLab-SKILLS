---
name: slipstream-captions
description: Recreate the Slipstream cyberpunk caption UI for video lower thirds, Blender breakdowns, or compact web annotations. Use for JetBrains Mono captions with an acid-yellow section label, clipped dark plate, subtle wear, and a short typewriter reveal.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/slipstream-captions
  source_license: MIT
  source_author: 2026 Meng To
---

# Slipstream Captions

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/ui/slipstream-captions) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for JetBrains Mono captions with an acid-yellow section label, clipped dark plate, subtle wear, and a short typewriter reveal.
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

### Slipstream captions

Match the approved frame. The transparent HTML overlay is ready to composite over footage. Replace its PNG and APNG with your own cue and update its alt text. For a narrow screen, render a wrapped cue and use that image in the narrow breakpoint. Keep the caption small enough for the viewer to see the surface it describes. Use the first line for context, such as `BLENDER  /  CAUSEWAY`, and the second for one observable change: “The wet road reflects more sharply than the facades.”

#### Render the original treatment

The renderer needs Python and Pillow. It uses the bundled JetBrains Mono Regular font and writes transparency around the panel. Run from the skill directory.

```sh
python3 the upstream file render_caption.py causeway.apng --label 'Blender / Causeway' \
  --text 'The wet road reflects more sharply than the facades.'
```

Use a `.png` filename for a still. The defaults match a 4K frame at 24 fps. Use `--scale 0.5` at 1080p, `--seconds` for the cue length and `--max-width` for wrapping, expressed in 4K design pixels. Position the transparent overlay around 2.2% from the left and 6% above the bottom in a 16:9 film. Move it when it covers the demonstration. For Blender's Sequencer, decode the APNG into RGBA frames and add the sequence above the film with Alpha Over.

```sh
ffmpeg -i causeway.apng -vf fps=24 -pix_fmt rgba 'cue-%04d.png'
```

#### Translate it to a live UI

- At 1080p, use a 13 px uppercase label in `#e4ed40`, a 20 px regular body in `#e8ede6`, and roughly 16 px of inset from the panel edge. Size the panel to the completed sentence before revealing the first glyph. On narrow views wrap at words and grow the plate vertically.
- Cut the upper-left and lower-right corners. Step the upper-right edge down near the end. Give the left edge a short acid-yellow stroke and the upper-right three tiny diagonal ticks, mint, mint and oxide red. Follow the outline with an offset soft shadow.
- Use a nearly opaque `#0c1215` face. At 1080p add a fine horizontal line every 4 px. Seed tiny scratches along the top and bottom margins once per cue so the wear stays fixed. Draw the glyphs last.
- At 24 fps the reference line types on over about 13 frames. A narrow mint caret follows the latest character. Use two one-frame red/cyan offsets near the start, then hold clean text for reading. The complete label is visible immediately.
- Keep the full sentence available to assistive technology. Animate only the visual copy. Use the completed state for reduced motion and still exports. Check the held frame on a bright and dark shot and the longest cue at the smallest display size.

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

Adapted from MengTo/Skills, file agent-skills/ui/slipstream-captions/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
