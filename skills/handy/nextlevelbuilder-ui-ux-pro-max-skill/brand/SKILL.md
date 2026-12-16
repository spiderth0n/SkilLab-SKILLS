---
name: brand
description: Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides. Use when the user needs a brand voice, visual identity, messaging frameworks, asset management, brand consistency.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, nextlevelbuilder-ui-ux-pro-max-skill, nextlevelbuilder-ui-ux-pro-max-skill
  tier: handy
  category: nextlevelbuilder-ui-ux-pro-max-skill
  origin: imported
  source_url: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/brand
  source_license: MIT
  source_author: 2024 Next Level Builder
---

# Brand

> Imported from nextlevelbuilder/ui-ux-pro-max-skill skill, imported from [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4c3e245ba35b05be63768977a7e185acb95d77d4/.claude/skills/brand) (MIT, by 2024 Next Level Builder) and normalised for SkilLab.

## When to use

- Use when the user needs a brand voice, visual identity, messaging frameworks, asset management, brand consistency.
- Not for: requests outside imported from nextlevelbuilder/ui-ux-pro-max-skill. Say so and suggest a better-suited skill.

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

### Brand

Brand identity, voice, messaging, asset management, and consistency frameworks.

#### When to Use

- Brand voice definition and content tone guidance
- Visual identity standards and style guide development
- Messaging framework creation
- Brand consistency review and audit
- Asset organization, naming, and approval
- Color palette management and typography specs

#### Script Paths

Script paths in this skill and its `references/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/<file>` is this skill's own `scripts/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root — the scripts read and write project files such as `the upstream file brand-guidelines.md`, `the upstream file design-tokens.json` or `src/` relative to it.

#### Quick Start

**Inject brand context into prompts:**
```bash
node the upstream file inject-brand-context.cjs
node the upstream file inject-brand-context.cjs --json
```

**Validate an asset:**
```bash
node the upstream file validate-asset.cjs <asset-path>
```

**Extract/compare colors:**
```bash
node the upstream file extract-colors.cjs --palette
node the upstream file extract-colors.cjs <image-path>
```

#### Brand Sync Workflow

```bash
# 1. Edit the upstream file brand-guidelines.md (or use /brand update)
# 2. Sync to design tokens
node the upstream file sync-brand-to-tokens.cjs
# 3. Verify
node the upstream file inject-brand-context.cjs --json | head -20
```

The sync stops when it detects existing token files, `:root` custom properties
or Tailwind v4 `@theme` variables in common CSS entry points and their local
CSS imports, or Tailwind theme colors and presets. Review the reported source
before proceeding. If the detected files are the managed
`the upstream file design-tokens*` outputs from an earlier sync and replacing them is
intentional, re-run with `--force`.

**Files synced:**
- `the upstream file brand-guidelines.md` → Source of truth
- `the upstream file design-tokens.json` → Token definitions
- `the upstream file design-tokens.css` → CSS variables

#### Subcommands

| Subcommand | Description | Reference |
|------------|-------------|-----------|
| `update` | Update brand identity and sync to all design systems | `the upstream file update.md` |

#### References

| Topic | File |
|-------|------|
| Voice Framework | `the upstream file voice-framework.md` |
| Visual Identity | `the upstream file visual-identity.md` |
| Messaging | `the upstream file messaging-framework.md` |
| Consistency | `the upstream file consistency-checklist.md` |
| Guidelines Template | `the upstream file brand-guideline-template.md` |
| Asset Organization | `the upstream file asset-organization.md` |
| Color Management | `the upstream file color-palette-management.md` |
| Typography | `the upstream file typography-specifications.md` |
| Logo Usage | `the upstream file logo-usage-rules.md` |
| Approval Checklist | `the upstream file approval-checklist.md` |

#### Scripts

| Script | Purpose |
|--------|---------|
| `the upstream file inject-brand-context.cjs` | Extract brand context for prompt injection |
| `the upstream file sync-brand-to-tokens.cjs` | Sync brand-guidelines.md → design-tokens.json/css |
| `the upstream file validate-asset.cjs` | Validate asset naming, size, format |
| `the upstream file extract-colors.cjs` | Extract and compare colors against palette |

#### Templates

| Template | Purpose |
|----------|---------|
| `the upstream file brand-guidelines-starter.md` | Complete starter template for new brands |

#### Routing

1. Parse subcommand from `$ARGUMENTS` (first word)
2. Load corresponding `references/{subcommand}.md`
3. Execute with remaining arguments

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

Adapted from nextlevelbuilder/ui-ux-pro-max-skill, file .claude/skills/brand/SKILL.md, at commit 4c3e245ba35b. Licence: MIT. Copyright 2024 Next Level Builder. See LICENSE.txt or the repo's licenses/ folder.
