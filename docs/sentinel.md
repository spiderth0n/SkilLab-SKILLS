# Sentinel: the self-healing tier

Sentinel skills watch SkilLab-test results and propose fixes. They never change a skill themselves.

## Healers

One healer per failure class per tier, each tuned to that tier's typical symptoms:

| Failure class | handy | coding | architecture |
| --- | --- | --- | --- |
| Drift (output wanders from the skill's job or format over turns) | drift-healer-handy | drift-healer-coding | drift-healer-architecture |
| Hallucination (invented facts, APIs, figures, citations) | hallucination-healer-handy | hallucination-healer-coding | **hallucination-healer-architecture** |
| Format loss (schema, headings, code fences or tables broken) | format-loss-healer-handy | **format-loss-healer-coding** | format-loss-healer-architecture |
| Context overflow (long inputs truncated, instructions dropped) | context-overflow-healer-handy | context-overflow-healer-coding | context-overflow-healer-architecture |

Plus **self-expanding-healer** (sentinel/meta). Bold = flagship.

## Safety model

1. **Proposals only.** A healer reads a failing skill and its SkilLab-test result and returns a unified diff against
   SKILL.md, skill.yaml or cases.yaml, with the evidence (case id, check, detail) and a confidence. It does not apply it.
2. **Every fix comes with a test.** Each proposal adds or tightens a case in cases.yaml that fails before the fix
   and should pass after it.
3. **Human review.** A person applies the diff, reruns `skillab-test` and the hub lint, and merges through a pull request.
4. **No self-activation.** The self-expanding healer drafts new healers into `skills/sentinel/_proposals/` with
   `status: proposed`, and lists them in `REVIEW_QUEUE.md` and `review-queue.json`. Folders starting with `_` are
   not skills: the validator, the manifest builder and the router all skip them, so a proposal is inert until a
   maintainer moves it into a category folder.
5. **Never overwrite.** The clustering script refuses to replace an existing proposal folder.
6. **Scope.** Healers work only on the skill named in the failure; they don't touch other skills, other repos or code.

## Self-expanding healer

`skills/sentinel/meta/self-expanding-healer/scripts/cluster_failures.py` (standard library only):

~~~bash
S=skills/sentinel/meta/self-expanding-healer
python $S/scripts/cluster_failures.py $S/data/sample-results.json                    # dry run: print clusters
python $S/scripts/cluster_failures.py results.json --write skills/sentinel/_proposals  # draft proposals
~~~

It routes failures that match the four known classes to their healers, groups the rest by check kind and shared
words, and drafts one proposed healer (SKILL.md, skill.yaml, cases.yaml) per cluster of at least two failures.
