---
name: pdlc-adopt
description: 已有代码、还没有 PDLC 文档的老项目接入——只读扫描后逆向生成基线文档并做健康检查，不改代码；note 往 CLAUDE.md / AGENTS.md 写一段本项目的 PDLC 用法说明；空目录新项目用 /pdlc-bootstrap. Use when the user needs a 已有代码、还没有 PDLC 文档的老项目接入——只读扫描后逆向生成基线文档并做健康检查，不改代码；note 往 CLAUDE.md / AGENTS.md 写一段本项目的 PDLC 用法说明；空目录新项目用 /pdlc-bootstrap.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kanfu-panda-pdlc-skills, kanfu-panda-pdlc-skills
  tier: handy
  category: kanfu-panda-pdlc-skills
  origin: imported
  source_url: https://github.com/kanfu-panda/pdlc-skills/tree/b2f0e718ae7b2d9a03e55e6b1e7ec23fa9107153/skills/pdlc-adopt
  source_license: MIT
  source_author: LEO
---

# Pdlc Adopt

> Discovered in kanfu-panda/pdlc-skills skill, imported from [kanfu-panda/pdlc-skills](https://github.com/kanfu-panda/pdlc-skills/tree/b2f0e718ae7b2d9a03e55e6b1e7ec23fa9107153/skills/pdlc-adopt) (MIT, by LEO) and normalised for SkilLab.

## When to use

- Use when the user needs a 已有代码、还没有 PDLC 文档的老项目接入——只读扫描后逆向生成基线文档并做健康检查，不改代码；note 往 CLAUDE.md / AGENTS.md 写一段本项目的 PDLC 用法说明；空目录新项目用 /pdlc-bootstrap.
- Not for: requests outside discovered in kanfu-panda/pdlc-skills. Say so and suggest a better-suited skill.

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

The full guidance is long, so it lives in [references/expert-guidance.md](references/expert-guidance.md). Read it before starting substantial work.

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

Adapted from kanfu-panda/pdlc-skills, file skills/pdlc-adopt/SKILL.md, at commit b2f0e718ae7b. Licence: MIT. Copyright LEO. See LICENSE.txt or the repo's licenses/ folder.
