---
name: dark-light-mode
description: Theme switching implementation, CSS custom properties, system preference detection, and persistence. Use when the user needs a theme switching implementation, CSS custom properties, system preference detection, and persistence.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/dark-light-mode
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Dark Light Mode

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/dark-light-mode) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a theme switching implementation, CSS custom properties, system preference detection, and persistence.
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

### Dark and Light Mode

Use this skill when implementing or reviewing theme switching, system preference detection, or theme persistence.

#### System Preference Detection

```typescript
const prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
```

- Default to system preference on first visit.
- User override persists to IndexedDB.
- Listen for system changes and update if user hasn't set a manual preference.

#### Implementation

##### CSS Custom Properties

Define all colors as CSS custom properties. Switch themes by changing the root attribute:

```css
:root,
[data-theme='light'] {
  --color-bg: var(--light-bg);
  --color-text: var(--light-text);
}

[data-theme='dark'] {
  --color-bg: var(--dark-bg);
  --color-text: var(--dark-text);
}
```

##### Theme Toggle

- Use `data-theme` attribute on `<html>` element.
- Three states: light, dark, system (auto).
- UI shows current effective theme and allows override.
- Transition between themes smoothly (short CSS transition on `background-color` and `color`).

##### Persistence

- Store user preference in IndexedDB (not localStorage for consistency with other data).
- On app start: check stored preference → apply. If none, detect system preference.
- Preference key: `theme` with values `'light' | 'dark' | 'system'`.

#### Contrast Verification

- Verify contrast meets WCAG AA in both themes.
- Test with various system display settings (night mode, high contrast).
- Test on both OLED (true black) and LCD (not-quite-black) screens.

#### Transition

- Apply a brief CSS transition (`150ms ease-in-out`) for theme changes.
- Respect `prefers-reduced-motion`: disable transition when set.
- Don't flash the wrong theme on load (apply theme before first paint).

#### Testing

- E2E tests should cover theme switching.
- Visual regression tests for both themes.
- Verify no elements are invisible or unreadable in either theme.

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

Adapted from kabaka/spc-player, file .github/skills/dark-light-mode/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
