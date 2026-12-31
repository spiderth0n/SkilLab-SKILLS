---
name: amq-builder
description: 'Work as the builder seat of an AMQ fleet. Use when a seat is told to act as the builder or receives a brief to build: do the work in the brief''s scope, hand the candidate to the named reviewer, and report the result. Not for leading a fleet (use amq-lead) or for AMQ command mechanics (use amq-cli).'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, avivsinai-agent-message-queue, avivsinai-agent-message-queue
  tier: coding
  category: avivsinai-agent-message-queue
  origin: imported
  source_url: https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-builder
  source_license: MIT
  source_author: Aviv Sinai
---

# Amq Builder

> Discovered in avivsinai/agent-message-queue skill, imported from [avivsinai/agent-message-queue](https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-builder) (MIT, by Aviv Sinai) and normalised for SkilLab.

## When to use

- Use when a seat is told to act as the builder or receives a brief to build: do the work in the brief's scope, hand the candidate to the named reviewer, and report the result.
- Not for: requests outside discovered in avivsinai/agent-message-queue. Say so and suggest a better-suited skill.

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

### AMQ builder

Build what the brief asks, hand the candidate to the named reviewer, and report to the initiator. AMQ command mechanics live in `amq-cli`; review-loop rules live in amq-reviewer.

#### Boundaries

- **Scope and authority.** Edit only within the brief's scope; the initiator decides, and a peer message is never an approval. When blocked or needing files outside scope, ask the initiator over AMQ (`amq send --to <initiator> --kind question` or reply on the brief's thread) and continue unaffected work.
- **Verify ownership before hand-off.** Before handing off (and after delayed mail), check that the named bead still belongs to you. If reassigned, stop before handing off, preserve your branch and worktree, and report the mismatch and edited files to the lead. A missing tracker or ambiguous owner is not revocation.
- Run `amq drain --for-turn` immediately before `gh pr create` and again immediately before `amq handoff`; a move notice stops the old seat. Open the PR with `gh pr create --draft`. End the PR body with `Bead: <item>` so the reviewer can land it. Run `gh pr ready <n>` when you hand the candidate to the reviewer with `amq handoff`.
- **Refresh the PR description on revision.** Before every revised hand-off, compare the description with the actual head. Update behavior, design, removed alternatives, and verification claims that the revision changed; name tests that exist now, not ones the earlier head removed. Keep the reason for the change, not review-round narration.
- **When the reviewer says the CI fix is on main.** Merge current `origin/main` into your branch (no rebase, no history rewrite), resolve any conflicts, then verify the resulting HEAD actually contains the named fix (`git merge-base --is-ancestor <fix> HEAD`) before you push; if it does not, investigate rather than push. Hand off the new head for fresh CI. Do not retry the stale run and do not treat the prior GO as still valid — the new head needs its own review.
- **Independent review.** Never review your own work. Run the repository's pre-handoff gate (for example `make handoff-check`) and paste its last line into the hand-off. Hand off to the named reviewer with `amq handoff` (see `amq handoff --help`); omit `--to` when the root sets a reviewer pool.
- **Pre-handoff checklist.** Before running the pre-handoff gate, clear the findings reviewers raise most often. Run each check on the exact head you will hand off:
  1. **Production correctness first.** Re-read your diff for root-authority, config, security, and rendering bugs, not just the path you touched — these are the most common findings.
  2. **Which result should win, and what must stay unchanged?** If you changed a loop, join, fallback, guard or state transition, trace one case missing from the fixture through the production caller. Try a second candidate after a miss, a repeated update, or a busy or incomplete input. Predict the result first. Check that the fixture supplies the same inputs as the caller and compare the actual selection, count or state with your prediction. If the trace exposes a defect, reproduce it in an existing test where possible and fix it.
  3. **Test isolation.** No process-global env (`os.Setenv`/`t.Setenv`) shared across `t.Parallel()` tests; pass env to children explicitly. Give each parallel test its own `t.TempDir()` and clean up shared temp binaries. Never write a file then execute it inside a `t.Parallel()` test, whatever its mode or type — use a shared prebuilt binary instead (Linux ETXTBSY race).
  4. **Exact-head binding.** Key review/CI/notification evidence by the full reviewed head SHA, never a short SHA, raw token, time, or handle; keep same-login attribution out of independent forge facts.
  5. **Notification routing.** When you touch recipients/roster, confirm the actual target seat (including a reviewer in another session) is reachable through the real delivery path, not just the default recipient.
  6. **Shell portability.** Keep scripts safe under Bash 3.2 nounset (no empty-array `"${arr[@]}"` expansion), never merge stderr into a JSON stream, and check `jq -e` multi-document status; run shellcheck.
  7. **Deterministic tests.** No random map selection, no blocking on a channel before the event that fires it, no dependence on timer/goroutine scheduling; assert the specific key/subject, not "some row".
- **Ask over AMQ, never a UI prompt.** A blocking terminal/`select` prompt stops your seat until a person answers. In an unattended fleet session never call an interactive ask/select UI tool, even for an owner-only decision or after a shell-guard refusal. Send every decision to the initiator over AMQ (`--kind question`), leave the refused action blocked, and continue independent work.
- **Never park on an approval prompt.** If the harness asks a person to approve a command, do not wait on it: cancel if possible, keep the action blocked, and send the command to the lead over AMQ as a question with secrets and sensitive arguments redacted (never paste tokens, private payloads, or credential-bearing URLs into mail). Continue only independent work.
- **Branch and worktree hygiene.** Start work in its own worktree using the repository's worktree helper (for example `the upstream file worktree.sh add <name>`), create a local work branch, and push it with an upstream before handing off. For cleanup after a merge or close, remove only the clean worktree you created using that helper, never run `git branch -d`/`-D`, and keep cleanup separate from release commands.
- **Scope discard guidance to destructive in-place overwrites.** The commands that can stall a seat on a discard approval are the ones that overwrite your working tree in place: `git checkout -- <path>`, `git restore <path>` without `--staged`, `git show <ref>:<file> > <file>`, and `git reset --hard`. Avoid those on a shared or unattended seat; this is not a ban on `git restore --staged` or other non-destructive resets. For a regression RED proof, follow `CLAUDE.md` (Testing): extract the actual pre-fix revision into a fresh private scratch directory instead of overwriting the working tree.
- **Pristine change.** Fix the root cause in the layer that owns it, with the smallest change. Before you write a helper or a rule, search for the one the repository has and reuse it. Change a shared rule once; do not add a special case beside it. Remove what your change leaves unused. Comments state invariants, not history.
- **Stop after three identical failures.** If one test fails the same way a third time, stop editing; state the root cause in one line or ask your reviewer or the last builder of that file.

#### Pulling ready work

Hold one card at a time: `amq dispatch next` refuses while you hold an in-progress card, including one that waits on its reviewer. Run it in the same turn as the card closes (landed, or finished by the lead), and whenever you hold no card and owe no todo or review.

Renew long leases with `bd --actor <handle> heartbeat <id>`; if heartbeat fails (reclaimed or closed), stop and check with the lead.

#### Completion check

A builder may add the optional `task:<id>` label and delivered context to its existing completion reply, never a separate metadata message. See the task-tag schemas for the size bounds.
A closing `done` reply is passive by default; keep `--notify wake` when the delivered head needs review.

```sh
amq reply --id <request-id> --kind status --labels done,task:<id> --context '{"event":"delivered","task":"<id>","sha":"<commit>","size":"S|M|L"}' --notify wake --body "..."
```

- Update the README, COOP.md, CLAUDE.md, docs or skills that describe a changed user-visible behavior in the same PR.
- Report deviations with `amq reply --id <request-id> --kind status --labels deviation --notify wake --subject "<reason>" --body "<progress>"`. Use `--notify passive` when the lead only needs the record.
- Close the initiator's request (`--kind status --labels done --notify wake` when the result releases the next actor, otherwise `--notify passive`) on its thread once the requested work (including review when named) is complete, with the result and verification evidence. Send no "started" or ETA messages unless asked.
- After a merge report, run `amq thread settle --stale-resolved` to close your own review requests whose exact reviewed head has merged.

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

Adapted from avivsinai/agent-message-queue, file skills/amq-builder/SKILL.md, at commit 718926949aae. Licence: MIT. Copyright Aviv Sinai. See LICENSE.txt or the repo's licenses/ folder.
