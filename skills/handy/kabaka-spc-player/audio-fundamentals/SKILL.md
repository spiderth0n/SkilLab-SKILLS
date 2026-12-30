---
name: audio-fundamentals
description: PCM audio concepts, sample rates, bit depth, dithering, resampling, and digital audio theory. Use when the user needs a pCM audio concepts, sample rates, bit depth, dithering, resampling, and digital audio theory.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/audio-fundamentals
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Audio Fundamentals

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/audio-fundamentals) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a pCM audio concepts, sample rates, bit depth, dithering, resampling, and digital audio theory.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Audio Fundamentals

Use this skill when working with audio data, sample rate conversion, bit depth, or audio quality decisions.

#### PCM Audio

- Audio is represented as a sequence of amplitude samples at a fixed rate.
- Sample rate: number of samples per second (Hz). Higher = more bandwidth.
- Bit depth: precision of each sample. Higher = more dynamic range.
- Channels: mono (1), stereo (2).

#### Key Sample Rates

| Rate      | Use                             |
| --------- | ------------------------------- |
| 32,000 Hz | SNES DSP native output          |
| 44,100 Hz | CD quality, common web default  |
| 48,000 Hz | DVD, most modern audio hardware |
| 96,000 Hz | High-resolution audio           |

#### Resampling

Converting from 32 kHz (native) to output rate (44.1/48 kHz) requires interpolation.

- **Nearest-neighbor**: fast, poor quality (aliasing).
- **Linear**: fast, acceptable quality.
- **Sinc interpolation**: high quality, more CPU. Variants include windowed sinc (Lanczos, Kaiser).
- **Polyphase filter**: efficient implementation of sinc for fixed-ratio conversion.

For SPC Player: use at least linear for real-time, sinc for export.

#### Bit Depth

- S-DSP produces 16-bit signed integer samples.
- Web Audio API uses 32-bit float internally.
- Export formats: 16-bit int (WAV/FLAC standard), 24-bit int (high quality), 32-bit float.
- Converting 16-bit int to float: divide by 32768.0.

#### Dithering

When reducing bit depth (e.g., float to 16-bit for export), add dithering to avoid quantization distortion. TPDF (Triangular Probability Density Function) dithering is standard.

#### Clipping

- Samples must stay within [-1.0, 1.0] (float) or [-32768, 32767] (16-bit int).
- Hard clipping introduces distortion. Normalize or soft-clip if levels exceed range.
- S-DSP can produce samples that overflow — emulate hardware clipping behavior.

#### Latency

- Audio latency = buffer size / sample rate.
- Smaller buffers = lower latency but higher CPU cost and risk of underrun (glitches).
- Target: 256–512 samples at 48 kHz = 5–10ms.
- AudioWorklet processes 128 frames at a time by default.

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

Adapted from kabaka/spc-player, file .github/skills/audio-fundamentals/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
