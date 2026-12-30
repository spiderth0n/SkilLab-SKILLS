---
name: root-cause-analysis
description: Active RCA methodology with hypothesis testing, evidence gathering, and systematic fault isolation. Use when the user needs a active RCA methodology with hypothesis testing, evidence gathering, and systematic fault isolation.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, kabaka-spc-player, kabaka-spc-player
  tier: coding
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/root-cause-analysis
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Root Cause Analysis

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/root-cause-analysis) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a active RCA methodology with hypothesis testing, evidence gathering, and systematic fault isolation.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Root Cause Analysis

Use this skill when investigating bugs, failures, or unexpected behavior. Active RCA means testing hypotheses, not guessing from code.

#### Process

##### 1. Reproduce

- Create a minimal reproduction of the issue.
- Document exact steps, inputs, and environment.
- If the issue is non-deterministic, identify the conditions that affect frequency.
- If you cannot reproduce, say so. Do not proceed with guesses.

##### 2. Gather Evidence

- Collect logs, error messages, stack traces.
- Compare working vs. broken cases — what differs?
- Check recent changes (git log, diff) for likely culprits.
- Instrument code with targeted logging if needed (remove after).

##### 3. Hypothesize

List possible causes ranked by likelihood. For each hypothesis:

- What evidence supports it?
- What evidence contradicts it?
- How can it be tested?

##### 4. Test

For each hypothesis (starting with most likely):

- Design a test that would confirm or rule it out.
- Execute the test. Record the result.
- Move to the next hypothesis if ruled out.
- If confirmed, verify it explains all observed symptoms.

##### 5. Fix

- Apply the minimal fix that addresses the root cause.
- Avoid band-aids that fix the symptom but not the cause.
- Write a regression test that fails without the fix and passes with it.

##### 6. Verify

- Confirm the fix resolves the original issue.
- Confirm no other tests are broken.
- Confirm the regression test is meaningful (not tautological).

##### 7. Document

- Commit message explains the root cause and fix.
- If the cause was architectural, flag for the architect.
- If the cause reveals a pattern (could happen elsewhere), search for similar issues.

#### Anti-Patterns

- **Reading code and guessing**: not RCA. You must test hypotheses.
- **Fixing the symptom**: the bug will return. Find the cause.
- **Changing things until it works**: not systematic. You won't know what fixed it.
- **Assuming the reporter is wrong**: they usually aren't.

#### Scratch Space

Use `.ephemeral/` for debug scripts, reproduction cases, and temporary instrumentation. Never `/tmp/`.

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

Adapted from kabaka/spc-player, file .github/skills/root-cause-analysis/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
