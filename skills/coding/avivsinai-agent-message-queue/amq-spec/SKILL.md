---
name: amq-spec
description: Use two agents to research a design independently and converge on one specification through AMQ. Trigger for collaborative design or messages labeled workflow:spec; use amq-cli for ordinary coordination. Use when the user needs a use two agents to research a design independently and converge on one specification through AMQ.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, avivsinai-agent-message-queue, avivsinai-agent-message-queue
  tier: coding
  category: avivsinai-agent-message-queue
  origin: imported
  source_url: https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-spec
  source_license: MIT
  source_author: Aviv Sinai
---

# Amq Spec

> Discovered in avivsinai/agent-message-queue skill, imported from [avivsinai/agent-message-queue](https://github.com/avivsinai/agent-message-queue/tree/718926949aaef955971f4c0555b7475b5e13f485/skills/amq-spec) (MIT, by Aviv Sinai) and normalised for SkilLab.

## When to use

- Use when the user needs a use two agents to research a design independently and converge on one specification through AMQ.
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

### AMQ collaborative specification

Two agents research a design problem independently, discuss it, and converge on one specification. The user approves the plan before anyone implements it. Per-phase commands and templates live in the upstream file spec-workflow.md

#### Labels

Run phases in order without skipping (`Research -> Discuss -> Draft -> Review -> Present -> Execute`) on thread `spec/<topic>`:

| Phase / Received label | Kind | Labels to send | Action |
|---|---|---|---|
| Kickoff (`phase:request`) | `question` | `workflow:spec,phase:request` | Initiator sends user's problem verbatim before researching. Receiver researches independently, then replies `brainstorm` with `workflow:spec,phase:research,done`. |
| Research (`phase:research`) | `brainstorm` | `workflow:spec,phase:research` | Send your own research before reading the partner's; then read the thread and open discussion. |
| Discuss (`phase:discuss`) | `brainstorm` | `workflow:spec,phase:discuss` | Reply with analysis until aligned. |
| Draft (`phase:draft`) | `review_request` | `workflow:spec,phase:draft` | Receiver reviews plan as `review_response` + `phase:review`. Do not implement. |
| Review (`phase:review`) | `review_response` | `workflow:spec,phase:review` | Revise plan or confirm alignment. |
| Decision (`phase:decision`) | `decision` | `workflow:spec,phase:decision` | Stop; do not implement until the approval gate passes. |

Select the requested partner handle, or pick an unambiguous peer from `amq who --json` (ask if ambiguous).

#### Boundaries

- **Independence.** Send the problem verbatim before researching, and send your research before reading the partner's. Keep tool access during research (do not enter a tool-blocking plan mode).
- **Approval gate.** `phase:decision` records agent agreement, never user approval. The initiator presents the final plan to the user in chat and sends an approval request to `user` on `gate/<topic>` (see operator gates). The human answers on the gate thread or in the chat. After an answer in the chat, the initiator closes the gate before it goes on: `amq reply --id <gate id> --kind decision --labels closed --notify passive --body "Answered in chat: <short answer>"`. Implementation starts only after human approval; a partner starts only after assignment.
- **Wake wait.** Yield to the existing live wake (`amq drain --for-turn` on doorbell); do not run `amq monitor` or polling loops (bounded `monitor --peek` is fallback only without an injecting wake).

#### Completion check

- Initiator: `phase:decision` recorded on `spec/<topic>`, plan presented to the user, and `gate/<topic>` sent to `user`. If the human answered in the chat, the gate is closed with that answer.
- Partner: final `phase:review` / `phase:decision` sent; no code written before explicit assignment.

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

Adapted from avivsinai/agent-message-queue, file skills/amq-spec/SKILL.md, at commit 718926949aae. Licence: MIT. Copyright Aviv Sinai. See LICENSE.txt or the repo's licenses/ folder.
