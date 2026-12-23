---
name: active-learning
description: Label smarter, not more — pick the most informative examples for annotation to maximize model gains per label. Use when the user needs a label smarter, not more — pick the most informative examples for annotation to maximize model gains per label.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, atlas-agents-hub-muse-hub, atlas-agents-hub-muse-hub
  tier: handy
  category: atlas-agents-hub-muse-hub
  origin: imported
  source_url: https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/active-learning
  source_license: MIT
  source_author: Muse AI Agent Presets contributors
---

# Active Learning

> Discovered in Atlas-Agents-Hub/muse-hub skill, imported from [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub/tree/42df6aa0b2b4740580a13e5a92c4391a3961b5ca/collections/library/skills/active-learning) (MIT, by Muse AI Agent Presets contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a label smarter, not more — pick the most informative examples for annotation to maximize model gains per label.
- Not for: requests outside discovered in atlas-agents-hub/muse-hub. Say so and suggest a better-suited skill.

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

### Active Learning

#### Working setup

Use the files, project settings, and connected tools available for this task. Read the relevant reference before changing an unfamiliar API or format. Run included commands from this skill folder, using the project's actual inputs.

#### When to use

- Labeling budget is the bottleneck and each label costs real money or expert
  time.
- The unlabeled pool is large and redundant (web crawls, logs, user queries).
- Building a classifier or preference model where the decision boundary region is
  small relative to the data.
- Cold-starting a model for a new domain with zero labeled data.
- Deciding which examples deserve expensive human review in a human-in-the-loop
  system.
- Preference data collection, where each judgment is costly and the informative
  comparisons are a small fraction of possible pairs.

#### Core concepts

- **Uncertainty sampling**: pick examples where the model is least confident —
  highest entropy, smallest margin between top classes, or largest disagreement
  across an ensemble/dropout passes. Simple and often the best baseline.
- **Query-by-committee**: train several models (or sample with dropout) and pick
  examples where they disagree most. Disagreement signals genuine ambiguity rather
  than single-model miscalibration.
- **Diversity sampling**: uncertainty alone clusters on near-duplicates. Constrain
  batches for coverage — cluster embeddings and sample across clusters, or use
  coreset methods that pick a representative subset.
- **Expected model change / expected error reduction**: pick the example whose
  label would most change the model or reduce expected error. Theoretically
  principled, computationally brutal; usually approximated.
- **Batch-mode active learning**: label in batches of tens to hundreds per round.
  Balance per-batch diversity against round latency — more rounds with smaller
  batches is statistically better but operationally slower.
- **Stopping criteria**: when the acquisition scores flatten, when validation
  accuracy plateaus across rounds, or when the marginal cost per point of accuracy
  exceeds the budget. Define this before starting.
- **Proxy models**: when the production model is expensive to retrain, use a
  smaller proxy for acquisition scoring. Validate that the proxy's uncertainty
  correlates with the real model's — otherwise you're optimizing the wrong thing.
- **Sampling bias**: active selection oversamples hard cases, skewing the training
  distribution. Account for this before deployment (reweighting, calibration on
  random samples).

#### Practical workflow

1. **Seed with a small random set.** Label 100–500 random examples to get a
   baseline model. Random seeds avoid pathological early bias toward one region.
2. **Set up the random baseline.** Run a parallel random-sampling track from the
   start. This is your ROI evidence — without it you can't tell if active learning
   is helping.
3. **Choose an acquisition function.** Start with margin/entropy uncertainty +
   embedding-diversity constraint. It's the 80/20 choice; only reach for fancier
   methods if this underperforms random sampling.
4. **Run the loop.** Score the pool → select a diverse batch → label → retrain (or
   fine-tune incrementally) → evaluate on a fixed held-out set. Keep the eval set
   fixed across rounds so progress is comparable.
5. **Track the learning curve.** Plot accuracy vs. cumulative labels for active vs.
   random. The gap is your ROI evidence. If active isn't beating random by round 3,
   debug the acquisition function or the pool.
6. **Watch for sampling bias.** Active learning oversamples hard/ambiguous cases,
   which skews the training distribution. For final model calibration, mix in a
   random sample or reweight.
7. **Stop deliberately.** When the curve flattens or the cost-per-gain crosses your
   threshold, stop and do a final training run on everything labeled.

Checklist for an active learning run:
- Random-sampling baseline running in parallel for comparison.
- Fixed held-out eval set, untouched by acquisition.
- Batch diversity enforced (no 500 near-duplicates).
- Stopping rule defined up front.
- Final calibration accounts for selection bias.

#### Common pitfalls

- **Uncertainty without diversity.** The model is uncertain about a whole cluster
  of duplicates; you label all of them and learn one thing 500 times.
- **No random baseline.** Active learning sometimes loses to random sampling
  (small pools, noisy labels, miscalibrated models). Without the baseline you'll
  never know.
- **Retraining cost killing the loop.** Full retraining of a large model per round
  is often infeasible; use incremental fine-tuning or a small proxy model for
  acquisition scoring.
- **Biased final dataset.** The actively-selected set is not representative — it's
  enriched for hard cases. Calibrate on a random sample before deployment.
- **Cold-start failure.** With a tiny seed set the model's uncertainty estimates
  are noise. Seed adequately and consider pure diversity sampling for the first
  rounds.
- **Label noise amplification.** Active learning preferentially selects ambiguous
  examples, which are exactly the ones annotators disagree on. Pair with
  adjudication or the "informative" examples are just noise.
- **Proxy-target mismatch.** The proxy model's uncertainty doesn't reflect the
  production model's. Validate the correlation before trusting proxy acquisition.
- **Moving the eval set.** Changing evaluation data between rounds destroys
  comparability. Fix the eval set for the entire run.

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

Adapted from Atlas-Agents-Hub/muse-hub, file collections/library/skills/active-learning/SKILL.md, at commit 42df6aa0b2b4. Licence: MIT. Copyright Muse AI Agent Presets contributors. See LICENSE.txt or the repo's licenses/ folder.
