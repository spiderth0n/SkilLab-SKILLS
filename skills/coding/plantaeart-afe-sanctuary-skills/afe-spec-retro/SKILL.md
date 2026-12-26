---
name: afe-spec-retro
description: 'Use when you need to write specs for an area of a project that already exists and has none: read the code, docs and tests, write what the software really does today, tag the tests that prove it. Not for new features (that is afe-spec).'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-spec-retro
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Spec Retro

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-spec-retro) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when you need to write specs for an area of a project that already exists and has none: read the code, docs and tests, write what the software really does today, tag the tests that prove it.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Spec an existing area (retro-spec)

Read `afe-spec` first (format, statuses, the project's own convention). A retro-spec describes **what the software does today**, proven by tests that already exist. It is not a wish list and not a refactor plan.

#### Method, per capability

1. **Pick the area and the spec type** the project's convention uses. List what has no spec yet (the project's audit command if it has one; otherwise compare the code folders, docs and test files against the existing specs). List the capabilities from the docs, the routes or commands, the server code and the UI. One capability = one spec (3 to 10 rules). Set a risk level where the project uses one (security, data loss and trust boundaries are the highest).
2. **Read the code and the existing tests of the capability**, not only the docs: the docs can be stale. Where docs and code disagree, the code (and a passing test) is the behavior; report the gap in the hand-over and fix the doc only if the user asks.
3. **Write the rules from observed behavior**: status codes, message keys, state fields, limits (constants), refusals. Quote the real identifiers. A rule you cannot point to in code or a test is not written; list it in the hand-over.
4. **Link existing tests, tag them**: for each rule find the test that proves it and give it a test code at the start of its title, using the project's scheme and its "next free code" tool or the highest code plus one. A title change is the only edit to a test; never change its body to fit the spec. If the title is referenced by a doc or a name filter, update that reference.
5. **No test proves a rule?** Either write the test now (from the spec; it must pass against current behavior) or leave the spec at the status below "implemented" with the missing test codes planned in Acceptance, and list the gap in the hand-over. Never mark a spec implemented with an unproven rule, and never delete a rule only because nothing tests it.
6. **Bugs found**: a behavior that is clearly a bug is not blessed and not written. Report it in the hand-over; write the intended rule only if the user said so.
7. Move the spec to its final status and rebuild the index and run the project's spec check, if it has them.

#### Rules for the work

- Parallel runs (subagents) split by **spec type** (each owns its folder) and by **test file** (a test file is retitled by exactly one agent). Test-code numbers are allocated from disjoint ranges given in the brief, so two agents never take the same code; run the check at the end.
- Only retitle tests that a rule really needs; do not tag everything. Untagged tests stay valid. A tagged title that names no spec is an orphan and fails the check. Run the project's formatter on each retitled test file: longer titles reflow.
- Specs say nothing about the version of a tool, engine or adapter; describe a limit by its behavior.
- Do not touch behavior, doc content or test bodies in a retro-spec pass. If the code needs a fix, report it.
- Hand over per area: specs written, tests tagged, behaviors left out because nothing proves them, bugs seen, anything not proven.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-spec-retro/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
