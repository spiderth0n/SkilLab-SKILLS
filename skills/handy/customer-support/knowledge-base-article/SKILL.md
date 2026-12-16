---
name: knowledge-base-article
description: 'Writes a help-centre article from a support thread, product notes or a resolved ticket: title phrased as the customer''s question, steps, screenshot placeholders and troubleshooting. Use when the user wants a support or FAQ article written.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, customer-support
  tier: handy
  category: customer-support
  origin: original
---

# Knowledge Base Article

> Customer support and success skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user wants a help-centre or FAQ article written from tickets or product notes.
- Not for: requests outside customer support and success. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Phrase the title as the question customers actually ask.
2. Write a one-line answer first, then numbered steps with exact UI labels.
3. Add a troubleshooting section for the top two failure cases and a 'still stuck' path.
4. Mark where screenshots go and list related articles.
5. Suggest tags and next options.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: An article answering "How do I reset my password?" in five steps with two troubleshooting tips.
Reply: # How do I reset my password?
Short answer: use "Forgot password" on the sign-in page.
1. Open the sign-in page. 2. Click Forgot password. 3. Enter your email. 4. Open the link within 30 minutes. 5. Choose a new password.
Troubleshooting: no email after 5 minutes, check spam; link expired, start again.
Next options:
1. Add screenshot placeholders
2. Translate it
3. Write the companion article on 2-step verification
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
