---
name: pdf-extractor
description: 从 PDF 中提取正文、表格与页码信息并输出为 Markdown。当用户提供 PDF 文件并要求提取文字、转成可编辑文本或整理其中表格时，使用本 Skill。. Use when the user needs a 从 PDF 中提取正文、表格与页码信息并输出为 Markdown。当用户提供 PDF 文件并要求提取文字、转成可编辑文本或整理其中表格时，使用本 Skill。.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, xiaoyuzhou21-pipefit, xiaoyuzhou21-pipefit
  tier: handy
  category: xiaoyuzhou21-pipefit
  origin: imported
  source_url: https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/broken-skills/pdf-text-extractor
  source_license: MIT
  source_author: Alejandro
---

# Pdf Extractor

> Discovered in xiaoyuzhou21/pipefit skill, imported from [xiaoyuzhou21/pipefit](https://github.com/xiaoyuzhou21/pipefit/tree/0f9465eacf7bec831f740644cdf06f04eb661bdf/examples/broken-skills/pdf-text-extractor) (MIT, by Alejandro) and normalised for SkilLab.

## When to use

- Use when the user needs a 从 PDF 中提取正文、表格与页码信息并输出为 Markdown。当用户提供 PDF 文件并要求提取文字、转成可编辑文本或整理其中表格时，使用本 Skill。.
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

### PDF Text Extractor

把 PDF 的内容提取为结构清晰的 Markdown，
保留标题层级、列表与表格的行列关系。

#### 步骤

1. 先确认 PDF 是文字版还是扫描版；扫描版先做文字识别，
   并在结果开头说明识别可能有误。
2. 按页提取正文，页眉页脚与页码单独标注，不混入正文段落。
3. 表格逐行输出为 Markdown 表格；合并单元格拆开后
   在表格下方注明原始合并关系。
4. 图片只记录所在页与图注，不臆测图片内容。
5. 输出全文，并在末尾列出提取失败或识别置信度低的页码。

#### 边界

- 加密或损坏的 PDF 直接说明情况，不尝试绕过密码。
- 提取结果与原文不一致时以原文为准，并标注差异位置。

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

Adapted from xiaoyuzhou21/pipefit, file examples/broken-skills/pdf-text-extractor/SKILL.md, at commit 0f9465eacf7b. Licence: MIT. Copyright Alejandro. See LICENSE.txt or the repo's licenses/ folder.
