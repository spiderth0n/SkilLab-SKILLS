---
name: add-channel-adapter
description: Wire a new communication platform into agentdial as an AIP channel — one inbound normalizer + one outbound formatter that collapse the platform into GatewayMessage / GatewayResponse, with no change to the agent backend. Use when the maintainer says 'add support for <platform>' (e.g. Matrix, LINE, Messenger, Mastodon) or a new channel appears in the connector registry.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, naman10parikh-agentdial, naman10parikh-agentdial
  tier: coding
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/add-channel-adapter
  source_license: MIT
  source_author: Naman Parikh
---

# Add Channel Adapter

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/add-channel-adapter) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the maintainer says "add support for <platform>" (e.
- Not for: requests outside discovered in naman10parikh/agentdial. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Skill: add-channel-adapter

#### Trigger

- The maintainer asks to support a new platform: "add Matrix", "we need LINE", "wire up Messenger".
- A new channel id is added to `SUPPORTED_CHANNELS` / `ChannelTypeSchema` and needs an adapter.
- An existing channel needs a second provider (e.g. a Vapi-style alternate for voice).

#### The contract you must satisfy

AIP has exactly two primitives. A channel adapter only has to do two jobs:

1. **Inbound:** map the platform's raw webhook/event shape → `GatewayMessage`
   (`{ id, channel, from, text, timestamp, threadId? }`).
2. **Outbound:** map `GatewayResponse` (`{ text, cards?, actions? }`) → the platform's native send shape.

The agent backend NEVER changes: it always receives a full `GatewayMessage` and returns `{ text }`, with
optional `cards` and `actions`. If your change touches
`src/lib/built-in-agent.ts` or the agent HTTP contract, you are doing it wrong.

#### Steps

1. **Register the channel id** (model tier: none): add it to `ChannelTypeSchema` in `src/adapters/types.ts`
   and to `SUPPORTED_CHANNELS` + the metadata maps in `src/lib/constants.ts`
   (`CHANNEL_TIERS`, `CHANNEL_DISPLAY_NAMES`, `CHANNEL_COSTS`, `CHANNEL_PROVIDERS`, ...). Keep all maps in sync.
   If the channel is listed in `PLANNED_CHANNELS` (today `imessage` and `web`), remove it there once its adapter
   is registered in `src/adapters/index.ts`. `src/__tests__/channels.test.ts` fails until the two agree.
2. **Add the inbound normalizer** (model tier: sonnet): extend `normalizeMessage()` in `src/lib/gateway.ts`
   with the platform's field names (its text field, its sender field, its timestamp). Prefer adding to the
   existing `??` fallback chains over branching — the function already handles Telegram-nested, Twilio
   `Body`/`From`, Slack `ts`, etc. Reuse those patterns.
3. **Add the outbound formatter** (model tier: sonnet): add a `case "<channel>"` to `formatResponse()` if the
   platform supports rich replies (buttons/cards); otherwise the `default` plain-`{ text }` branch is correct.
4. **(If webhook-based) add signature validation** (model tier: sonnet): add a validator in
   `src/lib/webhook-validation.ts` and a branch in `validateWebhook()` in `src/the upstream file serve.ts`.
   Mirror the Twilio HMAC-SHA1 / Slack HMAC-SHA256+replay / Telegram secret-token patterns already there.
5. **(If WebSocket-based, like Discord/Slack)** add a connector class under `src/adapters/` and register it in
   `connectWebSocketAdapters()` and `WEBSOCKET_CHANNELS` in `serve.ts`.
6. **Write a behavioral eval** (model tier: sonnet): add an inbound case to `L2-001` and an outbound case to
   `L2-002` in `eval/behavioral.test.ts` for the new channel.

#### Model tier per step

Step 1: none · Steps 2-6: sonnet (small, surgical diffs).

#### Verify (loop until green)

```bash
./node_modules/.bin/tsc                 # 0 type errors
./node_modules/.bin/vitest run          # all tests + your new behavioral case pass
node dist/index.js channels list        # new channel appears in the table
```

#### Expected output

A diff touching only `types.ts`, `gateway.ts`, `constants.ts`, optionally `webhook-validation.ts`/`serve.ts`,
plus a new `eval/` case — and ZERO change to the agent backend contract. The new channel round-trips an inbound
event to a normalized `GatewayMessage` and back out to a platform-appropriate reply.

#### Boundaries

Never change the agent contract (`GatewayMessage` in, `{ text }` out). Never add live API calls to the test suite — keep
adapters mocked and deterministic. Never store platform credentials in the repo (they live in
`~/.agentdial/credentials/<channel>.json`, `0600`).

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from naman10parikh/agentdial, file skills/add-channel-adapter/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
