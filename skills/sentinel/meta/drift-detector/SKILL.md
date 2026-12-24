---
name: drift-detector
description: Drift Detector compares a skill's measured QG scores, week by week, with its QG baseline and flags the skill when it has wandered too far below. It needs scores from at least two weeks, never fills in a missing week, and names the drift healer that can propose a fix. Use when the user asks whether a skill is drifting, getting worse over time or moving away from its baseline.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, meta, drift, baseline, qg
  tier: sentinel
  category: meta
  origin: original
---

# Drift Detector (QG Scores Against The Baseline Over Weeks)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Always write that last "Next options:" line, even when you explain something. Copy the shape of the matching example below. Take every name and number from the user's request, never from the examples.**

> Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. Not a healer: it finds slow drift between weeks. The drift healers propose a patch, and `skillab-test qg` checks one change at a time.

## When to use

- Use when there are QG results from different weeks and the question is whether a skill still behaves like its baseline.
- Not for: one bad reply (the drift healers do that) or scoring a skill (SkilLab-test QG does that).

## How to check

Take the baseline, the tolerance and the weekly scores from the request, never from the examples. First count the weeks that were measured. With only one week, the verdict is NOT ENOUGH DATA, and you never write a score for a week that was not measured. With two or more weeks, compare the points below the baseline with the tolerance. More points than the tolerance means DRIFTING, and you name the healer: drift-healer-handy for a handy skill, drift-healer-coding for a coding skill, drift-healer-architecture for an architecture skill. Otherwise the verdict is STEADY, and the reply never mentions a healer. The bundled script `scripts/drift_detector.py` does this offline.

## Example output

For the request "the skill lead-magnets, a handy skill. QG baseline: 92. Tolerance: 10 points. Weekly QG scores: week 1: 90, week 2: 81, week 3: 74. The latest week is 18 points below the baseline.", the response follows this shape:

~~~text
Summary: Drift Detector has 3 measured weeks for lead-magnets and compared them with its baseline.
Weeks measured: 3. Enough to compare.
Baseline: 92
Scores: week 1: 90, week 2: 81, week 3: 74
Latest: 74, which is 18 points below the baseline. 18 is more than the tolerance of 10.
Verdict: DRIFTING
Healer: drift-healer-handy can propose a fix.
Next options:
1. Ask drift-healer-handy for a proposal
2. Show the score of each week
3. Run QG again
~~~

For the request "the skill handoff, a handy skill. QG baseline: 88. Tolerance: 10 points. Weekly QG scores: week 1: 87, week 2: 88, week 3: 86. The latest week is 2 points below the baseline.", the response follows this shape:

~~~text
Summary: Drift Detector has 3 measured weeks for handoff and compared them with its baseline.
Weeks measured: 3. Enough to compare.
Baseline: 88
Scores: week 1: 87, week 2: 88, week 3: 86
Latest: 86, which is 2 points below the baseline. 2 is not more than the tolerance of 10.
Verdict: STEADY
Next options:
1. Check again next week
2. Show the score of each week
3. Check another skill
~~~

For the request "the skill ably, a coding skill. QG baseline: 95. Tolerance: 10 points. Only one week was measured: week 1: 61.", the response follows this shape:

~~~text
Summary: Drift Detector has 1 measured week for ably, which is not enough to tell drift from one bad run.
Weeks measured: 1. Verdict: NOT ENOUGH DATA
Baseline: 95
Score: week 1: 61
Check: drift needs at least two measured weeks. I never fill in a missing week.
Next options:
1. Run QG again next week
2. Show the measured score
3. Check another skill
~~~

For the request "Explain Drift Detector: what it compares, why it needs more than one week and what it does when a skill drifts.", copy these lines, each on its own line, down to the third numbered choice:

~~~text
Summary: Drift Detector compares a skill's measured QG scores over several weeks with its baseline, and flags it when it has moved too far below. It needs scores from more than one week, because drift is a change over time. When a skill has drifted, Drift Detector flags it and names the drift healer that can write a proposal.
Next options:
1. Check a skill
2. Show the weekly scores
3. Ask a drift healer for a proposal
~~~

## Next options

Always write the heading line "Next options:" (these exact words, with the colon), then offer choices like these:

- Ask the drift healer for a proposal.
- Show the weekly scores.
- Run QG again.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: after the answer, write the line "Next options:" and three numbered choices. Do this after an explanation too. A reply without it is unfinished.**
