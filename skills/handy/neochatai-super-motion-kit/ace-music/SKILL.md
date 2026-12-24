---
name: ace-music
description: Generate an original instrumental music bed for a film from a text prompt with ACE-Step 1.5 running locally on the GPU (2B turbo model, MIT licence), with the duration matched to the cut. Use whenever a video, explainer, reel or motion graphic needs its own music (documentary jazz, playful classical, café jazz, cinematic underscore, lo-fi), when stock or synthesized music sounds wrong for the style, or when someone says 'score it', 'new music', 'make a bed for this' or 're-score'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, neochatai-super-motion-kit, neochatai-super-motion-kit
  tier: handy
  category: neochatai-super-motion-kit
  origin: imported
  source_url: https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/ace-music
  source_license: MIT
  source_author: Super-Motion-Kit contributors
---

# Ace Music

> Discovered in NEOCHATAI/Super-Motion-Kit skill, imported from [NEOCHATAI/Super-Motion-Kit](https://github.com/NEOCHATAI/Super-Motion-Kit/tree/ad10827690139a56b3f5f3d860a4b334ee6a16b3/skills/ace-music) (MIT, by Super-Motion-Kit contributors) and normalised for SkilLab.

## When to use

- Use when a video, explainer, reel or motion graphic needs its own music (documentary jazz, playful classical, café jazz, cinematic underscore, lo-fi, etc.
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

### ace-music

Local text-to-music with ACE-Step 1.5. Instrumental only, original output, free for commercial use
(code MIT; checkpoints `ACE-Step/Ace-Step1.5` and `ACE-Step/acestep-5Hz-lm-0.6B` are MIT and ungated, checked 2026-12-08).

#### Run

```
python <this skill folder>/gen.py "<prompt>" --duration <seconds> --seed <int> --out <file.wav>
```

- `--duration`: length of the cut plus 4-6 s of spare tail, so the edit can land the music's own ending on the last frame.
- `--seed`: fixed seed = reproducible. Try 3 seeds or 3 prompts and pick by ear.
- `--bpm 96`, `--key "D minor"`: optional; otherwise the 5 Hz LM plans them.
- `--no-lm`: DiT only (faster, less musical structure). `--batch 3` writes `out_1.wav..out_3.wav` from consecutive seeds.
- The script re-launches itself inside the ACE-Step venv (`KIT_ACE_STEP_DIR`) and keeps caches inside the workspace. ACE-Step must be set up once (see the kit README).

Speed measured on an RTX 3070 (8 GB): model load 105-160 s per call (DiT + 0.6B LM, CPU offload), then about 60-80 s to generate 70-90 s of audio. Use `--batch` to pay the load once for several seeds.

#### Prompts that work

Write it like a tag list: genre, instruments, mood, tempo feel, use. Always say "instrumental".
- Documentary jazz: "instrumental documentary explainer jazz, curious walking upright bass, brushed drums, muted trumpet, light piano, witty, clean studio recording"
- Playful classical: "instrumental playful chamber music, pizzicato strings, piano, clarinet melody, curious and mischievous documentary underscore"
- Café jazz: "instrumental Italian cafe jazz, swing acoustic guitar, upright bass, brushed drums, light accordion and mandolin accents, warm, tasteful"

#### After generating

1. Measure: integrated loudness, spectral centroid, onset density (busy beds fight the voice), and check there is no vocal.
2. Map the beats with the `beat-map` skill, then place hits and cuts on downbeats. Trim or loop on a downbeat with a short crossfade.
3. For narrated films keep ONE continuous bed at a constant level about 19 LU under the voice: no ducking, no cuts (see the PLAYBOOK).

#### Limits

- 8 GB VRAM: use the 2B turbo DiT and the 0.6B LM (pt backend, CPU offload). Never the XL models.
- Long durations (> 3 min) need more VRAM and time; generate sections instead.
- Generated music can drift from the prompt; always listen, keep all candidates.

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

Adapted from NEOCHATAI/Super-Motion-Kit, file skills/ace-music/SKILL.md, at commit ad1082769013. Licence: MIT. Copyright Super-Motion-Kit contributors. See LICENSE.txt or the repo's licenses/ folder.
