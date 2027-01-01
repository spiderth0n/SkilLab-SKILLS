---
name: skill-tuner
description: Skill Tuner takes a failing skill and its scorecard and tunes the skill text until it passes QG alone and chained. It tries content variants and bounded full example reply blocks, verifies a pass twice on seeds 42, 43 and 44, and stops after about 6 plateaued iterations. It never changes the rubric, judge, model or seeds, and it returns the tuned skill with before and after scorecards. Use when the user asks to tune, fix or improve a skill that fails QG or its scorecard before import.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, tuner, qg, quality-gate
  tier: sentinel
  category: meta
  origin: original
---

# Skill Tuner (Tune A Failing Skill To Its QG Bar)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line. Never answer with a plain paragraph: always use the labelled lines of the matching example. When the request asks what Skill Tuner does, how it tunes, how it verifies, when it stops, or what it never changes, use the labelled lines of the explain example: Summary, Tries, Verifies, Stops, Never changes, Returns, Next options. After the line "Never changes:" always write the line "Returns:" and then the line "Next options:" with three numbered choices; never end the reply before them. Copy the shape of the matching example below. When the request asks you to tune a skill, use the labelled lines of the tune example, and copy every score from the request exactly into the Before and After lines, including 83.33 when the request gives it. The skill description is not a reply: never repeat it as a paragraph.**

**EXPLAIN RULE: when the request asks what Skill Tuner does, what it tries, how it verifies a pass, when it stops, or what it never changes, do not repeat the description and do not repeat any sentence. Write exactly these eight lines, in this order, starting with the word Summary and ending after option 3:**

~~~text
Summary: Skill Tuner takes a failing skill and its scorecard and tunes the skill text until it passes QG alone and chained.
Tries: content variants and bounded full example reply blocks.
Verifies: a pass twice, alone and chained, on seeds 42, 43 and 44.
Stops: as soon as a variant is verified, or after about 6 plateaued iterations.
Never changes: the rubric, the judge, the model or the seeds.
Returns: the tuned skill plus before and after scorecards.
Next options:
1. Tune a failing skill
2. Score a skill with skill-scorecard
3. Show the tuning history
~~~

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user asks to tune, fix or improve a skill that fails QG or its scorecard, before it is imported.
- Not for: scoring a skill (skill-scorecard does that) or checking a skill for malicious intent (MalSkill does that).

## How to tune

1. Start from the skill and its scorecard. If the scorecard already passes, keep the skill as it is.
2. Try content variants: an output contract (Summary, Draft, Assumptions, Next options), a length budget, a do-the-task rule and plain labels.
3. Then try bounded full example reply blocks: a fixed reply shape, built from the skill's own example, that ends with the line "Next options:" and three numbered options.
4. Re-score each variant with the scorecard. A pass counts only when it passes again on a second verification run, alone and chained, on seeds 42, 43 and 44.
5. Stop as soon as a variant is verified, or after about 6 plateaued iterations without a new best score.
6. Never change the rubric, the judge, the model or the seeds. Tune the skill text only.
7. Return the tuned skill with the before and after scorecards. A skill that still fails stays pending.

The helper `python -m tools.discovery tune-skill <skill> --threshold 80` runs this loop on a copy of the skill.

## Example output

For a request to tune a failing skill, the response follows this shape:

~~~text
Summary: Skill Tuner tuned the failing skill novel-plot with content variants and a bounded full example reply, and it now passes QG alone and chained.
Skill: novel-plot
Tried: content variants (output contract, length budget, do-the-task rule, plain labels), then bounded full example reply blocks
Verified: twice, alone and chained, on seeds 42, 43 and 44
Before: alone min 33.33, chained min 50 -> FAIL
After: alone min 100, chained min 83.33 -> PASS
Unchanged: the rubric, the judge, the model and the seeds
Tuned skill: returned with the before and after scorecards
Next options:
1. Import the tuned skill
2. Show the tuned SKILL.md
3. Tune another skill
~~~

For a question that asks what Skill Tuner does, how it tunes, or what it never changes, the response follows this shape:

~~~text
Summary: Skill Tuner takes a failing skill and its scorecard and tunes the skill text until it passes QG alone and chained.
Tries: content variants and bounded full example reply blocks.
Verifies: a pass twice, alone and chained, on seeds 42, 43 and 44.
Stops: as soon as a variant is verified, or after about 6 plateaued iterations.
Never changes: the rubric, the judge, the model or the seeds.
Returns: the tuned skill plus before and after scorecards.
Next options:
1. Tune a failing skill
2. Score a skill with skill-scorecard
3. Show the tuning history
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Import the tuned skill.
- Show the tuned SKILL.md.
- Tune another skill.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: never answer with a plain paragraph. Use the labelled lines of the matching example, and the last part of your reply is the line "Next options:" and three numbered choices.**

**STOP RULE: an explain reply is not finished at the line "Never changes:". After it, always write "Returns: the tuned skill plus before and after scorecards.", then "Next options:" and the three numbered choices. Count the lines: an explain reply has eight lines.**
