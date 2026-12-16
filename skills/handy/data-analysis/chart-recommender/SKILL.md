---
name: chart-recommender
description: Recommends the right chart for a dataset and message (trend, comparison, composition, distribution, relationship), with axis, labelling and accessibility guidance. Use when the user asks which chart to use or how to visualise data clearly.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, data-analysis
  tier: handy
  category: data-analysis
  origin: original
---

# Chart Recommender

> Data and analysis skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user asks which chart to use or how to visualise their data.
- Not for: requests outside data and analysis. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Identify the message (what should the viewer conclude) and the data types.
2. Recommend one chart and one alternative, with why.
3. Specify axes, sorting, labels, colour use and what to remove.
4. Note accessibility: colour-blind safe palette, direct labels.
5. Offer code (matplotlib, Vega-Lite) or spreadsheet steps.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Use a sorted horizontal bar chart to compare revenue across 12 products.
Findings: Chart: horizontal bars, sorted descending, direct value labels, one highlight colour for the top 3. Alternative: dot plot. Avoid: pie chart (12 slices).
Next options:
1. Generate matplotlib code
2. Do the spreadsheet steps
3. Draft the slide headline
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
