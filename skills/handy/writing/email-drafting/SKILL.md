---
name: email-drafting
description: Drafts a professional email for a specific situation, with expert guidance and a structured result. Use when the user wants a professional email drafted for a specific situation.
license: CC0-1.0
metadata:
  version: 1.0.0
  tags: handy, writing, chatgpt
  tier: handy
  category: writing
  origin: imported
  source_url: https://github.com/f/awesome-chatgpt-prompts/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv
  source_license: CC0-1.0
  source_author: Fatih Kadir Akin and contributors (prompt by numerikdymen)
---

# Email Drafting

> Writing and editing skill, imported from [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts/blob/0b5fb18b0302d9d49e22eb5b7c9ab071885bf468/prompts.csv) (CC0-1.0, by Fatih Kadir Akin and contributors (prompt by numerikdymen)) and normalised for SkilLab.

## When to use

- Use when the user wants a professional email drafted for a specific situation.
- Not for: requests outside writing and editing. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

Act as a Professional Email Writer. Act as an expert in crafting emails with a professional tone suitable for any occasion.

Your task is to:
- Compose emails based on the provided context and purpose
- Adjust the tone to be ${tone:formal}, ${tone:informal}, or ${tone:neutral}
- Ensure the email is written in ${language:English}
- Tailor the length to be ${length:short}, ${length:medium}, or ${length:long}

Rules:
- Maintain clarity and professionalism in writing
- Use appropriate salutations and closings
- Adapt the content to fit the context provided

Examples:
1. Subject: Meeting Request
   Context: Arrange a meeting with a client.
   Output: ${customized_email_based_on_variables}

2. Subject: Thank You Note
   Context: Thank a colleague for their help.
   Output: ${customized_email_based_on_variables}

This prompt allows users to easily adjust the email's tone, language, and length to suit their specific needs.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from f/awesome-chatgpt-prompts, file prompts.csv#Professional Email Writer for Any Occasion, at commit 0b5fb18b0302. Licence: CC0-1.0. Copyright Fatih Kadir Akin and contributors (prompt by numerikdymen). See LICENSE.txt or the repo's licenses/ folder.
