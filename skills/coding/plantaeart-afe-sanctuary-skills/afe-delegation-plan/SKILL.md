---
name: afe-delegation-plan
description: Prepare a feature for another agent to implement alone. Analysis and facts first, grilling of the open decisions, an approved plan, then a complete plans/<feature>/ folder (analysis, decisions, phased plan, draft specs with reserved codes, list of specs to update) that needs no memory of the conversation. Use when asked to delegate a feature, hand it to another agent, or plan it for someone else to build.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, plantaeart-afe-sanctuary-skills, plantaeart-afe-sanctuary-skills
  tier: coding
  category: plantaeart-afe-sanctuary-skills
  origin: imported
  source_url: https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-delegation-plan
  source_license: MIT
  source_author: afe-sanctuary-skills contributors
---

# Afe Delegation Plan

> Discovered in plantaeart/afe-sanctuary-skills skill, imported from [plantaeart/afe-sanctuary-skills](https://github.com/plantaeart/afe-sanctuary-skills/tree/7409bca5b2e47dfc0ef7014dd3637e73624749a0/skills/core/afe-delegation-plan) (MIT, by afe-sanctuary-skills contributors) and normalised for SkilLab.

## When to use

- Use when asked to delegate a feature, hand it to another agent, or plan it for someone else to build.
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

### Delegation plan

The output is a folder an implementing agent can work from **alone**: it never saw the conversation. Everything it needs (what exists, what was decided and why, what to build in which order, the specs with their tests) is in `plans/<feature>/`. You write no product code, no tests, and touch nothing outside that folder (not the source tree, the tests folder or the live specs folder).

Use the project's own location if it has one for plans or design docs (AGENTS.md, README, existing folders); otherwise `plans/<feature>/`. Templates are in `templates/`.

#### Flow (in order; every gate is a stop)

1. **Context.** Read AGENTS.md / README, the project's spec index and the specs the feature touches (search the index for its nouns), the concept docs they name, and the project's verification command (the loop per phase; the full check as the phase gate).
2. **Facts.** For each area you do not know, read the code, or spawn read-only exploration agents in one batch if your harness has them. Collect file paths, symbols, line ranges, spec codes, data shapes, existing patterns, and what does **not** exist. Facts are your job; never ask the user a fact.
3. **Grill** (the `grilling` skill if installed) through the question tool, or plain chat if there is none, in rounds: each round asks the whole frontier (decisions whose prerequisites are settled), 2-5 options each, recommended first, context (what exists today) at the top. Round 1 always includes: plan layout (one folder phased vs several), where the draft specs live (default `plans/<feature>/specs/`), and the names the user cares about. Continue until no branch is open. Record the user's own words when they answer "other".
4. **Plan approval.** Show: the folder's file list, the phases with their new spec codes and titles, the existing specs to update, and the decisions you derived yourself (each vetoable). **STOP until approved.** If changes are requested: revise and ask again.
5. **Write the folder** (fill every section; no `<...>` placeholder left):
   - `README.md`: status, goal, glossary, reading order, "How to start" for the implementer, new-specs table, planned test-code ranges and the date they were free, the check command.
   - `01-analysis.md`: what and why; what exists today with exact paths, symbols, approximate lines, spec codes (verify every line you cite); patterns to reuse (need -> existing file); risks with evidence and the plan's answer.
   - `02-decisions.md`: every grill question with the answer ("Owner: ..."), then the derived decisions `D-n` with their Why.
   - `03-plan.md`: conventions once; per phase: specs, spec updates, tests first (code -> test file, new files marked new), numbered steps naming files, symbols, constants, docs, changelog, and a smoke test the owner runs by hand; an appendix for any text or data the specs need.
   - `04-spec-updates.md`: table phase | spec | change | new tests; then the docs to update.
   - `specs/<area>/<code>.md`: one per capability, `status: draft`, in the project's spec template (Intent, Rules, Invariants, Acceptance, Decisions, Out of scope).
6. **Self-check** (below), then **hand-over**: what was written, the check result, open risks. No commit unless asked.

#### Codes

- Spec codes: next free per type, in phase order. Test codes: next free per kind, consecutive across all specs, in phase order. Updates of existing specs that need new tests take codes after the new specs' ones.
- A test code is defined once and lives in one test file; several specs may name it.
- Say in the README that codes are **reserved, not owned**, and the date they were free; the implementer re-checks and renumbers.
- A spec names only tests written in its own phase or an earlier one, or it blocks "implemented" at its gate.

#### Writing the specs

Follow the `afe-spec` skill's writing rules (or the project's): one capability per spec (3-10 rules); rules observable, `When/If ..., the system shall ...`; every rule and invariant covered by an Acceptance item naming rules in `( )` and tests in `[ ]`; `tests:` equals the codes named; `refs` only paths that exist today (new files go in the plan); `related` only live specs or the plan's new ones; no tool or dependency versions. Name constants and enums in rules only when they are the contract. Data from an external system: add a probe step to the plan before any code, and feed tests that real shape.

#### Self-check (all must hold before hand-over)

- [ ] Drafts pass the project's spec checker as if approved (copy them in temporarily and remove after), or are reviewed by hand against the template if there is no checker. With `afe-spec`'s tool, `bash the upstream file check-plan-specs.sh plans/<feature> [--root <project>]` (this skill) does exactly that: it copies the drafts into `specs/` as `approved`, runs `check`, removes them, refuses a spec file that already exists (its code is taken), and prints `PASS` or the checker's lines.
- [ ] Every grill answer is in `02-decisions.md`, and every decision shows up in a spec rule, a Decision or Out of scope.
- [ ] Every spec listed in `04-spec-updates.md` exists, and each change says which rule and why.
- [ ] No spec of phase N names a test written in a later phase.
- [ ] Every test code is in one Acceptance item and one row of "Tests first", none in two files, none already used (search the repo).
- [ ] Every path cited exists, or is marked "(new)".
- [ ] No contradiction between README, decisions, plan and specs (names, folders, limits, spellings).
- [ ] Nothing outside the plan folder changed.

#### Never

- Write product code, tests, or files in the live specs folder: the implementer moves all drafts there at once, still `draft`, so every `related` code exists, then gets each phase's specs accepted and implements phase by phase.
- Leave a decision for the implementer to guess: either decided (in a spec) or explicitly out of scope.
- Copy the conversation; write what was decided.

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

Adapted from plantaeart/afe-sanctuary-skills, file skills/core/afe-delegation-plan/SKILL.md, at commit 7409bca5b2e4. Licence: MIT. Copyright afe-sanctuary-skills contributors. See LICENSE.txt or the repo's licenses/ folder.
