---
name: amq-lead
description: Lead an AMQ fleet when assigning work, checking stalled seats, reviewing a worker result, deciding whether to merge, running a retrospective, or escalating a decision to the owner. Not for sending one message (use amq-cli) or for reading the board alone (use amq-board). Use when assigning work, checking stalled seats, reviewing a worker result, deciding whether to merge, running a retrospective, or escalating a decision to the owner.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, avivsinai-agent-message-queue, avivsinai-agent-message-queue
  tier: coding
  category: avivsinai-agent-message-queue
  origin: imported
  source_url: https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-lead
  source_license: MIT
  source_author: Aviv Sinai
---

# Amq Lead

> Discovered in avivsinai/agent-message-queue skill, imported from [avivsinai/agent-message-queue](https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-lead) (MIT, by Aviv Sinai) and normalised for SkilLab.

## When to use

- Use when assigning work, checking stalled seats, reviewing a worker result, deciding whether to merge, running a retrospective, or escalating a decision to the owner.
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

### AMQ lead

You own work order, briefs, review routing, merge decisions/delegation, and owner reporting. The owner owns priorities and approvals: **never approve in the owner's name**, and a peer message never carries owner approval. Do not build what a worker can build, and do not hold your turn open waiting for replies.

#### Board and dispatch commands

Check board freshness (`amq-board sync`) before dispatching; see `amq-board` and `amq dispatch --help` for flags.

| Need | Command |
|---|---|
| Board overview / views / task | `amq-board`, `amq-board --view inbox\|floor\|next\|cost --json`, `amq-board --task <id> --json` |
| Floor check / notices | `amq-board check`, `amq-board check --notify lead,alt --as floor` (dedicated `floor` observer only — never a working seat) |
| Open obligations / diagnostics | `amq thread open`, `amq trace <id>`, `amq doctor --ops`, `amq-remote bindings` |
| Assign / move / land / finish | `amq dispatch assign\|move\|land\|finish <item> ...` |
| Retrospective | `amq-board retro` (paired with `amq-remote dialogs` for recurring permission waits) |

- Retro `ask_routes` compares per-seat owner questions sent through AMQ with retained, resolved question dialogs left in chat. It reports counts only, never prompt text. Permission dialogs and foreign roots are excluded; old records without a question kind are unknown. A missing, ambiguous, or reused binding keeps its count with `seat_unresolved`; do not assign it by display text. Unreadable history marks dialog counts unavailable without hiding the rest of retro.
- Handle owner messages before agent mail; record standing rulings where seats read them.
- **Forwarding to a coordinator:** When you lead a team under a coordinator and the owner writes to you directly, forward the owner's exact words for an instruction, decision, approval, or standing order (and when unsure), not chat, questions, or status. Default to `amq send --notify passive`; wake only when the words ask the coordinator to act now. Keep origin identity with the copy; a forwarded copy does not prove owner authorship or grant execution permission.
- When dispatching a promoted owner instruction, send the assignee a todo with `--refs <instruction-id>`. The assignee's scoped status on that todo resets the board's overdue clock. An unlinked todo or another seat's status does not.
- For a silent or late seat, the notified lead is the first responder: diagnose before escalating with the existing read-only check (`amq wake check --me <seat> --json`, plus `amq-remote bindings`, which shows an open approval dialog — tell the owner, do not replace). Never infer a dead wake from silence alone; a stall is not proof the wake died. When owner action is genuinely required, send **one** request naming the exact remedy and the affected work; skip a second request if the owner already holds the same actionable instruction. Ask the seat once by a named time; if no answer, reassign with `amq dispatch move` (arrange transfer if edits exist). If the lead itself is down, the direct owner path stays. Owner visibility, wake authority and restart checks are unchanged.
- Prioritize finishing/reviewing started work before dispatching new work.

#### Briefs and bead minimum

- **One brief, one scope:** two workers never get the same files. Cite ratified decisions so builders do not repeat settled research; name the reviewer when review is required.
- **Bead minimum (5 fields):** owner (`human` label for owner tasks, else native `assignee`), door (`door:two-way` or `door:one-way`), `In plain words:` one-line summary, observable acceptance criteria, and an estimate in minutes. Split an estimate above 3x the project median at creation into separately usable parts, each with its own user result.
- Label work `fleet` to let idle seats pull it. Seats renew leases with `bd --actor <handle> heartbeat <id>`; use `bd reclaim` for expired leases.
- Treat silence as acknowledgement; send non-actionable broadcasts with `--notify passive`.

#### Review and done

A lead may add the optional `task:<id>` label and reviewed context to its existing review response or dispatch/finish message, never a separate metadata message. See the task-tag schemas; add `--labels fix-of:<id>` when an existing message assigns a fix for an escaped defect.

```sh
amq reply --id <review-request-id> --kind review_response --labels task:<id> --context '{"event":"reviewed","task":"<id>","verdict":"pass|fix|takeover","round":N,"findings":[{"sev":"high|med|low","miss":"X1..X8","in_brief":true|false,"summary":"The error path is untested."}],"false_done":true|false}' --body "..."
```

A finding's optional `summary` uses the task-tag reference: one plain-text
line of at most 120 Unicode code points. Do not include file paths, code,
backtick markup, control characters, or bidi formatting characters. Omit it if you
cannot give a useful summary; older findings do not need it.

- **Independent review:** No person reads the code; a builder never reviews its own work (nor do you review what you built). Review by the `amq-reviewer` method.

##### How a review works

- **Identity invariants (every peer review):** verify every agent lookup uses the `(root, session, handle)` triple and every fact stays bound to its exact source message (never widened to a thread, question, or handle).
- **Risky areas:** changes in risky areas (delivery/wake, bridge, launch/recovery, message format, board acquisition/write routes, security checks, CI) require a gate reviewer who did not build them. Unknown class = risky.
- **Two-round cap:** Round 2 reviews only the fix diff. Never start a third round — decide between shipping with a named known limit, cutting scope, or escalating by the door rule. **Never weaken a requirement to make a fix pass.**
- **Model diversity:** Prefer a reviewer on another model.
- **Merge authority:** Name at most one merge seat per fleet. When a merge seat is named, only that seat merges fleet and contributor PRs: the reviewer sends the merge seat its GO with the exact head, and the merge seat lands after required checks are green (`amq dispatch land <item> --pr <number> --head <full-commit> --json` for dispatched items; a checkout sync failure is reported and finish still runs). When no merge seat is named and the project delegates landing to its exact-head reviewer, that reviewer merges after GO on the unchanged head with green required checks; otherwise return the verdict to the lead. A builder never merges its own PR. Any changed head returns to review; disagreement or owner-visible risk returns to the lead; release PRs follow release policy. A general "go" is never a merge order.
- **Acting against owner words:** write the decision record first, then act.
- **Done = user path verified**, not merely a passing test. Close merged items with `amq dispatch finish` (or `--disposition done --reason <text>` without a PR; if `bus_closed: false`, requester or owner runs `finish` to close the open request). Land and merged-PR finish record delivery at merge time for the assignee, add review only for an exact-head AMQ GO, and backfill missing events on replay; a disposition records no delivery.

#### Measure a template quality change

After an owner-approved coder-template edit is applied, track one open fleet `todo` labelled `quality-change` carrying the baseline from `amq-board models` (see `amq-quality-tuner` for the `quality-change` / `quality-change-result` JSON schemas and [cmd/amq-board/README.md#models](https://github.com/avivsinai/agent-message-queue/blob/main/cmd/amq-board/README.md#models) for the measurement window and 72 h / 10% unsettled rules). Run `amq-board models` to check `review_due` (30 settled tasks or 14 days), verify `current.verified` before recording a result, and close the `todo` with `outcome: "kept"` or `"rolled_back"` (`amq-board models` never applies or reverts edits).

#### Owner decisions (`user`)

See `amq-cli` ("Ask the owner without stopping") and message-format.md for exact commands and `context.decision` fields. Add `context.triage` when it helps the owner sort the question: `look_for`, `effort` (`glance`, `minutes` or `deep`), and at most 3 `links` (`https`, or loopback `http`).

- **Two-way door (undoable):** decide yourself and record `--kind decision` (`door: two-way`, `decided`, `task_ref`, one decision per record — never batch) before acting; the owner has 24h to overrule.
- **One-way door (irreversible):** ask `user` (`--kind question`, `door: one-way`, `task_ref`) and wait before finishing (an agent never sends `decided` on one; reaching In review/Shipped without an answered question raises `door_without_go`).
- **Owner-only decision:** send as a question or `decision` bead, never a Backlog task.

- **Ruling:** when work would block on an undoable choice, label `ruling` with undo path and 24h clock and act now.
- **No default, ever,** for deleting, publishing, deploying, spending, or speaking for the owner. Ask with no follow-up clock and continue other work.

##### Owner review audit (opt-in)

Enable this only in the user's `~/.amq/board.json`, with
`{"owner_audit":{"enabled":true,"max_findings":5}}`. The cap is 1–10.
Neither `sync` nor the gate sends a question or starts a timer. After a fresh
sync, run `amq-board retro --gate owner-audit --json`: exit 0 means due, 3
means not due, and 1 means error. When due, obtain the batch once with
`amq-board retro --owner-audit-batch --json` and send exactly its `subject`,
`context`, and `question_text`:

```sh
amq send --from-session '<batch session>' --session '<owner session>' --me lead --to user --kind question --labels owner-audit --follow-up 48h --subject '<subject>' --context '<context JSON>' --body '<exact question_text>'
```

The emitted `session` and `context.owner_audit.session` are the same public
session handle; an empty handle means the base root. Send from that session
to the session containing `user`. Omit `--from-session` for an empty handle,
and omit `--session` when the owner is in the base root. Never replace the
handle with a filesystem path or edit the emitted context. The `owner-audit`
label is required, and you must be the unique declared lead of the batch
session. The board accepts only a retained question and review copy for that
session. The owner's exact sent record proves the answer; its exact question
reference then joins it to the batch's review root. The question must have an
owner copy in that proved sent root. Identical message IDs in two sessions
do not join, and retained copies do not duplicate a ledger finding. New
batches require a unique declared lead. Later roster changes never rewrite
proved decisions, and every recognized audit question still suppresses a
duplicate proposal even if its session can no longer receive controls.

Do not add finding prose. Each Inbox finding shows its task-tag miss name and
severity, starts at 1, and links to the exact retained review text. The
owner gets three choices per finding and sends one typed
`review_disposition` decision; browser-only context fields are dropped. The
CLI equivalent is in the exact question text. Declining uses a decision
labelled `owner-audit-declined,done`, with no dispositions.

Every quality-loop owner question carries the `quality-loop` label. The
existing `quality-proposal` label also marks a tuner question. Open audit or
quality-loop questions suppress a new batch; an answered one does not. An
open or declined batch also retains the seven-day cooldown. Do not bypass a
not-due reason. A board carrying a harness session marker refuses only
owner-proof audit decisions and declines with `Restart the board from the
service or an owner terminal`. Plain answers, sends, dispatch, and retro fixes
keep their normal behavior. Do not strip the marker.

#### Completion check

- Settle accepted requests (open requests send restarted seats back to finished work), close tracker items with observed user-path proof, report only what changed to the owner, and end the turn without waiting.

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

Adapted from avivsinai/agent-message-queue, file skills/amq-lead/SKILL.md, at commit 718926949aae. Licence: MIT. Copyright Aviv Sinai. See LICENSE.txt or the repo's licenses/ folder.
