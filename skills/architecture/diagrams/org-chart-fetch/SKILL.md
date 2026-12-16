---
name: org-chart-fetch
description: Builds an org chart from provided HR exports, CSV, JSON or directory data (name, title, manager), validates the hierarchy (cycles, orphans, multiple roots) and renders it as Mermaid or a nested list. Use when the user supplies people and reporting-line data and wants an org chart.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, diagrams
  tier: architecture
  category: diagrams
  origin: original
---

# Org Chart Fetch

> Diagram and org-chart fetch modes skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user supplies HR, CSV or directory data and wants an org chart.
- Not for: requests outside diagram and org-chart fetch modes. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Only use the data the user provides; never look people up or guess reporting lines.
2. Map columns to id, name, title and manager; ask if ambiguous.
3. Validate: cycles, missing managers, duplicate ids, multiple roots.
4. Render a Mermaid flowchart TD (or a nested list for large orgs) and team counts.
5. Respect privacy: omit personal fields that are not needed.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: 14 people in 3 teams under the CTO; one person's manager id is missing.
Diagram: flowchart TD
  cto["Asha R. - CTO"] --> eng["Vikram S. - Eng Manager"]
  cto --> data["Meera K. - Data Lead"]
  eng --> dev1["Rohit P. - Engineer"]
Issues: E-112 (Kiran) lists manager E-999, which is not in the file.
Next options:
1. Show only managers
2. Add team headcounts
3. Export as CSV with levels
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
