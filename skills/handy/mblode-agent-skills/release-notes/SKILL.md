---
name: release-notes
description: Writes Heron Press release notes for the product changelog from the merged changes since the last release. Use when asked to 'write the release notes', 'update the changelog', or 'what shipped this week'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/release-notes
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Release Notes

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/release-notes) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "write the release notes", "update the changelog", or "what shipped this week".
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Release Notes

#### Steps

1. Run `npm run changes` to list the merged changes since the last release tag.
2. Drop anything a customer cannot see.
3. Write one line per change, from the customer's side, most valuable first.
4. Add the entry to the top of `src/content/changelog.mdx` under a heading with the release date.
5. Run the tells check below before handing over.

#### Writing well

- Good writing is clear and concise.
- Always consider your audience.
- Use the active voice where possible.
- Proofread carefully for spelling and grammar.
- Read your writing aloud to hear how it flows.

#### Tells to remove

These mark a draft as machine-written. Remove every one before handing over.

- Openers that announce the topic: "In today's fast-paced world", "Let's dive in".
- Groups of three adjectives or three examples where one would do.
- "Not just X, but Y" and "It's not about X, it's about Y".
- A closing paragraph that restates the post.
- Bold on phrases that are not terms being defined.
- "Delve", "leverage", "seamless", "robust", "landscape", "tapestry".
- Rhetorical questions used as transitions.
- Sentences that start with "Additionally", "Furthermore", or "Moreover".

#### Gotchas

- A change behind a flag that is off for customers is not released. Leave it out until the flag is on for everyone.
- Never describe a fix by naming the customer who reported it.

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/release-notes/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
