---
name: api-design
description: Internal API contract design, type-safe interfaces, and worker/WASM message protocols. Use when the user needs a internal API contract design, type-safe interfaces, and worker/WASM message protocols.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/api-design
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# API Design

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/api-design) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a internal API contract design, type-safe interfaces, and worker/WASM message protocols.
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

### API Design

Use this skill when defining interfaces between modules, worker message protocols, or WASM interop boundaries.

#### Principles

- **Minimal surface**: expose only what consumers need.
- **Type-safe boundaries**: no `any` at API boundaries. Use discriminated unions for messages.
- **Immutable data**: prefer readonly types at boundaries.
- **Explicit errors**: use Result types or discriminated unions for expected failures.
- **Serializable messages**: worker/AudioWorklet messages must be structured-clone-safe.

#### Worker Message Protocol

Messages between main thread and workers/AudioWorklet use a discriminated union:

```typescript
type MainToWorker =
  | { type: 'load'; spcData: ArrayBuffer }
  | { type: 'play'; startSample?: number }
  | { type: 'pause' }
  | { type: 'set-voice-mask'; mask: number }
  | { type: 'set-speed'; factor: number };

type WorkerToMain =
  | { type: 'ready' }
  | { type: 'position'; sample: number }
  | { type: 'error'; message: string; code: string }
  | { type: 'metadata'; tags: SpcMetadata };
```

- Every message has a `type` discriminator.
- Protocol versioning: include a `version` field in the initial handshake.
- Use `Transferable` for large buffers (ArrayBuffer) to avoid copies.

#### WASM Interop

- Export only the functions JS needs to call.
- Use typed views (`Float32Array`, `Int16Array`) over WASM linear memory.
- Document memory layout: who allocates, who frees, what alignment.
- Keep the interop layer thin — logic lives in WASM or JS, not in the bridge.

#### Storage API

- IndexedDB access goes through a typed service layer.
- Operations return `Promise<Result<T, StorageError>>` or equivalent.
- Schema version is explicit. Migrations run on open.
- Transactions are scoped to the minimum necessary stores.

#### Rules

- Define interfaces before implementation.
- Changes to public APIs require review from the api-designer.
- Breaking changes to message protocols require a version bump and migration path.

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

Adapted from kabaka/spc-player, file .github/skills/api-design/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
