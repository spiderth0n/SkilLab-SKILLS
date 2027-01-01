---
name: add-mcp-tool
description: Expose a new agentdial capability to Claude Code (and any MCP client) through the `agentdial mcp-serve` surface — register a tool in the TOOLS array and wire its handler into the handleToolCall dispatch switch. Use when the maintainer says 'let Claude manage X over MCP', 'add an MCP tool for <capability>', or a new CLI verb needs an agent-callable equivalent.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, naman10parikh-agentdial, naman10parikh-agentdial
  tier: coding
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/add-mcp-tool
  source_license: MIT
  source_author: Naman Parikh
---

# Add MCP Tool

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/skills/add-mcp-tool) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the maintainer says "let Claude manage X over MCP", "add an MCP tool for <capability>", or a new CLI verb needs an agent-callable equivalent.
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

### Skill: add-mcp-tool

#### Trigger

- The maintainer wants an existing CLI capability callable by an agent: "Claude should be able to do X over MCP".
- A new CLI verb (`src/commands/*.ts`) was added and needs a matching MCP tool so `agentdial mcp-serve` exposes it.
- An MCP client (Claude Code) needs a new agent-callable action against the AIP gateway/identity surface.

#### Mental model

agentdial is BOTH an AIP gateway AND an MCP server. `agentdial mcp-serve` (`src/the upstream file mcp-serve.ts`)
speaks JSON-RPC over stdio and advertises a `TOOLS` array (~16 tools today: `identity_status`,
`channel_add`, `gateway_start`, `recipe_run`, `auth_login`, `send_message`, ...). A `tools/list` returns
`TOOLS`; a `tools/call` routes `name` through the `handleToolCall()` switch to a `handle*` function that
returns a `ToolResult` (`{ content: [{ type: "text", text }] }`). The `text(...)` helper builds that shape.

An MCP tool is almost always a thin wrapper over the SAME library/command the CLI verb calls — do NOT
re-implement the logic; import and reuse `src/lib/*` and the command modules. The MCP tool and the CLI verb
must stay behaviorally identical.

#### Steps

1. **Define the tool** (model tier: sonnet): add an entry to the `TOOLS` array in `src/the upstream file mcp-serve.ts`
   with `name` (snake_case, `<noun>_<verb>` e.g. `memory_search`), a one-line `description` an agent can act
   on, and a JSON-Schema `inputSchema` (`{ type: "object", properties: {...}, required: [...] }`). Mirror the
   existing entries — channel-typed args should use `channelNames()` in the description, which marks planned channels.
2. **Add the dispatch case** (model tier: sonnet): add `case "<tool_name>": return await handle<Tool>(args);`
   to the `switch (name)` in `handleToolCall()`. Keep it alphabetical-ish, next to its sibling (a memory tool
   near `identity_*`, a channel tool near `channel_*`).
3. **Write the handler** (model tier: sonnet): add `async function handle<Tool>(args: Record<string, unknown>):
   Promise<ToolResult>`. Pull typed args off `args` (validate/cast — it's `unknown`), call the EXISTING
   `src/lib/*` function or command module, and return `text(...)` (or a JSON string inside `text(...)` for
   structured output). Never duplicate command logic — reuse it.
4. **Reuse, do not fork** (model tier: none): if the capability already has a CLI verb (e.g. `memory-search` →
   `cmdMemorySearch` / `buildMemoryIndex`), import that module so the MCP tool and CLI never drift.
5. **Write an eval** (model tier: sonnet): add a behavioral case to `eval/` (or `src/__tests__/`) that calls
   `handleToolCall("<tool_name>", { ...args })` and asserts the `content[0].text` contains the expected result
   — proving the tool is registered AND dispatches.

#### Model tier per step

Step 4: none · Steps 1, 2, 3, 5: sonnet (small, surgical diffs).

#### Verify (loop until green)

```bash
./node_modules/.bin/tsc                                  # 0 type errors
./node_modules/.bin/vitest run                           # all tests + your new eval pass
node dist/index.js mcp-serve <<< '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'   # tool appears in the list
```

#### Expected output

A diff touching only `src/the upstream file mcp-serve.ts` (one `TOOLS` entry + one `switch` case + one `handle*`
function) plus an eval case — and ZERO duplicated business logic (the handler delegates to existing
`src/lib/*` / command code). `tools/list` advertises the new tool; `tools/call` returns its `ToolResult`.

#### Boundaries

Never re-implement a capability in the handler that already lives in `src/lib/` or `src/commands/` — wrap it.
Never return a raw object from a handler; always wrap in `text(...)` so it is a valid `ToolResult`. Never
expose a tool that writes credentials into the repo — credentials live only in
`~/.agentdial/credentials/<channel>.json`. Keep tool `name`s snake_case and stable (renaming breaks clients).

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

Adapted from naman10parikh/agentdial, file skills/add-mcp-tool/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
