---
name: afe-logo-creator
description: Use when the user wants a logo, an icon or favicon, a cover or social banner, or a wordmark for a project, or wants to pick between several designs and iterate. You draw several SVG variants, a script checks them and builds a throwaway index.html gallery where the user ticks the ones they like and copies the selection into the chat; you iterate and rebuild, and always give the link to open the page.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-logo-creator
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Logo Creator

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-logo-creator) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user wants a logo, an icon or favicon, a cover or social banner, or a wordmark for a project, or wants to pick between several designs and iterate.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### afe-logo-creator

You draw, a script packages. The user chooses in a browser, not in prose.

#### Flow

1. **Brief, short.** Name, what it is, mood, colors, anything to stay close to (an existing logo, a brand file). If the project already has a mark, start from it. Do not grill: draw first, the gallery is the question.
2. **Draw 4 to 8 different SVG variants** into a work folder (outside the repo, or git-ignored). Different ideas, not one idea in 8 colors.
3. **Build and hand over the link** (below). Say in one line what each kind of variant is.
4. **The user ticks logos, writes notes, clicks the floating "Copy selection" button and pastes the block in the chat.** It looks like:

   ```
   Logo gallery: <title>
   Selected (2):
   - logo/03-arch: keep, but warmer red
   - icon/01-hat: simpler at 16px
   ```
5. **Iterate.** Edit or replace the SVGs the notes talk about, keep the ones that were not touched, rebuild, give the link again. Repeat until the user is happy. Keep a rejected idea out of the next round; keep old rounds in a `round-N` folder if the user may want to go back.
6. **Export** the chosen ones when the user says it is final (below), then put them where the project wants them (README, favicon, repo social image).

#### Work folder

```
logos/
  01-hat.svg              a file in the root is a "logo"
  icon/01-hat-small.svg   a sub-folder name is the kind
  cover/01-wide.svg
  wordmark/01-mono.svg
```

Kinds are free: `logo`, `icon`, `cover`, `wordmark` are the usual ones; any other lowercase folder name (`avatar`, `sticker`) works and gets its own tab. File names: letters, digits, `.`, `_`, `-`. The id the user copies is `<kind>/<file name without .svg>`.

#### Commands

The script is `the upstream file logo.ts` of this skill, run with plain node (type stripping, no dependency).

```bash
node the upstream file logo.ts build logos --title "Round 1: first ideas" --open
node the upstream file logo.ts build logos --out /tmp/my-logo-gallery        # same folder every round: same link, the user just refreshes
node the upstream file logo.ts check logos                                   # validation only
node the upstream file logo.ts export logos logo/03-arch icon/01-hat --to the upstream file logo
```

`build` validates every SVG first and refuses the whole set when one fails, then prints the page link.

##### Always give the link

After every `build`, give the user the gallery link in your reply, and run `build` with `--open` so their default browser opens the page too (Ctrl+click on a `file://` link does not work in every terminal).

- Put the bare `file://` URL **alone on its own line**, not inside markdown brackets or parentheses, so a terminal can detect it, and the plain file path on the line below it.
- If the page did not open, say the file path and that they can drag it into a browser.
- Say the page is a throwaway: nothing is saved until they copy the selection. On a later round with `--out` the link is the same, so say "refresh the page" (a new `--open` is not needed).

#### Drawing rules

- Plain SVG: `xmlns`, a `viewBox` (square for logos and icons, 2:1 for covers). No `<script>`, no event attributes, no external file, no `<image>`, no `<a>`, no `@import`, no `url()` except `#fragments`. The script rejects them.
- Few shapes, bold strokes, 2 to 4 colors. A logo must still read at 32 px, an icon at 16 px: check the icon tab, which shows 16, 32 and 64 px on light and dark.
- Text in an SVG depends on the viewer's fonts. For a wordmark or a cover, say so, or draw the letters as paths. Do not ship a font name that is not on the user's machine as final.
- Provide a variant that works on both light and dark backgrounds (the gallery has a light / dark / checker switch).
- Reuse the brand colors and shapes of the project when they exist; ask before breaking them.

#### Export

`export` copies each chosen SVG to `--to`. When `rsvg-convert` or ImageMagick (`magick`) is installed it also writes PNGs (logo 512 px, cover 1280 px wide, icon 16 to 256 px) and a `.ico` for icons (ImageMagick only); when neither is installed it says so and writes SVG only. Never invent a converter or download one.

#### Rules

- Never claim the user chose: only the pasted block says what they ticked.
- Do not edit or delete files outside the work folder and the export folder.
- The gallery works offline: no network, no external assets. Keep it that way.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-logo-creator/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
