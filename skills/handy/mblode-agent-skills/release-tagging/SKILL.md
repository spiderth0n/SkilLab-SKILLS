---
name: release-tagging
description: Tags a Thistle Commons release and writes its notes. Use when asked to 'tag a release', 'cut a release', or 'what version should this be'.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, mblode-agent-skills, mblode-agent-skills
  tier: handy
  category: mblode-agent-skills
  origin: imported
  source_url: https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/frontier-model-refresh/base/skills/release-tagging
  source_license: MIT
  source_author: 2026 Matthew Blode
---

# Release Tagging

> Imported from mblode/agent-skills skill, imported from [mblode/agent-skills](https://github.com/mblode/agent-skills/tree/63e973e12d9bac2f69f10a7cda2bec2fbd399c5a/skills/agent-skills-creator/evals/fixtures/frontier-model-refresh/base/skills/release-tagging) (MIT, by 2026 Matthew Blode) and normalised for SkilLab.

## When to use

- Use when asked to "tag a release", "cut a release", or "what version should this be".
- Not for: requests outside imported from mblode/agent-skills. Say so and suggest a better-suited skill.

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

### Release Tagging

#### Version rules

- Versions are `MAJOR.MINOR.PATCH`. The library is consumed by the three council portals, which pin `~MINOR`, so a MINOR bump is not picked up automatically and a PATCH bump is.
- A change to a response field in `src/api/v2/` that removes or renames it is MAJOR, even behind a flag. The portals deserialize strictly.
- A new optional response field is MINOR.
- A database migration never ships in a PATCH. The portals deploy patches without a maintenance window.

#### Steps

1. Read the commits since the last tag and classify each one with the rules above. The highest class wins.
2. Run `npm run release:tag -- <version>`. It refuses to run off `main` or with a dirty tree.
3. Write the notes: one line per change a portal team would act on, breaking changes first.
4. It is important to be very careful here. Always think carefully about whether the version number is right, and make sure to double-check everything before you continue.
5. Push the tag. Do not create the release in the hosting UI; the publish workflow does it from the tag.

#### Gotchas

- `release:tag` reads the last tag from `git describe`, so a tag created on a branch that was never merged makes it compute the wrong base. Check `git tag --merged main` if the proposed range looks too short.
- Remember that good release notes are clear, concise, and helpful to the reader.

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

Adapted from mblode/agent-skills, file skills/agent-skills-creator/evals/fixtures/frontier-model-refresh/base/skills/release-tagging/SKILL.md, at commit 63e973e12d9b. Licence: MIT. Copyright 2026 Matthew Blode. See LICENSE.txt or the repo's licenses/ folder.
