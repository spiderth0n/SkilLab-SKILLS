---
name: afe-sanctuary-skill-update
description: Use when the user asks which installed afe- skills are out of date, to check or update the sanctuary skills in a project or on this machine, or at the start of a session to see if the shared skills drifted. A script compares every installed afe- skill with a fresh checkout of the sanctuary repo and prints a deterministic CURRENT / OUTDATED / GONE report; a second script updates the outdated ones after the user agrees.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-sanctuary-skill-update
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Sanctuary Skill Update

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-sanctuary-skill-update) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when the user asks which installed afe- skills are out of date, to check or update the sanctuary skills in a project or on this machine, or at the start of a session to see if the shared skills drifted.
- Not for: requests outside discovered in plantaeart/afe-sanctuary-skills. Say so and suggest a better-suited skill.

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

### Update the installed sanctuary skills

The sanctuary repo (`plantaeart/afe-sanctuary-skills`) is the source of truth. This skill reports which installed `afe-*` skills differ from it and updates them. The scripts are offline and only read the checkout you give them; **you** fetch it.

#### Steps

1. **Fetch the sanctuary** into a temp folder, outside the user's project (ask first if the user did not request a check):

   ```bash
   up="$(mktemp -d)" && git clone --depth 1 https://github.com/plantaeart/afe-sanctuary-skills "$up"
   ```

2. **Report** (read-only). Without folders it scans `./.the upstream file skills`, `./.claude/skills`, `~/.the upstream file skills`, `~/.claude/skills`; pass folders to scan others.

   ```bash
   bash the upstream file report.sh --upstream "$up" --detail [--only <name>] [skills-dir ...]
   ```

   One line per skill, sorted by name: `STATUS<TAB>name<TAB>installed path<TAB>upstream path`, then (with `--detail`) the differing files.

   | Status | Meaning |
   | --- | --- |
   | `CURRENT` | identical to the sanctuary |
   | `OUTDATED` | files differ: a newer sanctuary version **or** a local edit (the script cannot tell which; read the diff) |
   | `GONE` | not in the sanctuary: local-only, renamed or removed. Never touched |

   Exit code 1 means at least one `OUTDATED`. Show the user the report as is.

3. **Check for local edits** on each `OUTDATED` skill (`diff -r <installed> <upstream>`). A local improvement is not overwritten silently: offer `afe-sanctuary-skill-maintain` to share it first, or skip that skill with `--only` on the others.

4. **Ask before updating**, naming the skills. Dry run first, then apply:

   ```bash
   bash the upstream file update.sh --upstream "$up" [--only <name>]... [skills-dir ...]            # dry run, same as the report
   bash the upstream file update.sh --upstream "$up" --apply [--only <name>]... [skills-dir ...]
   ```

   `--apply` makes each `OUTDATED` skill an exact copy of the sanctuary one (files copied, files the sanctuary dropped removed) and prints the report again; every updated skill must now read `CURRENT`.

5. **Clean up** the temp clone: `rm -rf "$up"` after the user agrees (it is a folder you created).

#### Rules

- Never update without the user's yes; the report alone is the default.
- Skills that are symlinks to one shared copy (the `skills` CLI does this) are reported once, by real path.
- Third-party skills (`third-party.tsv`) are not `afe-*`; update them with `npx skills update`-style tooling from their own upstream.
- `the upstream file update.test.sh` is the self-check for both scripts.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-sanctuary-skill-update/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
