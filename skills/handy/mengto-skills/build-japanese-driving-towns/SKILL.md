---
name: build-japanese-driving-towns
description: Build a driveable Japanese town in a 3D game. Use when laying out port streets, a shopping district, tram frontage or a hillside temple, or when a detailed street looks empty or unreadable from the car.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mengto-skills, mengto-skills
  tier: handy
  category: mengto-skills
  origin: imported
  source_url: https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-japanese-driving-towns
  source_license: MIT
  source_author: 2026 Meng To
---

# Build Japanese Driving Towns

> Imported from MengTo/Skills skill, imported from [MengTo/Skills](https://github.com/MengTo/Skills/tree/30252786b11773f8249648198b13e3a5cdf2c408/agent-skills/game-development/build-japanese-driving-towns) (MIT, by 2026 Meng To) and normalised for SkilLab.

## When to use

- Use when laying out port streets, a shopping district, tram frontage or a hillside temple, or when a detailed street looks empty or unreadable from the car.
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

### Build a Japanese driving town

!The illuminated Shiomi Cinema and its koi display, seen from the street in Tideworks

Start with a route the player can describe after one lap. In Tideworks, the port opens onto a tram-side shopping street. A cinema and an arcade draw the driver through the market before the road climbs to a temple. Choose a different local industry, transit line and gathering place for your own town.

#### Set the road before the façades

1. Block the route at the scale of the actual car. Drive it at cruising speed with the normal chase camera. Place a landmark where it can be seen **before** the turn it identifies. At 40 km/h, a sign 33 m before a junction gives the driver about three seconds to read it.
2. Sample the road in world units. Record distance along its centerline, side offset and curb elevation for every shop, platform and traffic lane. Use a shared road-height query for tires, collision, curbs and pavement. At a fork, match the grade and tangent of the main road before separating the two meshes.
3. Use street-frame.mjs when the engine has no distance-based placement helper. Pass a densely sampled centerline in metres. The helper interpolates position and returns a horizontal heading for upright architecture. Positive side points toward +X when the road runs toward +Z. Banked lanes and sidewalks can supply their own crossfall.
4. Keep the silhouette of a parked delivery van as a sight-line test. Give each stop a pull-in and enough room to rejoin traffic. Move doors, market queues and the arcade's audience behind the curb.

```js
import { makeStreet } from "the upstream file street-frame.mjs";

const street = makeStreet([[0, 0, 0], [0, 0, 40], [8, 2, 80]]);
const shop = street.at(28, 7.5, 0.15);
building.position.set(...shop.position);
// For a model whose shopfront faces local +Z, turn it across the street.
building.rotation.y = shop.yaw - Math.PI / 2;
```

#### Give each block a job

| Place | What the driver sees first | Detail to build at the stop |
| --- | --- | --- |
| Port approach | Working-crane silhouettes, a numbered gate, a cool backdrop | Chipped painted steel, drain grates and wheel tracks beneath the gate |
| Tram street | The elevated track crossing the road and a lit station sign | Braced supports, platform edges, overhead wires, the food counter under shelter |
| Cinema and arcade | One large sign visible on approach, a warmer bank of cabinets below | Cabinet gaskets, coin slots, claw travel and a shelf with plush prizes |
| Temple ascent | A break in the shop roofs, trees framing the gate, lanterns on the grade | Laid stone, roof-tile overlaps, ridge end caps, exposed rafters and a bell pavilion |

Pick a particular reference for the religious buildings. A Buddhist bell pavilion and a Shinto shrine have different entrances, fittings and uses. Match Japanese sign copy to the shop and what it serves. In Tideworks the noodle counter serves soba. Put opening hours, menus and price cards where someone standing at the counter could read them.

#### Build detail at the scale it appears

- Give each façade a recessed entrance, a wall return, a sill and an eave underside. A parapet needs a coping edge. On a tiled roof, model the overlapping eave and ridge profiles, then use a repeated material for the field of tiles.
- Use large stains below downpipes, roughness variation across sheets of cladding, and fine grain on timber. Keep the wet road's reflections broken by aggregate and dry patches. Test normal maps under moving light at the same resolution the player will see.
- Let the sign face emit light and give its frame a separate material. Pool light on the shop threshold and nearby ground. Across the street, vary which windows are lit so the roof and skyline remain readable.
- Give overlapping floors one visible owner. Cut the pavement at the cabinet plinth or end the raised floor at the threshold. Run the camera past it in both directions to catch flashing on shallow angles.
- Instance repeated fixtures and roof sections. Spend unique geometry on the profiles the driver can name. For a trailer of this route, hold the whole storefront and tram exterior in frame so the viewer can place them on the street.

#### Check the drive

Run a full lap in both directions at normal speed, one slow approach to each stop and one wet-night pass. Check that a driver can find the next turn, read the district change and pull over. Inspect tire contact on slopes, traffic clearance through turns, poles in the camera path, flashing thresholds and distant textures that shimmer. Fix the underlying placement or material and repeat the same pass.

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

Adapted from MengTo/Skills, file agent-skills/game-development/build-japanese-driving-towns/SKILL.md, at commit 30252786b117. Licence: MIT. Copyright 2026 Meng To. See LICENSE.txt or the repo's licenses/ folder.
