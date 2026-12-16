---
name: support-replies
description: Drafts a reply to a Heron Press support conversation. Use when asked to 'draft a support reply', 'answer this customer', or 'how should we respond to this ticket'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/support-replies
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Support Replies

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/support-replies) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "draft a support reply", "answer this customer", or "how should we respond to this ticket".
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

### Support Replies

#### Steps

1. Read the whole conversation. Answer the question the customer is blocked on in the first sentence.
2. Give steps as a numbered list when there are three or more.
3. Say what happens next and who does it.
4. Run the tells check below before sending the draft to the agent.

#### Tells to remove

These mark a draft as machine-written. Remove every one before handing over.

- Openers that announce the topic: "In today's fast-paced world", "Let's dive in".
- Groups of three adjectives or three examples where one would do.
- "Not just X, but Y" and "It's not about X, it's about Y".
- A closing paragraph that restates the reply.
- "Delve", "leverage", "seamless", "robust".
- Rhetorical questions used as transitions.
- "I hope this helps" and "Please don't hesitate to reach out".

#### Gotchas

- A refund over 100 pounds is offered by a team lead, not in a drafted reply.
- Do not quote another customer's conversation, even anonymised.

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/duplicated-tells-list/base/skills/support-replies/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
