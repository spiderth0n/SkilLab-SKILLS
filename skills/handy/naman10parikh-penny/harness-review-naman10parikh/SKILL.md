---
name: harness-review-naman10parikh
description: Review an agent's harness (scaffold) for quality, token efficiency, and correctness. Based on harness engineering research. Use when the user needs a review an agent's harness (scaffold) for quality, token efficiency, and correctness.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-penny, naman10parikh-penny
  tier: handy
  category: naman10parikh-penny
  origin: imported
  source_url: https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/harness-review
  source_license: MIT
  source_author: Naman Parikh
---

# Harness Review Naman10parikh

> Discovered in naman10parikh/penny skill, imported from [naman10parikh/penny](https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/harness-review) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the user needs a review an agent's harness (scaffold) for quality, token efficiency, and correctness.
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

#### The Core Insight

Same model with scaffold A scores 42%. Same model with scaffold B scores 78%. The harness IS the product.

#### Review Checklist

##### 1. Context Loading

- [ ] Bootstrap memory under 2,000 tokens?
- [ ] Skills loaded on-demand, not all upfront?
- [ ] Total input under 40% of context window? (the "dumb zone" is past 60%)

##### 2. Tool Design

- [ ] Each tool has a clear, one-sentence description?
- [ ] Failed tool calls return actionable error messages (not stack traces)?
- [ ] Tool results are concise (no dumping raw HTML/JSON)?

##### 3. Error Recovery

- [ ] Retry logic with exponential backoff?
- [ ] Graceful degradation (if tool X fails, try alternative)?
- [ ] Never silent swallowing of errors?

##### 4. Model Routing

- [ ] Parsing/extraction tasks → cheapest tier (Haiku)?
- [ ] Reasoning/planning → middle tier (Sonnet)?
- [ ] Architecture/complex decisions → top tier (Opus)?
- [ ] Never sending 100K tokens to the expensive model?

##### 5. Memory Management

- [ ] Important facts written to disk BEFORE compaction?
- [ ] Memory files have clear structure (not just append-only)?
- [ ] Cross-session memory actually loads at session start?

##### 6. Planning

- [ ] Uses TodoWrite or equivalent for multi-step coherence?
- [ ] Each step has a testable definition of done?
- [ ] Can explain what it's doing and why at any point?

#### Reference

Read `the upstream file the_complete_story.md` — search for "harness engineering evidence"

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

Adapted from naman10parikh/penny, file archive/2026-12-25-lean-harness/claude/skills/harness-review/SKILL.md, at commit 3fd5c18e173f. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
