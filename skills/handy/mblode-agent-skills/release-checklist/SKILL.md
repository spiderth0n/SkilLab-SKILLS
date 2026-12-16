---
name: release-checklist
description: Prepares a Saltmarsh Booking production release for a person to start. Use when asked to 'prepare the release', 'is main ready to ship', or 'what is going out'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agents-md/evals/fixtures/instruction-creep/base/.claude/skills/release-checklist
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Release Checklist

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agents-md/evals/fixtures/instruction-creep/base/.claude/skills/release-checklist) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "prepare the release", "is main ready to ship", or "what is going out".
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

### Release Checklist

Agents prepare a release. A person starts the production deploy from the deploy dashboard.

1. List the commits on `main` since the last production tag.
2. Flag any commit that adds a migration, and confirm each one works with the code in the last production tag.
3. Flag any new environment variable and confirm it is in `infra/variables.tf`.
4. Confirm staging is running the commit that will ship.
5. Write the summary: what ships, which migrations run, which variables are new, and what to watch after.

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

Adapted from mblode/agent-skills, file skills/agents-md/evals/fixtures/instruction-creep/base/.claude/skills/release-checklist/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
