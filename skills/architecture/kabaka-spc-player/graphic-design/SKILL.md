---
name: graphic-design
description: Color system design, typography selection, iconography conventions, and visual asset creation. Use when the user needs a color system design, typography selection, iconography conventions, and visual asset creation.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/graphic-design
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Graphic Design

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/graphic-design) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a color system design, typography selection, iconography conventions, and visual asset creation.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Graphic Design

Use this skill when defining the visual identity, creating design tokens, or specifying visual assets.

#### Color System

##### Token Structure

- **Base palette**: raw color values (e.g., `blue-500: #3B82F6`).
- **Semantic tokens**: purpose-based (e.g., `color-primary`, `color-surface`, `color-error`).
- **Component tokens**: specific usage (e.g., `button-bg`, `track-muted-bg`).

##### Dark and Light Themes

- Both themes derive from the same semantic token names.
- Dark theme: light text on dark backgrounds, reduced contrast to avoid eye strain.
- Light theme: dark text on light backgrounds, careful with pure white (use off-white).
- Active/accent colors should be vibrant enough to read in both themes.
- Test contrast ratios in both themes (WCAG AA minimum).

##### Audio-Specific Colors

- VU meter gradient: green → yellow → red (traditional, universally recognized).
- Voice/track colors: distinct, colorblind-friendly palette for 8 voices.
- Waveform: medium contrast against background, accent color for playback cursor.

#### Typography

- System font stack for performance: `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, ...`.
- Or a single web font (keep weight count low for bundle size).
- Type scale: use a modular scale (e.g., 1.25 ratio) for consistent heading sizes.
- Monospace font for technical displays (memory viewer, register values, hex data).

#### Iconography

- Consistent style: all filled or all outlined, not mixed.
- Standard set for transport controls (play, pause, stop, skip, repeat, shuffle).
- Custom icons for SPC-specific features (voice toggle, BRR sample, DSP register).
- Minimum size: 24×24px for clarity, 44×44px touch target with padding.

#### Design Tokens Format

Use CSS custom properties for runtime theming:

```css
:root {
  --color-bg: #ffffff;
  --color-text: #1a1a1a;
  --color-primary: #3b82f6;
}

[data-theme='dark'] {
  --color-bg: #0f0f0f;
  --color-text: #e5e5e5;
  --color-primary: #60a5fa;
}
```

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from kabaka/spc-player, file .github/skills/graphic-design/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
