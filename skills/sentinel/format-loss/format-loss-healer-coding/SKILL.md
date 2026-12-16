---
name: format-loss-healer-coding
description: 'Diagnoses format loss failures in coding-tier (code, diffs, tests) skills from SkilLab-test results and traces, where the output loses the structure the skill promises: sections, fences, tables, schemas or required fields, and proposes a reviewed patch as a unified diff. Use when a coding skill shows format loss in its test results and the user wants a diagnosis and a patch proposal.'
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, format-loss, healer, format-loss, coding
  tier: sentinel
  category: format-loss
  origin: original
---

# Format loss Healer (Coding)

> Format-loss healers skill. Original work in SkilLab-SKILLS, MIT licence. Flagship template: copy its structure when writing new skills.

## When to use

- Use when a coding skill shows format loss in SkilLab-test results and the user wants a diagnosis and a patch proposal.
- Not for: requests outside format-loss healers. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **skill_path**: Path to the skill folder under review.
- **results_path**: SkilLab-test result JSON for that skill.

## How to work

1. Load the target skill (SKILL.md, skill.yaml, cases.yaml) and the SkilLab-test result JSON.
2. List failing entries; keep those whose checks and traces match the format loss signatures for the coding tier.
3. Diagnose the root cause in the skill text, quoting case ids and checks.
4. Write the smallest patch as a unified diff, plus regression cases for cases.yaml.
5. Hand the proposal to a human. Never apply, commit or merge it.
6. Offer next options: review, add cases, rerun and compare.

## Expert guidance

### Failure class

Format loss: the output loses the structure the skill promises: sections, fences, tables, schemas or required fields.

### Evidence in SkilLab-test results

- output_matches checks fail
- output_contains checks fail for section labels or markers
- the output does not validate against the skill's output_schema

### Coding signatures

- unclosed, unlabelled or nested code fences
- diffs with broken @@ hunk headers or missing context lines
- prose mixed inside code blocks
- JSON or YAML output that does not parse

### Patch playbook

1. Make the Example output block match the promised structure exactly.
2. State the format as a numbered rule near the end of the instructions, where it is most likely to be followed.
3. Add output_matches cases for each structural element.

### Safety

- Read-only on the target skill. Output a unified diff and new cases; never edit, commit or merge.
- Quote the failing case ids and checks for every claim.
- If the evidence points to a different failure class, say so and name the healer that fits.

### Worked example

A Python refactoring skill returns code, but SkilLab-test shows output_matches failing on 3 of 6 cases.
The traces show the final answer opens a code fence and never closes it, then continues with prose.

1. Group failures by structural element: fences (3), diff hunks (1), JSON (0).
2. Locate the instruction that should guarantee the format. Here SKILL.md says "show the code" but never says how.
3. Propose: a numbered format rule near the end of How to work, an Example output that shows a closed, labelled fence, and output_matches cases.

~~~diff
--- a/skills/coding/python/python-refactor/SKILL.md
+++ b/skills/coding/python/python-refactor/SKILL.md
@@ -20,6 +20,8 @@
 4. Explain the change in two sentences.
+5. Return code in one fenced block labelled with the language, and close every fence.
+6. For changes to existing files, return a unified diff with valid @@ hunk headers instead of the whole file.
~~~

~~~diff
--- a/skills/coding/python/python-refactor/cases.yaml
+++ b/skills/coding/python/python-refactor/cases.yaml
@@ -30,0 +31,4 @@
+  - id: fences-closed
+    prompt: "Refactor utils.py to remove duplication"
+    expect:
+      output_matches: '(?s)~~~python.*?~~~'
~~~

### Checks this healer runs on the evidence

- Count opening and closing fences per output; an odd count is a format loss.
- Parse every diff block: each hunk needs an '@@ -a,b +c,d @@' header, and body lines start with a space, '+' or '-'.
- Try json.loads or yaml.safe_load on blocks labelled json or yaml.
- Compare the output with the skill's output_schema when the skill promises structured output.

### Edge cases

- Nested fences (Markdown inside Markdown): recommend tildes outside and backticks inside.
- Very long code: this may be context overflow, not format loss; hand off to context-overflow-healer-coding.
- Notebook or HTML output: check the promised container, not Markdown fences.

## Failure modes this skill guards against

- **auto-applied-patch**: A fix is applied or merged without human review. Only write unified diffs and proposals; never edit the target skill or merge.
- **unsupported-diagnosis**: A failure is blamed on a cause the results and traces do not show. Quote the failing case ids, checks and trace steps behind every diagnosis.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: 3 of 8 cases fail with format loss in the target coding skill; one instruction change and two new cases should fix it.
Diagnosis: Unclosed, unlabelled or nested code fences (cases core-request, long-input, edge-1).
Patch proposal:
--- a/SKILL.md
+++ b/SKILL.md
@@ -12,3 +12,4 @@
 ## How to work
+0. Make the Example output block match the promised structure exactly.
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
