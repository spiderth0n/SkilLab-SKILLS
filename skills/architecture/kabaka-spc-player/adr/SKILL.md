---
name: adr
description: Author MADR 4.0.0 architecture decision records for significant technical decisions. Use when the user needs a author MADR 4.0.0 architecture decision records for significant technical decisions.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/adr
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Adr

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/adr) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a author MADR 4.0.0 architecture decision records for significant technical decisions.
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

### ADR Authoring (MADR 4.0.0)

Use this skill when creating or updating Architecture Decision Records. All significant technical decisions must be documented as ADRs.

#### When to Use

- New technology or framework selection
- Module boundary or API design decisions
- Build-vs-buy evaluations
- Changes to the data model or storage strategy
- Infrastructure or deployment changes
- Any decision that would confuse a future developer without documentation

#### Process

1. Copy the MADR template from `the upstream file MADR-TEMPLATE.md`.
2. Fill in all required sections. Remove optional sections only if genuinely irrelevant.
3. Number sequentially: `NNNN-slug.md` (e.g., `0002-ui-framework-selection.md`).
4. Place in `the upstream file adr`.
5. Set status to `proposed` for drafts. Set to `accepted` before committing.

#### Template Sections

- **Status/Date** (YAML frontmatter): track lifecycle.
- **Context and Problem Statement**: what decision is needed and why.
- **Decision Drivers**: forces and constraints influencing the decision.
- **Considered Options**: all options evaluated (minimum two).
- **Decision Outcome**: which option was chosen, with justification.
- **Consequences**: good and bad impacts of the decision.
- **Pros and Cons of the Options**: detailed analysis of each option.
- **More Information**: links, follow-ups, related ADRs.

#### Quality Criteria

- A new developer should understand the decision without external context.
- Each option must have at least one pro and one con.
- The chosen option must be justified against every decision driver.
- Superseded ADRs link to the new ADR; they are never deleted.

#### References

See `the upstream file MADR-TEMPLATE.md` for the full MADR 4.0.0 template.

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

Adapted from kabaka/spc-player, file .github/skills/adr/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
