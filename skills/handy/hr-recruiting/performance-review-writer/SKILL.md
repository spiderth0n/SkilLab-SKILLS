---
name: performance-review-writer
description: Writes balanced, evidence-based performance reviews and self-reviews from notes, goals and examples, using situation-behaviour-impact. Use when the user must write a performance review, self-review or peer feedback.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, hr-recruiting
  tier: handy
  category: hr-recruiting
  origin: original
---

# Performance Review Writer

> HR and recruiting skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user must write a performance review, self-review or peer feedback.
- Not for: requests outside hr and recruiting. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Collect goals, examples and the rating scale.
2. Use situation-behaviour-impact for each strength and growth area.
3. Avoid personality labels and biased language; stick to observable work.
4. End with two growth goals that are specific and measurable.
5. Offer a shorter calibration summary.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Strong delivery on the billing migration; growth area is earlier risk communication.
Draft: Strength: During the billing migration (S) Anil wrote the rollback plan and ran two rehearsals (B), so cut-over had zero downtime (I).
Growth: Flag schedule risk at the first slip, not at the deadline.
Goals: lead one design review per quarter; publish weekly risk notes.
Next options:
1. Write the self-review version
2. Shorten for calibration
3. Draft peer feedback
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
