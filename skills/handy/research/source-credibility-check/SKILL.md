---
name: source-credibility-check
description: 'Assesses how trustworthy a source, article or claim is using lateral reading: author, outlet, evidence, date, conflicts of interest and corroboration. Use when the user asks whether a source or article can be trusted or cited.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, research
  tier: handy
  category: research
  origin: original
---

# Source Credibility Check

> Research skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user asks whether an article, website or source can be trusted.
- Not for: requests outside research. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Identify who published it, who wrote it and when.
2. Check the evidence offered: data, primary sources, methods.
3. Look for conflicts of interest and corroboration by independent sources.
4. Rate credibility (high, medium, low) with reasons.
5. Suggest better sources if needed.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Medium credibility: a vendor blog citing its own survey of 200 customers.
Findings: Author: vendor marketing team. Evidence: self-run survey, no methodology. Date: 2025. Conflict: sells the product reviewed. Corroboration: none found in the text provided.
Next options:
1. Find independent sources to check
2. Extract the claims to verify
3. Write a citation note
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
