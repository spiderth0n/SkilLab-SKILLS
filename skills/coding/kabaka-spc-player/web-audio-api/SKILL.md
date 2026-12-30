---
name: web-audio-api
description: Web Audio API — AudioContext, AudioWorklet, real-time audio graph construction and management. Use when the user needs a web Audio API — AudioContext, AudioWorklet, real-time audio graph construction and management.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/web-audio-api
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Web Audio API

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/web-audio-api) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a web Audio API — AudioContext, AudioWorklet, real-time audio graph construction and management.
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

### Web Audio API

Use this skill when building the audio playback pipeline, implementing AudioWorklet processors, or managing audio routing.

#### Core Concepts

- **AudioContext**: main entry point. One per application. Manages the audio graph and hardware output.
- **AudioNode**: processing unit in the graph. Connect nodes together: source → processing → destination.
- **AudioWorklet**: custom audio processing on the audio thread. Replaces deprecated ScriptProcessorNode.
- **AudioParam**: automatable parameters (gain, frequency). Can be set or ramped over time.

#### AudioContext Lifecycle

```typescript
// Must be created/resumed after a user gesture (browser autoplay policy)
const ctx = new AudioContext({ sampleRate: 48000 });
// ctx.state: 'suspended' | 'running' | 'closed'
await ctx.resume(); // after user gesture
```

- Always handle the suspended state. Show a "Click to play" prompt if needed.
- Set sample rate explicitly to avoid resampling surprises.
- Only one AudioContext is needed. Reuse it.

#### AudioWorklet Pattern

Register a processor module, then instantiate it as a node:

```typescript
// Main thread
await ctx.audioWorklet.addModule('spc-processor.js');
const node = new AudioWorkletNode(ctx, 'spc-processor');
node.connect(ctx.destination);

// Send commands via port
node.port.postMessage({ type: 'load', data: spcBuffer });
```

```typescript
// spc-processor.js (runs on audio thread)
class SpcProcessor extends AudioWorkletProcessor {
  process(inputs, outputs, parameters) {
    const output = outputs[0];
    // Fill output[0] (left) and output[1] (right) with 128 samples each
    // Return true to keep processing, false to stop
    return true;
  }
}
registerProcessor('spc-processor', SpcProcessor);
```

#### Key Rules

- **128-frame quantum**: `process()` is called with exactly 128 frames per channel.
- **No allocations**: avoid creating objects/arrays in `process()`. Pre-allocate buffers.
- **No DOM access**: the audio thread has no access to DOM, fetch, or most Web APIs.
- **No blocking**: never block in `process()`. If data isn't ready, output silence.
- **MessagePort**: use `this.port` for communication between main thread and processor.
- **SharedArrayBuffer**: for high-performance data sharing (requires COOP/COEP headers).

#### Audio Graph for SPC Player

```
SpcWorkletNode → GainNode (master volume) → AnalyserNode → ctx.destination
                                          ↘ (optional) MediaStreamDestination (for recording)
```

- GainNode for volume control. Use `gain.setValueAtTime()` for click-free changes.
- AnalyserNode for visualization (FFT data, waveform).
- MediaStreamDestination for capturing output as a stream.

#### WASM in AudioWorklet

- Import WASM module inside the worklet processor.
- Use `WebAssembly.instantiate()` with a pre-compiled module passed via MessagePort.
- WASM memory is the emulator state; output samples directly from WASM to the output buffer.

#### Error Handling

- Listen for `processorerror` event on AudioWorkletNode.
- Handle AudioContext state changes (`statechange` event).
- Gracefully handle `NotAllowedError` when autoplay policy blocks audio.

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

Adapted from kabaka/spc-player, file .github/skills/web-audio-api/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
