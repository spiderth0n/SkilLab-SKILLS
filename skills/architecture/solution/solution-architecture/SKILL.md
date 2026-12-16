---
name: solution-architecture
description: 'Shapes a solution for a business requirement: context, quality attributes, building blocks, integration, data flow, build-vs-buy and a phased delivery plan. Use when the user needs a solution design or architecture proposal for a project.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, solution
  tier: architecture
  category: solution
  origin: original
---

# Solution Architecture

> Solution architecture skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs a solution design or architecture proposal for a project.
- Not for: requests outside solution architecture. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate business goals, users and quality attributes (latency, availability, cost).
2. Draw the context and main building blocks with their responsibilities.
3. Decide integration and data flow; consider build versus buy.
4. Give trade-offs, risks and a phased plan.
5. Offer an ADR for the key decision.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A modular monolith with an event outbox meets the launch date; split payments out later if volume demands.
Design: Blocks: web app, API (modular monolith), Postgres, outbox to SQS, payments via provider. Integration: webhooks in, events out. Phase 1 MVP in 10 weeks, phase 2 analytics.
Trade-offs: a monolith is faster to ship; microservices are deferred until the team grows past three squads.
Next options:
1. Write the ADR
2. Draw the C4 context diagram
3. Estimate effort
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
