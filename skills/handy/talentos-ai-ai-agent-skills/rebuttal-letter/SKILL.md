---
name: rebuttal-letter
description: Use when responding to peer reviews (ARR/conference author response or journal response-to-reviewers letter).
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/rebuttal-letter
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Rebuttal Letter

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/rebuttal-letter) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when responding to peer reviews (ARR/conference author response or journal response-to-reviewers letter).
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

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

### Rebuttal / response to reviewers
1. Split every review into atomic points and give each an ID (R1.1, R2.3, ...). Tag each as factual misunderstanding / request for experiment / clarification / disagreement / minor.
2. Decide priorities: answer first the points that drive the scores and the meta-review. Run cheap requested analyses if time allows.
3. Write each answer as: short thanks or acknowledgment, then a direct answer, then evidence (a new number, a quote with section and line, a citation), then the concrete change ("we will add X to Section 4"). Keep it polite and specific, never defensive.
4. Conference rebuttals: respect the character limit, open with a general response covering shared concerns, and don't add new results the venue forbids. Journal letters: quote each comment, reply, and point to tracked changes by page and line.
5. Check every claim against the paper. Don't promise anything you can't deliver for camera-ready.
6. Point out a factual reviewer error once, neutrally. Raise serious issues with the AC through the official channel only.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from TalentOS-AI/ai-agent-skills, file skills/rebuttal-letter/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
