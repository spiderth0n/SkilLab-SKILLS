---
name: file-tech-debt
description: Files a new tech-debt GitHub issue for an out-of-scope code-review finding. Builds the dedup key, skips an open or declined-closed match, else creates the labeled issue and touches the debt-count sentinel. Trigger on asks like 'file a tech-debt issue', 'record this as tech-debt', 'file this finding as debt'. Do NOT trigger on listing existing debt, on draining, fixing or prioritizing it (that's `/gaia-debt`), nor on general 'clean up the code' or 'fix this bug' asks that aren't about filing a new tracked issue. Use when the user needs a files a new tech-debt GitHub issue for an out-of-scope code-review finding.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, gaia-harness-gaia, gaia-harness-gaia
  tier: coding
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/file-tech-debt
  source_license: MIT
  source_author: Steven Sacks
---

# File Tech Debt

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/.claude/skills/file-tech-debt) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when the user needs a files a new tech-debt GitHub issue for an out-of-scope code-review finding.
- Not for: requests outside discovered in gaia-harness/gaia. Say so and suggest a better-suited skill.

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

### File a tech-debt issue

Files one real problem you found and are not fixing here. The caller keeps its own records; add none.

<!-- gaia:maintainer-only:start -->
GAIA maintainers: before filing a finding on a harness path, Read `.claude/maintainers/harness-triage-threshold.md`. One it waives is never filed, only listed under `## Waived below triage threshold (not filed)` in the pull request body.
<!-- gaia:maintainer-only:end -->

#### 1. Write the finding

Write this JSON with the Write tool, so the text never reaches a command line, to `.gaia/local/audit/finding-<unique>.json` (the session scratchpad if that write is refused), never to a path git tracks or would add:

```json
{
  "title": "<what is wrong, in one line>",
  "path": "<repo-relative path>",
  "line": 42,
  "failure_mode": "<what input or state triggers it, and what goes wrong>",
  "suggested_fix": "<the fix, how to verify it, and what it must not touch>",
  "member": "<who found it, such as the skill or agent name>",
  "security": false,
  "finding_class": "holistic/unclassified",
<!-- gaia:maintainer-only:start -->
  "audience": "adopter",
<!-- gaia:maintainer-only:end -->
  "severity": "minor",
  "footprint": "narrow",
  "grade": "easy"
}
```

- `line`: a line you confirmed in that file, or `0` for the whole file.
- `failure_mode` and `suggested_fix` are Markdown, written to `wiki/concepts/Issue Writing.md`.
- `security`: `true` when the problem reads as an exploitable weakness (missing authentication or authorization, injection, secret exposure, SSRF, path traversal, unsafe deserialization, weak cryptography). When unsure, `true`: the script keeps it out of a public issue.
- `finding_class`: `holistic/unclassified`, unless you know a class that fits and `.gaia/cli/gaia finding-class --filing <class>` exits 0 on it. The script handles a class that check rejects as a security problem.
- `severity`, `footprint`, `grade`: `## Choosing the labels`.
<!-- gaia:maintainer-only:start -->
- GAIA maintainers: `audience` is `adopter` or `maintainer`, by the same section. The script refuses a finding without it.
<!-- gaia:maintainer-only:end -->

#### 2. File it

```bash
bash .gaia/the upstream file file-tech-debt.sh file --finding <finding.json> --outcome-file .gaia/local/audit/filing-<unique>.jsonl
```

Never file a tech-debt issue with `gh issue create`. The script checks for a security problem and for a duplicate, creates the labels, writes the body and refreshes the debt count. Act on the line it prints:

- `filed <n>`: report the new issue.
- `matched <n>`: `#<n>` already holds it, open or declined. Report that, never a new issue.
- `diverted <count> <path>`: a finding the script treats as a security problem, saved only on this machine, such as one marked `security`, rated `critical`, or holding text shaped like a secret. Report the count and the path, never the detail.
- `refused-authored`: this branch wrote that line. Fix it on the branch, or follow `wiki/concepts/Audit Disposition and Debt Fix.md`, `## Findings on lines the branch wrote`.
- `absent`: this repository takes no issues from you. Nothing was filed; say so.
- `transient`: GitHub did not answer, or could not be read. Nothing was filed; run the same command again later.
- `failed <reason>`: correct what the reason or stderr names, then run it again. After `create` or a `verify-after-file` reason, first check whether the issue exists.

After `filed`, `matched` or `diverted`, delete the finding file.

#### Choosing the labels

**`severity`**: `critical`, `major` or `minor`, the finding's own rating. Use `investigate` only when the rating depends on a fact about the code nobody has established. It needs two more fields, `investigate_question` (the fact that decides the rating) and `investigate_settled_by` (the test or measurement that would answer it), and the script refuses it while too many such issues are open. To rate a reviewer's finding again, set `issue_severity` (`Critical`, `Major`, `Minor`, `Investigate`) and leave its `severity` as it was.

**`footprint`**, how far the fix reaches:

| Value | The fix is |
|---|---|
| `narrow` | one unit in one file, with no change to a public contract |
| `wide` | anything larger |
| `unknown` | not known yet: the approach itself needs a design |

**`grade`**, how much design the fix needs. Leave it out when you have not read the cited code. Take the first row that holds:

| Value | The fix carries |
|---|---|
| `easy` | no design decision: the issue and the code determine the change |
| `medium` | a design decision the surrounding code settles |
| `hard` | a design decision the surrounding code does not settle, or the correct behavior is itself in question |

The two are separate: a one-file fix whose correct behavior is in question is `narrow` and `hard`.
<!-- gaia:maintainer-only:start -->

**`audience`** (GAIA maintainers), who can observe the defect or proposed change: `adopter` when something GAIA ships misbehaves, misleads or blocks them, or would change for them; `maintainer` when it shows only in GAIA's own repository. Start from the cited path (release-excluded means `maintainer`), then let the failure or the change decide.
<!-- gaia:maintainer-only:end -->

To decline a tech-debt issue, close it as not planned: only that, or the `wontfix` label, stops it from being filed again. Close a fix as completed and a duplicate as a duplicate.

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

Adapted from gaia-harness/gaia, file .claude/skills/file-tech-debt/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
