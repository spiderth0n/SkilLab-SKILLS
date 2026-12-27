---
name: ags-3d-asset-factory
description: A pipeline for generating 3D assets from text descriptions using AI image generation and Trellis 3D reconstruction, with cloud inference support (Modal/Replicate/RunPod) and export to GLB/USDZ/STL for. Use when the user needs a a pipeline for generating 3D assets from text descriptions using AI image generation and Trellis 3D reconstruction, with cloud inference support (Modal/Replicate/RunPod) and export to GLB/USDZ/STL for.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, 8eeth0ven-skillfit, 8eeth0ven-skillfit
  tier: architecture
  category: 8eeth0ven-skillfit
  origin: imported
  source_url: https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/1llu50ry__mcp-gamehacking/ags-3d-asset-factory
  source_license: MIT
  source_author: SkillFit contributors
---

# Ags 3d Asset Factory

> Discovered in 8eeth0ven/skillfit skill, imported from [8eeth0ven/skillfit](https://github.com/8eeth0ven/skillfit/tree/cfa99770bbfac860ec7f825b5eaa69dfa4e72b0a/library/1llu50ry__mcp-gamehacking/ags-3d-asset-factory) (MIT, by SkillFit contributors) and normalised for SkilLab.

## When to use

- Use when the user needs a a pipeline for generating 3D assets from text descriptions using AI image generation and Trellis 3D reconstruction, with cloud inference support (Modal/Replicate/RunPod) and export to GLB/USDZ/STL for.
- Not for: requests outside discovered in 8eeth0ven/skillfit. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### 3d asset factory

**Author:** PSkinnerTech
**Source:** mcp-gamehacking/the upstream file ags-3d-asset-factory

#### Description

A pipeline for generating 3D assets from text descriptions using AI image generation and Trellis 3D reconstruction, with cloud inference support (Modal/Replicate/RunPod) and export to GLB/USDZ/STL formats.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from 8eeth0ven/skillfit, file library/1llu50ry__mcp-gamehacking/ags-3d-asset-factory/SKILL.md, at commit cfa99770bbfa. Licence: MIT. Copyright SkillFit contributors. See LICENSE.txt or the repo's licenses/ folder.
