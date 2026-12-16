---
name: job-description-writer
description: Writes inclusive, specific job descriptions with outcomes, must-have versus nice-to-have skills, level, pay range placeholder and hiring process. Use when the user needs a job posting or role description written or improved.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, hr-recruiting
  tier: handy
  category: hr-recruiting
  origin: original
---

# Job Description Writer

> HR and recruiting skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs a job description or job posting written.
- Not for: requests outside hr and recruiting. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Confirm role, level, team, location or remote policy and pay range.
2. Lead with the mission and three outcomes for the first year.
3. Split must-have from nice-to-have; remove biased or exclusionary wording.
4. Describe the hiring process and timeline.
5. Offer a short social-post version.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A senior backend engineer posting focused on three first-year outcomes, with 5 must-haves and 3 nice-to-haves.
Draft: Senior Backend Engineer (Payments), Remote India, Rs [range]
In your first year you will: cut checkout latency by 30%, ship UPI autopay, mentor two engineers.
Must have: 5+ years Go or Java; distributed systems; SQL; on-call experience; clear writing.
Nice to have: payments domain, Kafka, PCI DSS.
Next options:
1. Write the LinkedIn post
2. Build the interview loop with interview-designer
3. Draft the scorecard
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
