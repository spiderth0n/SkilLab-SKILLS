---
name: data-import
description: 把 CSV、JSON 或 Excel 文件导入数据库。当用户要导入、上传或加载数据文件时使用本 Skill。. Use when the user needs a 把 CSV、JSON 或 Excel 文件导入数据库。当用户要导入、上传或加载数据文件时使用本 Skill。.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, xiaoyuzhou21-pipefit, xiaoyuzhou21-pipefit
  tier: handy
  category: xiaoyuzhou21-pipefit
  origin: imported
  source_url: https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/corpus/skills/data-import
  source_license: MIT
  source_author: Alejandro
---

# Data Import

> Discovered in xiaoyuzhou21/pipefit skill, imported from [xiaoyuzhou21/pipefit](https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/corpus/skills/data-import) (MIT, by Alejandro) and normalised for SkilLab.

## When to use

- Use when the user needs a 把 CSV、JSON 或 Excel 文件导入数据库。当用户要导入、上传或加载数据文件时使用本 Skill。.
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

### Data Import / 数据导入

校验文件结构后导入，报告成功与失败行数。导入前先备份目标表。

#### 步骤

1. 校验表头与类型。
2. 备份目标表后导入。
3. 报告成功/失败行数，失败不静默跳过。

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

Adapted from xiaoyuzhou21/pipefit, file examples/corpus/skills/data-import/SKILL.md, at commit 0f9465eacf7b. Licence: MIT. Copyright Alejandro. See LICENSE.txt or the repo's licenses/ folder.
