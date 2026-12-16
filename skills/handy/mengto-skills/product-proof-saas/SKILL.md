---
name: product-proof-saas
description: Create or redesign SaaS and AI product landing pages where a real workflow, interface, or deterministic demo is the central proof. Use for pale atmospheric shells, product UI in the hero, prompt-to-output stories, audience tabs, compact feature modules, honest pricing comparisons, and FAQ handoffs.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/product-proof-saas
  source_license: MIT
  source_author: 2026 Meng To
---

# Product Proof SAAS

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/product-proof-saas) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for pale atmospheric shells, product UI in the hero, prompt-to-output stories, audience tabs, compact feature modules, honest pricing comparisons, and FAQ handoffs.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Product Proof SaaS

Show the product mechanism before making broad claims. Make the interface the evidence, not decoration.

#### Establish the Story

1. Name the user friction in one sentence.
2. Put a real, deterministic, or clearly labeled sample workflow in the hero.
3. Explain the mechanism as input, processing, draft, edit, approval, and publish states.
4. Organize features around user outcomes and audiences.
5. Keep pricing limits and objections in one continuous decision path.

Replace source brands, outputs, customers, metrics, prices, screenshots, and claims. Never fake generation speed or output quality.

#### Build the Visual System

- Use white-to-pale-blue surfaces, near-black text, soft gray grid lines, and one cool signal color.
- Pair a high-x-height grotesk with compact mono labels.
- Use 12-column product grids, 12–16px radii, thin borders, and honest UI screenshots.
- Keep product panels denser than the marketing copy around them.
- Use black primary actions and reserve the signal color for active state, progress, selection, and focus.
- Avoid decorative AI particles, constant floating, and vague glowing orbs.

#### Compose the Page

- Header: keep product routes compact and the primary trial or demo action obvious.
- Hero: pair the value proposition with a product stage that demonstrates one complete outcome.
- Friction proof: show a before/after, time breakdown, or concrete workflow constraint.
- Feature modules: use small icons and focused copy around real capabilities.
- Workflow: explain state changes and human control, not a magical one-click promise.
- Audience tabs: preserve content in the DOM and deep-link when useful.
- Proof: use verified examples, customer evidence, or clearly labeled samples.
- Pricing: align comparable limits, usage units, and footnotes.
- FAQ: deep-link ambiguous plan terms from the comparison table.
- Footer: resolve trust, documentation, and legal routes against a pale-blue fade.

#### Implement the Prompt-to-Output Story

- Model input, processing, draft, edit, approval, and publish as explicit states.
- Use real application state when available; otherwise label the path `Sample workflow`.
- Support edit, submit, cancel, retry, copy, version history, loading, quota, moderation, network, and error states.
- Provide a deterministic replay and a text transcript.
- Disable autoplay typing and large state motion for reduced motion.
- Keep the workflow understandable when JavaScript or animation is unavailable.

#### Implement Pricing and FAQ

- Use semantic comparison tables or lists with aligned shared features.
- Explain usage units, limits, overages, and billing cadence in plain language.
- Keep cadence, plan selection, CTA loading, disabled, error, and recovery states in place.
- Connect ambiguous terms to deep-linked FAQ answers.
- Restore the prior comparison view with browser Back.

#### Motion Defaults

- Use 160–220ms for control feedback and 420–700ms for interface state changes.
- Stagger cards by 45–70ms and animate one handoff at a time.
- Keep cloud or background drift slow, optional, and offscreen-paused.
- Avoid fake typing speed, perpetual floating cards, and decorative generation loops.
- Render settled UI states immediately under reduced motion.

#### Validate

- Test keyboard editing, submit, cancel, retry, copy, and comparison controls.
- Exercise quota, moderation, network, empty, loading, and error states.
- Confirm all outputs are real, deterministic samples, or clearly labeled demos.
- Verify focus, contrast, 200% zoom, mobile wrapping, history, and reduced motion.
- Remove invented customers, outcomes, security claims, availability, or performance metrics.

#### Avoid

- A marketing mockup that cannot explain its own state changes.
- Fake dashboards, fake typing, or unlabeled sample output.
- Feature grids with no relation to the central workflow.
- Hidden pricing limits or disconnected FAQ answers.
- Generic AI particles, floating glass cards, and continuous motion.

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

Adapted from MengTo/Skills, file agent-skills/web-design/product-proof-saas/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
