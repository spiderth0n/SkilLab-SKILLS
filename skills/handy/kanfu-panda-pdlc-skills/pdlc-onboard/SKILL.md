---
name: pdlc-onboard
description: 为新加入的开发者生成项目上手文档（docs/03_development/onboard-guide.md）；老项目首次接入 PDLC 用 /pdlc-adopt. Use when the user needs a 为新加入的开发者生成项目上手文档（docs/03_development/onboard-guide.md）；老项目首次接入 PDLC 用 /pdlc-adopt.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kanfu-panda-pdlc-skills, kanfu-panda-pdlc-skills
  tier: handy
  category: kanfu-panda-pdlc-skills
  origin: imported
  source_url: https://github.com/kanfu-panda/pdlc-skills/tree/b2f0e718ae7b2d9a03e55e6b1e7ec23fa9107153/skills/pdlc-onboard
  source_license: MIT
  source_author: LEO
---

# Pdlc Onboard

> Discovered in kanfu-panda/pdlc-skills skill, imported from [kanfu-panda/pdlc-skills](https://github.com/kanfu-panda/pdlc-skills/tree/b2f0e718ae7b2d9a03e55e6b1e7ec23fa9107153/skills/pdlc-onboard) (MIT, by LEO) and normalised for SkilLab.

## When to use

- Use when the user needs a 为新加入的开发者生成项目上手文档（docs/03_development/onboard-guide.md）；老项目首次接入 PDLC 用 /pdlc-adopt.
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

### 新人引导

<!-- @include the upstream file iron-law-tool.md（已内联于下方，无需另读） -->
⛔ **IRON LAW · 不可违反的硬门禁（工具型命令）**

本命令不是主链路上的阶段：**不追加 `history`，不改 `current_stage` / `next_step` / `last_phase_result`**，也不为此分配功能ID。以下规则不可协商：

1. **文件必须落盘**：正文要求创建的文件必须作为实际文件写入磁盘，不可仅在对话中输出（只要求在对话里输出的，照正文办）。
2. **自检必须执行**：产出后按本命令的自检项逐项核对，不得以"已经很好了"为由跳过。
3. **防循环**：修复只做一次，不递归。修不了的问题记进报告，继续往下走。

**违反任一条 = 立即中止当前命令，输出违规详情，等待人工介入。**
<!-- @include-end the upstream file iron-law-tool.md -->

为新加入项目的开发者生成引导文档，帮助快速上手。

#### 工作流程
1. 扫描整个项目结构，了解当前状态
2. 扫描项目目录，列出服务和应用（项目自带 `Makefile` / 脚本能列出时可直接用）
3. 阅读 `CLAUDE.md`、`README.md` 获取项目概述
4. 汇总输出新人引导信息

#### 输出内容

##### 1. 项目总览
- 项目名称和用途
- 技术栈概述
- 微服务列表及各自职责
- 前端应用列表及各自职责

##### 2. 环境搭建
- 必要的开发工具和版本要求
- 本地开发环境搭建步骤
- 配置文件说明

##### 3. 开发规范
- 引用 `the upstream file coding` 下的规范（未命中 → 提示 `consider /pdlc-standard add coding/<topic>`）
- Git 分支策略和提交规范
- PDLC 工作流说明

##### 4. 快速上手
- 如何运行项目
- 如何运行测试
- 如何创建新功能（指向 `/pdlc-feature` 命令）
- 常用 Make 命令一览

##### 5. 关键文档索引
- 列出 `docs/` 下所有重要文档的路径和摘要

##### 6. 常见问题
- 构建失败怎么办
- 测试报错怎么排查
- 如何联调

#### 要求
<!-- @include the upstream file output-language.md（已内联于下方，无需另读） -->
🌐 **Output language for generated artifacts**

All generated artifacts (PRDs, design docs, code comments, review reports,
test plans, deployment manuals, changelog entries, etc.) follow this policy:

1. **Default — match the conversation language exactly**:
   - 用户用中文与 Claude 对话 → 产中文文档、中文代码注释、中文报告
   - User talks to Claude in English → produce English artifacts
   - User talks in another language → produce artifacts in that language
   - **Never silently default to a fixed language regardless of the user's input.**

2. **Explicit override always wins**: when the user specifies a language for
   an artifact (e.g. "write the PRD in English", "用英文写 API 设计文档",
   "output the deploy doc in Japanese"), use that language for that artifact,
   regardless of conversation language.

3. **Mixed-language requirements**: if the user wants some artifacts in one
   language and others in a different language (common: Chinese PRD + English
   API docs for partners), honour each per-artifact instruction.

4. **Uncertain**: if you cannot reliably detect the conversation language,
   ask once before producing the first artifact.

This policy applies to **content** (prose, comments, headings). It does
**not** override technical conventions like English variable names, English
git commit subjects, or English error codes when the project's conventions
require them.
<!-- @include-end the upstream file output-language.md -->
- 输出到 `the upstream file onboard-guide.md`
- 步骤具体可操作
- 标注哪些步骤可以跳过（视角色而定）

$ARGUMENTS

<!-- @include the upstream file handoff.md（已内联于下方，无需另读） -->
#### 段四：交接（Handoff）

命令完成后必须输出以下格式的最终消息：

```
✅ <阶段名> 完成：<主要产出物路径>
📊 自检：<通过数>/<总数> 通过（若有未通过，附要点）
📦 状态快照：the upstream file .pdlc-state<feature-id>.json
👉 下一步：/pdlc-<next_step>
   （如果有分叉）或 /pdlc-<alt>（条件：<选择依据>）
```

**规则：**
- 主流程命令（写状态机的命令；下一跳见正文里「本命令的状态机取值」）必须显式输出"下一步"，不可省略
- 工具型命令（Layer 3）可以没有 `next_step`，此时输出 `👉 下一步：（本次流程结束，无后续）`
- 分叉场景必须说明**选择条件**，例如"若需补充测试用例 → `/pdlc-tdd`；若测试已齐 → `/pdlc-review`"
<!-- @include-end the upstream file handoff.md -->

**本命令的 handoff 输出：**

```
✅ 新人引导文档 完成
📦 产出：the upstream file onboard-guide.md
👉 下一步：（本次流程结束，无后续）
```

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

Adapted from kanfu-panda/pdlc-skills, file skills/pdlc-onboard/SKILL.md, at commit b2f0e718ae7b. Licence: MIT. Copyright LEO. See LICENSE.txt or the repo's licenses/ folder.
