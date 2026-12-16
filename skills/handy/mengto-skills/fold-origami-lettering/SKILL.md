---
name: fold-origami-lettering
description: Turn a supplied hero title into folded-paper lettering and animate selected facets around real creases. Use for a custom origami wordmark, a single accent fold, or a paper title that travels with a 3D emblem.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/fold-origami-lettering
  source_license: MIT
  source_author: 2026 Meng To
---

# Fold Origami Lettering

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/web-design/fold-origami-lettering) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for a custom origami wordmark, a single accent fold, or a paper title that travels with a 3D emblem.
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

### Fold Origami Lettering

!Cinder Flight in two lines of folded charcoal lettering with a red fold on the R

In Cinder Flight the title sits beneath a floating wax seal. The red fold of the **R** echoes the fan. The top of the **T** turns up like a wing. Those two decisions carry the motif even at small sizes.

#### Construct the wordmark

1. Set the exact title and line breaks first. Sketch it as strips of equal paper stock folded around stems and crossbars. Mark each crease, visible front, reverse face and open counter. Choose one accent facet that helps identify a letter. For a different title, pick a structural joint in that title.
2. Trace only the paper faces into a shared artwork coordinate system. Cut the counter of a D or R as a hole, or build strips around it. Triangulate concave contours. Give ridge vertices a shallow lift and map each vertex back to the original artwork UV, including the Y flip for top-down artwork. The scene should show through each opening as the camera moves.
3. Preserve sharp changes in tone at the folds. A textured, unlit material can hold an approved illustration exactly. For dynamic panel lighting, split vertices at hard creases and use a rough dielectric paper material with faceted normals. Keep the charcoal face separable from the warm reverse. At night, lift the charcoal toward pale blue-gray while preserving the hue of the accent.
4. Project the emblem's corners each frame. Use the lowest projected corner to locate the title's top edge and center it on the projected width. As a starting point, use a gap of `max(6px, 1.2vh)` and a width near 1.13 times the seal's on a wide cover. Place the title after the lens blur and depth-test it against the scene when an object passes in front. Expose the full words in a semantic HTML heading and supply a static wordmark or text fallback.

#### Animate a crease

The landing page moves the title with the cover-to-portrait camera and fades it as the seal leaves the frame. For a folding-letter variation, keep the stems stable and hinge one tip or reverse face. The crease helper inserts a pivot on the actual line through two rest-pose points. Distances from that line are preserved during the turn.

```js
import { creaseHinge } from 'the upstream file crease-hinge.mjs';
const foldTip = creaseHinge(THREE, tipMesh, creaseStart, creaseEnd);
function pose(seconds, reducedMotion) {
  const phase = (seconds % 4.6) / 4.6;
  const lift = reducedMotion ? 0 : 0.5 - 0.5 * Math.cos(phase * 2 * Math.PI);
  foldTip(THREE.MathUtils.degToRad(4 + 22 * lift));
}
```

Place each moving panel in its rest-pose parent before making the hinge. Use endpoints expressed in that parent's coordinates. Nest a second flap under the first if the paper folds twice. Split the panels at a shared edge so both sides meet on the hinge. Keep one camera-transition progress value for the seal position and title opacity. Reverse from current progress on a quick return.

**Check at reading size.** Pause at rest, maximum turn and exactly one loop period. The crease endpoints should stay coincident at all three poses. Read both lines on a narrow screen in daylight and night. With reduced motion active, the complete title and its accent should still be visible.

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

Adapted from MengTo/Skills, file agent-skills/web-design/fold-origami-lettering/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
