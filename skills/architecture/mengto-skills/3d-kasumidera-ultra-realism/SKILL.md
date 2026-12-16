---
name: 3d-kasumidera-ultra-realism
description: Build or art-direct walkable Three.js environments in Kasumidera’s painterly ultra-realism style. Use for warm weathered architecture, layered mountain scenery, volumetric light, and close-up materials that hold up at player height and 200% optical zoom.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, mengto-skills, mengto-skills
  tier: architecture
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-kasumidera-ultra-realism
  source_license: MIT
  source_author: 2026 Meng To
---

# 3d Kasumidera Ultra Realism

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/3d/3d-kasumidera-ultra-realism) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use for warm weathered architecture, layered mountain scenery, volumetric light, and close-up materials that hold up at player height and 200% optical zoom.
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

### Kasumidera ultra-realism

A vermilion gate frames a pale valley. Honey-colored boards lead to a dark timber doorway. From across the ravine, the bridge reads as one red stroke. From a step away, you can follow a peg through a board to the beam carrying it. Build for both distances. The painterly quality comes from the arrangement of light, color and silhouettes. The sense of reality comes from what the player can walk around, under and across.

!Six Kasumidera game frames showing the torii, eaves, bridge, mountain, clouds and paper journal

Inspect six frames from the finished game. The opening gate, under-eave light, bridge, cliff, cloud bank and journal each demonstrate a different test. Frame provenance and credits

#### Establish the shot

1. Choose the player's entrance, destination and route. Block them in with simple meshes. At Kasumidera the torii frames the uphill steps, with the pagoda offset and sky visible around its roof. Keep a strip of bright valley between the middle and far ridges.
2. Save the entrance camera, lens, sun direction, exposure and time. Use separate inspection cameras for the bridge rail, nearest cliff and eaves. Restore the entrance for the playable handoff.
3. Capture the live blockout. For the art target, give that frame to Seedream 5.0 Pro and ask it to preserve the silhouettes, crop and sunlight. Make the color decision explicit. Kasumidera kept worn vermilion, honey-brown hinoki, ochre stone and green fir needles. Keep both the approved reference and a baseline game frame.

#### Spend detail where it changes the walk

| If the shot fails here | Make this change first | Check from here |
| --- | --- | --- |
| A roof looks solid from the gate but hollow from below | Model the rafter tails, bearing blocks, tile lips and shadowed gaps. Give cut ends their own grain. | Look up from the doorway and move sideways one bay. |
| The deck looks like a single texture | Model boards, a cambered top, staggered ends, fasteners, bearers and stone seats. Run grain along each timber. | Cross at eye height, look back, then inspect the span from the ravine. |
| A close column looks like glossy plastic | Use a shared wear mask for exposed cedar, chip relief and roughness. Split the highlight where the finish has worn through. | Move a narrow grazing highlight across the front column at 200%. |
| A mountain looks soft despite a sharp map | Cut a coherent ledge and fracture into the nearest silhouette. Use surveyed elevation for the larger range and metre-scale rock detail for the near face. | Move across the ridge, then inspect it facing the light. |
| Red foliage hides the roof | Open a gap around the finial. Fold individual near leaves along their midribs and attach them to twigs. Preserve alpha coverage in the distant canopy. | Check a leaf against bright sky, then return to the entrance. |
| A cloud washes over the rail | Intersect the view ray with a bounded density field and stop at the first opaque surface. Match sun direction to the world. | Strafe past a dark rail with bright cloud behind it. |

Use Poly Haven scan maps at measured scale. Apply albedo, roughness and normal detail in register. Give walk-up hero buildings original geometry when their backs, interiors or undersides are visible. Single-view reconstruction is useful for selected props after a silhouette, backside and scale check. Construction, surface and atmosphere recipes

#### Run a visual review loop

For each Dream Loop review, capture the same entrance, walking-height approach and one diagnostic close-up. For a literal 200% inspection, use camera zoom 2 and update its projection. Size the drawing buffer for the device separately. Keep geometry and text sharp. Budget expensive fog and distant geometry independently.

Compare candidate and baseline at the same sun, lens and exposure. Score **composition /3, lighting /3, materials /3, fine detail /1**. Name one visible defect, change its physical cause, and repeat those frames. Carry a candidate forward when the requested shot improves and the protected view still works. A higher score once favored silver deck boards and blue-gray steps. The creator restored the warm albedo while keeping the geometry and surface relief.

Use the user's target as an acceptance goal. Report what was actually reviewed, what score it received and what remains visible. Walk the route once more for clipped geometry, floating supports, obstructions and unintended camera movement.

#### When the brief includes more than the environment

- Start a new scene or redirect an existing pass with the copy-ready prompts and creator steering. Trace the original requests in the creator’s production prompts, and the 21 saved image-generation inputs in the model prompt archive.
- For the minimal HUD, map, hinged journal, bookmark physics, positional ambience or a 4K walkthrough, use the interaction and delivery guide.
- Find the project's public asset sources, model references and credits in References. The skill can be applied to a new setting with locally available assets and tools.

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

Adapted from MengTo/Skills, file agent-skills/3d/3d-kasumidera-ultra-realism/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
