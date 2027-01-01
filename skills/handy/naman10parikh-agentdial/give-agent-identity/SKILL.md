---
name: give-agent-identity
description: Give an AI agent one identity and make it reachable on Telegram, Discord, Slack, SMS, WhatsApp, email or voice with AgentDial. Use when someone says 'let people message my agent', 'give my agent a phone number or a Telegram bot', or 'put my agent on Slack', and the agent already answers over HTTP.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, naman10parikh-agentdial, naman10parikh-agentdial
  tier: handy
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/give-agent-identity
  source_license: MIT
  source_author: Naman Parikh
---

# Give Agent Identity

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/give-agent-identity) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when someone says "let people message my agent", "give my agent a phone number or a Telegram bot", or "put my agent on Slack", and the agent already answers over HTTP.
- Not for: requests outside discovered in naman10parikh/agentdial. Say so and suggest a better-suited skill.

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

### Skill: give-agent-identity

#### When to use it

The user has A skill that answers HTTP requests (or wants AgentDial's built-in test agent) and wants
people to reach it on a messaging channel. One `IDENTITY.md` declares who the agent is; AgentDial's
gateway carries every channel to the agent in one message format.

#### Steps

1. **Run AgentDial** without installing it. Every command below works the same with `agentdial`
   after `npm i -g agentdial`.
   ```bash
   npx -y -p github:naman10parikh/agentdial agentdial --help
   ```
2. **Write the identity.** Create `IDENTITY.md` in the project. The frontmatter needs `name` and
   `version`; add `tagline`, `agent_url` (the agent's HTTP endpoint) and the channels to turn on. The
   body is the agent's personality, capabilities and boundaries, and doubles as its system prompt.
   ```yaml
   ---
   name: spark
   version: "1.0.0"
   tagline: Your AI concierge
   agent_url: http://localhost:8080/agent
   channels:
     telegram:
       enabled: true
   ---
   ```
3. **Start with a free channel.** Telegram needs one token from @BotFather and no payment details.
   Discord and Slack are also free. SMS, WhatsApp and voice need a Twilio account and cost cents per
   message or minute.
   ```bash
   agentdial setup --file ./IDENTITY.md
   agentdial channels add telegram      # asks for the bot token and stores it outside the project
   agentdial recipes run telegram       # guided setup with a check at the end
   ```
4. **Run the gateway.** Platforms need a public HTTPS address for webhooks; `--tunnel` opens one.
   ```bash
   agentdial serve --agent-url http://localhost:8080/agent --tunnel
   ```
   The agent receives one JSON shape for every channel, a `GatewayMessage`
   (`{ id, channel, from, text, timestamp }`), and replies with `{ "text": "..." }`.
5. **Prove it works.** `agentdial test -c telegram -m "hello"` sends one message to the agent backend
   and prints the reply. It does not touch Telegram.
   Then send a real message from a phone. A channel counts as reachable only after a real round trip.
6. **Report reachability honestly.** `agentdial status --json` lists every channel. Mark each one as
   declared, configured, tested or reachable.

#### Output

An `IDENTITY.md` in the project, the channels that were configured, and a table with one row per
channel (declared, configured, tested, reachable), plus the next step for any channel that is not
reachable yet.

#### Boundaries

- Never paste a token into `IDENTITY.md`, a prompt or a commit. AgentDial stores credentials in
  `~/.agentdial/credentials/` with owner-only permissions, and its plugin hook blocks reading them.
- Never turn off webhook signature checks to make a channel "work".
- Paid channels (SMS, WhatsApp, voice, some email) need the user's consent before setup.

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

Adapted from naman10parikh/agentdial, file skills/give-agent-identity/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
