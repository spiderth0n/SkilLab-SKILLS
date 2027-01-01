---
name: integrate-resources-naman10parikh
description: Process new resources dropped into resources/unread/. Extracts Claude Code tips, tools, patterns and updates the setup guide, skills, hooks, and knowledge catalog. Use when the user needs a process new resources dropped into resources/unread/.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, naman10parikh-penny, naman10parikh-penny
  tier: coding
  category: naman10parikh-penny
  origin: imported
  source_url: https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/integrate-resources
  source_license: MIT
  source_author: Naman Parikh
---

# Integrate Resources Naman10parikh

> Discovered in naman10parikh/penny skill, imported from [naman10parikh/penny](https://github.com/naman10parikh/penny/tree/3fd5c18e173fd7c5a4fe26048b121e6c938f4d25/archive/2026-12-25-lean-harness/claude/skills/integrate-resources) (MIT, by Naman Parikh) and normalised for SkilLab.

## When to use

- Use when the user needs a process new resources dropped into resources/unread/.
- Not for: requests outside discovered in naman10parikh/penny. Say so and suggest a better-suited skill.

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

#### Trigger

User says something like "new resources to integrate" or "process unread resources"

#### Process

1. List all files in `the upstream file unread`
2. Triage: batch-read all files, assign relevance 1-5 and category (HARNESS/AGENT/PRODUCT/CONTENT/CRYPTO/TECH/DESIGN/IRRELEVANT)
3. For each file with relevance >= 3:
   a. Read the full content
   b. Check: is this insight ALREADY covered in our docs? If yes, skip or enhance existing text only.
   c. Extract actionable items:
   - Tools/packages to install (`npm install`, MCP servers, CLI tools)
   - Skills/hooks patterns to adopt
   - Strategic insights that shift our architecture or content
   - Competitor moves that require response
     d. For mentioned projects/tools: WebSearch to get current state, repo URL, install instructions
4. **WEAVE into EXISTING documents — route by CATEGORY per `.claude/rules/resource-integration.md`:**
   - **Tier 1 (ALL categories):** the_complete_story.md, LEARNINGS.md, x-content-engine skill, vault notes
   - **Tier 2 (CONTENT):** content/distribution/ playbooks (MASTER-PLAYBOOK.md, PUBLISHING-WORKFLOW.md, PLATFORM-SPECIFIC-HOOKS.md), vault Ops - Content Engine / Distribution Playbook
   - **Tier 3 (CRYPTO/EARNING):** the upstream file strategies, vault Ops - Earning Strategy, CHAIRMAN-CHECKLIST.md
   - **Tier 4 (HARNESS/AGENT):** .claude/skills/, .claude/rules/, CLAUDE.md, .mcp.json, install tools
   - **Tier 5 (DESIGN):** .claude/rules/design.md, .claude/the upstream file knowledge
   - See `.claude/rules/resource-integration.md` for the COMPLETE routing table with 5 tiers and quick-reference chart
5. **INSTALL actionable tools immediately:**
   - `npm install -g <tool>` for CLI tools
   - Add MCP servers to `.mcp.json`
   - Download the upstream file hooks from discovered repos
6. **Update Obsidian vault relationships:**
   - Trace through `vault/MOC - Energy Platform.md` for where new knowledge connects
   - Add wikilinks in existing vault notes to connect new knowledge
   - Update frontmatter tags on relevant notes
7. Move processed files to `the upstream file read` with date prefix: `YYYY-MM-DD_originalname`
8. Summarize: what was integrated, WHERE it was integrated, what was installed

#### Rules (HARD — Chairman Directive)

- **NO new random documents.** Do not create `the upstream file research`, `content/intelligence/reports/`, or any other new standalone files for daily intake. Weave into existing docs.
- **Dedup before writing.** Check if an insight is already present. If yes, enhance the existing text — don't duplicate.
- Only add **high-value touchpoints** not already covered. Most articles will be "interesting but already addressed."
- Never remove existing content — only enhance
- If a tip contradicts existing guidance, flag it for human review
- Prefer concrete, actionable configurations over vague advice
- Always include source attribution inline (not in a separate catalog)
- Test any new hook or setting configurations for correctness
- **This pipeline builds the NEXT thing.** Every run should make the harness smarter, the content engine sharper, the vault more connected. It's a compounding intelligence loop sourced from the community and the digital AI town square.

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

Adapted from naman10parikh/penny, file archive/2026-12-25-lean-harness/claude/skills/integrate-resources/SKILL.md, at commit 3fd5c18e173f. Licence: MIT. Copyright Naman Parikh. See LICENSE.txt or the repo's licenses/ folder.
