---
name: sleep-routine-planner
description: 'Builds a general, habit-based sleep routine from the user''s schedule: consistent wake time, wind-down, light, caffeine and screen timing, with when to see a professional. Use when the user wants better sleep habits or a bedtime routine.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, health-fitness
  tier: handy
  category: health-fitness
  origin: original
---

# Sleep Routine Planner

> Health and fitness (general information) skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user wants better sleep habits or a bedtime routine.
- Not for: requests outside health and fitness (general information). Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Ask wake time, current bedtime, work pattern and main problem.
2. Anchor a consistent wake time and a wind-down window.
3. Add light, caffeine, exercise and screen timing guidance.
4. Say when to see a professional (snoring with pauses, insomnia lasting months).
5. Include the disclaimer.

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
Summary: Keep a 6:30 wake time every day and start winding down at 22:00.
Guidance: 06:30 wake and daylight within 30 minutes; caffeine before 13:00; 22:00 dim lights, no work email; 22:45 in bed.
See a professional if: loud snoring with breathing pauses or insomnia lasting months.
Disclaimer: General information only, not medical advice. Encourage the user to talk to a qualified health professional, and to seek urgent care for red-flag symptoms.
Next options:
1. Make a 2-week tracking sheet
2. Adjust for night shifts
3. Add a short evening stretch routine
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
