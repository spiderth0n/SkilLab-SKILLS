---
name: infrastructure-architecture
description: 'Designs infrastructure for a workload: compute, networking, storage, identity, environments, IaC layout, backup and DR targets, with costed trade-offs. Use when the user needs an infrastructure design or review for on-prem, cloud or hybrid.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, infrastructure
  tier: architecture
  category: infrastructure
  origin: original
---

# Infrastructure Architecture

> Infrastructure architecture skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs an infrastructure design or review.
- Not for: requests outside infrastructure architecture. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Gather workload profile, SLOs, RPO/RTO, compliance, budget and team skills.
2. Propose network zones, compute, storage, identity and environment layout.
3. Lay out IaC modules and state, plus backup and DR.
4. Give trade-offs, a rough cost and the main risks.
5. Offer a diagram via infra-diagram-fetch.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Two-AZ VPC with private EKS, RDS Multi-AZ and nightly snapshots meets the 99.9% SLO at about $3.1k a month.
Design: Network: VPC /16, public ALB subnets, private app and data subnets, NAT per AZ. Compute: EKS managed node groups. Data: RDS Postgres Multi-AZ, PITR 7 days. DR: RPO 15 min, RTO 2 h via snapshot restore in a second region.
Trade-offs: a single region keeps cost down, but a regional outage means an RTO of 2 h.
Next options:
1. Draw the diagram
2. Write the Terraform module layout
3. Run a security architecture review
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
