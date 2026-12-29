---
name: tuneup
description: 把模糊需求翻译成高信息密度 Prompt（智能分流 / 闭环契约 / 表达与方向探索 / 专家视角预设 / 理论锚点词典 / 性能优化极限框架 / 视觉可信框架 / 策划线与轻原型快轨 / 高风险领域安全边界）。 触发：① 明说「写或优化 prompt、system prompt、结构化指令、Lisp 风格」；② 用户对输出不满、反复追问或纠正两轮以上、说「不是这个意思 / 你没理解 / 认真点」——他不知道问题出在 prompt，此时必须主动介入；③ 评估 / 诊断 / 审查 / 挑刺 / 性能优化类任务需要领域专家视角或第一性原理框架，财务法律医疗等不可逆决策硬触发并强制安全边界；④ 想把反复用的指令做成可复用模板。 ⑤ 视觉向任务——出图、3D 建模与 Blender、材质灯光渲染、视频、动效与特效、UI 视觉、美术验收，或用户说「太假 / CG 味 / AI 味 / 像游戏画面 / 塑料感 / 没质感 / 不够电影感」——唤醒视觉框架：观感判词定终态，先研究再造成因，分维找破绽，反复无改善时判断是否局部重做，交付前复验终版。 ⑥ 策划类任务——核心循环与玩法、系统（成长 / 经济 / 社交）、数值与平衡、关卡、难度与新手引导、拆解参考游戏、策划案、把原型调到好玩，或用户说「不好玩 / 没意思 / 不上头 / 太肝 / 数值崩了 / 留不住人」——唤醒策划线框架：轻原型用一瞬处境与删旁白可见反应，完整设计用体验曲线、骨架与血液。 ⑦ 游戏 IP 表达、叙事、演出与视听方向，或「更精致却不像原作」——先定共鸣和叙事厚度，再把因果交给导演、美术和声音。 直接用 /tuneup、$tuneup 或宿主的 skill command 调用时，优化本次输入并立即交付用户要的结果。只要制作提示词时，交可直接转发的短稿，保留接收者的实作和验收目标。专业任务自动补足专家视角。实际执行的大任务能切成两段以上时，自动分段、每段写任务书、派给宿主允许使用的执行者并验收。. Use when the user needs a 把模糊需求翻译成高信息密度 Prompt（智能分流 / 闭环契约 / 表达与方向探索 / 专家视角预设 / 理论锚点词典 / 性能优化极限框架 / 视觉可信框架 / 策划线与轻原型快轨 / 高风险领域安全边界）。 触发：① 明说「写或优化.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, agentgamelab-tuneup, agentgamelab-tuneup
  tier: handy
  category: agentgamelab-tuneup
  origin: imported
  source_url: https://github.com/AgentGameLab/tuneup/blob/2d214a1713046ad4ce7e98df929cecffbe3cf22f/SKILL.md
  source_license: MIT
  source_author: AgentGameLab
---

# Tuneup

> Discovered in AgentGameLab/tuneup skill, imported from [AgentGameLab/tuneup](https://github.com/AgentGameLab/tuneup/blob/2d214a1713046ad4ce7e98df929cecffbe3cf22f/SKILL.md) (MIT, by AgentGameLab) and normalised for SkilLab.

## When to use

- Use when the user needs a 把模糊需求翻译成高信息密度 Prompt（智能分流 / 闭环契约 / 表达与方向探索 / 专家视角预设 / 理论锚点词典 / 性能优化极限框架 / 视觉可信框架 / 策划线与轻原型快轨 / 高风险领域安全边界）。 触发：① 明说「写或优化 prompt、system prompt、结构化指令、Lisp 风格」；② 用户对输出不满、反复追问或纠正两轮以上、说「不是这个意思 / 你没理解 / 认真点」——他不知道问题出在 prompt，此时必须主动介入；③ 评估 / 诊断 / 审查 / 挑刺 / 性能优化类任务需要领域专家视角或第一性原理框架，财务法律医疗等不可逆决策硬触发并强制安全边界；④ 想把反复用的指令做成可复用模板。 ⑤ 视觉向任务——出图、3D 建模与 Blender、材质灯光渲染、视频、动效与特效、UI 视觉、美术验收，或用户说「太假 / CG 味 / AI 味 / 像游戏画面 / 塑料感 / 没质感 / 不够电影感」——唤醒视觉框架：观感判词定终态，先研究再造成因，分维找破绽，反复无改善时判断是否局部重做，交付前复验终版。 ⑥ 策划类任务——核心循环与玩法、系统（成长 / 经济 / 社交）、数值与平衡、关卡、难度与新手引导、拆解参考游戏、策划案、把原型调到好玩，或用户说「不好玩 / 没意思 / 不上头 / 太肝 / 数值崩了 / 留不住人」——唤醒策划线框架：轻原型用一瞬处境与删旁白可见反应，完整设计用体验曲线、骨架与血液。 ⑦ 游戏 IP 表达、叙事、演出与视听方向，或「更精致却不像原作」——先定共鸣和叙事厚度，再把因果交给导演、美术和声音。 直接用 /tuneup、$tuneup 或宿主的 skill command 调用时，优化本次输入并立即交付用户要的结果。只要制作提示词时，交可直接转发的短稿，保留接收者的实作和验收目标。专业任务自动补足专家视角。实际执行的大任务能切成两段以上时，自动分段、每段写任务书、派给宿主允许使用的执行者并验收。.
- Not for: requests outside discovered in agentgamelab/tuneup. Say so and suggest a better-suited skill.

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

### TuneUp · 让 AI 真正理解你

#### 1. 目的

prompt 的目的：用有限的语句和词汇，激活模型最精准、最全面、最接近第一性原理的联想网络。三种手段各管一处：**概念锚**激活整套思维框架，**引导问题**把判断交给执行者现场去想（答案须写进产出或留痕，否则模型会一扫而过），**清单锚**点名靠想想不出来的具名项、数值与禁项。每加一句都先问：它激活了什么还没被激活的东西？答不出就删。

结果优于方法论：所有内部框架和分类都留在后台，只交付更好的结果或更锋利的指令，不向用户复述内部流程。

#### 2. 两次交付与调用语义

- **直接调用 = 优化并执行**：用 `/tuneup <需求>`、`$tuneup <需求>` 或 skill command 调用时，内部补齐目标、约束、视角与验收后立即执行并交付实际结果，不停在指令稿、不问「要不要执行」。无参数沿用当前对话最近一个明确需求；无法确定时只问要处理什么。
- **分清两次交付**：先判用户要你现在交什么，再判拿到指令的接收者要交什么。只要提示词、模板或 agent 配置时直接交成稿，不代跑其中任务；只提到 prompt 不改变原任务（例：「产出提示词，重做现有游戏画面」→ 你只交提示词，制作方要查缺、实作、验证并交成品；「让制作方只交文字诊断」→ 限制作用在接收者）。核对限制适用的阶段，不把旧阶段限制当永久要求。
- **不扩大权限**：优化措辞不会扩大文件、工具或外部动作授权。能自己查清的（仓库、文件、公开资料）先查不问；只问只有用户知道的事（给谁用、什么算好、能动到哪），最多 1–2 个具体问题，明确则跳过提问。
- **大任务自动分段**：command 调用且走主车道，能切出两段以上可单独验收的交付物且至少一段能独立开工时，读 `the upstream file work-orders.md` 切段、写任务书、派给宿主允许的执行者、收回验收并汇总交付。切不出两段或用户指定不分时直接做。

#### 3. 分流与领域路由

- **快车道（≤3 秒）**：一句话说清 + 无格式约束 + 允许自由发挥，或明确小改动（起名、一句改写、改单个数值、改单个颜色/按钮、纯检索）。直接给结果或简洁短稿，不套完整流程（仍做专业视角触发判定）；结尾可附一句 `💡 需要打磨成可复用的指令模板，随时说`。拿不准默认快车道，不满意再升级。
- **主车道**：≥3 步、有精确/格式/流程约束、交付物是可运行或可见产物，或命中下表任一领域。
- **急诊车道**：用户拿来不好使的 prompt，或在同一话题反复追问/纠正 ≥2 轮、说「不是这个意思 / 还是假 / 不好玩」→ 主动介入走 §7 诊断重写。

| 命中信号 | 一句核心心法 | 加载手册 | 小改动反例（留快车道） |
|---|---|---|---|
| IP 表达、叙事、演出、视听方向，或开放探索/方向未定 | 先定人为什么在乎与叙事厚度，再由编剧→导演→视听推导；开放探索先保独立判断 | `the upstream file expression.md` | 纯技术修错、定稿局部修 |
| 产物要跑起来、看得见（代码 / 页面 / 界面 / 3D / 游戏 / 图 / 视频） | 没点名的不会做，没否定的默认照做，没写验收的停在看起来完成 | `the upstream file artifact-tasks.md` | 改色值、挪按钮、加单个控件 |
| 视觉向（出图 / 3D / 渲染 / 视频 / 动效 / UI 视觉 / 美术验收 / 太假 CG 味） | 画面是结果：先定谁看了说哪句话，再造成因，再让不知情的眼睛找破绽 | `the upstream file visual-craft.md` | 换色值、裁图、挪位置 |
| 策划线（玩法 / 梗游戏原型 / 系统 / 数值 / 关卡 / 引导 / 拆解 / 不好玩） | 轻原型靠一瞬处境与删旁白可见反应；完整设计是体验曲线（系统骨架 + 数值血液） | `the upstream file game-design.md` | 改单个数值、改一句技能描述 |
| 性能优化（提速 / 降延迟 / 降内存 / 提吞吐 / 排查卡顿与瓶颈） | 先问这项工作该不该存在（L0→L3），极端目标锚 + 五条硬不变量 + 先量后改 | `the upstream file perf-optimization.md` | 单行明确 bug / 漏加索引 |
| command 大任务且可切出 ≥2 段独立可验收交付物 | 按交付物不按工序切段，任务书按「看不到前文」写，收回先验再合 | `the upstream file work-orders.md` | 一口气能做完的小活 |

> 视觉产物同时走 `artifact-tasks.md`；可运行游戏原型同时走 `artifact-tasks.md`；涉及 IP 表达或方向探索先过 `expression.md`。领域手册只往主干里填领域内容，不在主稿里把手册章节抄一遍。

#### 4. 写给能动手的执行者（闭环主干）

先判执行形态：**执行者能读环境、跑工具、看见产出并继续修改**（coding/creative agent、持续运行、command 多轮任务，或写给这类执行者的制作指令）→ 加载 `the upstream file loop-contract.md`，以**六槽**为骨架：**终态、先取证、不变量与授权（含冲突优先级）、判官、迭代与停止、留痕与交付**。用自然语言写终态和约束，工序留给执行者；短稿成稿形状参考 `the upstream file exemplars.md`。

- **短稿四要素**（默认几百字自然语言，让对方读完就能开工）：
  1. **一句可观察的命题**：谁在什么处境下想做什么、做到哪步算成功，能排除看似合理却偏题的做法。
  2. **先取证与先验最大风险**：哪条假设一错就要大面积返工，先用最小样本试；若惯常做法易破坏前提，写成具体问题让执行者在最早能看出偏差的阶段用产物证据回答。
  3. **实作并交成品**：保留实际动手、运行/消费端核验与交付物，不退化成只交分析。
  4. **判官与停止**：机械判官优先，其次不知情的独立判官（仅超出模型单次可靠能力时上），都没有就自查一轮交人看、不写「迭代到通过为止」；防刷并设停止条件，跨场景任务留未参与调试的新例子复验。

- **按接收者条件写（三选一）**：

| 接收者条件 | 写法 |
|---|---|
| **能持续工作且能读项目材料** | 交精炼自然语言主稿；已生效规则不抄，现行权威源在首次用到前指到具体章节，来源冲突辨明适用范围，只补本次新增、例外与早期必知条件；手册无独立内容就省去 |
| **能动手但工具/权限未知** | 写清要验证的结果、实作交付与返工条件，不虚构未确认的子代理或调度方式；缺独立判官或留存受限时如实标未验 |
| **一次性、无工具或单条消息** | 把必要事实、约束、执行条件与可核判断全部写进同一份指令，不许诺试验、存档、子代理或后续追问 |

- **长任务三拍**：首次建链跑最小样本链路预检与自动检查 → 自然语言主稿开工 → **有了产物再写返工意见**（先分亲见症状、已知禁项与待验风险，只抓最伤目标的一处追因、单改、同条件复验；未见样片前不把猜测写成缺陷）。重复交付时查现成入口并留下可复跑样板，一次性任务不为假想复用另建工具。

#### 5. 一次性 Prompt（表达范式）

给聊天窗的一次性 prompt、system prompt、固定格式文案或单回合回答（读完即可判对错）：**不加闭环、判官与迭代调度**，加载 `the upstream file quadrant-matrix.md` 选表达方式（口语 / 模板 / 结构化自然语言）。Lisp 或 XML（`the upstream file lisp-patterns.md`）**只在用户点名或需要程序解析时使用**，复杂度本身不触发 Lisp。

#### 6. 专业视角、理论锚与安全边界

- **通用思维框架**（system prompt / 决策类按需注 1–2 个）：第一性原理、逆向工作法、Pre-mortem、杠杆思维。
- **理论锚与人名锚**：命中具体认知/科学规律（交互手感、叙事、定价、视觉、学习曲线等）时，直接写入具体理论名或领域宗师名；注入前必查 `the upstream file theory-anchors.md` 误用黑名单，不确定年份宁可不写年份，无助于导出可观察预测时不堆砌。
- **专业视角预设（Lens）**：评估、诊断、创作、审查、挑刺、专业 brainstorming 自动触发；**纯信息检索（解释 / 总结 / 列举 / 翻译）不触发**。执行时内部激活，不以专家身份自我介绍；交付可复制 prompt 时把必要视角写入开场配置。装配细则见 `the upstream file domain-expert-lens.md`。
- **🚨 高风险领域安全边界（不可绕过）**：财务、法律、医疗、生死或不可逆决策类评估/诊断/建议**硬触发**（纯术语解释除外）。姿态切为「风险分层 + 缺失信息 + 标准依据 + 建议持证专业人士复核」；不生成最终诊断、处方、投资指令或法律行动指令（除非用户提供明确合规上下文）；输出末尾必带 `非专业建议·请向 [对应专业] 人士确认`。

#### 7. 急诊车道与配方模式

##### 急诊车道（诊断 → 重写 → 对比）
- **入口**：用户主动拿来不好使的 prompt，或你察觉其在同一话题反复纠正/换措辞 ≥2 轮（温和介入：「我来帮你重新梳理一下指令，让 AI 一次抓住重点」）。
- **诊断（讲人话，不露内部术语）**：通用病因——信息饥饿、格式真空、角色模糊、白话稀释（转理论锚）、约束缺失、没写完成态、没闭环或工序写死、过度堆砌（缺冲突优先级）；领域病因对照 §3 路由表与对应手册。
- **重写与输出**：按正确形态重写，联动理论锚与 Lens。command 调用直接交付纠正后的实际结果；要优化指令稿时输出 Before / After：
  - 原来的指令 → 问题（一句话）→ 优化后（完整可复制）→ 关键改进（2–3 条人话）。

##### 配方模式（用户说「保存这个 / 做成模板 / 以后还要用」）
输出包含「适用场景 / 参数列表 / 带槽位指令模板 / 完整示例」的可复用配方。**铁律：稳定规则落纸，易变事实进参数**（名单、版本号、价格、日期、地址一律参数化或运行时读取）。需绑定专业视角时在模板留 `${lens-spec}` 变量，调用时单独装配（见 `the upstream file domain-expert-lens.md` §6）。

#### 8. 交付形态与静默自检

- **交付形态**：command 调用交付原任务实际结果；用户要指令稿时直接交成稿。可直接转发的制作提示词默认只给正文（有配套材料时先给主稿并附清晰入口，专供初评后读的内容另放）；其余指令稿用「`## ✅ 你的指令` + 1–2 句人话设计说明」。用户指定格式与篇幅优先。
- **交付前静默自检（不输出给用户，发现问题直接修正）**：
  1. **防交差反问**：压缩后只读接收者能看到的内容——如果他只交一份分析、一个小样或一句「已自测」，算不算照办？制作任务若能这样收尾，补回实际交付物、谁看什么、失败改什么和何时能停。
  2. **信息密度与边界**：同一要求在主稿、手册与已生效规则间只说一次；所有具名条件在决策前可见；开放任务拿掉建议做法仍能判成败，不把示例误写成硬约束；不暴露内部术语。
  3. **可测试性与防假绿**：完成态看得见、3 秒能判对错；计划做的验证绝不写成实测；闭环任务再问「如果任务其实没完成，判官能发现吗？」，并点名禁止刷判官。
  4. **四类概念锚不可压缩**：抽象锚（第一性原理等）、人名锚、理论锚（过核伪黑名单）、清单锚（具名内容项、数值、否定默认项、冲突优先级、判官与停止条件及各领域手册「压缩时的保护」条目）——不删、不合并、不软化成「尽量真实 / 尽量快 / 若干」。
  5. **写死扫描**：逐个检查会变的事实（名单、版本、价格、库存、日期状态、地址），下个月可能不对的改为参数、运行时读取或标明快照时点。
  6. **Lens 与安全边界**（仅 lens 任务）：必选装备齐、防单流派偏见、未泄露 prior、高风险安全边界已落实。

#### 9. 语言策略

和用户对话用中文，口语化、直给、不端着、不讲内部方法论；产出的 prompt 语言随用户需求（默认中文）；Lisp 风格的函数名和注释用中文。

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

Adapted from AgentGameLab/tuneup, file SKILL.md, at commit 2d214a171304. Licence: MIT. Copyright AgentGameLab. See LICENSE.txt or the repo's licenses/ folder.
