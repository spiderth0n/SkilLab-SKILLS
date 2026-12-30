---
name: midi-integration
description: Web MIDI API — device discovery, note mapping, keyboard-to-instrument integration for SPC playback. Use when the user needs a web MIDI API — device discovery, note mapping, keyboard-to-instrument integration for SPC playback.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/midi-integration
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Midi Integration

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/midi-integration) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a web MIDI API — device discovery, note mapping, keyboard-to-instrument integration for SPC playback.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### MIDI Integration

Use this skill when implementing MIDI input for instrument interaction features.

#### Web MIDI API

```typescript
const midi = await navigator.requestMIDIAccess();
// midi.inputs: Map of MIDIInput devices
// midi.outputs: Map of MIDIOutput devices (not needed for input-only)

midi.onstatechange = (e) => {
  // Device connected/disconnected
};

for (const input of midi.inputs.values()) {
  input.onmidimessage = (msg) => {
    const [status, note, velocity] = msg.data;
    // status: 0x90 = note on, 0x80 = note off (channel 1)
    // note: 0-127 (60 = middle C)
    // velocity: 0-127 (0 on note-on = note off)
  };
}
```

#### Browser Support

- Chrome/Edge: full support.
- Firefox: behind a flag (`dom.webmidi.enabled`), requires secure context.
- Safari: not supported as of 2024.
- Always feature-detect: `if ('requestMIDIAccess' in navigator)`.
- MIDI is a progressive enhancement — the app must work fully without it.

#### MIDI Messages (relevant subset)

| Status    | Type           | Data              |
| --------- | -------------- | ----------------- |
| 0x80-0x8F | Note Off       | note, velocity    |
| 0x90-0x9F | Note On        | note, velocity    |
| 0xB0-0xBF | Control Change | controller, value |
| 0xE0-0xEF | Pitch Bend     | LSB, MSB          |

Channel is encoded in the lower nibble (0x90 = note on channel 1, 0x91 = channel 2).

#### Note Mapping for SPC

The SNES S-DSP uses BRR samples at specific pitches. Map MIDI notes to DSP pitch values:

- Extract the base pitch from the instrument's source data.
- Calculate pitch ratio: `2^((midiNote - baseNote) / 12)`.
- Set DSP pitch register accordingly.
- Velocity maps to DSP envelope or volume.

#### Latency

- MIDI hardware latency is typically <1ms.
- Audio latency (AudioWorklet buffer) adds 3-10ms.
- Total round-trip should be <20ms for responsive feel.
- If latency is too high, reduce AudioContext buffer size.

#### UI Integration

- Show a MIDI indicator when a device is connected.
- Allow users to select which MIDI input to use (if multiple).
- Map MIDI CC to controls (e.g., CC7 = volume, CC1 = modulation).
- Provide a virtual on-screen keyboard as a fallback when no MIDI device is available.

#### Error Handling

- `requestMIDIAccess()` may throw `SecurityError` if not in a secure context.
- Handle device disconnection gracefully — don't crash if a device is unplugged mid-session.
- If permission is denied, inform the user and fall back to keyboard input.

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

Adapted from kabaka/spc-player, file .github/skills/midi-integration/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
