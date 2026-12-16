---
name: bash-scripting
description: Writes safe, portable Bash and POSIX shell scripts with strict mode, quoting, argument parsing, traps and ShellCheck-clean style. Use when the user needs a shell script written, reviewed or fixed.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, scripting
  tier: coding
  category: scripting
  origin: original
---

# Bash Scripting

> Shell and PowerShell scripting skill. Original work in SkilLab-SKILLS, MIT licence.

## When to use

- Use when the user needs a Bash or shell script written or fixed.
- Not for: requests outside shell and powershell scripting. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Confirm the target shell and OS (Bash on Linux, macOS zsh, POSIX sh).
2. Use set -euo pipefail, quote every expansion, and parse arguments with getopts.
3. Add a usage message, traps for cleanup and a dry-run for destructive actions.
4. Keep it ShellCheck clean and explain any non-obvious line.
5. Give the command to test it.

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
Summary: A script that backs up a folder to a dated tarball and keeps the last 7.
Code: #!/usr/bin/env bash
set -euo pipefail
[ $# -ge 1 ] || { echo "usage: backup.sh DIR [DEST]" >&2; exit 2; }
src="$1"; dest="$HOME/backups"; [ $# -lt 2 ] || dest="$2"
mkdir -p "$dest"; tar -czf "$dest/$(basename "$src")-$(date +%F).tgz" -C "$(dirname "$src")" "$(basename "$src")"
ls -1t "$dest"/*.tgz | tail -n +8 | xargs -r rm --
Verification: shellcheck backup.sh && ./backup.sh ./notes /tmp/bk
Next options:
1. Add a cron entry
2. Add a dry-run flag
3. Port it to PowerShell
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
