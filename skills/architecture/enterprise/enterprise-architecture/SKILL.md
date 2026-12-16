---
name: enterprise-architecture
description: 'Produces enterprise architecture views: business capabilities, application portfolio rationalisation, target state, roadmaps and governance principles, TOGAF-aligned but pragmatic. Use when the user works on enterprise-wide architecture, portfolio or target-state planning.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, enterprise
  tier: architecture
  category: enterprise
  origin: original
---

# Enterprise Architecture

> Enterprise architecture skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user works on enterprise architecture, application portfolio or target-state planning.
- Not for: requests outside enterprise architecture. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Clarify the business strategy and the scope (division, enterprise).
2. Map capabilities to applications and owners; mark overlaps and gaps.
3. Rate applications (tolerate, invest, migrate, eliminate).
4. Draft target state, transition roadmap and principles.
5. List governance decisions needed.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Three CRMs overlap on customer management; consolidate on one by 2028.
Design: Capability 'Customer management': CRM-A (sales), CRM-B (service), legacy C (partners). Ratings: A invest, B migrate, C eliminate. Roadmap: 2027 migrate service, 2028 retire C.
Trade-offs: consolidation saves licences but needs a 9-month data migration.
Next options:
1. Build the capability map
2. Draft architecture principles
3. Plan the migration with migration-architect
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
