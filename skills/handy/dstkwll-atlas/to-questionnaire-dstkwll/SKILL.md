---
name: to-questionnaire-dstkwll
description: Draft a questionnaire for another person or group to supply missing facts or decisions, asynchronously or in a meeting; not a live interview with the user. Use when the user needs a draft a questionnaire for another person or group to supply missing facts or decisions, asynchronously or in a meeting; not a live interview with the user.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, dstkwll-atlas, dstkwll-atlas
  tier: handy
  category: dstkwll-atlas
  origin: imported
  source_url: https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/satchel/skills/to-questionnaire
  source_license: MIT
  source_author: Dan Stockwell
---

# To Questionnaire Dstkwll

> Discovered in dstkwll/atlas skill, imported from [dstkwll/atlas](https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/satchel/skills/to-questionnaire) (MIT, by Dan Stockwell) and normalised for SkilLab.

## When to use

- Use when the user needs a draft a questionnaire for another person or group to supply missing facts or decisions, asynchronously or in a meeting; not a live interview with the user.
- Not for: requests outside discovered in dstkwll/atlas. Say so and suggest a better-suited skill.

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

Turn something the user cannot answer alone into a **questionnaire**: a document they can hand to someone who holds the missing knowledge or decision. Aim at the **gap** between what that recipient knows and what the user needs back.

**Grill the send, not the subject.** Establish who it goes to and what the answers must enable. Use what the user already supplied; ask only for missing recipient context or purpose that would materially change the questions, or draft with labeled assumptions when the user wants a draft now. The user need not answer the very questions they are asking you to prepare.

- **Who is it going to?** Identify the recipient's role, relevant knowledge and relationship to the user so tone and context fit them. With several recipients, make each person's questions clear rather than assuming everyone knows or decides the same things.
- **What do you need back?** Identify the facts or decisions the user must walk away able to act on. Distinguish recipient decisions from requests for advice. Use known answers as context; keep assumptions visibly provisional.
- **Write the questionnaire.** Cover every item the user needs back and any other material gap with a question the intended recipient can answer. Put the important questions first and prerequisites before dependent questions. Express a dependency simply, such as “If yes, …”.

Give the recipient enough context to answer without this conversation: an asynchronous questionnaire may get only one pass. Include only material appropriate for that recipient; omit unrelated or restricted internal details. Flag any question that cannot be answered with shareable context, and continue drafting the rest. Keep questions neutral, one idea at a time. Where options help, allow an unlisted answer, uncertainty or a conditional answer. Do not smuggle a preferred decision into the question or supply answers on the recipient's behalf.

#### Document shape

Adapt the shape to the user's requested format. A short questionnaire can be a short list; use theme headings when they help.

- **Purpose:** the decision or action the answers will support.
- **Context:** the relevant facts and labeled assumptions, briefly.
- **How to answer:** the supplied deadline or effort expectation, if any. Partial answers and “I don't know” are useful; invite the recipient to distinguish facts from estimates.
- **Questions:** important first, grouped where useful, with room for answers in a document. Add a brief reason only where a question could be misunderstood or receive an unhelpful answer.
- **Anything else?** Invite missing context that could change the decision.

Return the draft in the requested place and format; without a requested destination, return it in the response. If the user wants a saved Markdown file and no location is established, use `to-questionnaire-<topic-slug>.md` in the working directory and report its path. Drafting does not itself authorize sending the questionnaire or collecting responses.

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

Adapted from dstkwll/atlas, file plugins/satchel/skills/to-questionnaire/SKILL.md, at commit f04dbf702ac6. Licence: MIT. Copyright Dan Stockwell. See LICENSE.txt or the repo's licenses/ folder.
