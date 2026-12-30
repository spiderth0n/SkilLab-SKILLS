---
name: react-typescript
description: React and TypeScript patterns, hooks, component design, and state management conventions. Use when the user needs a react and TypeScript patterns, hooks, component design, and state management conventions.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/react-typescript
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# React Typescript

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/react-typescript) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a react and TypeScript patterns, hooks, component design, and state management conventions.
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

### React + TypeScript

Use this skill when building or reviewing React components with TypeScript. Use Context7 to look up current React and TypeScript documentation when dealing with complex patterns or recent API changes.

#### Component Patterns

##### Function Components

All components are function components. No class components.

```tsx
export function TrackList({ tracks, onMute }: TrackListProps) {
  // component logic
}
```

- Named exports, no default exports.
- Props interface named `{Component}Props`.
- Destructure props in the parameter list.
- Return JSX directly or `null`. Never return `undefined`.

##### Hooks

- Custom hooks go in `hooks/` (shared) or colocated with the feature.
- Custom hook names start with `use`.
- Hooks must handle cleanup (return cleanup function from `useEffect`).
- Avoid `useEffect` for derived state — use `useMemo` or compute inline.
- Use `useCallback` for handlers passed to child components.

##### State Management

- Local state for component-only concerns.
- Shared state via the chosen state library (Zustand, Jotai, etc.).
- No prop drilling past two levels — lift to shared state or use context.
- Keep state minimal: derive what you can, store only what you must.

#### TypeScript Integration

- Strict mode enabled. No `any` at component boundaries.
- Use `React.ReactNode` for children. Use specific types where possible.
- Event handlers: use React's event types (`React.MouseEvent`, `React.ChangeEvent<HTMLInputElement>`).
- Ref types: `React.RefObject<HTMLElement>` for read-only, `React.MutableRefObject` for mutable.

#### Accessibility

- Use semantic HTML elements (`button`, `nav`, `main`, `section`).
- Add `aria-label` where visual context is missing.
- Manage focus on route changes and modal open/close.
- Test keyboard navigation for every interactive component.

#### Performance

- Use `React.memo` only when profiling shows unnecessary re-renders.
- Lazy-load feature routes with `React.lazy` and `Suspense`.
- Avoid creating objects/arrays in render — memoize or move to module scope.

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

Adapted from kabaka/spc-player, file .github/skills/react-typescript/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
