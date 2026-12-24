---
name: beat-map
description: Read a song with librosa and get the cut grid for a motion graphic or edit - true tempo, beats, downbeats (bar starts), accent onsets, loudness per bar, drops, breaks and section changes - as JSON plus a short summary. Use it before cutting any video to music, picking where a film should start (the drop) and end (a break), placing hits and sound effects on real transients, or checking a track's BPM, even when the user only says 'cut it to the beat' or 'where's the drop'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, neochatai-super-motion-kit, neochatai-super-motion-kit
  tier: handy
  category: neochatai-super-motion-kit
  origin: imported
  source_url: https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/beat-map
  source_license: MIT
  source_author: Super-Motion-Kit contributors
---

# Beat Map

> Discovered in NEOCHATAI/Super-Motion-Kit skill, imported from [NEOCHATAI/Super-Motion-Kit](https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/beat-map) (MIT, by Super-Motion-Kit contributors) and normalised for SkilLab.

## When to use

- Use it before cutting any video to music, picking where a film should start (the drop) and end (a break), placing hits and sound effects on real transients, or checking a track's BPM, even when the user only says "cut it to the beat".
- Not for: requests outside discovered in neochatai/super-motion-kit. Say so and suggest a better-suited skill.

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

### beat-map (librosa)

One command, on any audio or video file:

```
<workspace>/.venv/Scripts/python.exe (macOS and Linux: .venv/bin/python) <this skill folder>/the upstream file beatmap.py <song> [--bpm-hint 130] [--out x.beatmap.json]
```

`install.ps1` creates that `.venv` with librosa in it.

It writes `<song>.beatmap.json` next to the song (or `--out`) and prints tempo, bar length, the first downbeat, drops, quiet bars and section starts.

#### How to use the result
- **Grid:** `bar` and `first_downbeat` give `b(n) = first_downbeat + n * bar`. Snap every cut to `downbeats`, every hit to `beats`, small accents to `onsets`.
- **Where to start the film:** 1–2 bars before a `drop` with `loud_bars_after` ≥ 6, so the hook lands on the drop inside the first 2 s. Never open on a long intro.
- **Where to end:** on a `breaks` bar or a `sections` boundary, so the end card sits on a natural change.
- **BPM sanity:** if the tracker halves or doubles the tempo, rerun with `--bpm-hint`. When the launch-film skill's `fit-tempo.mjs` is in play, compare: the two should agree within ~0.2 BPM; trust whichever lines up with the kick on a waveform.
- Sound effects go on `beats`/`onsets` that also carry a visual hit, never on their own.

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

Adapted from NEOCHATAI/Super-Motion-Kit, file skills/beat-map/SKILL.md, at commit ad1082769013. Licence: MIT. Copyright Super-Motion-Kit contributors. See LICENSE.txt or the repo's licenses/ folder.
