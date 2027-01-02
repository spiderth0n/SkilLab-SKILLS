---
name: abc-xyz-segmentation
description: Segment a SKU portfolio on value (ABC) and demand variability (XYZ), produce the 9-box with a planning policy per cell, and reallocate planner attention accordingly. Use when the user mentions ABC analysis, inventory segmentation, SKU rationalization, stok segmentasyonu, envanter sınıflandırma, or asks which items deserve forecasting effort. Differentiator - ABC alone is treated as half an answer; policy lives in the value x variability combination.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, huytran1120-vie-agentic-skills, huytran1120-vie-agentic-skills
  tier: handy
  category: huytran1120-vie-agentic-skills
  origin: imported
  source_url: https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/abc-xyz-segmentation
  source_license: MIT
  source_author: Huy Tran (https://github.com/huytran1120)
---

# Abc Xyz Segmentation

> Discovered in huytran1120/vie-agentic-skills skill, imported from [huytran1120/vie-agentic-skills](https://github.com/huytran1120/vie-agentic-skills/tree/51a20b930e2aab6924310d5bd9ca3109fc02c680/skills/abc-xyz-segmentation) (MIT, by Huy Tran (https://github.com/huytran1120)) and normalised for SkilLab.

## When to use

- Use when the user mentions ABC analysis, inventory segmentation, SKU rationalization, stok segmentasyonu, envanter sınıflandırma, or asks which items deserve forecasting effort.
- Not for: requests outside discovered in huytran1120/vie-agentic-skills. Say so and suggest a better-suited skill.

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

### ABC-XYZ Segmentation

Value tells you where the money is. Variability tells you whether forecasting, buffering or restructuring can work. Never output a classification without the policy consequences.

#### Required data

Per-SKU demand history (`sku`, `period`, `qty`) covering 12+ periods, plus unit value (`unit_price` or cost). Without unit value, ABC degrades to a volume ranking - say so and ask for prices before presenting conclusions about money.

#### Workflow

1. **ABC on annual value.** Rank by annual consumption value; cumulative 80% = A, next 15% = B, rest = C. Report the actual concentration found (e.g. "15 SKUs = 80%"), not the folklore 20/80.
2. **XYZ on variability.** CV = std/mean of period demand per SKU. Defaults: X < 0.5, Y 0.5-1.0, Z >= 1.0. These are conventions - check the CV histogram for natural breaks and state the thresholds used. SKUs with structural zero periods (intermittent) belong in Z regardless of CV arithmetic; mean-based CV understates their risk.
3. **Build the 9-box** with SKU counts AND value share per cell. Value share is what makes managers act.
4. **Attach the policy per cell** (adapt wording to context):
   - A-X: tight forecasting pays; low buffer, frequent review, automate replenishment
   - A-Y: forecast + healthy buffer; investigate variability drivers
   - A-Z: do not chase forecasts - strategic buffer, lead-time negotiation, or make-to-order
   - B-X / C-X: min-max autopilot; withdraw planner attention
   - B-Z: buffer or longer promise dates; check if variability is self-inflicted (promotions, batching)
   - C-Z: rationalization shortlist - kill, consolidate, or on-demand sourcing
5. **Name the reallocation.** The deliverable is planner-hours and buffer money moving between cells - state explicitly which cells gain and lose attention.
6. **Validate.** Sum of cell value shares must equal 100%; spot-check two SKUs' classifications against their raw series before presenting.

#### Pitfalls to check explicitly

- ABC computed on quantity while unit values vary 10x+ ranks the wrong items.
- Self-inflicted variability (order batching, month-end pushes, promotions) shows up as Z; flag it as a process fix, not a demand fact.
- Classifications rot - recommend re-running quarterly and tracking cell migrations.
- A dominant "C-Z is 60% of SKUs" finding usually signals assortment bloat, not a planning problem.

#### Output format

1. The 9-box (counts + value share per cell)
2. Policy table per occupied cell
3. Attention-reallocation paragraph (from where, to where)
4. Rationalization shortlist (top C-Z items by holding cost or shelf age, if data allows)

Worked example including a safety-stock stress test: https://github.com/gulmezeren2-byte/abc-xyz-inventory

---

Source: [industrial-engineering-ai-skills](https://github.com/gulmezeren2-byte/industrial-engineering-ai-skills) by Eren Gulmez (MIT). The full method pack - entry skill, role agents, data-hygiene rules and artifact templates - lives there.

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

Adapted from huytran1120/vie-agentic-skills, file skills/abc-xyz-segmentation/SKILL.md, at commit 51a20b930e2a. Licence: MIT. Copyright Huy Tran (https://github.com/huytran1120). See LICENSE.txt or the repo's licenses/ folder.
