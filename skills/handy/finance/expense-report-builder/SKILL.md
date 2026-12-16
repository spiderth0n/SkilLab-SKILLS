---
name: expense-report-builder
description: Turns receipts, card exports or notes into a clean expense report with dates, categories, currency conversion notes, totals and policy flags. Use when the user needs an expense report or reimbursement claim prepared.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, finance
  tier: handy
  category: finance
  origin: original
---

# Expense Report Builder

> Finance and accounting skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs an expense report or reimbursement claim prepared.
- Not for: requests outside finance and accounting. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Extract each expense: date, vendor, amount, currency, category, purpose.
2. Flag missing receipts, duplicates and items over policy limits.
3. Total by category and overall; note exchange rates used.
4. Produce a table ready for the claim form.
5. Offer a short note for the approver.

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
Summary: Six expenses from the Bengaluru trip total Rs 18,640; one taxi receipt is missing.
Analysis: | Date | Vendor | Category | Amount |
| 03 Dec | IndiGo | Travel | Rs 9,200 |
| 03 Dec | Uber | Local transport | Rs 640 (receipt missing) |
Totals: Travel Rs 9,200; Hotel Rs 6,800; Meals Rs 2,000; Local Rs 640.
Disclaimer: General information only, not financial, tax or investment advice. Recommend a qualified professional for decisions with real money at stake.
Next options:
1. Draft the approver note
2. Export as CSV
3. Check against the travel policy
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
