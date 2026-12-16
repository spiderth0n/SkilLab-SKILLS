---
name: runbook-generator
description: Use when a service needs runbooks for deploy, incident response, maintenance or rollback, before launch. Generates them per environment with runbook_generator.py.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, reliability, alireza
  tier: architecture
  category: reliability
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/runbook-generator
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Runbook Generator

> Reliability and incident response skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/runbook-generator) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when a service needs runbooks for deploy, incident response, maintenance or rollback, before launch.
- Not for: requests outside reliability and incident response. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Runbook Generator

**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** DevOps / Site Reliability Engineering

---

#### Overview

Generate operational runbooks quickly from a service name, then customize for deployment, incident response, maintenance, and rollback workflows.

#### Core Capabilities

- Runbook skeleton generation from a CLI
- Standard sections for start/stop/health/rollback
- Structured escalation and incident handling placeholders
- Reference templates for deployment and incident playbooks

---

#### When to Use

- A service has no runbook and needs a baseline immediately
- Existing runbooks are inconsistent across teams
- On-call onboarding requires standardized operations docs
- You need repeatable runbook scaffolding for new services

---

#### Quick Start

```bash
# Print runbook to stdout
python3 the upstream file runbook_generator.py payments-api

# Write runbook file
python3 the upstream file runbook_generator.py payments-api --owner platform --output the upstream file payments-api.md
```

---

#### Recommended Workflow

1. Generate the initial skeleton with `the upstream file runbook_generator.py`.
2. Fill in service-specific commands and URLs.
3. Add verification checks and rollback triggers.
4. Dry-run in staging.
5. Store runbook in version control near service code.

---

#### Reference Docs

- `the upstream file runbook-templates.md`

---

#### Common Pitfalls

- Missing rollback triggers or rollback commands
- Steps without expected output checks
- Stale ownership/escalation contacts
- Runbooks never tested outside of incidents

#### Best Practices

1. Keep every command copy-pasteable.
2. Include health checks after every critical step.
3. Validate runbooks on a fixed review cadence.
4. Update runbook content after incidents and postmortems.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Plan: <the main deliverable, following the workflow above>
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

Adapted from alirezarezvani/claude-skills, file engineering/skills/runbook-generator/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
