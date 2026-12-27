---
name: office-flow
description: 办公与文档处理自动化：Office 三件套（Word/Excel/PPT）程序化读写、PDF 分层处理（提取/合并/生成/OCR）、格式转换、简历与求职文档。当用户提到：处理 word、excel 表格、批量改文档、pdf 提取、pdf 合并拆分、格式转换、做简历、批量生成报告、发票/合同处理 等时触发。. Use when the user needs a 办公与文档处理自动化：Office 三件套（Word/Excel/PPT）程序化读写、PDF 分层处理（提取/合并/生成/OCR）、格式转换、简历与求职文档。当用户提到：处理 word、excel 表格、批量改文档、pdf 提取、pdf 合并拆分、格式转换、做简历、批量生成报告、发票/合同处理 等时触发。.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, 8eeth0ven-skillfit, 8eeth0ven-skillfit
  tier: handy
  category: 8eeth0ven-skillfit
  origin: imported
  source_url: https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/handmade-skills/office-flow
  source_license: MIT
  source_author: SkillFit contributors
---

# Office Flow

> Discovered in 8eeth0ven/skillfit skill, imported from [8eeth0ven/skillfit](https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/handmade-skills/office-flow) (MIT, by SkillFit contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a 办公与文档处理自动化：Office 三件套（Word/Excel/PPT）程序化读写、PDF 分层处理（提取/合并/生成/OCR）、格式转换、简历与求职文档。当用户提到：处理 word、excel 表格、批量改文档、pdf 提取、pdf 合并拆分、格式转换、做简历、批量生成报告、发票/合同处理 等时触发。.
- Not for: requests outside discovered in 8eeth0ven/skillfit. Say so and suggest a better-suited skill.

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

### office-flow：办公与文档处理

**一句话定位**：文件级的批量操作找工具矩阵对号入座，先备份原件、批量先试 3 条、转换必抽查保真。

#### 必读短表

| 场景 | 动作 | 开哪节 |
|---|---|---|
| 要读/写/批量改 docx·xlsx·pptx | 查工具矩阵对号入座 | kb/office-automation.md §1 |
| Excel 公式读出来是空的/日期变数字 | dtype/公式值陷阱 | kb/office-automation.md §2 |
| PDF 提取文字/表格 | 先判文本层有无再选工具 | kb/pdf-and-career-docs.md §1 |
| PDF 合并/拆分/加水印/生成 | pypdf / reportlab 路线 | kb/pdf-and-career-docs.md §2 |
| 扫描件要文字 | OCR 路线与降级预期 | kb/pdf-and-career-docs.md §3 |
| A 格式转 B 格式 | 查无损/有损矩阵 | kb/office-automation.md §4 |
| 做简历 | 信息采集→一页化→量化改写→ATS 检查 | kb/pdf-and-career-docs.md §4 |

#### 执行纪律

1. **动格式先备份**：任何写操作前 `cp 原件 原件.bak`，批量跑完抽查无误再删 .bak
2. **批量先试 3 条**：全量前抽 3 个文件跑通完整链路（读→改→写→抽查），再放全量
3. **转换必抽查**：转换后随机抽 2-3 份对照原件（文本完整性/表格结构/图片），保真不达标换工具
4. **公式 vs 值分清**：openpyxl 读不到公式计算值是特性不是 bug（§2 有三路解法）
5. **敏感文档不外传**：合同/简历/发票不进任何在线转换服务，一律本地工具
6. **产物落盘结构固定**：输出目录 + 台账（处理了什么/成功几个/失败清单）

#### 产物约定

```
<任务目录>/
├── 原件/          # 输入（只读）
├── 输出/          # 处理结果
├── 失败清单.md    # 处理失败文件 + 原因（逐条追加）
└── 台账.md        # 时间/工具/条数/抽查结论
```

#### 目录

- kb/INDEX.md — 总索引
- kb/office-automation.md — 工具矩阵 / docx / xlsx / pptx / 转换矩阵
- kb/pdf-and-career-docs.md — PDF 分层处理 / 生成三路 / OCR / 简历与 ATS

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

Adapted from 8eeth0ven/skillfit, file handmade-skills/office-flow/SKILL.md, at commit cfa99770bbfa. Licence: MIT. Copyright SkillFit contributors. See LICENSE.txt or the repo's licenses/ folder.
