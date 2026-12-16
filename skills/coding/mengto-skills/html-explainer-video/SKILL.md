---
name: html-explainer-video
description: 'Turn a product, a feature or an idea into a finished one-minute explainer video in any look: a script (hook, benefit, quick tutorial, try it), a voice whose words are the clock, HTML scenes drawn from that one clock and rendered frame by frame at 2×, and an edit in Fil''s video editor over MCP with captions, music, sound effects and chapters. The look is an input, read from the person''s site or a named style, so the same film can wear any type, colour, corners and motion. The shape is an input (4:3, 16:9, 1:1, 9:16). No camera by default: a voice-led film whose scenes fill the frame; ask for a camera and it adds record slots, layouts by keyframes and a teleprompter. Use when someone wants an explainer, a feature video, a product walkthrough, an onboarding video, a how-it-works video or a launch video, wants one in their own brand, or wants it without filming any request.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/media/html-explainer-video
  source_license: MIT
  source_author: 2026 Meng To
---

# Html Explainer Video

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/media/html-explainer-video) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when someone wants an explainer, a feature video, a product walkthrough, an onboarding video, a how-it-works video or a launch video, wants one in their own brand, or wants it without filming anything.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### HTML Explainer Video

**HTML scenes · Fil's video editor over MCP · Playwright · ffmpeg.** A scene engine without a framework is in `the upstream file explainer.js`.

An explainer is a voice with pictures cut to it. This skill writes the voice, then draws every picture in HTML from one number: the film's seconds. Each thing on screen lands on the word that names it, because its time *is* that word's time (`T.clock` is when the voice says "clock"). It looks like motion design and it's a web page, so its look, its shape and its camera are settings, not rebuilds.

**Boundary.** Use `html-demo` for a live app window on a web page (no video file). Use `html-reel` to turn an existing post, video or page into a 9:16 reel in that source's look. Use `website-to-motion-design` for a short piece with no voice. Use this skill when the deliverable is a finished explainer film, about one minute, that explains something.

**Provenance.** Extracted from seven one-minute onboarding films for Fil, 31 October to 1 November 2026. Each had a hook, a benefit, a quick tutorial with numbered headings and an ask, with scenes rendered at 2× and 60 fps and assembled in Fil's video editor. Those were locked to one dark look, one shape (4:3) and a camera slot, and built on Fil's own demo components. Here all three are inputs and nothing depends on Fil's components. The film in `demo/` is this skill's own explainer, made with it: one script, in four looks and four shapes, with the camera off or on, and no change to a scene. The rules below are what those films cost to learn.

#### The mechanism

**Every frame is a pure function of one number, and every time is a word.** A scene sets everything from `t`, the film's seconds. `HTMLExplainer.times(WORDS)` names each word of the voice (`T.clock`, `T.clockEnd`, a word said again `T.look2`). A renderer calls `window.__frame(t)` once a frame and screenshots; nothing reads a clock.

```js
// film.js: a scene. No colour, no font, no pixel of layout from the shape.
const T = times(window.WORDS);
const step3 = {
  id: 'step3', from: T.three - 0.12, tone: 3,
  draw(t, $, f) {
    show($('.x-head'), t, T.three);            // when; the look says how
    show($('#code'), t, T.clock);              // lands on the word "clock"
    ring($('#last'), t, T.word);               // a thin line, on "word"
    $('#code').textContent = `T.clock = ${T.clock.toFixed(2)}`;
  },
};
film({ words: window.WORDS, end: T.end + 2.4, scenes: [hook, step3, end] });
```

Take that away and all of it breaks. A scene on CSS timelines or timers plays at its own pace, so a new voice means animating it again, and the cuts drift a few frames every time. A frame drawn from `t` is the same picture every run, so a re-render changes only what you changed.

##### The three inputs

None of these touches a scene. Read them from the person, or use the defaults.

| input | how it's set | default | what it changes |
| --- | --- | --- | --- |
| **Look** | `<html data-look="…">` or `?look=`, one block of `--x-` variables (`the upstream file looks.md`) | read from their site, else ask for a style | type, colour, corners, edges, where the headline sits, window chrome, picture treatment, captions, and how things move |
| **Shape** | `shape:` or `?shape=`: `4:3`, `16:9`, `1:1`, `9:16` | where it'll be seen; `4:3` if nobody says | the stage (short side always 1080) and every region: `--pic-x`, `--head-y`… |
| **Camera** | `camera:` or `?camera=on` | **off** | off: no slots, no kept corner, scenes fill the frame. On: `the upstream file camera.md` |

`show(el, t, at, leave)` is why a look can move differently without a change to a scene: the scene says when, and `--x-motion` (`rise`, `fade`, `snap`, `wipe`) says how. A look's block of variables can sit on any element too, which is how the film shows three looks side by side.

#### Workflow

Ask at most one question before starting, and only if the thing to explain is missing. Say the defaults you took.

1. **Write Explainer.md**: what it is, the one idea someone should leave believing, who it's for, every fact the film may state with where it comes from, and the ask. Read the product's own site, docs or source for those facts. A film can only say what's on this list.
2. **Set the look** (`the upstream file looks.md`): `the upstream file read-look.mjs <their site> --name brand` measures it into `brand.css` and `brand.md`; or they name a style and you write the block. Compare it with their page by eye. Collect their real logo and real pictures now, sized for where they'll be drawn.
3. **Write the script** (`the upstream file format.md`): hook, benefit, quick tutorial, try it. About 2.6 words a second, so 140 to 155 words a minute. Write for the ear. Under each line, say what the picture does and the word it lands on.
4. **Build on a free clock.** `the upstream file words.py --draft script.txt --out words` times the script from its letters and punctuation, for nothing. Scenes on it are timed by name, so the real voice replaces it without changing a scene.
5. **Build the scenes** on `the upstream file explainer.js` and `explainer.css`, one `<section class="x-scene">` each, about 4 to 8 s long. The first frame is the cover. Only variables and regions, no fixed colour or size that belongs to one look or one shape. Look at stills as you go: `the upstream file render.mjs film.html --stills 0,3,8,16 --out stills`. At least three rounds, in at least two looks: a scene that only works in one look isn't finished.
6. **Check.** `the upstream file check-film.mjs film.html` in every look, shape and camera setting you'll render: enlarged pictures, soft 3D, two headlines at once, words at the edge or under the camera, a frame that differs between runs.
7. **Show the price, then make the voice.** In Fil, an audio node on `eleven-v4` with `max_credits: 0` gives the price. Wait for the person's typed yes, then run it. For their own cloned ElevenLabs voice, what worked best: `eleven-v4` with no tag, run-on text, numbers as words. Captions with `look: { max_words: 1 }` give word times (about ⚡1 a minute); `get_video` with `captions: "list"`, saved, goes through `the upstream file words.py --voice voice.mp3`. Read the words against the script before going on: names and numbers above all.
8. **Place the sound.** `window.SFX` lists the cues, and `the upstream file sfx.mjs film.html` gives each its take, sync point and level (`the upstream file sound.md`).
9. **Preview it.** `the upstream file preview.mjs film.html --voice voice.mp3 --music bed.mp3 --sfx sfx.json --out preview.mp4`: the whole film at 1×, 30 fps, with captions and sound at −14 LUFS, and a contact sheet. Judge it here: a change costs a minute.
10. **Render.** `the upstream file render.mjs film.html --scene all --fps 60 --scale 2 --out final` writes one MP4 per scene. Run it niced and in the background; it takes minutes per scene.
11. **Assemble in Fil over MCP** (`the upstream file fil-editor.md`): scenes in order, voice, captions in the look, music, sound effects, chapters.
12. **Export and verify** the file, not the timeline. Then score it with blind judges and fix what they both name (`the upstream file checks.md`).

With a camera, steps 7 and 11 change and the person records last: `the upstream file camera.md`.

#### Rules, each with the failure it prevents

- **Every claim comes from Explainer.md.** Helpers on the source films found "one button" (three presses), "one click" (two), "your own address" (the free plan's is random), "pull the frame wider" (shape chips): each sounded fine and each was false. Check every claim on screen and in the voice against the product, and report what it contradicts rather than papering over it.
- **The first frame is the cover.** Grids, feeds and Fil's edit node all show a film's first frame. At `t = 0` the hook's headline and its best picture are already drawn, with no entrance. A hook that opens on an empty frame opens on nothing.
- **The hook is something no screen recording could show.** Result first, then how. In the source films it's a set piece that fills the frame; here it's the frame itself taken apart into its layers.
- **Something changes on nearly every phrase, on its word.** That's what "engaging" came to mean. Calm camera: eased moves, never chasing. Hold on a result long enough to read it.
- **Times come from words, always by name.** Draft 1 of any film timed by reading speed lands every beat early or late. `T.clock`, never `35.63`.
- **A scene names no colour and no font.** Fixed values belong in a look. If you need a value only one look wants, add a variable. Otherwise the second look shows you everything you hard-coded.
- **Two looks must differ in composition, not only colour.** Blind judges called the first pass of this film's looks reskins: same layouts, other fonts. Move the headline (`--x-head-at`), redraw the windows, treat the pictures differently. Then they scored them apart.
- **Never a wireframe.** Grey bars standing in for "your site" read as an unfinished film, and they did to both judges. Show a real page from the first frame, and ring what's being named.
- **Keep the end moving, and make the address big.** A name held for 7 seconds with a faint address under it is dead air at the one moment that matters. Land things on the words after the name.
- **Scenes lay out from regions, not coordinates.** `--pic-x`, `--pic-w` and container units, so 9:16 and the camera's corner just work. A position measured in one shape is wrong in the other three.
- **Nothing scaled above 1 under 3D.** Chromium rasterises anything under `perspective`, `preserve-3d` or a 3D matrix at its layout size and stretches the bitmap, so `scale(1.7)` on a card goes soft however large the file and whatever the device scale. Lay it out at the size it's drawn and push it back in Z. The hooks are where this shows first.
- **Pictures are never enlarged past their real pixels.** At a 2× render a picture reads 2.0 at most. Show it smaller, or use a bigger real file. Never CSS sharpening, an upscale, or a blur over a picture.
- **Highlights fit what they mark.** `ring()`: a 1.5 px line by `outline` and `outline-offset`, with 4 to 6 px of even clear space. Never a band, and text never touches the line. A fill behind a word hugs it, with about 0.14 em at the sides. It must never be clipped by a window.
- **Real logos and real pictures only.** Copy them from the person's own files. Never draw or approximate a company's mark, and never use lorem or stand-ins. Where there's no picture, draw the thing in HTML: a window, a chart, type.
- **Real words in any UI you draw.** Copy every label, menu item and number from the product. One invented word ("Processing…") and someone who uses it stops believing the rest. Anything you had to write for the film, say so in your report.
- **Pointers land on real targets.** `pointer()` aims at selectors, measured as drawn. Arrive 0.3 to 0.6 s before a click, press 0.15 s. A hard-coded point misses in the next look.
- **Headlines never overlap.** A headline's leave plus 0.22 s is at or before the next one's start.
- **About one sound a second.** On presses, arrivals you can see and the hook's beats, at measured sync points, never more than two in 150 ms, with quiet stretches under the voice. Fewer and better.
- **A caption edit must keep its word count.** A longer `text` eats the next caption's id and merges them. Read `get_video` with `captions: "list"` first; if it merges, set the whole text and `split_after`.
- **Never remove a caption under big type.** Hide it with a caption range at offset 400. Removing deletes words the teleprompter reads, and renumbers the rest.
- **No generated person, ever, unless asked.** The stand-in for a camera is a drawn silhouette. A film that needs a face has a camera slot, and the person records, or, if they have one, their approved HeyGen Avatar 6 twin fills it, speaking the final voice, priced, run only on their typed yes and approved by them before it goes in (`the upstream file camera.md`).
- **Spend nothing without the price and a typed yes.** `max_credits: 0` first, every time, however small the run. A voice is about ⚡7 a minute. Everything else in this skill is free, including all of the rendering and the whole edit.
- **Post nothing.** The film is finished when it's exported and checked. Publishing it is the person's step: any post is saved paused and goes out only on their typed yes.

#### Numbers from the source films and this one

| what | value |
| --- | --- |
| length | 57 to 60 s, about 2.6 words a second, 146 to 155 words |
| stage | short side 1080: 1440 × 1080, 1920 × 1080, 1080 × 1080, 1080 × 1920; rendered at 2× |
| frames | 60 fps for the edit; 30 fps at 1× for a draft |
| parts | hook 3 to 6 s; benefit 12 to 20 s; quick tutorial 22 to 30 s; try it 6 to 14 s |
| scenes | 10 to 12, about 4 to 8 s each |
| end | the last word's end plus about 2.4 s |
| headlines | 62 px on 4:3, 76 px on 16:9, 78 px on 9:16; two-tone: a lead-in and a statement |
| sounds | about 1 a second; 64 in this film's 59 s, 18 of them keys under typing |
| voice | ⚡7 for 146 words on ElevenLabs v4, in a stock voice |
| captions | ⚡1 for one minute |
| corner camera | 374 × 210, 40 px from the right and the bottom (4:3, 16:9) |
| loudness | −14 LUFS |

#### Verify

- [ ] The first frame is the cover: headline and best picture, already drawn.
- [ ] `check-film.mjs` is all clear in every look, shape and camera setting rendered.
- [ ] Every claim on screen and in the voice is on Explainer.md's list, and checked against the product.
- [ ] Scenes were looked at as stills in at least two looks, and it holds up in both.
- [ ] The voice's words match the script, names and numbers above all.
- [ ] Moves land on their words in the export (scrub a few at 0.25×).
- [ ] Full-size crops of every highlight, and of the hook: nothing soft, nothing clipped.
- [ ] Frames every 0.5 s from the export: no text cut off, no caption under big type.
- [ ] Integrated loudness −14 LUFS ± 1, true peak under −1 dBTP.
- [ ] Chapters name the parts.

#### Files

- `the upstream file explainer.js`, `the upstream file explainer.css`: the engine and its parts: `film()`, `times()`, regions by shape and camera, `show()`, `ring()`, `view()`, `pointer()`, captions and a stand-in for previews, the controls.
- `the upstream file render.mjs`: scenes to MP4, the whole film, or stills and a sheet, in any look, shape and camera setting.
- `the upstream file check-film.mjs`: enlarged pictures, soft 3D, two headlines, edges, the camera's corner, repeatable frames.
- `the upstream file read-look.mjs`: a site's look, measured, as a block of variables and a note of what's left for you.
- `the upstream file words.py`: the clock: from Fil's captions list, or a free draft from the script.
- `the upstream file sfx.mjs`: the cues as placed, levelled takes, and the commands to add them in Fil.
- `the upstream file preview.mjs`: the whole film with captions, voice, music and sound, locally.
- `the upstream file format.md`: the four parts, the script, the scene patterns, and explaining an idea rather than a product.
- `the upstream file looks.md`: every variable, how to read or name a look, and worked looks.
- `the upstream file camera.md`: turning the camera on: slots, layouts by keyframes, titles, the teleprompter, the take.
- `the upstream file fil-editor.md`: every command to assemble it in Fil's video editor over MCP.
- `the upstream file sound.md`: the takes, their sync points and levels, music, and listening.
- `the upstream file checks.md`: what to look at, what the checker can't see, and the blind judges.
- `sounds/`: 24 sound effects from earshot's launch kit, with their measured sync points (MIT licence).
- `demo/`: this skill's own film, live: its scenes, its four looks, its words and voice, with switches for look, shape and camera.

**Without Fil.** The edit is Fil's, but the film doesn't have to be: `the upstream file preview.mjs` makes a finished MP4 on your own machine from any voice file and its word times (`words.py --json`).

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

Adapted from MengTo/Skills, file agent-skills/media/html-explainer-video/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
