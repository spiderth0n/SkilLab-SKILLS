---
name: storytelling
description: Create catchy explanatory stories for posts, Slidev videos or both. Handles /story prompts, with Mermaid programming flows and relevant visual assets. Uses Paul Smith's Sell with a Story method. Use when the user needs a create catchy explanatory stories for posts, Slidev videos or both.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, creative-writing, creative-writing
  tier: handy
  category: creative-writing
  origin: imported
  source_url: https://github.com/oyenet1/skill-bank/tree/55b4b79dac75d744fef51673092458360ff2db11/storytelling
  source_license: MIT
  source_author: Bowofade Oyerinde / Bonifade Technologies
---

# Storytelling

> Storytelling and creative writing skill, imported from [oyenet1/skill-bank](https://github.com/oyenet1/skill-bank/tree/55b4b79dac75d744fef51673092458360ff2db11/storytelling) (MIT, by Bowofade Oyerinde / Bonifade Technologies) and normalised for SkilLab.

## When to use

- Use when the user needs a create catchy explanatory stories for posts, Slidev videos or both.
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

### Storytelling

#### Automatic first-use setup

For video or deck output only, after clarification, run the bundled launcher with `--yes`; it detects the host, prepares private runtimes, and installs the declared sibling dependency graph. Do not ask the requester to install packages manually.

- Linux/macOS: `sh tools/setup.sh --yes`
- Windows: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/setup.ps1 --yes`

Use `--check` for a read-only readiness check. If prerequisites are missing, rerun setup. Follow the returned `pythonExecutable` and runtime paths for later commands. Model-license acceptance, image rights and account credentials remain explicit inputs.

Turn a topic, supplied account or source material into a catchy story that
explains clearly and pays off its opening hook. Deliver post text, an editable
Slidev video project, or both, according to the request. A post does not require
video production.

#### Social media output

Read social-media before producing audience-facing text or video.
Resolve the publishing platform and audience, keep the hook and payoff clear,
and verify mobile readability, captions and the chosen channel's format.
Ask for missing material choices at intake. Aim for shareability without
claiming guaranteed viral performance; preserve the requested teaching depth.

#### Clarification breakpoint

Read intake. When the format is unclear, ask **post / video / both**,
then batch any missing topic, audience, purpose and delivery choices. Wait for
answers before writing or producing dependent artifacts. Treat the text after
`/story` as the brief. Do not re-ask supplied details; explicit "choose for me"
delegates creative choices.

#### Build the story

Read sell-with-story first. Use its story-selection method and seven-part
narrative structure for posts and Slidev videos; keep original events, imagery
and explanations grounded in the supplied material.

Follow storytelling for the hook, relatable situation, cause and effect,
payoff, asset plan, Mermaid programming diagrams and smooth entrances/exits.
Preserve verified facts, keep analogies understandable and label invented
scenarios as illustrative. Use code for runnable technical examples.

For post-only work, deliver platform-appropriate text ready to copy, with a
complete explanation and payoff. Do not prepare video dependencies.

For video or deck work, use **Slidev**, slidev and
`slide-decks`. Resolve needed assets through objects,
generated-assets and `visual-assets`. Write `story.md`, `script.md`,
`storyboard.md`, `style.md` and the asset manifest. Record each beat's narration,
on-screen objects, flow, Mermaid diagram when needed, entrance, hold/action, exit
and transition. Use voice and `voice-narration` when speech is
requested, preserving supplied audio.

After intake, read preflight and prepare only the selected video needs.
Use verified runtime paths. Render through live Slidev playback capture to
preserve animation; static frame exports alone do not meet the motion contract.
Reuse `explainer-video` for narration/caption timing, assembly and
delivery checks while retaining Slidev as the visual authoring framework.

#### Deliver and verify

Check the hook's promise, causal explanation, factual grounding, labels and
payoff. Review the exported video for actual smooth entrances/exits, readable
holds and synced flows. Deliver requested post text, narration, portable assets,
editable `slides.md` and the MP4 when rendering succeeds. Report a blocked render
explicitly and retain sources. When both post and video are requested, deliver
both adaptations of the same story.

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

Adapted from oyenet1/skill-bank, file storytelling/SKILL.md, at commit 55b4b79dac75. Licence: MIT. Copyright Bowofade Oyerinde / Bonifade Technologies. See LICENSE.txt or the repo's licenses/ folder.
