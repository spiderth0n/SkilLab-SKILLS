---
name: forecast-models
description: Guidance for the demand forecasting models that predict parcel volume per depot for the Mossback capacity planner. Covers model training, model features, feature engineering, training data, holdout windows, model accuracy, error metrics, model retraining, model versions, model registry entries, model rollout, and model rollback. Also covers the nightly training job, the weekly accuracy report, how forecasts are written to the planner tables, and how a depot manager's manual override interacts with a forecast. supports adding a feature, diagnosing a bad forecast, retraining after a holiday period, and promoting a new model version. Use when the user mentions a forecast, the planner, demand, capacity, volume prediction, a model, training, accuracy, features, or retraining, or asks why a depot's forecast is wrong or how to improve it. Always follows the Mossback platform conventions, house style, and established best practices.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mblode-agent-skills, mblode-agent-skills
  tier: architecture
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/crowded-skill-listing/base/.agents/skills/forecast-models
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Forecast Models

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/crowded-skill-listing/base/.agents/skills/forecast-models) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when the user mentions a forecast, the planner, demand, capacity, volume prediction, a model, training, accuracy, features, or retraining, or asks why a depot's forecast is wrong or how to improve it.
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Forecast Models

#### Rules

- Training code lives in `forecast/train.py`; features in `forecast/features/`.
- The holdout window is always the most recent 28 days. Do not tune on it.
- A new model version is promoted with `python -m forecast.promote <version>` only when its error on the holdout beats the live version for at least 80% of depots.
- A manual override in `planner_overrides` always wins over a forecast for its date range.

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
Design: <the main deliverable, following the workflow above>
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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/crowded-skill-listing/base/.agents/skills/forecast-models/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
