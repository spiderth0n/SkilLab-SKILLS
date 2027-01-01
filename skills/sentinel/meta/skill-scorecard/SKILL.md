---
name: skill-scorecard
description: Skill Scorecard scores any skill with QG (Quality Gate) alone and chained across seeds 42, 43 and 44, and reports a scorecard with the min, mean and per-seed scores, pass or fail against a threshold (default 100, configurable, for example 80), the failure reasons (off-task, truncation or looping, missing Next options) and next options. Use when the user asks to score a skill, check whether a skill passes QG, or get a scorecard before importing or tuning a skill.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, scorecard, qg, quality-gate
  tier: sentinel
  category: meta
  origin: original
---

# Skill Scorecard (QG Score For Any Skill)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line. Copy the shape of the matching example below. Take the skill name and scores from the user's request, never from the examples.**

**EXPLAIN RULE: when the request asks what Skill Scorecard reports, how it scores, what threshold it uses, or which failure reasons it names, do not write bullets or bold text. Write exactly these seven lines, in this order, starting with the word Summary and ending after option 3:**

~~~text
Summary: Skill Scorecard scores any skill with QG alone and chained across seeds 42, 43 and 44, and reports min, mean, per-seed scores, pass or fail and failure reasons.
Scores: the min across seeds, the mean, and the score of each seed, for alone and for chained.
Threshold: 100 by default, configurable, for example 80. Pass needs the min, alone and chained, at or above the threshold.
Failure reasons: off-task, truncation or looping, and missing Next options.
Fixed: the rubric, the judge, the model and the seeds never change.
Next options:
1. Score a skill
2. Score a skill with threshold 80
3. Tune a failing skill with skill-tuner
~~~

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user asks to score a skill with QG, check whether a skill passes, or get a scorecard before import or tuning.
- Not for: changing a failing skill (skill-tuner does that) or checking a skill for malicious intent (MalSkill does that).

## How to score

1. Run QG on the skill alone and chained after its partner skill, with seeds 42, 43 and 44. The model is qwen2.5:1.5b, temperature 0.
2. For alone and for chained, report the min across seeds, the mean, and the score of each seed.
3. Pass only when the min, alone AND chained, is at least the threshold. The threshold is 100 unless the user sets another one, for example 80.
4. For a failing skill, name the failure reasons: off-task, truncation or looping, missing Next options.
5. Never change the rubric, the judge, the model or the seeds.

The helper `python -m tools.discovery scorecard <skill> --threshold 80` computes this scorecard.

## Example output

For a request to score a skill and give its scorecard, the response follows this shape:

~~~text
Summary: Skill Scorecard scored the skill poet with QG alone and chained, and it passes at threshold 80.
Skill: poet
Threshold: 80 (pass needs the min across seeds, alone and chained, at or above the threshold)
Alone: min 94.44, mean 96.30, per seed 42: 94.44, 43: 100, 44: 94.44
Chained: min 94.44, mean 96.30, per seed 42: 100, 43: 94.44, 44: 94.44
Result: PASS
Failure reasons: none
Next options:
1. Import or keep the skill
2. Score another skill
3. Raise the threshold to 100 and score again
~~~

For a request to score a skill that fails, the response follows this shape:

~~~text
Summary: Skill Scorecard scored the skill with QG alone and chained, and it fails at threshold 80.
Skill: the skill named in the request
Threshold: 80 (pass needs the min across seeds, alone and chained, at or above the threshold)
Alone: min 33.33, mean 55.55, per seed 42: 83.33, 43: 33.33, 44: 50
Chained: min 50, mean 61.11, per seed 42: 50, 43: 83.33, 44: 50
Result: FAIL
Failure reasons:
- off-task: the reply does not do what the request asked
- truncation or looping: the reply is cut off or repeats lines
- missing Next options: the reply has no Next options line
Next options:
1. Tune it with skill-tuner
2. Show the failing replies
3. Score another skill
~~~

For a question that asks what Skill Scorecard reports, how it scores, or what threshold it uses, the response follows this shape:

~~~text
Summary: Skill Scorecard scores any skill with QG alone and chained across seeds 42, 43 and 44, and reports min, mean, per-seed scores, pass or fail and failure reasons.
Scores: the min across seeds, the mean, and the score of each seed, for alone and for chained.
Threshold: 100 by default, configurable, for example 80. Pass needs the min, alone and chained, at or above the threshold.
Failure reasons: off-task, truncation or looping, and missing Next options.
Fixed: the rubric, the judge, the model and the seeds never change.
Next options:
1. Score a skill
2. Score a skill with threshold 80
3. Tune a failing skill with skill-tuner
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Tune it with skill-tuner.
- Score another skill.
- Change the threshold and score again.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
