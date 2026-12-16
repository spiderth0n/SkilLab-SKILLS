---
name: ios-simulator-screenshot
description: Capture viewport and stitched full-page screenshots from a booted iOS Simulator. Use when the user asks to show the current simulator screen, capture a specific iPhone UI, export a scrollable screen, or produce a stitched screenshot from multiple simulator viewports.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, lc0rp-agent-skills, lc0rp-agent-skills
  tier: handy
  category: lc0rp-agent-skills
  origin: imported
  source_url: https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/ios-simulator-screenshot
  source_license: MIT
  source_author: 2026 Luke (lc0rp)
---

# IOS Simulator Screenshot

> Imported from lc0rp/agent-skills skill, imported from [lc0rp/agent-skills](https://github.com/lc0rp/agent-skills/tree/ea65d6de52ef2122c4090295f86d13d1c0374fd6/ios-simulator-screenshot) (MIT, by 2026 Luke (lc0rp)) and normalised for SkilLab.

## When to use

- Use when the user asks to show the current simulator screen, capture a specific iPhone UI, export a scrollable screen, or produce a stitched screenshot from multiple simulator viewports.
- Not for: requests outside imported from lc0rp/agent-skills. Say so and suggest a better-suited skill.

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

### iOS Simulator Screenshot

Use this skill when the task is about producing screenshots from the local iOS Simulator.

#### Scope

In scope:
- capture the current visible simulator viewport
- save a screenshot artifact from the booted simulator
- create a stitched long screenshot from a vertically scrollable screen
- verify that the simulator is booted and the target app is frontmost enough for capture

Out of scope:
- design critique or UI redesign by itself; pair with `$ios-ux-design` when needed
- arbitrary swipe automation inside any iOS app; generic simulator scrolling is still manual
- physical iPhone screenshots

#### Quick Start

##### Current viewport

```bash
TS=$(date +%Y%m%d-%H%M%S)
OUT="output/ios-sim-${TS}.png"
xcrun simctl io booted screenshot "$OUT"
```

Use this first for "show me the current simulator screen" or when only the visible region matters.

##### Full-page stitched screenshot

Run the bundled helper:

```bash
python3 the upstream file fullpage_screenshot.py
```

Workflow:
1. Put the target scroll view on screen in the booted simulator.
2. Press Enter to capture the current viewport.
3. Scroll manually in the Simulator.
4. Press Enter again for the next segment.
5. Type `s` to stitch.

Outputs:
- raw frames under `output/ios-sim-fullpage/<timestamp>/raw/`
- stitched result as `stitched-fullpage.png`
- overlap report as `capture-metadata.json`

#### Health Check

Before capturing, confirm the simulator is usable:

```bash
xcrun simctl list devices | rg Booted
open -a Simulator
```

If no device is booted, boot or launch one first.

#### Decision Guide

- User wants the visible screen only: use `simctl io ... screenshot`.
- User wants "the whole page" or content below the fold: use `the upstream file fullpage_screenshot.py`.
- User needs a shareable artifact after UI work: save into repo-local `output/` or another task-local artifact directory.
- User asks why the screenshot is incomplete: explain that Simulator only captures the current viewport natively.

#### Long Screenshot Rules

- Keep the same device orientation and scale for every frame.
- Scroll vertically only; horizontal drift weakens overlap matching.
- Capture with small overlaps between frames; do not skip large sections.
- If the stitch leaves a visible seam, recapture that segment with more overlap.
- If the screen changes while scrolling, state that the result is stitched and may contain seams.

#### Dependencies

The stitched workflow expects:
- `xcrun`
- `magick` from ImageMagick

Quick check:

```bash
command -v xcrun
command -v magick
```

If `magick` is missing, you can still take viewport screenshots, but you cannot stitch them with the bundled helper.

#### Script

Use the bundled helper instead of rewriting the overlap-detection logic:

- the upstream file fullpage_screenshot.py

It supports:
- interactive capture from the booted simulator
- stitching from an existing raw directory via `--from-dir`
- custom output directories and filenames

#### Output Expectations

When you use this skill:
- leave behind the screenshot file path
- say whether it is a viewport capture or a stitched long screenshot
- mention any visible seam or limitation
- keep the artifact in a predictable local directory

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

Adapted from lc0rp/agent-skills, file ios-simulator-screenshot/SKILL.md, at commit ea65d6de52ef. Licence: MIT. Copyright 2026 Luke (lc0rp). See LICENSE.txt or the repo's licenses/ folder.
