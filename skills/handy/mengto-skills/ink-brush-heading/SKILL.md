---
name: ink-brush-heading
description: Create authentic hand-painted dry-brush ink and calligraphy headings for websites, combining bespoke generated horsehair brush artwork optically extracted into zero-halo transparent WebP/PNG assets with accessible HTML markup and cohesive brush/editorial typography pairing. Use when the user asks for a painting-style heading, hand-brushed calligraphy title, custom ink typography, or sumi-e / watercolor display lettering over photography or 3D scenes.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/ink-brush-heading
  source_license: MIT
  source_author: 2026 Meng To
---

# Ink Brush Heading

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/ink-brush-heading) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user asks for a painting-style heading, hand-brushed calligraphy title, custom ink typography, or sumi-e / watercolor display lettering over photography or 3D scenes.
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

### Ink Brush Heading

Build display headings that feel genuinely hand-painted with a real horsehair brush — never generic system cursives or hard-edged raster cutouts with white fringe halos.

#### Reference Modules & Scripts

| Need | Resource |
| :--- | :--- |
| Prompting dry-brush calligraphy plates, optical alpha math, gradient tinting & WebP compression | generation-and-alpha.md |
| Accessible responsive `<h1>` markup, legible shadows over bright/dark 3D scenes & secondary brush/sans/mono font pairing | typography-pairing.md |
| Executable zero-halo optical alpha extraction + tint gradient + auto-trim + WebP/PNG export | extract_ink_alpha.py |

#### Workflow

1. **Choose the right tier**
   - **Hero `<h1>` centerpiece (recommended):** generate a dedicated hand-painted dry-brush calligraphy plate (`black sumi ink on pure flat #FFFFFF background`) and extract true bristle-level transparency using extract_ink_alpha.py.
   - **Secondary chapter `<h2>` headings & dynamic copy:** pair the hero artwork with a lightweight expressive brush webfont (e.g., `Kaushan Script`) for live HTML text, anchored by a crisp geometric sans (`Geist` / `Inter`) for body text and a technical monospace (`Geist Mono`) for specs/labels.
2. **Generate a clean dry-brush master plate**
   - Follow the prompting template in generation-and-alpha.md: enforce **pitch-black sumi ink on pure uniform `#FFFFFF`**, zero paper grain, zero drop shadows, zero decorations, and intentional line breaks (e.g. two stacked lines).
   - Inspect the generated image visually before extraction to verify every letter is spelled accurately and brush ends taper naturally with dry-brush bristle streaks (*kasure*).
3. **Extract zero-halo optical alpha & export crisp WebP**
   - Never use crude luminance thresholding (which destroys delicate dry-brush bristles and leaves ugly white/dark fringes). Run:
     ```bash
     python3 the upstream file extract_ink_alpha.py input_plate.jpg the upstream file hero_title_brush.webp \
       --top-color "#fffdf7" --bottom-color "#ebd39c" --gamma 0.88 --quality 92
     ```
   - Inspect the output on both dark and sunlit backgrounds (or via a checkerboard preview) to confirm zero fringe halos and intact dry-brush taper.
4. **Integrate with accessible responsive HTML & subtle optical legibility**
   - Follow typography-pairing.md: place the `<img>` inside `<h1>` alongside `<span class="sr-only">Exact Title</span>`, set explicit `width` and `height` attributes for zero CLS, size responsively with `clamp()`, and apply soft layered `filter: drop-shadow(...)` so warm ivory-gold ink stays effortlessly readable over sunlit 3D interiors or photography without boxing it in an opaque card.
5. **Verify visually & measure weight**
   - Confirm the transparent WebP is lightweight (`~60–130 KB`, typically `4–6×` smaller than PNG) and visually verify the live rendered heading across desktop and narrow viewports.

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

Adapted from MengTo/Skills, file agent-skills/web-design/ink-brush-heading/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
