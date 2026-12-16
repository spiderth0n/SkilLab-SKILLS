---
name: cloud-finops
description: Use for any cloud cost question on AWS, Azure or Google Cloud - a bill that jumped or one service that spiked (NAT gateway, egress, storage), cost anomaly alert thresholds, untagged or unallocated spend and tag cleanup for showback or chargeback, Savings Plans, Reserved Instances or committed use discounts (utilization, coverage, unused commitment, effective savings rate, whether to buy more), or whether cost per order or per customer got worse. Reads a FOCUS billing export with stdlib scripts.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, cloud, alireza
  tier: architecture
  category: cloud
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/cloud-finops/skills/cloud-finops
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Cloud Finops

> Cloud architecture skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/cloud-finops/skills/cloud-finops) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use for any cloud cost question on AWS, Azure or Google Cloud - a bill that jumped or one service that spiked (NAT gateway, egress, storage), cost anomaly alert thresholds, untagged or unallocated spend and tag cleanup for showb.
- Not for: requests outside cloud architecture. Say so and suggest a better-suited skill.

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

### Cloud FinOps

> **Portability:** 3 stdlib Python scripts plus a shared loader. Input is a CSV you export; no cloud credentials, no API calls.
> **Definitions verified 2026-11-17** against FOCUS v1.4 and the FinOps Foundation.

A cloud bill answers "how much"; it rarely answers "whose", "was the discount
worth it" or "is this spike real". FOCUS, the open billing schema that AWS,
Azure and Google Cloud all export, makes the three questions computable the
same way on every provider. This skill computes them and refuses the common
shortcuts: allocating by BilledCost, measuring coverage in discounted dollars,
buying commitments while existing ones sit idle, and alerting on percentages
alone.

#### Workflow

```bash
# 0 - Export FOCUS: AWS Data Exports (FOCUS 1.x), Azure Cost Management export (FOCUS), GCP BigQuery FOCUS view
# 1 - Who owns the spend?
python the upstream file allocation_check.py --input focus.csv --required-tags team,env,cost-center
# 2 - Are the commitments earning their keep? Should we buy more?
python the upstream file commitment_check.py --input focus.csv --eligible Compute
# 3 - What changed, and is it the business or the bill?
python the upstream file cost_anomaly.py --input focus.csv --units orders.csv
```

**Step 1** reports the share of EffectiveCost carrying every required tag,
the largest unallocated resources, and tag values that split one owner
(`Prod`/`prod`). Cost with no ResourceId (shared charges, unused commitment)
needs a split rule, not a tag.

**Step 2** computes utilization, coverage in on-demand equivalent (ListCost),
and the effective savings rate with unused commitment counted as negative
savings. It names under-used commitments, says "fix utilization first" when
coverage is low and commitments are idle, and gives the lowest daily uncovered
spend as the size a new commitment would keep fully used.

**Step 3** flags a group-day only when it beats a robust z-score (median and
MAD), a relative floor and a money floor together, and compares cost per
business unit between the two halves of the period. Under 14 days it refuses.

#### Hard rules

- **EffectiveCost for ownership and trends; BilledCost only for the invoice.** Purchases are spread by EffectiveCost.
- **Never recommend a commitment purchase while utilization is under target.** Move workloads onto what is paid for first.
- **Size new commitments to the floor, not the average.** Above the floor is a growth bet; say it is one.
- **Thresholds and targets are policy.** State every default you used (`--target`, `--min-coverage`, `-k`, `--min-abs`).
- **A total that rises with the business is not an anomaly.** Check unit cost before calling a spike waste.
- **Read-only.** Never change tags, buy or exchange commitments, or delete resources; produce the recommendation and its numbers.

#### Scripts

| Script | Role | Exit codes |
|---|---|---|
| `the upstream file allocation_check.py` | Allocation coverage, spend by category and account, unallocated resources, tag hygiene | 0 at target · 2 findings · 3 bad input |
| `the upstream file commitment_check.py` | Utilization, coverage, ESR, per-commitment waste, sizing floor | 0 healthy · 2 findings · 3 bad input |
| `the upstream file cost_anomaly.py` | Robust daily anomalies by service or account, unit-cost drift | 0 none · 2 findings · 3 bad input |

All support `--help`, `--sample` and `--output json`. `the upstream file focus_common.py` is the shared loader.

#### References and assets

- `the upstream file focus_and_allocation.md`: FOCUS columns, EffectiveCost vs BilledCost, allocation and shared costs (7 sources)
- `the upstream file commitments_and_esr.md`: coverage, utilization, ESR formulas and the decisions they drive (6 sources)
- `the upstream file anomalies_and_unit_economics.md`: the detector, its defaults, unit cost (7 sources)
- `the upstream file focus_export.example.csv`: 14-day FOCUS sample
- `the upstream file finops_review_template.md`: monthly review write-up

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

Adapted from alirezarezvani/claude-skills, file engineering/cloud-finops/skills/cloud-finops/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
