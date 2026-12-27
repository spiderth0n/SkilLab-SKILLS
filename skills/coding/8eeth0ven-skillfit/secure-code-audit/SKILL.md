---
name: secure-code-audit
description: 白盒源码安全审计：从入口到利用链到报告的全流程。多栈 sink 速查（Java/PHP/Python/Go/Node）、污点链追踪、鉴权矩阵、历史 CVE 模式匹配。当用户提到：代码审计、白盒审计、安全审计、审代码、审计这个项目、找漏洞（有源码）、漏洞挖掘（源码）、source/sink、污点分析、反序列化审计、SQL 注入审计 等时触发。. Use when the user needs a 白盒源码安全审计：从入口到利用链到报告的全流程。多栈 sink 速查（Java/PHP/Python/Go/Node）、污点链追踪、鉴权矩阵、历史 CVE 模式匹配。当用户提到：代码审计、白盒审计、安全审计、审代码、审计这个项目、找漏洞（有源码）、漏洞挖掘（源码）、source/sink、污点分析、反序列化审计、SQL 注入审计 等时触发。.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, 8eeth0ven-skillfit, 8eeth0ven-skillfit
  tier: coding
  category: 8eeth0ven-skillfit
  origin: imported
  source_url: https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/handmade-skills/secure-code-audit
  source_license: MIT
  source_author: SkillFit contributors
---

# Secure Code Audit

> Discovered in 8eeth0ven/skillfit skill, imported from [8eeth0ven/skillfit](https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/handmade-skills/secure-code-audit) (MIT, by SkillFit contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a 白盒源码安全审计：从入口到利用链到报告的全流程。多栈 sink 速查（Java/PHP/Python/Go/Node）、污点链追踪、鉴权矩阵、历史 CVE 模式匹配。当用户提到：代码审计、白盒审计、安全审计、审代码、审计这个项目、找漏洞（有源码）、漏洞挖掘（源码）、source/sink、污点分析、反序列化审计、SQL 注入审计 等时触发。.
- Not for: requests outside discovered in 8eeth0ven/skillfit. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### 白盒源码安全审计（secure-code-audit）

**一句话定位**：拿到源码 → 六步走完 → 输出可复现的漏洞报告；表格优先、按需开节、不空扫不误报。

#### 必读短表

| 场景 | 先做什么 | 开哪节 |
|---|---|---|
| 刚拿到代码库 | 定栈定框架定入口，§1 三分钟画地图 | kb/audit-workflow.md |
| Java / Spring 系 | 按 SQL/SpEL/反序列化/XXE 逐类过 sink | kb/sinks-java.md |
| PHP / Laravel / ThinkPHP / WP | 先查注入与反序列化 POP 链起点 | kb/sinks-php.md |
| Python / Django / Flask / FastAPI | SSTI 与 pickle/yaml 双重点 | kb/sinks-python.md |
| Go / Node.js | text/template 与原型污染双重点 | kb/sinks-go-node.md |
| 找到疑似 sink | 回溯污点源，确认可达性与过滤强度 | kb/audit-workflow.md §3 |
| 要出报告 | 两张表格式 + 分级口径 | kb/audit-workflow.md §5 |
| 只想先跑自动化 | 每张 sink 表末节有 semgrep/codeql 查询思路 | 对应速查表 §自动化辅助 |

#### 执行纪律

1. **先地图后深挖**：入口（路由/Controller/命令行）→ 中间件链 → 数据层，画完对象图再挑肥面
2. **污点链完整才算数**：source → 传播 → sink 三段都落在纸上，断链即标记"疑似"不进报告
3. **过滤要证伪不要默认**：每个过滤点先找黑名单缺口/编码差异/二次解码，证伪后才降级
4. **同对象先升链**：同一参数位置既有低危又有高危，只报高危链，低危作链上节点
5. **鉴权面优先于注入面**：越权是业务逻辑里的静默炸弹，sink 表之外的独立检查项
6. **不堆低危**：信息泄露类合并一条报，不刷条数
7. **授权边界**：只审用户拥有/授权的代码；依赖漏洞给 CVE 编号与修复版本即可

#### 产物约定

```
<任务目录>/
├── 对象图.md      # 入口-中间件-数据层 地图（§1 产物）
├── 漏洞清单.md    # 两张表：漏洞总表 + 复现明细表（§5 模板）
└── 线索.md        # 疑似断链/待深挖，逐条追加
```

#### 目录

- kb/INDEX.md — 总索引：每文件管什么、何时开
- kb/audit-workflow.md — 六步流程 + 污点链判定 + 报告两张表
- kb/sinks-java.md — Spring/Mybatis/Fastjson/Shiro 全家
- kb/sinks-php.md — 原生函数 + Laravel/ThinkPHP/WordPress
- kb/sinks-python.md — Django/Flask/FastAPI + pickle/yaml
- kb/sinks-go-node.md — gin/gorm + express/原型污染

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from 8eeth0ven/skillfit, file handmade-skills/secure-code-audit/SKILL.md, at commit cfa99770bbfa. Licence: MIT. Copyright SkillFit contributors. See LICENSE.txt or the repo's licenses/ folder.
