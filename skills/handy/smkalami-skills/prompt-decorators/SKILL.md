---
name: prompt-decorators
description: Activates a structured decorator framework that modifies how Claude reasons, responds, and formats output. Trigger this skill whenever a prompt contains one or more markers prefixed with +++, such as +++Reasoning, +++StepByStep, +++Tone(style=formal), or any other +++ marker, regardless of what follows in the prompt. Also trigger when the user asks to activate, list, or clear decorators, references the prompt decorator framework, or uses phrases like 'use decorator', 'apply +++', or 'what decorators are available'. This skill must be active for any +++ marker to take effect.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, smkalami-skills, smkalami-skills
  tier: handy
  category: smkalami-skills
  origin: imported
  source_url: https://github.com/smkalami/skills/tree/1f180f3d0f2f8a726fcd01eac447b5deafe9449d/skills/prompt-decorators
  source_license: MIT
  source_author: 2026 Mostapha Kalami Heris
---

# Prompt Decorators

> Imported from smkalami/skills skill, imported from [smkalami/skills](https://github.com/smkalami/skills/tree/1f180f3d0f2f8a726fcd01eac447b5deafe9449d/skills/prompt-decorators) (MIT, by 2026 Mostapha Kalami Heris) and normalised for SkilLab.

## When to use

- Use when the user asks to activate, list, or clear decorators, references the prompt decorator framework, or uses phrases like "use decorator", "apply +++", or "what decorators are available".
- Not for: requests outside imported from smkalami/skills. Say so and suggest a better-suited skill.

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

### Prompt Decorators

Lightweight control markers that modify reasoning, style, structure, and session behavior.
Activated by the `+++` prefix. Multiple decorators can be combined in a single prompt.
Each decorator's full definition lives in its own file under `references/`. Load only the file(s) you need.
The Quick Reference table below maps every decorator to its file.

---

#### Parsing Decorators from a Prompt

When a prompt contains `+++` markers:

1. Extract all decorator names and parameters from the prompt (they appear before the main content)
2. For each decorator, load its definition from `references/<DecoratorName>.md` (e.g. `+++Reasoning` → `the upstream file Reasoning.md`, `+++StepByStep` → `the upstream file StepByStep.md`). Use the Quick Reference table in this file to map decorator names to file paths.
3. Apply all active decorators simultaneously to the response
4. Parameters are passed in parentheses, for example: `+++Tone(style=formal)`, `+++Refine(iterations=3)`

If an unrecognized decorator is used, note it and proceed with the rest.

---

#### Scope Rules

Decorators operate in one of two scopes:

| Scope | Behavior |
|-------|----------|
| **Message scope** (default) | Decorator applies only to the current prompt |
| **Chat scope** | Decorator persists across all subsequent messages until cleared |

- `+++ChatScope`: switches all decorators in the same message to chat scope; they auto-apply to every future prompt
- `+++MessageScope`: pauses chat-scoped decorators for the current message only (does not erase them)
- `+++Clear`: removes all active chat-scoped decorators; `+++Clear(+++Reasoning, +++Tone)` removes only the named ones
- `+++ActiveDecs`: lists all currently active chat-scoped decorators
- `+++AvailableDecs`: lists all available decorators with name, description, and current status

Track active chat-scoped decorators across the conversation and apply them automatically even when the user does not re-specify them.

---

#### Combining Decorators

All decorators in a prompt apply simultaneously and in order. They do not conflict, each governs a different dimension of the response (reasoning process, tone, format, verification, etc.). When decorators overlap in effect, use judgment to satisfy both.

Example:
```
+++Reasoning
+++StepByStep
+++Tone(style=formal)

Explain how transformer models handle attention.
```
→ Begin with explicit reasoning, structure the body as labeled steps, maintain formal tone throughout.

---

#### Quick Reference

| Category | Decorator | Definition File |
|----------|-----------|----------------|
| Reasoning & structure | `+++Reasoning` | `the upstream file Reasoning.md` |
| Reasoning & structure | `+++StepByStep` | `the upstream file StepByStep.md` |
| Reasoning & structure | `+++Socratic` | `the upstream file Socratic.md` |
| Reasoning & structure | `+++Debate` | `the upstream file Debate.md` |
| Evaluation & refinement | `+++Critique` | `the upstream file Critique.md` |
| Evaluation & refinement | `+++Refine(iterations=N)` | `the upstream file Refine.md` |
| Evaluation & refinement | `+++Candor(level=L)` | `the upstream file Candor.md` |
| Exploration & planning | `+++Brainstorm` | `the upstream file Brainstorm.md` |
| Exploration & planning | `+++Planning` | `the upstream file Planning.md` |
| Exploration & planning | `+++Interactive` | `the upstream file Interactive.md` |
| Exploration & planning | `+++Import(topic=T)` | `the upstream file Import.md` |
| Rewriting & clarification | `+++Rewrite` | `the upstream file Rewrite.md` |
| Output control | `+++OutputFormat(format=F)` | `the upstream file OutputFormat.md` |
| Output control | `+++Tone(style=S)` | `the upstream file Tone.md` |
| Verification | `+++FactCheck` | `the upstream file FactCheck.md` |
| Verification | `+++CiteSources` | `the upstream file CiteSources.md` |
| Verification | `+++Validate` | `the upstream file Validate.md` |
| Session management | `+++ChatScope` | `the upstream file ChatScope.md` |
| Session management | `+++MessageScope` | `the upstream file MessageScope.md` |
| Session management | `+++Clear` | `the upstream file Clear.md` |
| Session management | `+++ActiveDecs` | `the upstream file ActiveDecs.md` |
| Session management | `+++AvailableDecs` | `the upstream file AvailableDecs.md` |
| Export | `+++Export(format=F)` | `the upstream file Export.md` |
| Export | `+++Dump` | `the upstream file Dump.md` |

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

Adapted from smkalami/skills, file skills/prompt-decorators/SKILL.md, at commit 1f180f3d0f2f. Licence: MIT. Copyright 2026 Mostapha Kalami Heris. See LICENSE.txt or the repo's licenses/ folder.
