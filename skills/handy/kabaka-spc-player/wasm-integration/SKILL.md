---
name: wasm-integration
description: WebAssembly build pipeline, memory management, JS interop patterns, and AudioWorklet loading. Use when the user needs a webAssembly build pipeline, memory management, JS interop patterns, and AudioWorklet loading.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/wasm-integration
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Wasm Integration

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/wasm-integration) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a webAssembly build pipeline, memory management, JS interop patterns, and AudioWorklet loading.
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

### WASM Integration

Use this skill when working with the WebAssembly build pipeline, JS-WASM interop, or WASM module loading.

#### Build Pipeline

- Source language (C/C++ or Rust) is compiled to `.wasm` via Emscripten or wasm-pack.
- WASM build step integrates into the main build pipeline (Vite plugin or npm script).
- Output: a `.wasm` binary and a thin JS loader/bindings module.
- CI must build WASM as part of the standard build.

#### Module Loading

##### In Main Thread

```typescript
const module = await WebAssembly.instantiateStreaming(
  fetch('/dsp.wasm'),
  importObject,
);
```

##### In AudioWorklet

AudioWorklet has no `fetch()`. Two options:

1. **Message passing**: main thread fetches the WASM binary, sends `ArrayBuffer` via `postMessage`, worklet compiles from buffer.
2. **Inline**: embed WASM as base64 in the worklet script (increases bundle, avoids message round-trip).

Prefer option 1 for smaller initial load.

#### Memory Management

- WASM linear memory is allocated at instantiation. Size it for 64KB SPC RAM + DSP state + audio buffers.
- Use typed array views (`new Float32Array(memory.buffer, offset, length)`) to read/write.
- Views are invalidated when memory grows — re-create views after `memory.grow()`.
- Allocate audio output buffers in WASM memory for zero-copy transfer to AudioWorklet.

#### Interop Conventions

- Exported WASM functions use C naming (`dsp_init`, `dsp_render`, `dsp_set_voice_mask`).
- JS wrapper provides TypeScript-typed API over raw WASM exports.
- String passing: use `TextEncoder`/`TextDecoder` with WASM memory views (avoid for hot paths).
- Error reporting: WASM sets an error flag; JS checks after each call.

#### Performance

- Minimize JS-WASM boundary crossings on the audio thread.
- Batch operations: render a full buffer of samples per call, not one sample at a time.
- Avoid allocations in the render loop — pre-allocate all buffers.
- Use Context7 to check current WASM best practices and browser support.

#### Cross-Origin Isolation

If using `SharedArrayBuffer` (for shared memory between threads):

- Server must send `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`.
- GitHub Pages supports this via response headers (verify deployment config).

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

Adapted from kabaka/spc-player, file .github/skills/wasm-integration/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
