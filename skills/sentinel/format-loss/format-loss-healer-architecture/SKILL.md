---
name: format-loss-healer-architecture
description: 'Diagnoses format loss failures in architecture-tier (designs, diagrams, assessments) skills from SkilLab-test results and traces, where the output loses the structure the skill promises: sections, fences, tables, schemas or required fields, and proposes a reviewed patch as a unified diff. Use when a architecture skill shows format loss in its test results and the user wants a diagnosis and a patch proposal.'
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, format-loss, healer, format-loss, architecture
  tier: sentinel
  category: format-loss
  origin: original
---

# Format loss Healer (Architecture)

> Format-loss healers skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when a architecture skill shows format loss in SkilLab-test results and the user wants a diagnosis and a patch proposal.
- Not for: requests outside format-loss healers. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **skill_path**: Path to the skill folder under review.
- **results_path**: SkilLab-test result JSON for that skill.

## How to work

1. Load the target skill (SKILL.md, skill.yaml, cases.yaml) and the SkilLab-test result JSON.
2. List failing entries; keep those whose checks and traces match the format loss signatures for the architecture tier.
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

### Architecture signatures

- Mermaid or PlantUML that does not render
- ADR or design-doc sections missing
- tables of options truncated
- structured output that fails the output_schema

### Patch playbook

1. Make the Example output block match the promised structure exactly.
2. State the format as a numbered rule near the end of the instructions, where it is most likely to be followed.
3. Add output_matches cases for each structural element.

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
Summary: 3 of 8 cases fail with format loss in the target architecture skill; one instruction change and two new cases should fix it.
Diagnosis: Mermaid or PlantUML that does not render (cases core-request, long-input, edge-1).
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
