---
name: deslop
description: 'Use when reviewing or revising academic prose (esp. Chinese journal drafts) to remove AI writing tells: stacked connectives, antithetical boilerplate, defensive hedging, formulaic structures, filler transitions.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, talentos-ai-ai-agent-skills, talentos-ai-ai-agent-skills
  tier: handy
  category: talentos-ai-ai-agent-skills
  origin: imported
  source_url: https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/deslop
  source_license: MIT
  source_author: 2026 Jimmy Wang
---

# Deslop

> Imported from TalentOS-AI/ai-agent-skills skill, imported from [TalentOS-AI/ai-agent-skills](https://github.com/TalentOS-AI/ai-agent-skills/tree/3b167bc71d1247dabca8f4a6ef4aa8175fa7853b/skills/deslop) (MIT, by 2026 Jimmy Wang) and normalised for SkilLab.

## When to use

- Use when reviewing or revising academic prose (esp.
- Not for: requests outside imported from talentos-ai/ai-agent-skills. Say so and suggest a better-suited skill.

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

### Deslop (academic)

Adapted from [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) (MIT). Strip predictable AI patterns from manuscripts.

#### Quick checks (run before delivering)
- Cut filler: 「值得注意的是」「综上所述」「在此基础上」「不难发现」; EN: it's worth noting, despite these challenges, in conclusion, navigate the landscape, delve.
- Break formulaic binary contrasts (Not X. Y.), tricolon stacks, rhetorical Q→immediate A.
- Prefer direct claims; put caveats once in limitations—no repeated preemptive apologetics.
- Active voice with clear actors (we / 本文 / named systems).
- Vary sentence rhythm; avoid metronomic parallel couplets (对仗套话).
- No meta-announcements of what the section will do unless the venue template requires it.
- Score 1–10 on Directness / Rhythm / Trust / Authenticity / Density; below 35/50 → revise.

#### Chinese journal extras (科技管理研究-style)
- Prefer 问题→做法→发现→启示 over ACL-style contribution laundry lists.
- Cut stacked connectives (此外/同时/进一步/因此 连用).
- Scope claims: example/probe language when scenario is illustrative.

#### Output
List flagged spans with location + rewrite; apply fixes only when the user asked to edit, or when the parent task is a full self-check-and-fix.

#### Provenance
Upstream: https://github.com/stephenturner/skill-deslop (MIT). Local adaptation adds Chinese journal boilerplate checks.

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

Adapted from TalentOS-AI/ai-agent-skills, file skills/deslop/SKILL.md, at commit 3b167bc71d12. Licence: MIT. Copyright 2026 Jimmy Wang. See LICENSE.txt or the repo's licenses/ folder.
