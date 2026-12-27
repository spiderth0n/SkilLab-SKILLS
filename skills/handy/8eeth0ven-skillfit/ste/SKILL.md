---
name: ste
description: Explain technical ideas in clear, precise language. Use when an explanation is confusing, jargon-heavy, vague, or hard to follow, or when the user asks for Standard Technical English.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, 8eeth0ven-skillfit, 8eeth0ven-skillfit
  tier: handy
  category: 8eeth0ven-skillfit
  origin: imported
  source_url: https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/23jmo__jmo-skills/ste
  source_license: MIT
  source_author: SkillFit contributors
---

# Ste

> Discovered in 8eeth0ven/skillfit skill, imported from [8eeth0ven/skillfit](https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/23jmo__jmo-skills/ste) (MIT, by SkillFit contributors) and normalised for SkilLab.

## When to use

- Use when an explanation is confusing, jargon-heavy, vague, or hard to follow, or when the user asks for Standard Technical English.
- Not for: requests outside discovered in 8eeth0ven/skillfit. Say so and suggest a better-suited skill.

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

### Clear Technical English

Explain the subject so the reader can understand it on the first pass without losing technical accuracy.

#### Write the explanation

- Start with what the thing does and why it matters.
- Use one main idea per sentence.
- Prefer common, concrete words. Keep a technical term when it is the correct term, then define it the first time.
- Expand an acronym the first time you use it.
- Prefer active voice and name the actor: say what component performs each action.
- State cause and effect directly.
- Put steps in the order they happen.
- Separate confirmed behavior, assumptions, and recommendations.
- Use a short example when the idea is abstract.
- Use lists for steps or parallel items. Use prose when the ideas depend on one another.
- Remove filler, vague intensifiers, and decorative jargon.

Do not make the explanation less accurate just to make it shorter. If a detail is uncertain, say what is unknown and what would verify it.

#### Check the result

Before finishing, confirm that every pronoun has a clear referent, every technical term is defined or familiar to the intended reader, and each step says what changes and why.

This skill follows the general goals of clear technical communication. It does not certify formal ASD-STE100 compliance.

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

Adapted from 8eeth0ven/skillfit, file library/23jmo__jmo-skills/ste/SKILL.md, at commit cfa99770bbfa. Licence: MIT. Copyright SkillFit contributors. See LICENSE.txt or the repo's licenses/ folder.
