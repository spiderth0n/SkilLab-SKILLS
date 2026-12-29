---
name: skeleton-loaders
description: Builds skeleton loading states that are pixel-perfect matches of real content. Use this skill whenever adding loading states to components, building skeletons for async data, handling pending loader states in route transitions, or implementing the shimmer animation pattern. Also trigger when the user asks about preventing layout shift during data fhing.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, gaia-harness-gaia, gaia-harness-gaia
  tier: handy
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/apps/web/.claude/skills/skeleton-loaders
  source_license: MIT
  source_author: Steven Sacks
---

# Skeleton Loaders

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/apps/web/.claude/skills/skeleton-loaders) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when adding loading states to components, building skeletons for async data, handling pending loader states in route transitions, or implementing the shimmer animation pattern.
- Not for: requests outside discovered in gaia-harness/gaia. Say so and suggest a better-suited skill.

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

### Skeleton Loaders

A skeleton takes exactly the space the real content will take, so nothing moves when the content arrives. Build it from the real component's own elements and layout classes, never from boxes with guessed `h-*` and `w-*` values.

#### Build it

Copy the real component's markup into `<name>-skeleton/index.tsx` in its folder, then replace what loads. The `skeleton` utility (`app/styles/tailwind.css`) draws the bar, waits 200ms before showing so a fast load never flashes, and stops moving under reduced motion. The skeleton holds its space from the first render, so never delay it with state or return `null` first.

- **Text**: keep the element and its font classes, and put `skeleton` on a `<span>` inside it. On the element itself the bar fills the whole container, and wrapped text becomes one block instead of one bar per line.
  - Static text uses the real `t()` value.
  - Dynamic text uses a constant placeholder that wraps onto as many lines as a typical value.
- **Avatars, images and icons**: an empty `div` with the real size classes plus `skeleton`. Inside a `<p>`, where a `div` is invalid HTML, use `<span className="skeleton block ..." />`.
- **Controls** (`Button`, `Input`): wrap the real control, with `className="invisible"`, in a `div` with `skeleton` and the control's radius. Size the wrapper as the control is sized, because the layout test does not compare widths: `w-full` around an `Input`, `w-fit` around a `Button` that its parent does not stretch.

```tsx
const NAME = 'Placeholder';

<h2 className="text-lg font-bold">
  <span className="skeleton">{NAME}</span>
</h2>
<div className="skeleton size-14 shrink-0 rounded-full" />
```

#### Accessibility

Set `aria-hidden={true}` and `inert={true}` on the skeleton's root. The region that receives the content carries `aria-busy={true}` while loading. It may also hold a visually hidden `role="status"` message, but never that message alone: the story checks wait only for a busy region to clear, so they would check the skeleton as if it were the loaded page.

The dark story check fails a story that still shows a busy region after 10 seconds. A story that keeps one on screen on purpose sets `parameters: {storyScan: {rendersBusy: true}}`.

#### Prove it matches

The skeleton's story renders the real component, with typical data, beside the skeleton at the same width, and a `.test()` compares them:

```tsx
MatchesContent.test('matches the real card', async ({canvasElement}) => {
  const [content, skeleton] = canvasElement.querySelectorAll('section');

  await expect(layoutOf(skeleton)).toEqual(layoutOf(content));
});
```

`layoutOf` (`test/same-layout.ts`) lists each element's tag, vertical position and height, so changing any of these in the component without its skeleton fails. It does not compare widths, because dynamic text differs.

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

Adapted from gaia-harness/gaia, file apps/web/.claude/skills/skeleton-loaders/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
