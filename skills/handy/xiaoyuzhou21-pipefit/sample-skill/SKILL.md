---
name: sample-skill
description: 示例 Skill：演示合规的 SKILL.md 写法。当用户想了解 pipefit skill 的文件结构、frontmatter 字段或引用写法时，使用本 Skill 作为模板讲解。. Use when the user needs a 示例 Skill：演示合规的 SKILL.md 写法。当用户想了解 pipefit skill 的文件结构、frontmatter 字段或引用写法时，使用本 Skill 作为模板讲解。.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, xiaoyuzhou21-pipefit, xiaoyuzhou21-pipefit
  tier: handy
  category: xiaoyuzhou21-pipefit
  origin: imported
  source_url: https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/sample-skill
  source_license: MIT
  source_author: Alejandro
---

# Sample Skill

> Discovered in xiaoyuzhou21/pipefit skill, imported from [xiaoyuzhou21/pipefit](https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/sample-skill) (MIT, by Alejandro) and normalised for SkilLab.

## When to use

- Use when the user needs a 示例 Skill：演示合规的 SKILL.md 写法。当用户想了解 pipefit skill 的文件结构、frontmatter 字段或引用写法时，使用本 Skill 作为模板讲解。.
- Not for: requests outside discovered in xiaoyuzhou21/pipefit. Say so and suggest a better-suited skill.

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

### Sample Skill

这是一个合格的示例 Skill，用来演示 `pipefit skill validate`
期望的文件结构与写法。它本身不执行任何操作，只提供讲解模板。

#### 何时使用

- 用户询问 Skill 文件夹应该如何组织时。
- 用户想照着模板新建自己的 Skill 时。
- 演示 frontmatter 必填字段（`name`、`description`）与可选字段
  （`version`、`license`、`tags`）的写法时。

#### 步骤

1. 先说明根目录必须有 `SKILL.md`，且 frontmatter 位于文件开头。
2. 再讲解 `name` 使用小写 kebab-case，并应与文件夹名一致。
3. 最后说明 `description` 要写清「做什么 + 何时触发」，
   这是 Agent 判断是否启用本 Skill 的依据。

更详细的字段说明与常见错误见
the upstream file notes.md，讲解时引用其中内容，
不要凭记忆编造字段规则。

#### 边界与注意事项

- 本示例只做讲解，不修改用户文件，不运行任何命令。
- 若用户的问题超出 Skill 结构范畴，明确说明并转交其他能力，
  不要硬套本模板。
- 引用包内文件时使用相对路径，并确保目标文件真实存在；
  引用不存在的文件会被校验器以 PF-SKILL-E030 报错。

Codex 技能列表展示用的界面元数据在 `the upstream file openai.yaml`，
Claude Code 会忽略它；两边共用同一份 `SKILL.md`。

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

Adapted from xiaoyuzhou21/pipefit, file examples/sample-skill/SKILL.md, at commit 0f9465eacf7b. Licence: MIT. Copyright Alejandro. See LICENSE.txt or the repo's licenses/ folder.
