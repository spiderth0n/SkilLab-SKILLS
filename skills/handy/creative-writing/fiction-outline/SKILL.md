---
name: fiction-outline
description: 'Plans the outline of a book: outline form choices, chapter beats and the spine of the story. Use when the user is starting a new book, restructuring an existing one or asks for planning or outline work.'
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/Eicbro3ding/pi-write/tree/d39171d7987afb39a7733fb510372edcbbb7c37e/skills/outline
  source_license: MIT
  source_author: Eicbro3ding
---

# Fiction Outline

<!-- topic-tuning: output contract -->
**OUTPUT CONTRACT (follow exactly):** Start the reply with a line beginning `Summary:`. Then write the deliverable after a line beginning `Draft:`. Then write a line beginning `Assumptions:`. End the reply with a line `Next options:` followed by three numbered options. Never stop to ask a question: if a detail is missing, choose a sensible option and name it under Assumptions.
**OUTLINE LENGTH:** the Draft is the outline itself: exactly 8 numbered chapters, numbered 1. to 8., one line each, each line giving the chapter title and its key beat. Do not use code fences, markdown headings or placeholders like [protagonist]. After chapter 8, stop the outline and write the Assumptions line and the Next options. Never write a chapter 9 and never repeat a chapter.

Example Draft (outline for a book about a clockmaker whose clocks run backwards):
1. The Stopped Tower: the clockmaker notices the town clock running backwards.
2. A Lost Hour: a day disappears from everyone's memory except hers.
3. The Apprentice: a stranger offers to help and asks too many questions.
4. The Hidden Gear: she finds a gear engraved with her late father's mark.
5. Turning Back: she reverses one clock and meets her younger self.
6. The Price: each repair costs someone a memory.
7. The Choice: she must choose between the town's memories and her father's.
8. The Forward Hour: she lets the clocks run forward and keeps one memory.


> Storytelling and creative writing skill, imported from [Eicbro3ding/pi-write](https://github.com/Eicbro3ding/pi-write/tree/d39171d7987afb39a7733fb510372edcbbb7c37e/skills/outline) (MIT, by Eicbro3ding) and normalised for SkilLab.

## When to use

- Use when the user is starting a new book, restructuring the spine of an existing one or asks for planning or outline work.
- Not for: requests outside storytelling and creative writing. Say so and suggest a better-suited skill.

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

### Outline skill

Activates when the user wants to set up or rework the spine of a book.

#### When to use

- The user says: "outline", "plan this book", "structure", "I have an idea for a novel", "help me organize chapters".
- The book has no outline entry yet; the workspace needs seeding.
- The user is stuck mid-draft and wants to re-architect before more writing.

#### Steps

1. **Read what exists.** Use `world_find` to read the current outline entry (`type: "outline"`); glance at `draft/*.md` chapter titles with `ls`/`read`. Do not assume a blank slate. Note: `outline.md` and `.writer/*.md` are generated views of `world.json` — never write them directly, they get regenerated and your edits would be silently overwritten. The world book is only updated through the `world_update` tool.
2. **Ask two things at most, briefly:**
   - Form: novel / novella / linked-stories / serialized. Approximate target length.
   - Spine: 3-act, hero's journey, kishōtenketsu, sequence of episodes, or "I have no idea."
3. **Propose a chapter-level outline** as an `outline` entry via `world_update upsert_entry` (omit `id` and match the existing entry by `(type, title)` so it updates in place). Each chapter row has: index, working title, one-sentence promise, the turn it makes, and the open question it leaves. Keep it editable, not a manifesto.
4. **Offer the next step** — `~/.pi/writer` lets the user run `/new-chapter` to start chapter 1, or iterate the outline first.

#### Outline entry body format

```markdown
# <Book title>

Premise: one line.

## Chapters

### 1. <working title>
Promise: ...
Turn: ...
Cliff/open: ...

### 2. ...
```

#### 深度方法论（craft-outline 技能）

本技能只讲**怎么把大纲落进 `world.json`**；大纲与结构本身的技法在 `craft-outline` 技能里
（它的 `<location>` 见系统提示词的 `<available_skills>`，方法论文档在 `references/` 下）。
需要时 read **一份**，整份读，别 grep 摘读：

| 要做的事 | 读 |
|---|---|
| 搭大结构、选框架、等级循环与奖励节奏 | `the upstream file plot-frameworks.md` |
| 大纲阶段方法、五步创建法、节点设计、八节点结构 | `the upstream file outline-methods.md` |
| 主线矛盾、拉长剧情、设门槛、冲突设计 | `the upstream file outline-conflict.md` |
| 升级感、情绪节奏、高潮设计与逆推 | `the upstream file outline-rhythm.md` |
| 开篇（黄金一章、题材开头模板） | `the upstream file opening-design.md` |
| 选题与卖点是否立得住 | `the upstream file commercial-core-methods.md` |
| 结构层级、三幕五幕、因果链、换地图、多线写长 | `the upstream file outline-structure-theory.md` |
| 小纲四步法、高潮构建、卡文对策 | `the upstream file plot-core-methods.md` |
| 题材选型、核心梗与微创新 | `the upstream file long-genre-catalog.md`、`the upstream file long-genre-mechanics.md` |

当前用户请求、本书 `world.json` 里的写作约束、以及已有的大纲条目，**都优先于这些默认做法**。

#### Do not

- Do not write prose during outlining. Stay at beat level.
- Do not propose more than ~12 chapters for a first pass unless the user named a target length that warrants it.
- Do not invent character names; use placeholders (`[protagonist]`, `[mentor]`) until the user supplies them, then add them as `character` entries via `world_update upsert_entry`.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Draft: <the main deliverable, following the workflow above>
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

Adapted from Eicbro3ding/pi-write, file skills/outline/SKILL.md, at commit d39171d7987a. Licence: MIT. Copyright Eicbro3ding. See LICENSE.txt or the repo's licenses/ folder.
