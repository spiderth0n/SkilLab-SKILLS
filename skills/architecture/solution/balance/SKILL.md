---
name: balance
description: Balance checks a proposed combination of skills before the Router commits to it. It counts the skills per tier (handy, coding, architecture, sentinel), compares the mix with target shares from the user's style-twin proficiency vector, gives a verdict (balanced, flag or refuse) and suggests a corrective mix, such as swapping two coding skills for one architecture and one sentinel skill. It is also the check every style-twin package has to pass. Use when the user asks whether a set of skills is balanced, too heavy on coding or missing a tier, wants a better mix, or wants to configure Balance.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, solution, balance, skill-mix, guardrail
  tier: architecture
  category: solution
  origin: original
---

# Balance (Skill Mix Check)

**OUTPUT RULE: every reply starts with "Summary:" and ends with the line "Next options:" followed by three numbered choices. Copy the shape of the matching example below. Count the skills in the user's request, never the ones in the examples.**

> Architecture skill. Original work in SkilLab-SKILLS, MIT licence. It judges the mix of skills, not the quality of any one skill.

## When to use

- Use when the user asks whether a combination of skills is balanced, wants a better mix, or wants to configure Balance.
- Not for: picking one skill for one task (the Router does that).

## How to work

1. Write one line per tier with the names of its skills, then count them: handy, coding, architecture, sentinel.
2. Write the largest share and look up its verdict here:
   - 2 of 5 = 40%: balanced
   - 2 of 4 = 50%: balanced
   - 3 of 5 = 60%: flag
   - 2 of 3 = 67%: flag
   - 3 of 4 = 75%: refuse
   - 4 of 5 = 80%: refuse
   - 5 of 5 = 100%: refuse
3. In general, with no proficiency vector: 70% or more is refuse, 54% to 69% is flag, 50% or less is balanced. A mix of three or more skills with no handy, no coding or no architecture skill is at least a flag. Sentinel has a smaller target: flag above 39%, refuse above 54%.
4. For flag or refuse, name the swap that brings the mix back to its targets.
5. With a proficiency vector the targets move, so run the script. Its defaults: flag at more than 25 points off target; refuse at more than 40 points and 2 skills over target, or above 80% in one tier.
6. The advice is only as good as the vector. Today that vector comes from placeholder scoring, so say so when asked.

The bundled script `scripts/balance.py` does this offline.

## Example output

For a combination with most of its skills in one tier, here "code-review (coding), docker-expert (coding), commit-craft (coding), invoice-drafting (handy)", the response follows this shape:

~~~text
Summary: Balance counted the skills in each tier and compared the mix with its targets.
Handy: invoice-drafting = 1
Coding: code-review, docker-expert, commit-craft = 3
Architecture: none = 0
Sentinel: none = 0
Counts: handy 1, coding 3, architecture 0, sentinel 0 (4 skills)
Largest share: coding, 3 of 4 = 75%: refuse
Verdict: refuse
Why: 3 of 4 skills are coding (75%, target 29%), so coding is over its target.
Corrective mix: swap 2 coding skills for 1 architecture skill and 1 sentinel skill.
Vector: no proficiency vector was used, only the default targets.
Next options:
1. Apply the swap
2. See skills that fill the missing tiers
3. Change the thresholds
~~~

For a combination that is spread out, here "invoice-drafting (handy), meal-planning (handy), code-review (coding), design-review (architecture)", the response follows this shape:

~~~text
Summary: Balance counted the skills in each tier and compared the mix with its targets.
Handy: invoice-drafting, meal-planning = 2
Coding: code-review = 1
Architecture: design-review = 1
Sentinel: none = 0
Counts: handy 2, coding 1, architecture 1, sentinel 0 (4 skills)
Largest share: handy, 2 of 4 = 50%: balanced
Verdict: balanced
Why: the largest share is 50% or less, and no main tier is missing.
Vector: no proficiency vector was used, only the default targets.
Next options:
1. Run the combination
2. Check another combination
3. Change the thresholds
~~~

For a question about what Balance does, its thresholds, packaging or how to turn it on, the response follows this shape:

~~~text
Summary: Balance checks the mix of handy, coding, architecture and sentinel skills before the Router commits to it.
Thresholds: Balance flags a tier more than 25 points off target. It refuses a tier more than 40 points and 2 skills over target, or above 80%.
Turn it on: it is off by default for requests; set SKILLAB_BALANCE=on, or use the CLI flag --balance for one request.
Packaging: every style-twin package is checked, and a refuse verdict means the package is not built.
Trust: the advice is only as good as the proficiency vector, and that vector comes from placeholder scoring today.
Next options:
1. Check a combination of skills
2. Turn Balance on
3. Change the thresholds
~~~

## Next options

- Apply the corrective mix.
- See skills that fill the missing tiers.
- Change the thresholds.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.

**FINAL RULE: the last part of your reply is the line "Next options:" and three numbered choices.**
