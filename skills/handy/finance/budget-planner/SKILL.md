---
name: budget-planner
description: Builds a monthly personal or team budget from income and expenses, with categories, targets, a savings rate and a simple tracking table. Use when the user wants to plan a budget, cut spending or see where money goes.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, finance
  tier: handy
  category: finance
  origin: original
---

# Budget Planner

> Finance and accounting skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user wants to plan a monthly budget or cut spending.
- Not for: requests outside finance and accounting. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Gather income, fixed costs and variable spending (or estimates).
2. Group into needs, wants and savings and compare with a 50/30/20 style baseline.
3. Propose targets and the two biggest levers to change.
4. Give a tracking table the user can paste into a spreadsheet.
5. Add the disclaimer for anything beyond budgeting.

**Disclaimer to include:** General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.

## Failure modes this skill guards against

- **financial-advice-overreach**: Recommends specific trades, investments or tax positions as advice. Explain options and risks, add the disclaimer and recommend a professional.
- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: On Rs 90,000 take-home, needs are 62%; trimming food delivery and subscriptions frees Rs 7,500 a month.
Analysis: Needs Rs 56,000 | Wants Rs 24,000 | Savings Rs 10,000 (11%). Target savings 20%: cut delivery Rs 5,000, unused subscriptions Rs 2,500.
Disclaimer: General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.
Next options:
1. Build the spreadsheet version
2. Plan an emergency fund
3. Review the subscriptions list
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
