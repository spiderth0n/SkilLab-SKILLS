---
name: deep-linking
description: URL routing, state serialization, and shareable deep links for SPC Player. Use when the user needs a uRL routing, state serialization, and shareable deep links for SPC Player.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/deep-linking
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Deep Linking

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/deep-linking) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a uRL routing, state serialization, and shareable deep links for SPC Player.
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

### Deep Linking

Use this skill when implementing URL-based navigation, shareable links, or browser history integration.

#### URL Structure

Design clean, human-readable URLs:

```
/                           → Home / file picker
/play?src=url               → Play SPC from a URL
/play#local:id              → Play SPC from local IndexedDB
/play?src=url&t=30          → Start at 30 seconds
/play?src=url&ch=1,2,5      → Mute all channels except 1, 2, 5
```

- Use query parameters for shareable state (source URL, start time).
- Use hash fragments for local-only state (IndexedDB references).
- Keep URLs short and readable.

#### State Serialization

Encode playback state in the URL so links can reproduce a specific configuration:

| Parameter | Type   | Description                            |
| --------- | ------ | -------------------------------------- |
| `src`     | URL    | Remote SPC file URL                    |
| `t`       | number | Start time in seconds                  |
| `ch`      | string | Active channels (comma-separated: 1-8) |
| `vol`     | number | Volume (0-100)                         |
| `speed`   | number | Playback speed (percentage)            |

##### Rules

- Only include parameters that differ from defaults.
- URL-encode special characters properly.
- Validate all parameters from URLs — they are untrusted user input.
- Reject malformed or suspicious URLs.

#### History API

```typescript
// Push state when user navigates
history.pushState({ src, time }, '', buildUrl(state));

// Handle back/forward
window.addEventListener('popstate', (e) => {
  if (e.state) {
    loadState(e.state);
  }
});
```

- Push state on meaningful navigation events (load new file, not on every time update).
- Replace state for minor changes (volume, seek position on pause).

#### Initial Load

On page load:

1. Parse the URL for parameters.
2. Validate all parameters.
3. If `src` is present, fetch and play the SPC file.
4. If no parameters, show the file picker / home screen.

#### Security

- Never auto-fetch arbitrary URLs without user consent or CORS validation.
- Sanitize all URL parameters before use.
- Do not include sensitive data in URLs.
- Validate that `src` URLs point to expected domains or are user-confirmed.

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

Adapted from kabaka/spc-player, file .github/skills/deep-linking/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
