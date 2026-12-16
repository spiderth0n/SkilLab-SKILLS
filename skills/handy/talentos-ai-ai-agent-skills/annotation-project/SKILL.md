---
name: annotation-project
description: Use when building a labeled dataset (annotation scheme, guidelines, LLM pre-annotation, human adjudication, inter-annotator agreement, data statement and licensing).
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/annotation-project
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Annotation Project

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/annotation-project) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when building a labeled dataset (annotation scheme, guidelines, LLM pre-annotation, human adjudication, inter-annotator agreement, data statement and licensing).
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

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

### Dataset / annotation project
1. Sourcing: check the site's terms of service, robots.txt and the copyright/license of the data. Record provenance (URL and crawl date) for every item. Strip personal data you don't need.
2. Scheme: define labels grounded in the literature, each with a definition, positive and negative examples, and decision rules for borderline cases. Write guidelines.md and version it.
3. Pilot: have 2+ annotators label 50-100 items, compute agreement, revise the guidelines, and repeat until agreement is stable.
4. LLM pre-annotation (optional): use a fixed prompt, model, version and temperature 0, and log everything. Humans must review every item. Report LLM-human agreement separately, and keep an untouched human-only subset so you can measure LLM bias.
5. Agreement (if system pip is blocked by PEP 668: `python3 -m venv ~/.venv-research && ~/.venv-research/bin/pip install scikit-learn statsmodels krippendorff`):
   - 2 annotators: `sklearn.metrics.cohen_kappa_score(a,b)`. Use `weights='quadratic'` for ordinal labels.
   - Fixed group of 3+ annotators: `statsmodels.stats.inter_rater.fleiss_kappa(aggregate_raters(M)[0])`.
   - Missing labels or any setup: `krippendorff.alpha(reliability_data=R, level_of_measurement='nominal')` (rows = annotators, use np.nan for missing).
   Report agreement per label plus a confusion matrix, and resolve disagreements through a documented adjudicator.
6. Splits: train/dev/test with no leakage (split by entity or time). Publish baselines.
7. Release: write a data statement (Bender & Friedman 2018) or datasheet, pick a license (e.g. CC BY-NC 4.0 if the source requires it), and publish the guidelines, annotator pay and demographics if collected, and the intended uses. Go through ethics review if human subjects are involved.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/annotation-project/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
