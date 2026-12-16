---
name: release-threeui-demo
description: Release an interactive web project on ThreeUI with a direct HTML preview, a verified 4K60 MP4, open-source technique skills, and one Fil post with platform variants for X, Threads and LinkedIn. Use when the user needs a release an interactive web project on ThreeUI with a direct HTML preview, a verified 4K60 MP4, open-source technique skills, and one Fil post with platform variants for X, Threads and LinkedIn.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/workflow/release-threeui-demo
  source_license: MIT
  source_author: 2026 Meng To
---

# Release Threeui Demo

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/workflow/release-threeui-demo) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when the user needs a release an interactive web project on ThreeUI with a direct HTML preview, a verified 4K60 MP4, open-source technique skills, and one Fil post with platform variants for X, Threads and LinkedIn.
- Not for: requests outside imported from mengto/skills. Say so and suggest a better-suited skill.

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

### Release a ThreeUI demo

Use this for the launch of a working project. Start from the user's requested stages and any release already in progress. A request to write or update this workflow delivers the skill itself. Run a launch when the user asks to release a project.

#### Establish the release

Identify the build revision, the model the user actually used, the thing they built, and one interaction a viewer can reproduce. Confirm the project slug, catalog category and access tier from the request or existing entry. Locate the intended Fil canvas and post. Carry their identifiers forward on retries. A duplicate canvas name needs an owner or a link to disambiguate it.

For a draft-only rehearsal, prepare the build, skill folders, recording and captions locally. Save to Fil if requested. A request for social drafts alongside an authorized ThreeUI and GitHub release permits those named releases. Track pending URLs in the handoff and insert verified links before marking a caption ready.

Track revision, model credit, master filename and hash, live preview URL, the individual GitHub skill URLs, Fil node and media IDs. If someone edits the project before release, check which recordings, skills and claims the change affects.

#### Record the project in 4K at 60 fps

1. Rehearse the requested sequence on the working build. Frame the interaction target and the result together. For Studio Glass, a lighting change across the whole room, pulling the blinds and lifting the pen each show something different. Honor the user's shot order and final state.
2. Capture the browser content at **3840 × 2160**, for example a 1920 × 1080 CSS viewport at device scale 2. Check the WebGL backing buffer and exported frames. Capture native 60 fps when the machine sustains it. For a heavy scene, advance the animation clock in 1/60-second steps, dispatch real pointer events, wait for the renderer to present each frame and stream frames into the encoder. Exclude the browser chrome and loading screen unless they are part of the demo.
3. Export an H.264 MP4 with a 4:2:0 pixel format and fast start. Keep this social master separate from ThreeUI's smaller catalog previews. Play the press, drag and final state at normal speed. Watch for repeated frames during motion, misplaced clicks and a soft canvas. Metadata alone cannot detect an upscaled or duplicated-frame capture.
4. Run the bundled check against the master. It decodes the video, checks presentation timestamps and prints a receipt with frame count, duration, bytes and SHA-256.

   ```sh
   python3 the upstream file verify_master.py "/path/to/demo.mp4"
   ```

#### Publish the technique skills

Use the number and scope of skills requested for the release. Choose independently reusable techniques demonstrated by the build. For Studio Glass they were background refraction, the button-press shader and the lit Three.js workspace. Use the release's own techniques for another project. Keep the workflow skill separate from the project skills.

For each technique, inspect the corresponding implementation, check the destination for an existing skill, and create or improve its skill folder. Give it a trigger, the implementation steps that affect the outcome, and a small reproducible check. A refraction check might drag the glass across a straight window mullion and inspect how the edge bends. Validate each skill and exercise its example. When publishing the skills is in scope, push them to the agreed skills repository and verify one public GitHub folder URL per skill against the published revision. Only then describe them as open source.

#### Publish the interactive HTML on ThreeUI

- Register or update the item in the requested category and tier. Package the editable project through ThreeUI's source delivery for that tier. Use the catalog's current media pipeline for its thumbnail, gallery video, detail video and runtime assets. Follow the release checkout's upload budget. The social MP4 belongs in Fil.
- Register the authored, hosted HTML as the catalog item's `liveSiteDocument`. In the current ThreeUI catalog, `showsLiveSite` uses that field to select the live HTML frame on the fullscreen route. Use an existing hosted scene as the template. Keep the gallery video in its own preview field.
- Use the catalog's generated short preview path as the social URL, for example [Studio Glass](https://threeui.com/studio-glass). Keep the category detail URL for documentation and Pro source access.
- After deployment, open that **exact short URL** as a signed-out visitor. Wait for the controls, perform an interaction and verify its visible result. For Studio Glass, select Sunset and verify the scene and intensity change. Check that the renderer and textures load from the configured media origin. Verify the private source gate for a Pro release. A successful HTTP response or a working underlying HTML file alone misses a short route that still plays a video.

#### Prepare the social post

Use one Fil social-post node with three platform variants. Put the same verified MP4 on each. Each caption leads with the credited model, what was built and a visible result. If the release includes a public demo, include its verified preview URL when requested. See Fil upload, copy and readback for the node format, platform edits and link counts.

| Platform | Caption and links |
| --- | --- |
| X | One post. Put the requested links to individual skills in the main caption. Shorten the prose to fit the platform counter. |
| Threads | One post. Fit each requested skill link in the caption, using individual GitHub release downloads when folder URLs and copy exceed the limit. |
| LinkedIn | One professional post. Explain the model's role, one implementation decision and what the viewer can try. Include the demo and the relevant named skills. Link every requested skill. |

Save drafts unless the user asks to schedule or publish to named platforms. For a scheduled release, use the same post node for every destination and verify one active delivery per account at the requested local time. Follow the rescheduling steps in the Fil reference. If a tweet is published, open the returned X status URL, check the account and post, and include that permalink in the release handoff. If the user supplies an existing tweet URL, verify and use that specific link where requested. Distinguish the demo URL shared *inside* the tweet from the permalink *to* the published tweet.

Hand back the live preview, the 4K60 master or its receipt, the individual skills and the shared Fil post link. State which platform drafts were saved and which posts were actually published.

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

Adapted from MengTo/Skills, file agent-skills/workflow/release-threeui-demo/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
