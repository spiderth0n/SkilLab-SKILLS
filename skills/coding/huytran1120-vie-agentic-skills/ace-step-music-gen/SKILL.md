---
name: ace-step-music-gen
description: Generate local full-length music and instrumental backing tracks from prompts and lyrics using ACE-Step 1.5 (MIT). Covers uv setup, VRAM tiering (2B vs XL 4B DiT), Gradio UI/API launch, plus selection guidance for YuE (Apache-2.0) and Sonic Pi. Use when the user needs a generate local full-length music and instrumental backing tracks from prompts and lyrics using ACE-Step 1.5 (MIT).
license: MIT
metadata:
  version: 1.0.0
  tags: coding, huytran1120-vie-agentic-skills, huytran1120-vie-agentic-skills
  tier: coding
  category: huytran1120-vie-agentic-skills
  origin: imported
  source_url: https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/ace-step-music-gen
  source_license: MIT
  source_author: Huy Tran (https://github.com/huytran1120)
---

# Ace Step Music Gen

> Discovered in huytran1120/vie-agentic-skills skill, imported from [huytran1120/vie-agentic-skills](https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/ace-step-music-gen) (MIT, by Huy Tran (https://github.com/huytran1120)) and normalised for SkilLab.

## When to use

- Use when the user needs a generate local full-length music and instrumental backing tracks from prompts and lyrics using ACE-Step 1.5 (MIT).
- Not for: requests outside discovered in huytran1120/vie-agentic-skills. Say so and suggest a better-suited skill.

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

### ACE-Step 1.5 — Local Music Generation Studio

This is an independently authored MIT runbook for generating complete songs, vocal tracks, and instrumental background music locally using **ACE-Step 1.5** (`ACE-Music/ACE-Step-1.5`, MIT License), plus routing notes for **YuE** and **Sonic Pi**.

---

#### 1. Architecture & Requirements

ACE-Step 1.5 pairs a Language Model planner (which turns brief queries into structured song metadata, style tags, and lyrics) with a DiT decoder supporting **2B** and **XL (4B)** model families.

- **Python:** `3.11–3.12` (ROCm on Windows requires Python `3.12`).
- **Backends:** CUDA GPU recommended; also supports Apple Silicon MPS, AMD ROCm, Intel XPU, and CPU.
- **LoRA fine-tuning:** Supported via the Gradio UI (upstream notes ~8 songs in ~1 hour on a 12 GB RTX 3090).

---

#### 2. Installing & Launching ACE-Step 1.5

Inside your cloned `ACE-Step-1.5` directory:

```bash
# 1. Install dependencies into the project environment
uv sync

# 2. Launch the Gradio UI (auto-downloads selected models on first run)
uv run acestep

# 3. Or launch the local REST API server
uv run acestep-api
```

Create a `.env` file in the repo root to persist custom model choices, ports, and runtime flags across updates. Windows and macOS portable archives are also linked from the upstream project README.

---

#### 3. Model Selection by GPU VRAM (Upstream Guidance)

| Hardware / VRAM | Recommended DiT | Weight Footprint | Notes |
| :--- | :--- | :--- | :--- |
| **>= 24 GB VRAM** | XL `sft` (4B) or `xl-base` (extract/lego/complete) | ~9 GB weights (+ `acestep-5Hz-lm-4B` w/ `vllm`) | Best audio quality; fits without offloading |
| **12–23 GB VRAM** | XL (4B) with offloading, or 2B DiT | ~9 GB (XL) / ~4.7 GB (2B) | Gradio UI auto-selects offloading & quantization |
| **< 12 GB VRAM / MPS / CPU** | 2B DiT | ~4.7 GB weights | Faster iteration; let tier-aware UI defaults apply |

---

#### 4. Companion Open-Source Music Engines

| Tool / Repo | License | When to Use |
| :--- | :--- | :--- |
| **ACE-Step 1.5** (`ACE-Music/ACE-Step-1.5`) | MIT | Fast default for commercial-grade local tracks, stems, and background beds |
| **YuE** (`multimodal-art-projection/YuE`) | Apache-2.0 | Lyrics-to-full-song generation with vocals and instruments (check upstream branch for v1 vs current) |
| **Sonic Pi** (`sonic-pi-net/sonic-pi`) | Custom / multi-form (check LICENSE) | Deterministic live-coded synth loops, algorithmic beats, and MIDI-driven cues |

---

#### 5. Video Backing Track Checklist

1. **Request instrumental beds when voiceover is present:** Avoid competing lead vocals behind narration unless ducking aggressively.
2. **Match BPM and mood to pacing:** Upbeat tutorials (`100–120 BPM`), calm explainers (`75–95 BPM`), energetic shorts (`120–135 BPM`).
3. **Export dry WAV stem (`02_music.wav`):** Keep music separate from voiceover (`01_voice.wav`) and sound effects (`03_sfx.wav`) so `pedalboard-audio-mastering` and `ffmpeg-skill` can duck music cleanly beneath speech.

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

Adapted from huytran1120/vie-agentic-skills, file skills/ace-step-music-gen/SKILL.md, at commit 51a20b930e2a. Licence: MIT. Copyright Huy Tran (https://github.com/huytran1120). See LICENSE.txt or the repo's licenses/ folder.
