---
name: developer-documentation
description: Developer-facing documentation — architecture docs, onboarding guides, API references, and ADRs. Use when the user needs a developer-facing documentation — architecture docs, onboarding guides, API references, and ADRs.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/developer-documentation
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Developer Documentation

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/developer-documentation) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a developer-facing documentation — architecture docs, onboarding guides, API references, and ADRs.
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

### Developer Documentation

Use this skill when writing documentation intended for developers (human or AI) working on SPC Player.

#### Audience

Developers contributing to the codebase. Includes AI agents, open-source contributors, and the project owner. Assume TypeScript proficiency but not necessarily SNES audio domain knowledge.

#### Documentation Types

##### Architecture Documentation

- Lives in `the upstream file architecture.md`.
- High-level component map with relationships.
- Data flow diagrams for key paths (file load → parse → play).
- Updated when architecture changes.

##### ADRs (Architecture Decision Records)

- Format: MADR 4.0.0 (see `adr` skill).
- Stored in `the upstream file decisions`.
- Created for every significant technical decision.
- Immutable once accepted — supersede with a new ADR if revisiting.

##### API Documentation

- Inline TSDoc comments on all public interfaces.
- Generated API reference from TSDoc (TypeDoc or similar).
- Focus on the "what" and "why", not the "how" (code shows the how).

##### Onboarding Guide

A single `CONTRIBUTING.md` or `the upstream file developer-guide.md` covering:

1. Prerequisites (Node.js, browser).
2. Clone and install.
3. Development server.
4. Project structure overview.
5. How to run tests.
6. How to add a new feature (typical workflow).
7. Commit and PR conventions.

##### README.md

- Keep it brief: project description, screenshot, quick start, links to detailed docs.
- Update the status line as the project matures.

#### Principles

- **DRY**: don't duplicate what's in the code. Link to source files.
- **Proximity**: keep docs close to the code they describe.
- **Currency**: outdated docs are worse than no docs. Update or delete.
- **Bounded growth**: follow `the upstream file documentation-plan.md` constraints.

#### Code Comments

- Explain "why", not "what".
- Document non-obvious decisions, workarounds, and hardware behavior quirks.
- Use `// to-do:` with a description for planned work (no assignees or dates).
- Use `// HACK:` for intentional workarounds that should be revisited.

#### Diagrams

- Use Mermaid syntax for diagrams in markdown (renders on GitHub).
- Keep diagrams simple — if it needs more than 15 nodes, split it.
- Store diagram source in markdown, not as image files.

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

Adapted from kabaka/spc-player, file .github/skills/developer-documentation/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
