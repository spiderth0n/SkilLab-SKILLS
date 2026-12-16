---
name: survey-analysis
description: 'Analyses survey results: response rates, closed-question distributions, cross-tabs, NPS or CSAT, and themes from open-text answers, with sample-size caveats. Use when the user has survey data or responses to analyse.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, data-analysis
  tier: handy
  category: data-analysis
  origin: original
---

# Survey Analysis

> Data and analysis skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user has survey responses to analyse.
- Not for: requests outside data and analysis. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Check sample size, response rate and obvious bias.
2. Summarise each closed question; compute NPS or CSAT if relevant.
3. Cross-tab by the segments that matter.
4. Code open-text answers into themes with counts and quotes from the data.
5. Give caveats and next options.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: NPS is +18 from 312 responses; onboarding confusion is the top detractor theme.
Findings: Promoters 41%, passives 36%, detractors 23%. Detractor themes: onboarding (38), pricing (21), bugs (14). Enterprise NPS +31 vs SMB +9.
Caveat: response rate 12%, likely skewed to engaged users.
Next options:
1. Draft the exec summary
2. Chart the themes
3. Plan follow-up interviews
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
