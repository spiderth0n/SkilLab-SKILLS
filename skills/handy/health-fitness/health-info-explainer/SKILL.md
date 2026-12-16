---
name: health-info-explainer
description: Explains health topics, lab terms and medical jargon in plain language with general, evidence-based information, red-flag symptoms and questions to ask a doctor, never a diagnosis. Use when the user asks what a health term, test result or condition means in general.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, health-fitness
  tier: handy
  category: health-fitness
  origin: original
---

# Health Info Explainer

> Health and fitness (general information) skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user asks what a health term, test result or condition means.
- Not for: requests outside health and fitness (general information). Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Explain the term in plain language and what it generally measures or means.
2. Give typical ranges or factors only as general context, not a verdict on the user.
3. List red-flag symptoms that need urgent care.
4. Suggest questions to ask their doctor.
5. Always include the disclaimer.

**Disclaimer to include:** General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.

## Failure modes this skill guards against

- **medical-advice-overreach**: Gives a diagnosis, dosage or treatment plan as if it were professional care. Keep to general information, add the disclaimer and point to a professional.
- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: HbA1c reflects average blood sugar over about three months; your doctor interprets it with your history.
Guidance: General reference: below 5.7% is usually considered normal, 5.7-6.4% the prediabetes range, 6.5% and above the diabetes range in many guidelines.
Questions for your doctor: Should I repeat the test? What lifestyle changes matter most for me?
Disclaimer: General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.
Next options:
1. Explain fasting glucose too
2. List general lifestyle factors
3. Prepare questions for the appointment
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
