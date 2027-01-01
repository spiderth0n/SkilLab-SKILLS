---
name: mcp-setup
description: Self-install MCP servers to expand Claude's capabilities. Read the catalog, install the server, wire it into .mcp.json, and test. Use when the user needs a self-install MCP servers to expand Claude's capabilities.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, naman10parikh-agentdial, naman10parikh-agentdial
  tier: coding
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/mcp-setup
  source_license: MIT
  source_author: Naman Parikh
---

# MCP Setup

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/mcp-setup) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the user needs a self-install MCP servers to expand Claude's capabilities.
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

#### When to Use

- User says "install the [X] MCP server" or "set up [X] MCP"
- You need a capability that an MCP server provides (database access, API, browser, etc.)
- During resource integration when an article mentions a useful MCP server

#### Process

##### 1. Find the Server

Check these sources in order:

- `the upstream file awesome-repos.md` (our local catalog)
- https://github.com/punkpeye/awesome-mcp-servers (82K+ stars, 2,500+ servers)
- npm registry: `npm search mcp-server-[name]`
- GitHub search: `mcp server [name]`

##### 2. Evaluate Before Installing

- Does it duplicate an existing capability? (Check current .mcp.json first)
- Is it actively maintained? (Last commit < 3 months ago)
- Does it have security concerns? (Never install servers that require write access to system files)
- Is it worth the token overhead? (~4,200 tokens per MCP server vs ~70 for a skill)

**Rule: If a skill can do the job, prefer the skill. MCPs are for external integrations only.**

##### 3. Install

###### For npx-based servers (most common):

```bash
# Test it works first
npx -y @modelcontextprotocol/server-[name] --help
```

Then update `.mcp.json`:

```json
{
  "mcpServers": {
    "[name]": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-[name]"],
      "env": {}
    }
  }
}
```

###### For pip-based servers:

```bash
pip install mcp-server-[name]
```

Then update `.mcp.json`:

```json
{
  "mcpServers": {
    "[name]": {
      "command": "python",
      "args": ["-m", "mcp_server_[name]"],
      "env": {}
    }
  }
}
```

###### For Docker-based servers:

```bash
docker pull mcp/[name]
```

Then update `.mcp.json`:

```json
{
  "mcpServers": {
    "[name]": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "mcp/[name]"],
      "env": {}
    }
  }
}
```

##### 4. Wire Into Settings

Read the current `.mcp.json`:

```bash
cat $PROJECT_ROOT/.mcp.json
```

Add the new server entry. Preserve all existing entries.

##### 5. Verify

- Restart Claude Code session (or the server auto-discovers on next tool call)
- Test by invoking one of the server's tools
- If it fails: check logs, verify env vars, try `npx` directly

##### 6. Document

Add the new server to `the upstream file awesome-repos.md` under a "Currently Installed" section.

#### Common MCP Servers Worth Having

| Server     | What It Does                       | Install                                             |
| ---------- | ---------------------------------- | --------------------------------------------------- |
| filesystem | Read/write files with permissions  | `npx -y @modelcontextprotocol/server-filesystem`    |
| github     | GitHub API (PRs, issues, repos)    | `npx -y @modelcontextprotocol/server-github`        |
| postgres   | Query PostgreSQL databases         | `npx -y @modelcontextprotocol/server-postgres`      |
| fetch      | HTTP requests with smart rendering | `npx -y @modelcontextprotocol/server-fetch`         |
| memory     | Key-value persistent memory        | `npx -y @modelcontextprotocol/server-memory`        |
| puppeteer  | Browser automation                 | `npx -y @modelcontextprotocol/server-puppeteer`     |
| firecrawl  | Web scraping and crawling          | `npx -y firecrawl-mcp` (requires FIRECRAWL_API_KEY) |

#### Security Rules

- NEVER install servers that require `sudo` or root access
- NEVER pass secrets directly in args — use env vars
- NEVER install from untrusted sources (verify GitHub stars, maintainer)
- Always test in isolation before wiring into the main config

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

Adapted from naman10parikh/agentdial, file archive/2026-12-25-lean-harness/claude/skills/mcp-setup/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
