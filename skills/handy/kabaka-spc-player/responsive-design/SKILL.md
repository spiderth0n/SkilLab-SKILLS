---
name: responsive-design
description: Responsive layout patterns, breakpoints, touch targets, and viewport adaptation strategies. Use when the user needs a responsive layout patterns, breakpoints, touch targets, and viewport adaptation strategies.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/responsive-design
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Responsive Design

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/responsive-design) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a responsive layout patterns, breakpoints, touch targets, and viewport adaptation strategies.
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

### Responsive Design

Use this skill when designing or implementing layouts that adapt to different screen sizes and input methods.

#### Breakpoints

| Name    | Range      | Target Devices                         |
| ------- | ---------- | -------------------------------------- |
| Phone   | < 640px    | Mobile phones (portrait and landscape) |
| Tablet  | 640–1024px | Tablets, small laptops                 |
| Desktop | > 1024px   | Laptops, desktops, large monitors      |

#### Layout Strategy

- Mobile-first: start with the phone layout, enhance for larger screens.
- Use CSS Grid or Flexbox. Avoid fixed widths.
- Key breakpoint transitions:
  - **Phone**: single-column, bottom navigation, full-width player.
  - **Tablet**: two-column (sidebar + main), larger controls.
  - **Desktop**: multi-panel (sidebar, main player, detail panel), keyboard-centric.

#### Touch Considerations

- Minimum touch target: 44×44px (Apple HIG) / 48×48dp (Material).
- Spacing between touch targets: at least 8px gap.
- No hover-dependent interactions. Use tap/long-press instead.
- Support swipe gestures where natural (swipe to dismiss, swipe between tracks).
- Consider thumb zones: primary actions near bottom of screen on phones.

#### Platform Adaptations

- **iOS**: safe area insets (notch, home indicator), viewport-fit=cover.
- **Android**: system back gesture compatibility, status bar coloring.
- **Desktop**: scrollbar styling, hover states, right-click context menus.

#### Typography

- Use relative units (`rem`, `em`) not fixed pixels for text.
- Minimum body text: 16px equivalent on mobile (prevents iOS zoom).
- Scale headings proportionally across breakpoints.

#### Images and Icons

- Use SVG for icons (resolution-independent).
- Responsive images with `srcset` where applicable.
- Icon sizes scale with touch target requirements.

#### Testing

- Test at each breakpoint and at intermediate sizes.
- Test landscape orientation on phones and tablets.
- Test with different system font sizes (accessibility zoom).
- Use Chrome DevTools device emulation and real devices.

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

Adapted from kabaka/spc-player, file .github/skills/responsive-design/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
