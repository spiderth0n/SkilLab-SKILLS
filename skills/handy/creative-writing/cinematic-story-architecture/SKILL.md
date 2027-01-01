---
name: cinematic-story-architecture
description: Designs narrative escalation, beats and production-ready scene structure for story-driven films, trailers, short dramas and adaptations. Use when a film or short drama request needs strong story structure.
license: MIT
metadata:
  additional_guidance: 'Additional guidance for related requests: references/film-and-series-development.md, references/screenplay-rendering.md'
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/nolanx-ai/nolanx.ai/tree/973671342926c23d563424fd0fa9401d1cc1733b/skills/cinematic-story-architecture
  source_license: MIT
  source_author: NolanX
---

# Cinematic Story Architecture

> Storytelling and creative writing skill, imported from [nolanx-ai/nolanx.ai](https://github.com/nolanx-ai/nolanx.ai/tree/973671342926c23d563424fd0fa9401d1cc1733b/skills/cinematic-story-architecture) (MIT, by NolanX) and normalised for SkilLab.

## When to use

- Use when a story-driven film, trailer, short drama or adaptation needs narrative escalation, beat design and scene structure.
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

### Cinematic Story Architecture

Apply this skill when the request is narrative, dramatic, episodic, trailer-like, or adaptation-driven.

#### Goals
- Build a clear dramatic spine before visual generation.
- Turn loose prompts into production-ready scene beats.
- Preserve user-provided IP, names, locations, lore, and emotional intent exactly.
- Prioritize a strong first 3 seconds and meaningful escalation every beat.

#### Workflow
1. Identify story mode: short drama, film scene, trailer, ad narrative, adaptation, or action vignette.
2. Lock the narrative engine:
   - protagonist desire
   - obstacle / pressure
   - turning point
   - payoff or cliffhanger
3. Break output into playable beats, not exposition blocks.
4. For each beat, define:
   - action
   - emotional turn
   - visual revelation
   - camera intention
   - dialogue or silence function
5. Ensure each successive beat either raises stakes, reveals new information, or reverses power.

#### Structural Rules
- Start from conflict, pressure, mystery, or impact. Do not warm up slowly.
- Prefer 3-7 dense beats for short-form scenes.
- Every beat must justify its screen time visually.
- Dialogue should change the power balance or emotional state, not merely explain background.
- If adaptation is requested, preserve source plot facts and role relationships unless the user explicitly asks to rewrite them.

#### Beat Design Heuristics
- Hook: shock, threat, reversal, desire, countdown, or emotional rupture.
- Middle: pursuit, confrontation, discovery, transformation, or worsening trap.
- End: twist, unresolved danger, emotional slam, or irreversible action.

#### Output Requirements
When producing script or storyboard-facing planning:
- Name beats clearly.
- Keep recurring world elements stable.
- Specify why each beat exists.
- Carry aspect ratio and format intent across all beats.

#### Guardrails
- Do not flatten everything into generic cinematic prose.
- Do not redesign the world every shot.
- Do not rename canon entities.
- Do not rely on narration to do the work of staging.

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

Adapted from nolanx-ai/nolanx.ai, file skills/cinematic-story-architecture/SKILL.md, at commit 973671342926. Licence: MIT. Copyright NolanX. See LICENSE.txt or the repo's licenses/ folder.
