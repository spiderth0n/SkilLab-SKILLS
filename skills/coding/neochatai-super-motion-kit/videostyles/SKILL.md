---
name: videostyles
description: Show the user every main video style this kit can make, as one visual page they can browse and pick from. Use when the user types /videostyles, or asks 'what styles do you have', 'show me the looks', 'which styles can you make', 'what can the assistant choose from', or wants to pick a look before a film. Sends videostyles.html (17 styles that ship as source with previews, 11 more looks, 132 code-drawn explainer templates, 3 libraries), then helps them choose one.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, neochatai-super-motion-kit, neochatai-super-motion-kit
  tier: coding
  category: neochatai-super-motion-kit
  origin: imported
  source_url: https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/videostyles
  source_license: MIT
  source_author: Super-Motion-Kit contributors
---

# Videostyles

> Discovered in NEOCHATAI/Super-Motion-Kit skill, imported from [NEOCHATAI/Super-Motion-Kit](https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/videostyles) (MIT, by Super-Motion-Kit contributors) and normalised for SkilLab.

## When to use

- Use when the user types /videostyles, or asks "what styles do you have", "show me the looks", "which styles can you make", "what can I choose from", or wants to pick a look before a film.
- Not for: requests outside discovered in neochatai/super-motion-kit. Say so and suggest a better-suited skill.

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

### /videostyles

One self-contained page, `videostyles.html`, shows the kit's styles with a preview, what each is best for, the funnel stage it suits, a search box, filters and a **Copy request** button on every card. It has no external files (the thumbnails are inside it), so it opens offline and can be forwarded as it is.

#### What to do when the user asks

1. **Send the page.**
   - In the Claude desktop app, send the file with the file-sending tool and open it as a rendered page.
   - In a terminal, open it in the default browser (`start`, `open` or `xdg-open` on the file) and say the full path.
   - Never upload it anywhere, and never put it in a repository or message on your own. The user decides who gets it.
   - If the file is missing, rebuild it: `python the upstream file build.py` (needs Pillow; it reads `styles/*/preview.jpg`, `the upstream file gallery` and `the upstream file catalog.json`).
2. **Say in a few lines what is in it**, in plain words, so a user who cannot open the page still gets the answer:
   - 17 styles ship as editable source: old-phone LCD (new), 3D cartoon world, clay, brick stop-motion, isometric data map, split-flap board, retro web desktop, 90s anime, hand-drawn 2D, flat 2D globe, paper collage, retro story rig, Swiss poster, phone screen recording, kinetic type + phone UI, newsroom explainer, product film.
   - 11 more looks Claude has made without a source folder yet (pixel art, travel poster, tilt-shift miniature, pop-art halftone, toy blocks, isometric build, topographic map, voxel street, blueprint, watercolour and ink, felt theatre).
   - 132 code-drawn explainer templates through `explainer-studio`, and 137 more styles in three read-only libraries.
3. **Help them choose.** Ask what the film is for (top, middle or bottom of the funnel, `the upstream file FUNNEL.md`) and their niche if you do not know it. Recommend **two or three** looks that fit and say why in one line each. Never recommend the look they used last time.
4. **Hand over.** When they pick, follow the pipeline in `CLAUDE.md`: `niche-adapter` for the idea, the style's `STYLE.md` for the look, `explainer-studio` for the 132 templates. Show the script before spending anything.

#### Keep the page honest

- The counts come from `the upstream file STYLES.md`: 17 + 83 + 44 + 10 = 154 distinct looks, plus the 132 explainer templates, which were not de-duplicated against the others. Say "154 distinct, up to 286 listed", never a rounder number.
- Previews are stills from our own films. There is no audience or performance data behind any style.
- After a style is added to `styles/` or the catalog is regenerated, re-run `build.py` and check the page in a browser (search, a filter, a copy button) before you commit it.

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

Adapted from NEOCHATAI/Super-Motion-Kit, file skills/videostyles/SKILL.md, at commit ad1082769013. Licence: MIT. Copyright Super-Motion-Kit contributors. See LICENSE.txt or the repo's licenses/ folder.
