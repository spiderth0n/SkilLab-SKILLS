---
name: ephemeral-files
description: Usage conventions for .ephemeral/ scratch directory — research notes, drafts, and temporary artifacts. Use when the user needs a usage conventions for .ephemeral/ scratch directory — research notes, drafts, and temporary artifacts.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ephemeral-files
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Ephemeral Files

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/ephemeral-files) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a usage conventions for .ephemeral/ scratch directory — research notes, drafts, and temporary artifacts.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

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

### Ephemeral Files

Use this skill when creating temporary files for research, drafts, debugging, or scratch work.

#### Purpose

The `.ephemeral/` directory is a gitignored scratch space for temporary artifacts that should not be committed. It replaces the use of system temp directories (e.g., `/tmp/`) to keep work visible and organized.

#### Directory Structure

```
.ephemeral/
├── research/          # Research notes, web findings, comparisons
├── drafts/            # Draft documents, WIP content
├── debug/             # Debug logs, test outputs, repro cases
├── scratch/           # Anything temporary that doesn't fit elsewhere
└── exports/           # Temporary audio exports for testing
```

#### Rules

1. **Never commit**: `.ephemeral/` is in `.gitignore`. Nothing here should be committed.
2. **Always use `.ephemeral/`**: never create scratch files in `/tmp/`, the home directory, or anywhere outside the project.
3. **Organize**: use subdirectories by purpose (`research/`, `debug/`, etc.).
4. **Name descriptively**: `research/brr-decode-comparison.md`, not `notes.txt`.
5. **Promote or delete**: if content is valuable, move it to a proper location (docs, code). Otherwise, delete it.
6. **No secrets**: don't store credentials, tokens, or sensitive data in ephemeral files.
7. **Subagent output**: write code and tests directly to their final locations. Write plans, research, reviews, and lengthy reports to `.ephemeral/` and return the file path to the orchestrator. The orchestrator passes paths — not content — to downstream agents.

#### Common Use Cases

##### Research Notes

```markdown
# .ephemeral/research/dsp-pitch-calculation.md

Investigating how S-DSP calculates pitch from the pitch register...
Sources:

- [link to fullsnes documentation]
- [link to reference implementation]

Findings:

- Pitch register is 14-bit, value represents...
```

##### Debug Artifacts

```
.ephemeral/debug/crackle-repro.spc    # File that reproduces a bug
.ephemeral/debug/waveform-dump.bin     # Raw audio output for analysis
```

##### Draft Documents

```
.ephemeral/drafts/adr-003-draft.md    # ADR draft before promoting to the upstream file decisions
```

#### Cleanup

- Clean up ephemeral files when they're no longer needed.
- Agents should create files here freely but also clean up after themselves.
- The directory can be safely deleted at any time: `rm -rf .ephemeral/*`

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

Adapted from kabaka/spc-player, file .github/skills/ephemeral-files/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
