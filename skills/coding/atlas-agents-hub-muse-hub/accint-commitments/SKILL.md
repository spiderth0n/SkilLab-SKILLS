---
name: accint-commitments
description: Triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime='outcome'). Use when the user needs a triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").
license: MIT
metadata:
  version: 1.0.0
  tags: coding, atlas-agents-hub-muse-hub, atlas-agents-hub-muse-hub
  tier: coding
  category: atlas-agents-hub-muse-hub
  origin: imported
  source_url: https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/accint-commitments
  source_license: MIT
  source_author: Muse AI Agent Presets contributors
---

# Accint Commitments

> Discovered in Atlas-Agents-Hub/muse-hub skill, imported from [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/accint-commitments) (MIT, by Muse AI Agent Presets contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").
- Not for: requests outside discovered in atlas-agents-hub/muse-hub. Say so and suggest a better-suited skill.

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

### Accint Commitments

Use the task's actual files, connected services, and project settings. Run included helpers from this skill folder. Set `SKILL_DIR` to its full path when a command uses that variable.

#### When to Use

Use this skill when you need triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").

Routing sugar over the two MCP verbs — no logic lives here.

1. List open promises: `acc commitments` (CLI, read-only observation).
2. For each closeable one: `acc_act(runtime="outcome", input={"ref": "<id>", "good": true|false, "note": "..."})`.
3. Provenance discipline: the default `self_graded` is a WEAK prior (credits at 0.25×).
   Pass `owner` only when the owner validated, `external`/`runtime` only when reality did
   (a real reply, a passing test, a world result). Never tag your own grade as reality.
4. Leave genuinely-waiting commitments open — `waiting` is a first-class clean state.

#### Example

**User request:**

> Triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").

#### Limitations

- Use this skill only when the task clearly matches its upstream source and local project context.
- Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
- Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.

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

Adapted from Atlas-Agents-Hub/muse-hub, file collections/library/skills/accint-commitments/SKILL.md, at commit 42df6aa0b2b4. Licence: MIT. Copyright Muse AI Agent Presets contributors. See LICENSE.txt or the repo's licenses/ folder.
