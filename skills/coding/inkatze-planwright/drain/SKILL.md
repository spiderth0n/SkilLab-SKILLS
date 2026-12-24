---
name: drain
description: 'Run the on-demand drain pass over every spec bundle''s Gate deferral entries: evaluate structured GATE(when:) conditions, surface date and free-text gates, report malformed ones, inventory each live bundle''s [manual] test-spec entries, and surface the observations log''s unmined state. Read-only; nothing is auto-resolved or auto-dropped. Use when the user needs a run the on-demand drain pass over every spec bundle''s Gate deferral entries: evaluate structured GATE(when:) conditions, surface date and free-text gates, report malformed ones, inventory each live bundle''s [manual] test-spec entries, and surface the observations log''s unmined state.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, inkatze-planwright, inkatze-planwright
  tier: coding
  category: inkatze-planwright
  origin: imported
  source_url: https://github.com/inkatze/planwright/tree/e4102caa610d24f3ee02a666bfd944e6f995f612/skills/drain
  source_license: MIT
  source_author: Diego Romero
---

# Drain

> Discovered in inkatze/planwright skill, imported from [inkatze/planwright](https://github.com/inkatze/planwright/tree/e4102caa610d24f3ee02a666bfd944e6f995f612/skills/drain) (MIT, by Diego Romero) and normalised for SkilLab.

## When to use

- Use when the user needs a run the on-demand drain pass over every spec bundle's Gate deferral entries: evaluate structured GATE(when:) conditions, surface date and free-text gates, report malformed ones, inventory each live bundle's [manual] test-spec entries, and surface the observations log's unmined state.
- Not for: requests outside discovered in inkatze/planwright. Say so and suggest a better-suited skill.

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

### /drain — on-demand gate drain pass

`/drain` is the on-demand entry point to the shared gate evaluator
(REQ-H1.4, D-17, D-31). It sweeps every spec bundle's `tasks.md` for
`**Gate:**` deferral entries, evaluates the structured `GATE(when: …)` ones
against the closed grammar (free-text gates surface unevaluated), and
presents the drain report. The scheduled entry point to the same
evaluator is `/orchestrate --bookkeeping`; neither may parse gates on its
own. Normative semantics (accumulator classes, grammar productions, lanes,
data-only handling) live in the `accumulator-taxonomy` doctrine doc — read
it via the rule-doc resolution path before interpreting the report.

Doctrine manifest (machine-parseable, per `doctrine/instruction-hygiene.md`;
`run-start` loads before work begins, `point-of-use` at the named step):

Doctrine: run-start accumulator-taxonomy
Doctrine: point-of-use interaction-style (Steps 3 and 4, the attended turns)

#### Procedure

##### 1. Resolve the evaluator and the spec root

Resolve the planwright root via the standard chain
(`PLANWRIGHT_ROOT` → `CLAUDE_PLUGIN_ROOT` → `<claude-dir>/planwright`); the
evaluator is `<root>/the upstream file drain-gates.sh`. The spec root is what
`the upstream file resolve-root.sh spec` prints from the current repository, in any
posture (`the upstream file spec-location.md`); the sweep only reads it. If the root does
not resolve or names no directory, report that there is nothing to drain and
stop, naming the resolver's refusal when it gave one (this is a read-only
authoring-path move: degrade gracefully, REQ-K1.7).

##### 2. Run the evaluator

```sh
<planwright-root>/the upstream file drain-gates.sh <spec-root>
```

The evaluator resolves task-completion atoms through the derivation engine
(`the upstream file orchestrate-state.sh`), which on a format-version 2 bundle is the
only completion source — no `## Completed` section exists (invariant-tasks
D-8); v1 bundles keep the v1 read. Version keying reads the declared
`Format-version:`; unparseable fails closed, never the v1 arm (D-7).
Exit 0 means the sweep completed — malformed gates are report content, not
failures. A non-zero exit means the evaluator could not run or could not
complete the sweep; surface the error verbatim and stop. A complete report
always ends with the `== summary ==` section; treat a report missing it as
a failed sweep, not a result.

##### 3. Present the report

The evaluator's report is the record; the turn is its projection
(`interaction-style`, the arbitration). Lead with **one count per lane**, the
actionable lanes (1–4 below) first, then ask which lane to open, or go
straight to Step 4 on the first actionable item when only one lane has any.
A lane's rows reach the turn when the operator asks for that lane, never by
default; re-running the evaluator regenerates the whole report, so nothing
withheld is lost. Every lane follows the shape PENDING / DORMANT always had:
counts first, detail on request. Mirror each turn into the structured
decision/transcript log as one `turn` record, sanitized like the log's other
records (D-19); where the harness provides no such log, say the mirror was
skipped, never improvising one into the repository.

The lanes, in the order the counts and any opened detail follow, grouped by
what the human should do with each:

1. **MALFORMED** — drain-report-level errors. For each, show the file:line,
   the reason, and the offending gate text, and propose the corrected entry
   (restate the condition in the closed grammar, or reword it as a free-text
   gate if it cannot be said in the grammar). A row whose reason is that no
   atom is in the closed grammar already carries that second remedy as a
   hint; relay it rather than re-deriving one. Never evaluate or guess around
   a malformed gate.
2. **SATISFIED** — condition gates whose atoms all hold: these items have
   re-surfaced and are actionable now.
3. **SURFACED** — date gates whose date has been reached (reminders, not
   proof; a human judges whether the world caught up with the date).
4. **FREE-TEXT** — gates the machine never evaluates; list them so the
   human can judge each condition.
5. **PENDING / DORMANT** — not yet actionable.
6. **Manual verification** — the `== manual verification ==` section: each
   live bundle (Draft, Ready, Active) with its `[manual]` test-spec entries,
   `[test + manual]` included. This is inventory, not state (D-15): nothing
   records whether an entry was ever exercised, so relay it as a standing
   reminder of what still needs a human to run it, not as a to-do list the
   sweep is tracking. Done and terminal bundles are out of scope by design.
7. **Observations** — the unmined count and oldest-entry age, derived from
   the fragment store (`entries/`) and the frozen legacy file's unconsumed
   lines and naming both surfaces, plus any stuck consumes (fragments
   annotated `Consumed-by:` but not yet moved to `archive/`) and skipped
   invalid fragments; the reminder that its canonical reader is `/spec-draft`
   (mining happens there, not here). Then the venture drop's entry count from
   `<planwright-root>/the upstream file inception-registry.sh drop-read` (its `entry` lines, `entry none`
   counting zero; exit 6 named as unavailable), mined in `/spec-draft` too.

Items within each lane of each spec's section arrive ordered
low-confidence first (REQ-H1.5); when merging lanes across specs, re-sort
by the `[confidence]` tag so low still comes first.

##### 4. Disposition (human-reserved)

The sweep never auto-resolves and never auto-drops (REQ-H1.4) — and neither
does this skill. For each re-surfaced or malformed item, one item per turn,
ask the human what to do (un-defer the work, record the decision, re-gate
with a new condition, fix the malformed entry, or leave it), each option
stating its action and consequence, and apply only what they choose. Edits
to `tasks.md` follow the normal state-move commit discipline
(`commit_on_state_move`) on v1 bundles; on a format-version 2 bundle the
edit is a human-payload write (a Deferred entry or reference bullet — the
task block never moves) and `commit_on_state_move` does not apply
(invariant-tasks D-2, D-7). A follow-up the operator names beyond the item at
hand is captured per `interaction-style`'s *Capture at birth*: this skill
proposes the tracked form, and writes only what the operator confirms.

#### Maintenance

After each run, compare these instructions against the doctrine and spec
they implement: the `accumulator-taxonomy` doctrine doc (lanes, grammar,
drain-pass contract) and REQ-H1.3/REQ-H1.4/REQ-H1.5. If the evaluator's
report format, lanes, or grammar have drifted from what this skill
describes, record a one-line drift observation through the shared helper
(`the upstream file obs-record.sh --slug skill-drift --scope <repo> --text
'skill-drift(drain): <what>'` — the entry text keeps the `skill-drift(...)`
prefix) and commit the fragment as its own chore commit, per REQ-B3.2 /
D-42; surface a non-zero helper exit rather than silently dropping the
observation. In repositories without `specs/`, surface the drift to the
user instead of recording it. Do not edit this skill or the doctrine docs
to resolve the drift; the accumulator's canonical reader (`/spec-draft`)
owns folding drift into spec amendments.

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

Adapted from inkatze/planwright, file skills/drain/SKILL.md, at commit e4102caa610d. Licence: MIT. Copyright Diego Romero. See LICENSE.txt or the repo's licenses/ folder.
