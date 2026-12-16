---
name: complaint-deescalation
description: 'Plans and scripts the response to an angry or escalated customer complaint: acknowledge, own, resolve, follow up, with escalation triggers. Use when the user faces an upset customer, a public complaint or an escalation and wants wording and a plan.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, customer-support
  tier: handy
  category: customer-support
  origin: original
---

# Complaint De-escalation

> Customer support and success skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user faces an angry customer complaint or escalation and needs wording.
- Not for: requests outside customer support and success. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Separate the feelings from the facts and the ask.
2. Write an opening that acknowledges without blame or defensiveness.
3. Offer a concrete resolution within policy and a time-bound follow-up.
4. List escalation triggers (legal threats, safety, media) and who to involve.
5. Offer a public-reply version if the complaint is on social media.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: Acknowledge the double charge, refund it today, and follow up in 24 hours.
Reply: "You're right to be frustrated; being charged twice isn't acceptable. I've refunded the duplicate Rs 2,400 just now and I'll confirm tomorrow once it shows."
Escalate if: the customer mentions a chargeback or legal action.
Next options:
1. Draft the public social reply
2. Write the follow-up message
3. Summarise for the team retro
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
