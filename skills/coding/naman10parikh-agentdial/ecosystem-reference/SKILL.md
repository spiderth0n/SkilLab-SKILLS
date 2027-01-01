---
name: ecosystem-reference
description: Quick-access directory of Claude Code ecosystem repos, skills, plugins, MCPs, and patterns. Use when improving the harness.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, naman10parikh-agentdial, naman10parikh-agentdial
  tier: coding
  category: naman10parikh-agentdial
  origin: imported
  source_url: https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/ecosystem-reference
  source_license: MIT
  source_author: Naman Parikh
---

# Ecosystem Reference

> Discovered in naman10parikh/agentdial skill, imported from [naman10parikh/agentdial](https://github.com/naman10parikh/agentdial/tree/12523ee85232b6318c90fc407a082facde5a9ee9/archive/2026-12-25-lean-harness/claude/skills/ecosystem-reference) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when improving the harness.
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

### Ecosystem Reference — Claude Code Harness Optimization

#### Trigger

- Improving Claude Code setup, skills, hooks, or agents
- Looking for existing patterns before building something new
- "What repos have good examples of X?"

#### Tier 1 Repos (Study These First)

| Repo                                                                                            | Stars | Use For                                                |
| ----------------------------------------------------------------------------------------------- | ----- | ------------------------------------------------------ |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)         | ~25K  | Master index of everything                             |
| [rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit) | —     | 135 agents, 42 commands, 19 hooks, 7 templates         |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code)           | —     | 16 agents, 65+ skills, 40 commands (hackathon winner)  |
| [wshobson/commands](https://github.com/wshobson/commands)                                       | —     | 57 production slash commands (15 workflows + 42 tools) |
| [trailofbits/claude-code-config](https://github.com/trailofbits/claude-code-config)             | —     | Security-focused config, sandboxing, claude-yolo mode  |
| [ChrisWiles/claude-code-showcase](https://github.com/ChrisWiles/claude-code-showcase)           | —     | Skill evaluation engine, GitHub Action PR reviews      |
| [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips)                           | —     | 45 tips, dx plugin, status line customization          |

#### Skills & Plugins

| Resource                                | URL                                                                  | What                                              |
| --------------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------- |
| SkillKit                                | `npx skillkit@latest`                                                | 15,000+ skills, interactive TUI                   |
| travisvn/awesome-claude-skills          | [GitHub](https://github.com/travisvn/awesome-claude-skills)          | ~8K stars, curated by category                    |
| alirezarezvani/claude-skills            | [GitHub](https://github.com/alirezarezvani/claude-skills)            | 180+ production skills                            |
| VoltAgent/awesome-claude-code-subagents | [GitHub](https://github.com/VoltAgent/awesome-claude-code-subagents) | ~12K stars, 100+ sub-agents                       |
| Official plugins marketplace            | `anthropics/claude-plugins-official`                                 | Asana, Firebase, Linear, Slack, Stripe, Supabase  |
| Community plugins                       | `anthropics/claude-code`                                             | ralph-wiggum, code-review, hookify, agent-sdk-dev |

#### MCP Servers

| Server              | Install                                                                | Use For                        |
| ------------------- | ---------------------------------------------------------------------- | ------------------------------ |
| Awesome MCP Servers | [GitHub](https://github.com/punkpeye/awesome-mcp-servers) (~82K stars) | Master catalog, 2,500+ servers |
| MCP Directory       | [mcpservers.org](https://mcpservers.org)                               | Searchable catalog             |
| Supabase MCP        | `npx supabase mcp`                                                     | Database via natural language  |
| Sentry MCP          | sentry docs                                                            | Error tracking                 |
| Vercel MCP          | vercel docs                                                            | Deployment management          |

#### Documentation Sites

| Site             | URL                                                                | What                            |
| ---------------- | ------------------------------------------------------------------ | ------------------------------- |
| Claude Code Docs | [code.claude.com](https://code.claude.com/the upstream file settings)        | Official reference              |
| SFEIR Institute  | [institute.sfeir.com](https://institute.sfeir.com/en/claude-code/) | Training tracks                 |
| ClaudeLog        | [claudelog.com](https://claudelog.com)                             | Changelog, tutorials            |
| claudefa.st      | [claudefa.st](https://claudefa.st)                                 | Settings reference, model guide |
| awesomeclaude.ai | [awesomeclaude.ai](https://awesomeclaude.ai)                       | Visual directory                |

#### How To Use

1. **Before building a new skill/hook/agent**: Search these repos first. Someone probably built it.
2. **Use GitHub MCP**: `gh search repos "claude code {topic}" --sort=stars --limit=5`
3. **Use web search**: For latest community patterns from Reddit (r/ClaudeAI, r/ClaudeCode)
4. **Install via SkillKit**: `npx skillkit@latest` for the broadest skill catalog
5. **Check Trail of Bits**: For security patterns before deploying anything public

#### Key Patterns Borrowed

- **Tool Search** (46.9% context reduction): `ENABLE_TOOL_SEARCH=auto:5`
- **File protection hooks**: Block writes to lock files and .env
- **Ralph Wiggum loop**: Official autonomous iteration plugin
- **Sandbox-first security**: OS-level isolation > prompt-level permissions
- **CLI tools > MCP servers**: `gh`, `sentry-cli` etc. have zero context overhead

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

Adapted from naman10parikh/agentdial, file archive/2026-12-25-lean-harness/claude/skills/ecosystem-reference/SKILL.md, at commit 12523ee85232. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
