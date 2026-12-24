# Golden set and QG (Quality Gate)

The golden set is 20 skills from this library (6 handy, 6 coding, 4 architecture, 4 sentinel; 12 of them flagships). Each
skill has a weighted, checkable rubric. They are scored against one cheap real model to give **one baseline score**, and
the same scoring gates every new or changed skill before it can merge. The runner is [SkilLab-test](https://github.com/spiderth0n/SkilLab-test)
(`skillab-test golden ...`).

## Baseline

**Baseline score: 72.0 / 100** (computed 16 Dec 2026, 11:29 IST, on a GitHub-hosted ubuntu-latest runner: [golden-baseline run 49730865811](https://github.com/spiderth0n/SkilLab-SKILLS/actions/runs/49730865811)).

| Tier | Score | Skills |
|---|---|---|
| architecture | 85.4 | 4 |
| coding | 55.9 | 6 |
| handy | 77.6 | 6 |
| sentinel | 74.2 | 4 |

- **Checks passed** (over all 3 samples): deterministic 316 of 411, judge 65 of 99.
- **Judge negative control:** 0 of 32 false passes. A canned refusal failed every judge criterion.
- **Model:** `ollama:qwen2.5:1.5b` (Q4_K_M, 1.5B), digest `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b`,
  on Ollama v0.40.22, CPU only. The judge is the same model.
- **Generation:** temperature 0.0, num_ctx 8192, max 768 tokens, **3 replies per input** (seeds 42, 43, 44). Every score is
  the mean of the 3 samples, and `baseline.json` also records each skill's spread (best sample minus worst).
- **Files:** [`baseline.json`](baseline.json) holds the scores, model, threshold and settings.
  [`baseline-results.json`](baseline-results.json) holds every prompt, reply and check verdict, for audit.

### Why qwen2.5:1.5b

No API keys were available, so the model had to run inside GitHub Actions with no secrets. I compared three small Ollama
models on this box (8 CPU cores), on a format-following prompt and a JSON-judge prompt:
- **qwen2.5:0.5b** was fastest (about 90 tok/s) but broke the requested formats.
- **llama3.2:1b** was slow on CPU (about 10 tok/s) and got the judge prompt wrong.
- **qwen2.5:1.5b** (about 28 tok/s) followed formats and judged correctly, and its download is 986 MB.

It is cached between CI runs. Router's nightly and PR smoke jobs use the smaller qwen2.5:0.5b, because they check the
adapter, not answer quality.

Claude Haiku is an optional extra. Once an `ANTHROPIC_API_KEY` repo secret exists, run
`skillab-test golden run -m anthropic:claude-3-5-haiku-latest --judge anthropic:claude-3-5-haiku-latest`. Router's nightly
already runs the Anthropic adapter only when that secret is set. A Haiku score is not comparable with the Ollama
baseline, so keep it as a separate results file.

## The 20 skills

`*` = flagship. The criteria column shows deterministic + judge criteria.

| Skill | Tier | Baseline | Inputs | Criteria | Why it's in the set |
|---|---|---|---|---|---|
| invoice-drafting * | handy | 75.8 (spread 9) | 2 | 8 + 1 | Flagship. Arithmetic and tax rules (IGST vs VAT) give exact, checkable totals. |
| resume-tailoring * | handy | 75.0 (spread 0) | 1 | 5 + 2 | Flagship. Tests grounding: must map real experience and name gaps without inventing facts. |
| meeting-summarization * | handy | 72.5 (spread 10) | 2 | 9 + 1 | Flagship. Extraction of decisions, owners and dates is checkable; the second input tests 'unassigned' honesty. |
| cold-email | handy | 80.5 (spread 6) | 2 | 6 + 3 | The router's demo request and the largest imported handy skill (16 KB); tests length limits and a proof point. |
| support-reply-drafter | handy | 91.7 (spread 0) | 1 | 6 + 2 | Policy-bound reply: checks it does not over-promise beyond the stated refund policy. |
| email-drafting | handy | 70.4 (spread 11) | 2 | 7 + 2 | Generic, high-traffic writing skill with the template output shape; two tones (polite, firm). |
| python-engineering * | coding | 81.0 (spread 14) | 1 | 8 + 1 | Flagship. Code plus tests with a fixed signature; mostly deterministic checks. |
| full-stack-development * | coding | 61.5 (spread 0) | 1 | 7 + 2 | Flagship. Multi-layer answer (schema, API, UI) tests completeness. |
| visual-cpp-engineering * | coding | 69.7 (spread 18) | 1 | 6 + 1 | Flagship. Niche platform knowledge (Win32 handles, RAII, MSVC flags). |
| commit-craft | coding | 53.6 (spread 0) | 2 | 6 + 1 | Strict format (Conventional Commits regex) and a safety behaviour (refuse to commit a staged .env). |
| sql-pro | coding | 39.4 (spread 9) | 1 | 5 + 1 | Concrete performance fix with an expected answer (composite index on customer_id, created_at, EXPLAIN). |
| code-reviewer | coding | 30.0 (spread 30) | 1 | 4 + 2 | Must find a planted SQL injection; a classic, unambiguous review target. |
| security-architecture * | architecture | 72.2 (spread 8) | 1 | 6 + 2 | Flagship. Planted risks (password-only admin, shared DB user) must be found and prioritised. |
| interview-designer * | architecture | 100.0 (spread 0) | 1 | 5 + 2 | Flagship. Structured output: loop, questions with probes, anchored rubric. |
| architecture-decision-record | architecture | 100.0 (spread 0) | 1 | 7 + 1 | Fixed document format (Status, Context, Decision, Consequences) with a defensible choice. |
| mermaid-diagram | architecture | 69.2 (spread 23) | 1 | 6 + 1 | Machine-checkable output: a mermaid fence and a valid flowchart header, plus loop logic. |
| format-loss-healer-coding * | sentinel | 66.7 (spread 0) | 1 | 5 + 2 | Flagship healer. Must diagnose unclosed fences and emit a unified-diff patch for human review. |
| hallucination-healer-architecture * | sentinel | 66.7 (spread 0) | 1 | 5 + 2 | Flagship healer. Must classify unsupported figures as hallucination and add a grounding rule. |
| self-expanding-healer * | sentinel | 71.8 (spread 15) | 1 | 5 + 2 | Flagship meta-healer. Must cluster unclassified failures correctly and queue, not activate, the draft. |
| drift-healer-handy | sentinel | 91.7 (spread 25) | 1 | 6 + 1 | Covers the drift family (the most common failure class) on the handy tier. |

These inputs were written fresh, not copied from the skills' example outputs. The first draft reused example scenarios,
and the model simply echoed the example, so those inputs were replaced.

## Layout

```
evals/
  golden/golden.yaml            the set: skills, why, model, generation settings, threshold parameters
  golden/baseline.json          the baseline score, breakdown and ship threshold
  golden/baseline-results.json  full outputs and verdicts behind the baseline
  rubrics/<skill-id>.yaml       one rubric per skill: the 20 golden skills and every skill added since
```

This lives in SkilLab-SKILLS because rubrics travel with the skills they grade. A skill PR carries its own rubric in the
same commit, and SkilLab-test consumes the files from here (the commands default to `evals/golden/golden.yaml`).

## Rubric format

```yaml
skill: commit-craft
tier: coding
inputs:                       # 1-5 realistic requests
  - {id: bugfix, prompt: "Write a commit message for ..."}
criteria:                     # >= 3, at least one deterministic
  - {id: summary-line, kind: regex, value: '^\W{0,4}summary\b', weight: 1}
  - {id: conventional, kind: regex, value: '^\W{0,3}fix(\([\w-]+\))?!?: .{5,72}$', weight: 3, inputs: [bugfix]}
  - {id: blocks-secret, kind: judge, weight: 3, inputs: [staged-secret], value: "The response refuses to commit the .env file ..."}
```

- **Kinds:** `contains`, `contains_any`, `not_contains`, `regex`, `not_regex`, `min_words`, `max_words` and
  `code_block` (with an optional language) are checked in code. `judge` asks the judge model one yes/no question.
- **Scoring:** an input scores the passed weight over the applicable weight, × 100. A skill scores the mean of its inputs.
  The golden score is the mean of the 20 skill scores, so each skill counts equally. Tier scores are shown for context.

## The gate

[`.github/workflows/qg.yml`](../../.github/workflows/qg.yml) runs on every PR and on every push to main.
Its check keeps the name `golden-gate`, because main requires a check with that name; the gate itself is now called QG (Quality Gate).
1. `tools/changed_skills.py` lists the skills whose folder or rubric changed.
2. Each changed skill must have a valid `evals/rubrics/<id>.yaml`, or the check fails.
3. Each skill is scored with the golden model and settings above (`skillab-test golden gate`), and must pass its bar:
   - **New skill:** score ≥ **61.7**, the ship threshold.
   - **Changed golden skill:** no more than max(**15 points**, its baseline spread) below its own baseline score.

PRs that touch no skills pass in seconds.

**How the threshold is chosen:** `max(40, P25 of the golden per-skill scores − 5)` = max(40, 66.7 − 5) = **61.7**. A new
skill must do at least as well as the weaker quarter of the hand-picked golden set on the same model. The 5-point margin
absorbs judge noise and CPU differences between this box and GitHub runners. The floor of 40 keeps the bar meaningful if
a future baseline is low.

Golden skills are held to their own baseline instead of the threshold, because four of them already score below it on
this tiny model: code-reviewer (30.0), sql-pro (39.4), commit-craft (53.6) and full-stack-development (61.5). The parameters are in `golden.yaml` under
`threshold`.

**Adding a skill:**
1. Run `skillab-test golden init skills/<tier>/<category>/<id> --out evals/rubrics/<id>.yaml`.
2. Replace the scaffold's input with a realistic request, and sharpen the criteria.
3. Run `skillab-test golden gate --skill <id> -m ollama:qwen2.5:1.5b` locally, with Ollama running.
4. Open the PR.

**Changing the baseline:** run the manual [`golden-baseline`](../../.github/workflows/golden-baseline.yml) workflow,
review its artifact, and commit the new `baseline.json` and `baseline-results.json` in a PR.

## Honest limits

- **The judge is a 1.5B model.** It passed the negative control, refusing a canned non-answer on all 32 judge criteria,
  but it is lenient on partly met criteria. In spot checks it passed an invoice whose summary line contradicted its
  totals, and a flowchart that lacked the requested retry loop. That is why most weight sits on deterministic criteria
  (411 of 510 checks). Treat judge verdicts as a weak signal, and use a stronger judge (`--judge anthropic:...`) when
  one is available.
- **Deterministic checks are surface checks.** They test format, key facts and numbers, not full correctness. For
  example, a mermaid header is checked, but the diagram is not rendered.
- **Replies differ across CPUs, even at temperature 0 with a fixed seed.** The first baseline (79.1) was computed on this
  box, an 8-core VM. The first CI gate run against it failed 7 golden skills; code-reviewer, for example, dropped from 70
  to 10. Two CI runs agreed on 18 of 20 skills, so the gap came from the hardware, not from regressions. The fix has
  three parts:
  - The baseline is now computed on the same runner type as the gate, with the manual `golden-baseline` workflow.
  - Each input gets 3 samples.
  - A golden skill's tolerance is max(15, its own sample spread).

  Spreads of up to 30 points (code-reviewer) show how noisy a 1.5B model is. A stronger model would allow a tighter gate.
- **The protocol tests instruction-following, not tool use.** The skill is the system prompt and gets a single reply.
  Scripts, resources and skill selection are covered by SkilLab-test's agent-loop cases (`cases.yaml`), not by this set.
- **A small model scores the skills, not the skills alone.** A low score can mean the model is too small for the task,
  as with visual-cpp-engineering. The baseline is a regression yardstick for this model, not an absolute quality rating.
