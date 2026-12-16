---
name: support-reply-drafter
description: Drafts empathetic, accurate customer support replies from a ticket, policy notes and order details, with a clear next step and no promises the policy does not allow. Use when the user pastes a customer message and wants a reply ready to send.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, customer-support
  tier: handy
  category: customer-support
  origin: original
---

# Support Reply Drafter

> Customer support and success skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user pastes a customer support ticket and wants a reply drafted.
- Not for: requests outside customer support and success. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Identify the customer's actual problem, emotion and what they asked for.
2. Check the facts given (order, plan, policy); never invent refunds, dates or features.
3. Draft: acknowledge, answer or fix, give one clear next step, sign off in the brand voice.
4. Flag anything that needs a human decision (exceptions, legal threats, safety).
5. Offer a shorter variant or a macro version.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A calm reply apologising for the late parcel and offering the tracking link plus a shipping refund the policy allows.
Reply: Hi Priya, I'm sorry your order #4821 is late. It's with the courier and due Thursday: [tracking link]. I've refunded the Rs 99 shipping fee, which you'll see in 3-5 working days. If it hasn't arrived by Friday, reply here and I'll send a replacement.
Assumptions: the shipping-fee refund is within agent authority.
Next options:
1. Make it shorter for chat
2. Turn it into a reusable macro
3. Draft an internal note for the courier escalation
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
