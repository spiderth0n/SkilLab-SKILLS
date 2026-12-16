---
name: finetuning
description: 'Fine-tune models on Microsoft Foundry using SFT (supervised), DPO (preference), or RFT (reinforcement with graders). Covers dataset preparation, training job submission, deployment, and evaluation. USE FOR: fine-tune, SFT, DPO, RFT, training data, grader, distillation, fine-tuned model, training job, large file upload, calibrate grader, deploy fine-tuned model, evaluate fine-tuned model. DO NOT USE FOR: general model deployment without fine-tuning (use deploy-model), agent creation (use agents), prompt optimization without training (use prompt-optimizer).'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, microsoft-skills, microsoft-skills
  tier: coding
  category: microsoft-skills
  origin: imported
  source_url: https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/microsoft-foundry/finetuning
  source_license: MIT
  source_author: Microsoft Corporation
---

# Finetuning

> Imported from microsoft/skills skill, imported from [microsoft/skills](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/microsoft-foundry/finetuning) (MIT, by Microsoft Corporation) and normalised for SkilLab.

## When to use

- Use when the user needs a fine-tune models on Microsoft Foundry using SFT (supervised), DPO (preference), or RFT (reinforcement with graders).
- Not for: requests outside imported from microsoft/skills. Say so and suggest a better-suited skill.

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

### Fine-Tuning on Microsoft Foundry

Fine-tune models using SFT (supervised), DPO (preference), or RFT (reinforcement with graders). Covers dataset prep, training, deployment, and evaluation.

#### When to Use

Use this sub-skill when the user asks about:
- Fine-tuning a model (SFT, DPO, or RFT)
- Preparing, validating, or formatting training data
- Submitting, monitoring, or diagnosing training jobs
- Calibrating graders or pass thresholds for RFT
- Deploying or evaluating a fine-tuned model
- Choosing between training types (SFT vs DPO vs RFT)
- Distillation, synthetic data generation, or dataset quality scoring
- Large file uploads for training data
- Cleaning up fine-tuning resources (files, deployments)

**Do NOT use for:** General model deployment without fine-tuning (use deploy-model), agent creation (use agents), prompt optimization without training (use prompt-optimizer).

#### Workflows

| Stage | Guide |
|-------|-------|
| **Quick start** | workflows/quickstart.md |
| **Full pipeline** | workflows/full-pipeline.md |
| **Create data** | workflows/dataset-creation.md |
| **Iterate** | workflows/iterative-training.md |
| **Diagnose** | workflows/diagnose-poor-results.md |

#### References

| Topic | File |
|-------|------|
| SFT vs DPO vs RFT | the upstream file training-types.md |
| Hyperparameters | the upstream file hyperparameters.md |
| Data formats | the upstream file dataset-formats.md |
| Grader design (RFT) | the upstream file grader-design.md |
| Reward hacking | the upstream file reward-hacking.md |
| Agentic RFT (tools) | the upstream file agentic-rft.md |
| Deployment | the upstream file deployment.md |
| Training curves | the upstream file training-curves.md |
| Evaluation | the upstream file evaluation.md |
| Vision fine-tuning | the upstream file vision-fine-tuning.md |
| Large file uploads | the upstream file large-file-uploads.md |
| Platform gotchas | the upstream file platform-gotchas.md |

#### Scripts

| Script | Purpose |
|--------|---------|
| `the upstream file submit_training.py` | Submit SFT/DPO/RFT jobs |
| `the upstream file monitor_training.py` | Poll job until completion |
| `the upstream file calibrate_grader.py` | Find optimal RFT pass_threshold |
| `the upstream file check_training.py` | Analyze curves, list checkpoints |
| `the upstream file deploy_model.py` | Deploy via ARM REST API |
| `the upstream file evaluate_model.py` | LLM judge evaluation |
| `the upstream file convert_dataset.py` | Convert between SFT/DPO/RFT formats |
| `the upstream file generate_distillation_data.py` | Generate synthetic training data |
| `the upstream file score_dataset.py` | Quality scoring on training data |
| `the upstream file cleanup.py` | Delete old files and deployments |
| `the upstream file validate` | Data validators (SFT, DPO, RFT) + stats |

#### Rules

1. **Always baseline first** — evaluate the base model before fine-tuning
2. **Validate data** before submitting — run `the upstream file validate_sft.py`
3. **Calibrate RFT graders** — target 25-50% failure rate on the base model
4. **Evaluate checkpoints** — don't blindly deploy the final one
5. **Measure token cost** alongside accuracy when comparing models

#### Quick Reference

| Task | Command |
|------|---------|
| Validate SFT data | `python the upstream file validate_sft.py data.jsonl` |
| Submit SFT job | `python the upstream file submit_training.py --model gpt-4.1-mini --training-file train.jsonl --validation-file val.jsonl --type sft` |
| Monitor job | `python the upstream file monitor_training.py --job-id ftjob-xxx` |
| Analyze curves | `python the upstream file check_training.py --job-id ftjob-xxx` |
| Deploy model | `python the upstream file deploy_model.py --model-id ft:gpt-4.1-mini:... --name my-eval` |
| Evaluate model | `python the upstream file evaluate_model.py --deployment-name my-eval --test-file test.jsonl` |

#### Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| "API version not supported" | Older `openai` SDK on `/v1/` endpoint | Upgrade to `openai>=1.0` |
| "does not support fine-tuning with Standard TrainingType" | OSS model needs `globalStandard` | Use `--use-rest` flag or script auto-falls back |
| Job stuck in post-training eval | Under-provisioned tool endpoint (RFT) | Scale to S2+, enable Always On |
| "DeploymentNotReady" after ARM succeeds | ARM/data-plane race condition | Delete and recreate deployment, wait 5 min |
| Content safety block at deployment | PII-dense training data | Remove problematic document types |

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

Adapted from microsoft/skills, file .github/plugins/azure-skills/skills/microsoft-foundry/finetuning/SKILL.md, at commit a50fc3f32c92. Licence: MIT. Copyright Microsoft Corporation. See LICENSE.txt or the repo's licenses/ folder.
