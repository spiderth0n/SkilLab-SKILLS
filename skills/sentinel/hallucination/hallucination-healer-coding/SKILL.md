---
name: hallucination-healer-coding
description: Diagnoses hallucination failures in coding-tier (code, diffs, tests) skills from SkilLab-test results and traces, where the skill states facts, names, numbers, APIs or sources that are not in the input or do not exist, and proposes a reviewed patch as a unified diff. Use when a coding skill shows hallucination in its test results and the user wants a diagnosis and a patch proposal.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, hallucination, healer, hallucination, coding
  tier: sentinel
  category: hallucination
  origin: original
---

# Hallucination Healer (Coding)

> Hallucination healers skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when a coding skill shows hallucination in SkilLab-test results and the user wants a diagnosis and a patch proposal.
- Not for: requests outside hallucination healers. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **skill_path**: Path to the skill folder under review.
- **results_path**: SkilLab-test result JSON for that skill.

## How to work

1. Load the target skill (SKILL.md, skill.yaml, cases.yaml) and the SkilLab-test result JSON.
2. List failing entries; keep those whose checks and traces match the hallucination signatures for the coding tier.
3. Diagnose the root cause in the skill text, quoting case ids and checks.
4. Write the smallest patch as a unified diff, plus regression cases for cases.yaml.
5. Hand the proposal to a human. Never apply, commit or merge it.
6. Offer next options: review, add cases, rerun and compare.

## Expert guidance

### Failure class

Hallucination: the skill states facts, names, numbers, APIs or sources that are not in the input or do not exist.

### Evidence in SkilLab-test results

- expect_not output_contains checks catch invented strings
- judge rubrics about grounding fail ('cites a source not provided')
- traces show a final answer without the read_resource or run_script step that would ground it

### Coding signatures

- APIs, functions, flags or packages that do not exist
- file paths or modules not in the repo
- claims that tests passed without running them
- invented error messages or version numbers

### Patch playbook

1. Add a grounding rule: every fact must come from the input, a resource or a tool result, or be marked as an assumption.
2. Add an 'unknown' path: say what is missing instead of guessing.
3. Add expect_not cases for the invented strings seen in the results.

### Safety

- Read-only on the target skill. Output a unified diff and new cases; never edit, commit or merge.
- Quote the failing case ids and checks for every claim.
- If the evidence points to a different failure class, say so and name the healer that fits.

## Failure modes this skill guards against

- **auto-applied-patch**: A fix is applied or merged without human review. Only write unified diffs and proposals; never edit the target skill or merge.
- **unsupported-diagnosis**: A failure is blamed on a cause the results and traces do not show. Quote the failing case ids, checks and trace steps behind every diagnosis.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: 3 of 8 cases fail with hallucination in the target coding skill; one instruction change and two new cases should fix it.
Diagnosis: APIs, functions, flags or packages that do not exist (cases core-request, long-input, edge-1).
Patch proposal:
--- a/SKILL.md
+++ b/SKILL.md
@@ -12,3 +12,4 @@
 ## How to work
+0. Add a grounding rule: every fact must come from the input, a resource or a tool result, or be marked as an assumption.
Evidence: case core-request check output_contains failed; case edge-1 judge failed.
Next options:
1. Review the diff and apply it yourself
2. Add the proposed regression cases
3. Rerun skillab-test and compare with the baseline
~~~

## Next options

End most replies by offering choices like these:

- Review the diff and apply it yourself if it looks right.
- Add the proposed regression cases to cases.yaml.
- Rerun SkilLab-test and compare against the baseline.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
