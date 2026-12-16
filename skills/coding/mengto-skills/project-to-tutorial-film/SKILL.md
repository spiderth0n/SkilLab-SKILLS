---
name: project-to-tutorial-film
description: Turn a finished project (a landing page, game, app, 3D piece, plugin or any demo) and its history of prompts, commits, images, video, 3D files and code into a detailed 20 to 30 minute 4K60 YouTube tutorial, in the style of Meng To's Saltmere film and the project's own look. Covers the facts file, chapters, script, voice, frame-exact captures, scenes drawn in HTML and timed to the voice, an on-camera twin, Blender shots, sound, music, render, checks and the YouTube release, and ships a working film engine with scene builders and tools. Use it whenever someone wants a long tutorial, a walkthrough, a 'how the assistant made this' film, a 30-minute video or a build breakdown of a project, says 'make a video like Saltmere', asks for any one stage of it, or only points at a folder and says 'make a tutorial about this'. For a 4 to 5 minute making-of use making-of-film; for a one-minute explainer, html-explainer-video; for a short from a finished film, long-video-to-short.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, mengto-skills, mengto-skills
  tier: coding
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/video-editing/project-to-tutorial-film
  source_license: MIT
  source_author: 2026 Meng To
---

# Project To Tutorial Film

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/video-editing/project-to-tutorial-film) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when someone wants a long tutorial, a walkthrough, a "how I made this" film, a 30-minute video or a build breakdown of a project, says "make a video like Saltmere", asks for any one stage of it, or only points at a folder and.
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

### Project to tutorial film

You get a project folder. You make a 30-minute film that teaches how it was made, from what really happened, with the real thing on screen almost all the time. No crew, no screen recording session, no stock footage: the film is a web page drawn frame by frame from one clock, the times of the words in the voice.

**The film you make looks, moves and sounds like *Saltmere*,** a 31-minute film about one 3D landing page (163 scenes, 14 chapters, 19 cuts in nine days). Its compositions, its transitions, its liquid glass, its animations, its camera and its way of speaking are in the starter as working code, taken from the film itself. Use them as they are. Do not design a new style.

| Saltmere's, always | The new project's |
|---|---|
| the layouts and their places on the frame, the one glass, the one window, the type and its sizes | the pictures and footage, full frame and in the windows |
| how things arrive, leave and join: the scan, the particle typing, the rolling numbers, the hard cut on a word, the trip into the desk and back | the accent colours, the tint of the glass, the blurred picture behind everything |
| the creator in the bottom right corner, in the same box, from the first second | the words, the prompts, the numbers, the files |
| their own voice, calm and plain, a little unscripted | the order of the steps that really happened |

#### What makes these films work

1. **Only what happened.** Every claim, prompt, number and file comes from the project's record, with a source. The viewer can do it too because it was really done.
2. **The real thing, moving, from the first frame.** Pages, games and apps are captured live at 4K60. Type-only scenes stay under 3 % of the film.
3. **Cause, then effect.** The real prompt is typed over the thing, sent, and the thing changes. This one scene type carries a quarter of the film.
4. **One clock.** Every cut, label and number lands on a spoken word. Change a line, and the picture follows.
5. **Calm.** One subject, one move, one highlight at a time. Real margins. A new picture every 4 to 7 seconds, and nothing ever frozen.

#### Before you start: ask once, in one message

Offer the default in brackets and go ahead on it if they don't mind. Write the answers at the top of `LEDGER.md` in the film folder, in their words.

1. **The project** and where its record is: folder, repo, chat threads, exports [the folder you were given].
2. **Who it is for and the one thing they should take away** [designers and builders who use AI; one sentence you propose].
3. **Length** [20 to 30 minutes] and whether a course or short will be cut from it.
4. **The voice**: their own cloned voice or their recording [the one they used last time]. A computer voice is only for your own timing tests: nobody else ever hears it, not even in a one-minute sample.
5. **On camera**: their AI twin or their footage [the same one as last time, 25 to 30 % of the film, on screen from the first seconds].
6. **Sponsor**, if any: what must be said, what must not, the link, the dates. Never put a brief or a fee in any file that leaves their machine.
7. **Names that must never be readable or said**: references, clients, people, unreleased work.
8. **Money**: what may be spent, and that every paid run is priced first and waits for a yes. [nothing paid without a yes]

**Your own defaults.** If there is a `private/` folder beside this file, read its `README.md` first: the creator's voice, twin, accounts, house rules and spending limits live there, and they win over the defaults above. It is for this machine only and is never published. No such folder? After the first film, offer to write one, so nobody has to answer twice.

Price the voice and the camera clips of the **first minute** in that same message: it is small (a minute of cloned voice is cents, a minute of twin a few dollars) and the first thing they see must already sound and look like them. Until the yes comes, build on the draft voice and show nothing.

#### The workflow

Work in a new folder anywhere outside the project; nothing is ever written in the project's own. `S` is this skill's folder.

```bash
cp -R "$S/starter" my-film && cd my-film        # the film: engine, tools, sounds, one sample chapter
npm i && npx playwright install chromium        # needs node 20+ and ffmpeg; whisper-cpp is optional and worth it
```

| # | Do | With | Read first | Stop when |
|---|---|---|---|---|
| 1 | Gather the history | `node "$S/the upstream file history.mjs" ../project --out facts` | `the upstream file history.md` | `facts/00-facts.md` has no empty line in its last section, and they have seen the list of what is missing |
| 2 | Colour it, choose the shape | `node tools/look.mjs …` | `the upstream file adapt.md` | `PLAN.md`: the takeaway, chapters as questions with minutes, the demo of each one |
| 3 | Write the script | `script.md` | `the upstream file script-and-voice.md` | every claim checked against the facts by a second reader |
| 4 | Their voice, then the clock | takes in `voice/takes/`, `node tools/voice.mjs check`, `join` | same | every take says its words; they have heard one line and said yes |
| 5 | Capture the real thing | `node tools/serve.mjs ../project`, `node tools/capture.mjs takes/x.mjs` | `the upstream file captures.md` | 40 to 60 distinct takes for 30 minutes, 12 for a first chapter |
| 6 | Build the scenes | `chapters/ch-a.js` … | `the upstream file scenes.md`, then each builder in `the upstream file scene-types.md` as you use it | `anchors` 0, `probe` 0, and you have looked at a contact sheet of every 2 seconds |
| 7 | The person on camera, 3D shots | | `the upstream file camera.md`, `the upstream file blender.md` | each test approved before its batch |
| 8 | Sound and music | `node tools/sound.mjs` | `the upstream file sound.md` | heard on a one-minute stretch first |
| 9 | Render, mix, check | `render.mjs`, `mix.mjs`, `check.mjs` | `the upstream file render-and-checks.md` | every line of `check` reads ok |
| 10 | Hand over, take notes, next cut | | `the upstream file lessons.md` | they say it is done |
| 11 | Release, only on their word | | `the upstream file release.md` | read back after it is public |

Read each file when its step comes. `scene-types.md` and `lessons.md` are for looking things up: a scene by its number, the lessons of the step you are on. No npm? Set `FILM_PLAYWRIGHT` to the `package.json` of any project that has Playwright.

Make **the first minute first**, in their voice, with them on camera, all the way to a rendered file. Put a frame of it beside Saltmere's same scene (`the upstream file saltmere.md` has the times). If it looks like another film, fix it before you show it. Every later chapter is cheaper after their first notes. Expect 10 to 15 cuts on a 30-minute film: each scene renders to its own file, so a note on one scene costs minutes.

#### How a scene is written

```js
// chapters/ch-b.js — every time is a phrase the voice says, never a number of seconds
K.prompt('b-fire', {
  from: 'the first real prompt',                       // the scene starts here and lasts until the next one
  chapter: 'b', url: 'ashfall.html', media: 'campBefore',
  prompts: [{ text: 'Make the fire warmer.', at: 'make the fire', send: 'and then', n: 'prompt 12', date: '4 Sep', result: 'campWarm' }],
  chips: [['it changed the light', 'one line,', 'one change']],
});
```

The builders are Saltmere's own scenes: `hook objects lines desk stack who steps chapter demo numbers recap end` (the result and the story), `prompt agent dialog code files` (the work), `grid pair compare dodont site wall marks values timing settings sharp live` (choices and teaching). `the upstream file scenes.md` says which one a sentence needs, and what to build by hand when none fits. Media keys come from `media.json` (`node tools/media.mjs` cuts them).

Look at your work the way the viewer will: `film.html?controls` in a browser, then `node tools/stills.mjs --every 2 --dpr 1 --cols 6`, and read every frame of the sheet. If you cannot tell what a frame is about with the sound off, the scene is not done.

#### Checks before anyone sees it

```bash
node tools/anchors.mjs                 # every phrase is said, every picture exists
node tools/probe.mjs                   # margins, safe area, small text, overlaps, soft pictures, anything over the person
nice -n 15 node tools/render.mjs --chapter a --jobs 2
node tools/sound.mjs && node tools/mix.mjs --chapter a --out out/chapter-a.mp4 && node tools/check.mjs out/chapter-a.mp4 --phone
```

Run **all** of them again after every fix: sharpening a picture can freeze it, and moving a window can cut a heading. Then have someone who did not build it read the contact sheet and play the file. Say plainly what nobody watched or heard.

#### Rules that are never worth breaking

- A prompt on screen is a prompt that was typed, word for word. Cut with "…", never reword. If no prompts exist, call the notes what they are.
- Nothing is drawn larger than its own pixels at 4K. Re-record closer instead.
- Real logos from the maker's own site, or just the name. No invented numbers, screens, reviews or results.
- The person's face is never retouched, warped, graded or covered.
- Other people's work: a first screen with its address, never a whole page as a picture, never something that copies a reference.
- Scan for keys, names, addresses and private paths in prompts, terminals, sidebars and file lists before recording, not after.
- Price every paid run, wait for a typed yes, and log it. Publishing anything is its own yes.
- Never fall back quietly. A missing picture stops the render.

#### Working on a shared machine, with helpers

One owner per chapter file, a short written brief each, and nobody edits `engine/` but you. Check the load before a render, run it under `nice -n 15` with 2 jobs, and send a full film to a rented GPU (`starter/pod/README.md`). Long jobs run detached and write their last line to a log; wait for that line. Keep `LEDGER.md`: every note in their words, every spend, every delivery, newest last, so any session can take over.

#### Files

| Path | What |
|---|---|
| `the upstream file history.mjs` | a project's prompts, commits, assets and code as a sourced record |
| `starter/` | the film: `engine/`, `tools/`, `sounds/`, `pod/`, a sample chapter |
| `the upstream file history.md` | reading a history, the facts file, what to do when parts are missing |
| `the upstream file adapt.md` | the look from the project; chapters and demos for a page, a game, an app, 3D work, a library |
| `the upstream file script-and-voice.md` | the script's shape and words, takes, cloned voices, changing a line later |
| `the upstream file captures.md` | recording pages, games, apps and sites at 4K60 |
| `the upstream file scenes.md` | which scene a line needs, what all scenes share, transitions, rhythm, the first and last minute |
| `the upstream file scene-types.md` | every builder: when to use it, its exact places and times, a call to copy |
| `the upstream file look-and-motion.md` | type, colour, glass, layout, easing, transitions, highlights, zooms |
| `the upstream file camera.md` · `blender.md` · `sound.md` | the person on camera, 3D shots, effects and music |
| `the upstream file render-and-checks.md` · `release.md` | render, mix, every check, delivery; the YouTube release |
| `the upstream file lessons.md` | what went wrong and how it was fixed |
| `the upstream file saltmere.md` | the worked example: its chapters, numbers and prompts |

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

Adapted from MengTo/Skills, file agent-skills/video-editing/project-to-tutorial-film/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
