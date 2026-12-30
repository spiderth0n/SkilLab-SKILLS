---
name: ux-design
description: Interaction design patterns, information architecture, visual hierarchy, and component UX for web applications. Use when the user needs a interaction design patterns, information architecture, visual hierarchy, and component UX for web applications.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ux-design
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# UX Design

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ux-design) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a interaction design patterns, information architecture, visual hierarchy, and component UX for web applications.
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

### UX Design

Use this skill when designing interactions, layouts, navigation, and component behavior.

#### Design Process

1. **Define the user goal**: what are they trying to accomplish?
2. **Map the flow**: steps from goal to completion.
3. **Minimize friction**: reduce steps, clicks, and cognitive load.
4. **Handle errors**: what happens when something goes wrong?
5. **Consider edge cases**: empty states, loading states, error states, first-run experience.

#### Information Architecture

- Group related controls together.
- Use progressive disclosure: show common actions first, advanced options on demand.
- Navigation should reflect the user's mental model, not the code architecture.
- Consistent placement: same type of action in the same location across views.

#### Visual Hierarchy

- Size and weight signal importance: primary actions are prominent, secondary are subtle.
- Proximity groups related items.
- Contrast draws attention to active/important elements.
- Whitespace prevents overwhelm and creates rhythm.

#### Interaction Patterns

- Direct manipulation where possible (drag to reorder, click to toggle).
- Immediate feedback for every action (loading indicator, success confirmation, error message).
- Undo over confirmation dialogs for reversible actions.
- Keyboard shortcuts for frequent actions with discoverability (tooltip, help overlay).

#### State Design

Every interactive element has multiple states to consider:

- **Default**: normal appearance.
- **Hover**: cursor feedback (desktop).
- **Active/Pressed**: click/tap feedback.
- **Focused**: keyboard focus ring.
- **Disabled**: clearly non-interactive.
- **Loading**: activity indicator.
- **Error**: error message with recovery action.
- **Empty**: helpful messaging when no content exists.

#### Responsive Behavior

- Design for the smallest target first (mobile), then enhance for larger screens.
- Touch targets: minimum 44×44px.
- Avoid hover-dependent interactions on mobile.
- Consider thumb zones for bottom navigation on phones.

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

Adapted from kabaka/spc-player, file .github/skills/ux-design/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
