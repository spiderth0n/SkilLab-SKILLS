---
name: architect
description: Use when making architectural decisions for the Energy/NRG platform. Loads architecture from VISION.md and debates trade-offs using Socratic thinking.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, naman10parikh-agentdial, naman10parikh-agentdial
  tier: architecture
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/architect
  source_license: MIT
  source_author: Naman Parikh
---

# Architect

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/architect) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when making architectural decisions for the Energy/NRG platform.
- Not for: requests outside discovered in naman10parikh/agentdial. Say so and suggest a better-suited skill.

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

#### Context Loading

Read these files for architectural grounding:

1. `the upstream file VISION.md` lines 1-60 (Super TLDR)
2. `the upstream file VISION.md` lines 203-1000 (How It Actually Works)

#### Decision Protocol

1. **State the question clearly** — one sentence.
2. **List 3+ approaches** — each with:
   - Pros (why this works)
   - Cons (what breaks at scale)
   - Precedent (who does this already?)
3. **Second-order thinking** — what happens when this scales 100x? What about 1000x?
4. **Third-order thinking** — how does this affect the AutoLab loop? The GEA mesh?
5. **Recommend one approach** with clear justification.
6. **Name what you're sacrificing** — every choice has a cost. State it.

#### Reference Patterns

- Harness > model (same model, different scaffold → 42% vs 78%)
- Bootstrap memory ≤ 2,000 tokens (Level 1 always loaded)
- Progressive disclosure (load skills on demand, not upfront)
- Model routing by step complexity (Haiku for parsing, Sonnet for reasoning, Opus for architecture)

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

Adapted from naman10parikh/agentdial, file archive/2026-12-25-lean-harness/claude/skills/architect/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
