---
name: file-organization
description: Project structure conventions, module boundaries, and file placement rules. Use when the user needs a project structure conventions, module boundaries, and file placement rules.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/file-organization
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# File Organization

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/file-organization) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a project structure conventions, module boundaries, and file placement rules.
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

### File Organization

Use this skill when creating new files, moving code, or evaluating project structure.

#### Directory Structure

```text
src/
  app/              # App shell, routing, layout, entry point
  components/       # Shared, reusable UI components
  features/         # Feature modules (self-contained vertical slices)
    player/         # Playback controls, transport, speed
    playlist/       # Playlist management
    inspector/      # Metadata viewer, memory viewer
    instrument/     # Instrument performer, MIDI, keyboard
    export/         # Export UI and format selection
    settings/       # User preferences
  core/             # Domain logic: SPC parsing, DSP bridge, format handling
  audio/            # Web Audio integration, AudioWorklet processor
  storage/          # IndexedDB layer, persistence utilities
  midi/             # Web MIDI integration
  workers/          # Web Worker entry points
  wasm/             # WASM module build config and bindings
  utils/            # Pure utility functions (no side effects)
  types/            # Shared TypeScript type definitions
  hooks/            # Shared React hooks (if using React)
  styles/           # Global styles, theme tokens, CSS utilities
```

#### File Placement Rules

- **Feature code** goes in `src/features/{feature}/`. Each feature is a vertical slice: components, hooks, state, tests.
- **Shared components** go in `src/components/` only when used by 2+ features.
- **Domain logic** (SPC parsing, DSP math) goes in `src/core/`. No UI imports.
- **Tests** are colocated: `Component.test.tsx` next to `Component.tsx`.
- **Integration tests** go in `tests/integration/`.
- **E2E tests** go in `tests/e2e/`.
- **Types** shared across modules go in `src/types/`. Feature-local types stay in the feature.

#### Naming Conventions

- Files: `kebab-case.ts` for utilities, `PascalCase.tsx` for React components.
- Directories: `kebab-case`.
- Index files: use `index.ts` only as a public API barrel for a module. Keep them minimal.

#### Import Rules

- Use path aliases (`@/core/...`, `@/components/...`).
- No circular imports. Enforce with ESLint.
- `core/` must not import from `features/` or `components/`.
- `features/` may import from `core/`, `components/`, `hooks/`, `utils/`, `types/`.
- `components/` may import from `hooks/`, `utils/`, `types/`, `styles/`.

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

Adapted from kabaka/spc-player, file .github/skills/file-organization/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
