---
name: audio-codecs
description: Browser-compatible audio encoding — WAV, FLAC, OGG Vorbis, MP3 — for SPC export functionality. Use when the user needs a browser-compatible audio encoding — WAV, FLAC, OGG Vorbis, MP3 — for SPC export functionality.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/audio-codecs
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Audio Codecs

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/audio-codecs) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a browser-compatible audio encoding — WAV, FLAC, OGG Vorbis, MP3 — for SPC export functionality.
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

### Audio Codecs

Use this skill when implementing SPC-to-audio export features.

#### Export Format Matrix

| Format     | Container | Lossy | Browser Encode | File Size | Metadata        |
| ---------- | --------- | ----- | -------------- | --------- | --------------- |
| WAV        | RIFF      | No    | Native (easy)  | Large     | Minimal         |
| FLAC       | FLAC/OGG  | No    | Library needed | Medium    | Vorbis comments |
| OGG Vorbis | OGG       | Yes   | Library needed | Small     | Vorbis comments |
| MP3        | MP3       | Yes   | Library needed | Small     | ID3v2           |

#### WAV Encoding

WAV is the simplest to encode — just write a RIFF header + raw PCM data.

```
RIFF header (44 bytes):
  "RIFF" + file size + "WAVE"
  "fmt " + 16 + format(1=PCM) + channels + sampleRate + byteRate + blockAlign + bitsPerSample
  "data" + data size + raw PCM samples (little-endian)
```

- Always use little-endian byte order.
- 16-bit PCM is the standard choice.
- No external libraries needed.

#### FLAC Encoding

- Use a WASM-compiled FLAC encoder (e.g., libFLAC compiled to WASM).
- Compression levels 0–8; level 5 is a good default (balanced speed/size).
- Supports Vorbis comment metadata for embedding track info.

#### OGG Vorbis Encoding

- Use a WASM-compiled libvorbis or pure JS implementation.
- Quality settings: -1 to 10. Quality 6 (~192kbps) is a good default.
- Supports Vorbis comment metadata natively.

#### MP3 Encoding

- Use a WASM-compiled LAME encoder.
- VBR quality 0–9 (0 = best). V2 (~190kbps) is a good default.
- ID3v2 tags for metadata.
- Note: MP3 patents have expired; no licensing concerns.

#### Implementation Pattern

1. Render SPC audio to a PCM buffer (Float32Array or Int16Array).
2. Pass buffer to the selected encoder.
3. Collect encoded output as a Blob.
4. Trigger download via `URL.createObjectURL()` + `<a download>`.

#### Metadata to Include

- Title (from ID666/xid6 tag)
- Artist / Game
- Duration
- Dumper info
- Comment: "Exported by SPC Player"

#### Performance

- Encoding can be CPU-intensive. Run in a Web Worker to avoid blocking the main thread.
- Show progress for long renders.
- Allow cancellation of in-progress exports.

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

Adapted from kabaka/spc-player, file .github/skills/audio-codecs/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
