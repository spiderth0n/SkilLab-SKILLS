---
name: llm-council-critique-naman10parikh
description: Run a 6-hat brutal LLM Council self-critique on any deliverable, session output, or status update. Surfaces what's actually missing, where the work is shallow, and what was tabled-for-later. Use BEFORE re-attacking a problem the maintainer has flagged twice. Encodes the Karpathy LLM Council pattern from CP82 ralph loop iterations 2 and 3 — applying the council BEFORE the next attack saves three iterations. Use it BEFORE re-attacking a problem the maintainer has flagged twice.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/llm-council-critique
  source_license: MIT
  source_author: Naman Parikh
---

# LLM Council Critique Naman10parikh

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/llm-council-critique) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use it BEFORE re-attacking a problem the maintainer has flagged twice.
- Not for: requests outside discovered in naman10parikh/agentdial. Say so and suggest a better-suited skill.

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

### LLM Council Critique — Brutal Self-Reflection Skill

Permanent harness asset for the 6-hat brutal self-critique pattern Karpathy popularized and maintainer invoked in CP82 ralph loop iterations 2 and 3.

#### When to invoke

- Maintainer says "be very blunt with yourself, I'm not seeing it"
- Maintainer re-invokes the same prompt for a 2nd or 3rd time (proves prior iteration was insufficient)
- Before any "I think we're done" claim on a complex deliverable
- After spawning sub-agents and getting output back — BEFORE applying their proposals
- Anytime you catch yourself listing "follow-ups" or "still ungated" items at the end of a deliverable

#### The 6 hats (always run in this order)

##### Hat 1: Senior FDE / Architect

Lens: did you ship a SYSTEM or just words? What's the gap between "I added prose" and "the platform is buildable from this"? Are there scenes/sections/files you avoided?

##### Hat 2: Boris Cherny / Harness Engineer

Lens: did you DOGFOOD the framework you described? If you added a "5-axis Observer" claim to the doc, does Energy's actual harness implement it? Where's the test that proves the prose isn't aspirational?

##### Hat 3: Karpathy / Open-Endedness

Lens: did you USE the framework as a generative lens or just CITE it? Open-endedness means: when you ask "what's genuinely different from anything we already do?" — what does the answer surface? Did you generate any genuinely new ideas, or just stitch existing material?

##### Hat 4: Auditor / Coverage

Lens: count what was asked vs done. If maintainer said "every bookmark" and you processed 30 of 117 (25%), that's a 75% miss. If maintainer said "create tools out of every single thing I've told you" and you created ZERO, that's a hard miss. Be quantitative.

##### Hat 5: Process Skeptic

Lens: is iteration N shaped the SAME as iteration N-1? If yes, you're loop-aware but loop-trapped. To make progress, attack a NEW SURFACE (different sections, different files, different artifact types). Same-shape iteration with fancier prose isn't progress.

##### Hat 6: Maintainer's voice

Lens: read the literal words of the maintainer's prompt. What did they ask for that you SKIPPED? Words like "every", "all", "create tools out of every single thing", "boil the ocean", "don't stop until done" are LITERAL — not aspirational. Where did you treat a literal directive as aspirational?

#### Output format

```
## LLM Council Critique — Iteration N

**Hat 1 (FDE):** "<one-sentence brutal observation>"
**Hat 2 (Boris Cherny):** "<one-sentence brutal observation>"
**Hat 3 (Karpathy):** "<one-sentence brutal observation>"
**Hat 4 (Auditor):** "<one-sentence brutal observation with quantification>"
**Hat 5 (Process Skeptic):** "<one-sentence brutal observation>"
**Hat 6 (Maintainer):** "<one-sentence brutal observation>"

## What's actually left (the new attack surface)

1. <specific deliverable, not category>
2. <specific deliverable>
3. ...

## Iteration N+1 plan (DIFFERENT shape from N)

<2-3 sentences on what makes this iteration structurally different>
```

#### Anti-patterns (banned)

- ❌ "Soft" critiques ("this is good but could be better") — must be brutal, must name specific gaps
- ❌ "Things to consider" or "follow-ups" — the WHOLE POINT is to surface what's left and DO it, not list it
- ❌ Repeating an iteration N-1 critique in iteration N (means you didn't actually fix the prior issues)
- ❌ Running the council AFTER claiming completion (run it BEFORE — saves 3 iterations)
- ❌ Skipping any of the 6 hats (each surfaces a different blind spot; missing hats = missed gaps)

#### When NOT to invoke

- Routine bug fixes with no maintainer directive
- Single-file edits where the scope is unambiguous
- Tasks the maintainer explicitly closed ("ship it", "good enough", "stop here")

#### Why this skill exists (provenance)

Maintainer invoked the same Ralph Loop prompt twice in CP82 (iterations 2 and 3) because each time the prior iteration's "follow-up list" at the end was a tell that the work was incomplete. Iteration 3's attack surface (Scenes/Mechanics + new skills + Appendix + vault MOC) was structurally different from iter 1+2 (which both attacked TLDR sections). The skill codifies: when maintainer re-invokes, run the council BEFORE the next attack — surface what was missed, then attack a NEW surface.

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

Adapted from naman10parikh/agentdial, file archive/2026-12-25-lean-harness/claude/skills/llm-council-critique/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
