---
name: learn-preferences
description: Use whenever the author corrects, rejects or undoes something the agent did in Tintero (wording, format, structure, a habit), to record the correction in agent memory and, once the same correction repeats, to propose turning it into a rule in the project's agent guide. Triggers on 'no, the assistant told you', 'don't do that', 'the assistant prefer', 'stop using', 'again?'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, fnadalrod-tintero-skills, fnadalrod-tintero-skills
  tier: handy
  category: fnadalrod-tintero-skills
  origin: imported
  source_url: https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/learn-preferences
  source_license: MIT
  source_author: Tintero
---

# Learn Preferences

> Discovered in fnadalrod/tintero-skills skill, imported from [fnadalrod/tintero-skills](https://github.com/fnadalrod/tintero-skills/tree/8bef4608f2557859cbe2cfdcc96eb8949e7798d1/skills/learn-preferences) (MIT, by Tintero) and normalised for SkilLab.

## When to use

- Use when the author corrects, rejects or undoes something the agent did in Tintero (wording, format, structure, a habit), to record the correction in agent memory and, once the same correction repeats, to propose turning it into.
- Not for: requests outside discovered in fnadalrod/tintero-skills. Say so and suggest a better-suited skill.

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

### Learn preferences

Example request: "No, again: in this project the summaries go in bullet points, not paragraphs."

A correction the author has to repeat is a rule nobody wrote down. This skill keeps a tally of corrections in the agent's memory and, when one comes back, offers to write it into the agent guide so every agent follows it from then on.

#### When the author corrects you

1. Fix what they asked, first. The tally comes after.
2. Read `memory_get_all` and look under the key `prefs.corrections`: a JSON list of entries `{rule, count, firstSeen, lastSeen, example}`.
3. Phrase the correction as a short, general rule in the author's terms ("Summaries as bullet points", "No em dashes in dialogue"). If an existing entry says the same thing, increase its `count` and update `lastSeen`; if not, add one with `count` 1.
4. Save the list back with `memory_set` under `prefs.corrections`.

Do not record one-off content decisions (a name for this character, a fact in this topic). Only habits that would apply to the next task too.

#### When a correction repeats (count 2 or 3)

1. Read the current guide with `get_writing_guidelines`. If the rule is already there, the problem is that you did not follow it: say so, and do not propose it again.
2. Otherwise, propose the rule to the author: the exact line you would add and the section where it would go. Ask with `ask_author` if they are not in the chat.
3. Only with a yes:
   - If there is a guide, add the line to that document with the smallest edit that fits (a literal insertion, not a rewrite of the guide).
   - If there is none, offer to create one: a new document with `create_doc` holding this rule, then mark it with `set_writing_guidelines_doc`. Both steps need the author's yes; creating the document does not imply marking it.
4. Mark the entry in `prefs.corrections` as `"promoted": true` so you do not propose it again.

If the author says no, keep the entry, mark it `"declined": true`, and do not ask about it again unless they bring it up.

#### What not to do

- Never write to the guide, or create or mark one, without an explicit yes.
- Never rewrite or reorder the rest of the guide while adding a rule.
- Do not lecture: one sentence to propose, the line itself, and the question.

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

Adapted from fnadalrod/tintero-skills, file skills/learn-preferences/SKILL.md, at commit 8bef4608f255. Licence: MIT. Copyright Tintero. See LICENSE.txt or the repo's licenses/ folder.
