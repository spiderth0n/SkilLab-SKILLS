---
name: pipefit
description: Lint Claude Code / Codex skill folders, audit why installed skills/MCP never trigger (listing visibility), and check whether a CLI is agent-friendly. Use when the user asks to validate, pack, or verify a skill folder, diagnose a skill that does not trigger or MCP token cost, audit a CLI for agent or CI use, or generate a score badge.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, xiaoyuzhou21-pipefit, xiaoyuzhou21-pipefit
  tier: coding
  category: xiaoyuzhou21-pipefit
  origin: imported
  source_url: https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/skills/pipefit
  source_license: MIT
  source_author: Alejandro
---

# Pipefit

> Discovered in xiaoyuzhou21/pipefit skill, imported from [xiaoyuzhou21/pipefit](https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/skills/pipefit) (MIT, by Alejandro) and normalised for SkilLab.

## When to use

- Use when the user asks to validate, pack, or verify a skill folder, diagnose a skill that does not trigger or MCP token cost, audit a CLI for agent or CI use, or generate a score badge.
- Not for: requests outside discovered in xiaoyuzhou21/pipefit. Say so and suggest a better-suited skill.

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

### pipefit

`pipefit` probes a CLI the way an agent experiences it (no TTY, stdin
closed, piped output) and scores it 0-100 with concrete fixes. It also
validates and deterministically packs agent skill folders.

#### Probe a CLI

```sh
pipefit probe <command>            # human-readable report (ruleset v2)
pipefit probe <command> --json     # machine-readable; parse .score / .checks[]
pipefit probe git curl ls          # leaderboard for several CLIs
pipefit probe <command> --fail-under 80   # CI gate: exit 1 below threshold
pipefit probe <command> --baseline last.json --fail-on-regression
pipefit probe <command> --fix --lang zh   # copy-pasteable fixes, Chinese
pipefit badge <command> --out badge.svg
pipefit badge <command> --endpoint ep.json  # shields.io endpoint JSON
pipefit mcp                        # MCP server over stdio (probe_cli tool)
```

- Only safe probes run: `--help`/`-h`, `--version`/`-V`, one invalid flag.
  Each has a 3s timeout and capped output. Probing still executes the
  target binary — only probe tools the user trusts.
- Exit codes: 0 ok/gate passed, 1 check or gate failed, 2 usage error.
- A low score means "designed for humans first", not "bad tool". Report
  the per-check `fix` fields; do not disparage the tool or its author.
- Scores are only comparable within one ruleset: v2 (0.2.0+) runs
  5-15 points lower than v1 for mature tools. JSON carries `ruleset`
  and `score_v1`; `--ruleset v1` reproduces the old score.
- Do not publish scores for tools whose maintainers did not opt in.

#### Validate / pack / verify a skill folder

```sh
pipefit skill validate <dir>... [--json] [--strict]   # many dirs OK; --strict: warnings also fail
pipefit skill fix <dir> [--json] [--apply]   # dry-run diff preview; --apply writes frontmatter only
pipefit skill pack <dir> --out <name>.zip   # deterministic, embedded SHA-256 manifest
pipefit skill verify <name>.zip
```

- `validate` checks SKILL.md frontmatter (`name`, `description`),
  referenced files exist, and scans for dangerous instructions
  (e.g. pipe-to-shell, recursive delete). Findings are a lint, not a
  safety proof: "no findings" means no known patterns matched.
- `pack` refuses folders with validation errors. Same input produces a
  byte-identical ZIP; it prints the archive SHA-256.
- `verify` re-checks CRCs and manifest hashes and rejects
  path-traversal entries. Hash match proves integrity, not trust.

#### Describe: installed but never triggers?

```sh
pipefit describe check [--path <dir>] [--json]   # one-screen listing bill
pipefit describe simulate --agent codex --context 200k
pipefit describe mcp [--probe]                   # MCP token bill
pipefit describe stress <skill> --installed 15,30,60
```

- Simulates the skill listing Claude Code / Codex actually see
  (truncated / name-only / omitted, lost trigger words) plus the
  estimated per-turn MCP tool-definition bill. Read-only, offline;
  configured MCP commands run only behind explicit `--probe`.
- Config secrets are always redacted (presence/counts only).
- Visibility simulation under documented rules — not a trigger
  guarantee. Exit 0 clean/degraded, 1 findings, 2 usage error.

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

Adapted from xiaoyuzhou21/pipefit, file skills/pipefit/SKILL.md, at commit 0f9465eacf7b. Licence: MIT. Copyright Alejandro. See LICENSE.txt or the repo's licenses/ folder.
