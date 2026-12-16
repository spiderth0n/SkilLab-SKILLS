---
name: sop-writer
description: Writes standard operating procedures with purpose, scope, roles, numbered steps, checks, exceptions and revision history. Use when the user wants a business process documented as an SOP, checklist or procedure for non-engineers.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, operations
  tier: handy
  category: operations
  origin: original
---

# SOP Writer

> Operations and project management skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user wants a business process documented as an SOP or checklist.
- Not for: requests outside operations and project management. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Confirm the process boundaries, owner and who performs each step.
2. Write numbered, single-action steps with the system or form named.
3. Add quality checks, exceptions and what to do when a step fails.
4. Include a revision table and review date.
5. Offer a one-page checklist version.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: A 9-step SOP for processing vendor invoices, owned by Finance Ops.
Plan: Purpose, scope, roles (AP clerk, approver). Steps: 1 Receive invoice in the AP inbox. 2 Match to PO in the ERP. 3 Check the GST number. 4-9 approve, post, pay, archive.
Exceptions: no PO, send to the buyer within 1 day.
Next options:
1. Make the checklist version
2. Draw it as a flowchart
3. Add a RACI table
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
