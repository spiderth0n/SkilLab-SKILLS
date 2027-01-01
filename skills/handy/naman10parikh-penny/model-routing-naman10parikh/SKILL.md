---
name: model-routing-naman10parikh
description: Adaptive budget-aware model routing. Manages 4-tier system to maximize $200/mo Max plan usage across full weekly cycle. Run when starting sessions, hitting usage warnings, or optimizing sub-agent costs. Use when starting sessions, hitting usage warnings, or optimizing sub-agent costs.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-penny, naman10parikh-penny
  tier: handy
  category: naman10parikh-penny
  origin: imported
  source_url: https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/model-routing
  source_license: MIT
  source_author: Naman Parikh
---

# Model Routing Naman10parikh

> Discovered in naman10parikh/penny skill, imported from [naman10parikh/penny](https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/model-routing) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when starting sessions, hitting usage warnings, or optimizing sub-agent costs.
- Not for: requests outside discovered in naman10parikh/penny. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

#### When to Use

- Session start (automatically via hook)
- When Claude flags usage at 75%, 90%, or 95%
- Breaking large tasks into sub-tasks with different complexity levels
- When starting overnight/long-running autonomous sessions
- When you want to check or change the current budget tier

#### Adaptive Budget System (Chairman Directive — April 10, 2026)

The $200/mo Max plan has a weekly rolling limit. Opus burns ~5x faster than Sonnet. Without management, budget exhausts in 3 days.

##### 4-Tier System

| Tier | Name       | Model    | Effort | Subagents | Cost vs Opus  |
| ---- | ---------- | -------- | ------ | --------- | ------------- |
| 1    | FULL POWER | opus     | max    | inherit   | 1x (baseline) |
| 2    | BALANCED   | opusplan | high   | sonnet    | ~0.3-0.4x     |
| 3    | CONSERVE   | sonnet   | high   | haiku     | ~0.15x        |
| 4    | EMERGENCY  | sonnet   | medium | haiku     | ~0.1x         |

##### Quick Commands

```bash
# Check current tier
the upstream file budget-manager.sh status

# Record a usage warning (when Claude flags it)
the upstream file budget-manager.sh warn 75
the upstream file budget-manager.sh warn 90

# Force full power for a critical session
the upstream file budget-manager.sh set 1

# Return to adaptive after override
the upstream file budget-manager.sh auto

# New weekly cycle started
the upstream file budget-manager.sh reset

# Apply current tier to settings (auto-runs on session start)
the upstream file budget-manager.sh apply
```

##### How opusplan Works

The `opusplan` model alias (Tier 2) is the efficiency sweet spot:

- **Plan mode** (Shift+Tab): Uses Opus for deep reasoning, architecture, trade-offs
- **Execution mode**: Switches to Sonnet for code generation, edits, tool calls
- Result: Opus-quality planning at ~30-40% of full Opus cost

##### Sub-Agent Routing

`CLAUDE_CODE_SUBAGENT_MODEL` env var controls what model sub-agents use:

- Tier 1: Subagents inherit Opus (no env var set)
- Tier 2: `CLAUDE_CODE_SUBAGENT_MODEL=sonnet`
- Tier 3-4: `CLAUDE_CODE_SUBAGENT_MODEL=haiku`

Override per-agent via frontmatter in agent `.md` files:

```yaml
---
model: opus
effort: max
---
```

##### Effort Levels

| Level  | Thinking Budget | When                               |
| ------ | --------------- | ---------------------------------- |
| max    | Unconstrained   | Deep architecture, security review |
| high   | Large budget    | Standard development, debugging    |
| medium | Moderate        | Simple tasks, file edits           |
| low    | Minimal         | Quick lookups, formatting          |

Use `/effort` in-session or `CLAUDE_CODE_EFFORT_LEVEL` env var.

#### Model Tier Recommendations (When Manually Routing)

##### Tier 0 — No Model Needed

Pure code operations: formatting, linting, file copying, git operations, running tests.

##### Tier 1 — Haiku (fast, cheapest)

- Simple text transformations and formatting
- Straightforward search and replace
- Generating boilerplate code from clear templates
- Summarizing short documents

##### Tier 2 — Sonnet (default, balanced)

- Standard coding tasks (implement a function, fix a bug, write tests)
- Multi-file refactoring with clear scope
- Processing articles and extracting insights
- Most development work falls here

##### Tier 3 — Opus (deep thinking, expensive)

- Architecture decisions with trade-offs
- Security reviews and vulnerability analysis
- Complex multi-system design
- Resolving contradictory requirements
- Writing or revising vision documents

#### Cost Reference

| Model      | Input/MTok | Output/MTok | Relative Cost |
| ---------- | ---------- | ----------- | ------------- |
| Haiku 4.5  | $0.80      | $4.00       | 1x            |
| Sonnet 4.6 | $3.00      | $15.00      | ~4x           |
| Opus 4.6   | $15.00     | $75.00      | ~19x          |

#### Additional Token Savings

1. **Use `/clear` between unrelated tasks** — stale context wastes tokens every message
2. **Delegate verbose operations to subagents** — logs, tests, docs stay in subagent context
3. **CLAUDE.md under 200 lines** — move specialized instructions to skills (on-demand loading)
4. **Use skills over MCP when possible** — skills = ~70 tokens, MCP tool definitions = ~4,200 tokens
5. **Specific prompts** — "add validation to auth.ts" not "improve the codebase"
6. **Plan mode for complex tasks** — Shift+Tab before implementation prevents expensive re-work

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from naman10parikh/penny, file archive/2026-12-25-lean-harness/claude/skills/model-routing/SKILL.md, at commit 3fd5c18e173f. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
