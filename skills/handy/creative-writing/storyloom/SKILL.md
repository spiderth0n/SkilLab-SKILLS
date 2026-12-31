---
name: storyloom
description: Turns one sentence into an illustrated mini story with Pollinations text and image models. Use when the user asks for a picture book, an illustrated story, a comic, a storyboard or a visual tale from a premise, a dream, a character or a single line, or asks to illustrate a story with AI pictures.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/Sugamdeol/storyloom/blob/5ed53cde92ac3e9a1d716ba2e7b54a292ec67532/SKILL.md
  source_license: MIT
  source_author: Sugamdeol
---

# Storyloom

> Storytelling and creative writing skill, imported from [Sugamdeol/storyloom](https://github.com/Sugamdeol/storyloom/blob/5ed53cde92ac3e9a1d716ba2e7b54a292ec67532/SKILL.md) (MIT, by Sugamdeol) and normalised for SkilLab.

## When to use

- Use when the user asks for a picture book, an illustrated story, a comic, a storyboard or a visual tale from a premise, a dream, a character or a single line, or asks to illustrate a story with AI pictures.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### Storyloom

One sentence in, a finished illustrated mini story out: title, logline, one
art direction, a caption and a matching picture for every page, optionally
narrated.

Storyloom is a **director**, not a text expander. The value is that the pictures
match each other and the words earn their place. A run that produces eight
beautiful but unrelated images has failed.

#### When to use this skill

- "Make me a picture book about …", "illustrate this idea", "turn this into a
  story", "write and draw a children's story".
- A user hands over a premise, a dream, a memory, a character sketch or a
  photograph caption and wants a story, not a paragraph of prose.
- A storyboard or shot list is needed for something small and narrative.

Do **not** use it for a single image request (call the image model directly) or
for long-form prose with no pictures.

#### Requires

- The `polli` CLI, logged in: `npm i -g @pollinations/cli` then `polli auth login`.
  Storyloom shells out to `polli` and uses `polli gen text`, `polli gen image`
  and `polli gen audio`.
- No CLI? The script falls back to HTTPS against `gen.pollinations.ai` and reads
  `POLLINATIONS_API_KEY`. Prefer the CLI: it signs the agent in without keys.

#### Run it

```bash
node the upstream file storyloom.mjs "a lighthouse that collects lost voices" --pages 4 --out ./story
```

| Flag | Meaning |
|---|---|
| `--pages <2-12>` | Page count. Default 4. |
| `--out <dir>` | Output directory. Default `./out`. |
| `--model <id>` | Text model. Default `openai/gpt-5.4-nano`. |
| `--image-model <id>` | Image model. Default `black-forest-labs/flux.1-schnell`. |
| `--audio` | Also narrate each caption with `polli gen audio` (`openai/tts-1`, voice `nova`). |

It writes `storyboard.json` plus one image per page (`page-<n>.jpg`; the
extension follows the response's content type), and `page-<n>.mp3` with
`--audio`. The JSON is written **before** the images, so a slow or failed image
call still leaves a captioned story on disk.

#### The workflow

1. **Get the premise in the user's own words.** Ask only if the sentence is
   genuinely ambiguous. One sentence is enough; do not interview the user first.
2. **Plan the storyboard.** The model returns JSON with a title, protagonist,
   logline, one art direction and one caption per page. The prompt fixes the
   shape: arc, one named character, captions that add what the picture cannot
   show, and a rule against describing the image.
3. **Fix one art direction for the whole book.** `storybook`, `ink`,
   `papercraft`, `risograph` or `noir`. A style per page is the single most
   common way this looks broken.
4. **Write the image prompts separately**, against that style and the recurring
   character, so the prose stays clean of camera jargon. Under 60 words each.
5. **Generate, then read the result.** Open the images. If the protagonist
   changes species, age or colour between pages, or a page shows text, re-run
   that page with a fixed seed and a tighter character phrase — do not re-run the
   whole book.
6. **Report** the title, logline, page count and the output directory.

#### What good output looks like

- **One protagonist, recognisable on every page.** Name them once in the story,
  then keep describing them the same way in every image prompt.
- **A turn, not a slideshow.** Something changes between page 2 and the second
  to last page; the last page shows the consequence.
- **Captions that add.** "She kept the light on all night." Not "Mira sits in
  the lighthouse with a lamp."
- **One art direction.** Same style words, same palette, same world.
- **No text in the images.** Models that render words produce typos and stray
  glyphs. The script appends a no-lettering clause in code, because a model
  asked for it in prose quietly drops it. Check the pictures anyway.
- **Free models by default.** `openai/gpt-5.4-nano` and
  `black-forest-labs/flux.1-schnell` both work on the free tier, so a user's
  Pollen goes a long way. Check `polli models` before switching.

#### Pitfalls

- **Style words inside the image prompt fight the art direction.** Keep the
  direction in one place. The script prepends it, so the prompt stays about the
  scene.
- **A page whose caption describes the picture.** Rewrite it to add information
  or an action instead.
- **More pages than the premise supports.** At 8+ pages a one-line premise
  starts padding. Raise `--pages` only when the user asks for a longer book.
- **The image endpoint takes the prompt in the path**, so it must be
  URL-encoded; `imageUrl()` in the script handles it. Do not hand-build these
  URLs.
- **The image route serves JPEG, not PNG**, whatever the filename suggests. The
  script reads the response content type and names the file to match, so a
  `.png` suffix from a hand-built URL would mislabel the bytes.
- **`polli gen audio --play` blocks** until playback finishes. The script saves
  files and never passes `--play`.
- **Seeds.** The script fixes a seed per page, so re-running the same story
  regenerates the same pictures. Change the seed to reroll one page.

#### Files

- `the upstream file storyloom.mjs` — the whole pipeline: plan, prompts, images, audio.
- `the upstream file prompt-recipes.md` — longer guidance for premixes that need a
  specific look, plus how to keep a character consistent across pages.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from Sugamdeol/storyloom, file SKILL.md, at commit 5ed53cde92ac. Licence: MIT. Copyright Sugamdeol. See LICENSE.txt or the repo's licenses/ folder.
