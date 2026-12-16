---
name: interview-system-designer
description: Use when designing a hiring loop, competency matrix, scoring rubric or question bank, or checking interviewer calibration. Plans the loop per role with interview_planner.py.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, interviews, alireza
  tier: architecture
  category: interviews
  origin: imported
  source_url: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/interview-system-designer
  source_license: MIT
  source_author: Alireza Rezvani and contributors
---

# Interview System Designer

> Interview design skill, imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/interview-system-designer) (MIT, by Alireza Rezvani and contributors) and normalised for SkilLab.

## When to use

- Use when designing a hiring loop, competency matrix, scoring rubric or question bank, or checking interviewer calibration.
- Not for: requests outside interview design. Say so and suggest a better-suited skill.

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

### Interview System Designer

Comprehensive interview loop planning and calibration support for role-based hiring systems.

#### Overview

Use this skill to create structured interview loops, standardize question quality, and keep hiring signal consistent across interviewers.

#### Core Capabilities

- Interview loop planning by role and level
- Round-by-round focus and timing recommendations
- Suggested question sets by round type
- Framework support for scoring and calibration
- Bias-reduction and process consistency guidance

#### Quick Start

```bash
# Generate a loop plan for a role and level
python3 the upstream file interview_planner.py --role "Senior Software Engineer" --level senior

# JSON output for integration with internal tooling
python3 the upstream file interview_planner.py --role "Product Manager" --level mid --json
```

#### Recommended Workflow

1. Run `the upstream file interview_planner.py` to generate a baseline loop.
2. Align rounds to role-specific competencies.
3. Validate scoring rubric consistency with interview panel leads.
4. Review for bias controls before rollout.
5. Recalibrate quarterly using hiring outcome data.

#### References

- `the upstream file interview-frameworks.md`
- `the upstream file bias_mitigation_checklist.md`
- `the upstream file competency_matrix_templates.md`
- `the upstream file debrief_facilitation_guide.md`

#### Common Pitfalls

- Overweighting one round while ignoring other competency signals
- Using unstructured interviews without standardized scoring
- Skipping calibration sessions for interviewers
- Changing hiring bar without documenting rationale

#### Best Practices

1. Keep round objectives explicit and non-overlapping.
2. Require evidence for each score recommendation.
3. Use the same baseline rubric across comparable roles.
4. Revisit loop design based on quality-of-hire outcomes.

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
Interview plan: <the main deliverable, following the workflow above>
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

Adapted from alirezarezvani/claude-skills, file engineering/skills/interview-system-designer/SKILL.md, at commit 40b19f35dbeb. Licence: MIT. Copyright Alireza Rezvani and contributors. See LICENSE.txt or the repo's licenses/ folder.
