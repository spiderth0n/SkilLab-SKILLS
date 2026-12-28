---
name: atlas-to-tickets
description: Turn accepted scope into ordered, testable vertical-slice ticket drafts for an implementation handoff. Use when the user needs a turn accepted scope into ordered, testable vertical-slice ticket drafts for an implementation handoff.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, dstkwll-atlas, dstkwll-atlas
  tier: handy
  category: dstkwll-atlas
  origin: imported
  source_url: https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/atlas/skills/atlas-to-tickets
  source_license: MIT
  source_author: Dan Stockwell
---

# Atlas To Tickets

> Discovered in dstkwll/atlas skill, imported from [dstkwll/atlas](https://github.com/dstkwll/atlas/tree/f04dbf702ac6d64c64e140a608a12cf7cca3d1e9/plugins/atlas/skills/atlas-to-tickets) (MIT, by Dan Stockwell) and normalised for SkilLab.

## When to use

- Use when the user needs a turn accepted scope into ordered, testable vertical-slice ticket drafts for an implementation handoff.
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

Read the shared Atlas lead guidance for this assignment, then apply to-tickets. Announce the runbook and its purpose. The requested artifact is the outcome; preserve the current task's authority and stopping point. Do not start implementation or external publication merely because the artifact is ready.

Resolve these paths relative to this installed skill. The sibling `atlas` folder is required; if shared guidance is unavailable, report the missing dependency rather than claiming this skill ran. Install this entry point together with that folder. Do not substitute a donor skill or a remembered policy.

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

Adapted from dstkwll/atlas, file plugins/atlas/skills/atlas-to-tickets/SKILL.md, at commit f04dbf702ac6. Licence: MIT. Copyright Dan Stockwell. See LICENSE.txt or the repo's licenses/ folder.
