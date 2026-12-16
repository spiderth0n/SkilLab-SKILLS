---
name: ticket-reply
description: Drafts a reply to a Fennel Desk customer ticket in the support team's voice. Use when asked to 'draft a reply', 'answer this ticket', or 'how should we respond to this customer'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/claude-only-frontmatter/base/skills/ticket-reply
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Ticket Reply

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/claude-only-frontmatter/base/skills/ticket-reply) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "draft a reply", "answer this ticket", or "how should we respond to this customer".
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

### Ticket Reply

#### Steps

1. Read the whole ticket thread, oldest message first. Find what the customer is actually blocked on; it is often not the first thing they asked.
2. Answer that in the first sentence.
3. Give the steps as a numbered list only when there are three or more.
4. Close with what happens next and who does it.

#### Gotchas

- Never promise a date for an unreleased feature. Say it is planned and offer to add them to the notify list.
- A refund request over 200 pounds is escalated to a team lead, not answered.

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/claude-only-frontmatter/base/skills/ticket-reply/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
