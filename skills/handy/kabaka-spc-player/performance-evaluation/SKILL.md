---
name: performance-evaluation
description: Profiling methodology, metric collection, bottleneck analysis, and optimization verification. Use when the user needs a profiling methodology, metric collection, bottleneck analysis, and optimization verification.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/performance-evaluation
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Performance Evaluation

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/performance-evaluation) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a profiling methodology, metric collection, bottleneck analysis, and optimization verification.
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

### Performance Evaluation

Use this skill when profiling, analyzing, or optimizing performance. Always measure before and after changes.

#### Methodology

1. **Establish baseline**: collect metrics before any changes.
2. **Identify bottleneck**: profile to find the biggest contributor, not the easiest fix.
3. **Hypothesize**: predict what improvement the fix will yield.
4. **Implement**: apply the targeted fix.
5. **Verify**: re-measure. Confirm improvement and no regressions.
6. **Document**: record the change and measured impact.

#### Key Metrics

##### Load Performance (Core Web Vitals)

- First Contentful Paint (FCP): target < 1.5s.
- Time to Interactive (TTI): target < 3s.
- Largest Contentful Paint (LCP): target < 2.5s.
- Cumulative Layout Shift (CLS): target < 0.1.

##### Runtime Performance

- Audio latency: target < 20ms from user action to sound.
- Frame rate: target 60fps during playback with visualizations.
- DSP emulation throughput: must sustain real-time (32 kHz) on mid-range mobile.
- Memory usage: WASM heap + JS heap should remain bounded during extended playback.

##### Bundle Performance

- Initial bundle size: minimize for fast first load.
- Code splitting: lazy-load features not needed at startup.
- WASM module size: optimize with `-Oz` or equivalent.
- Asset caching: leverage content-hashed filenames for long cache lifetimes.

#### Profiling Tools

- Chrome DevTools Performance tab: CPU profiling, flame charts.
- Chrome DevTools Memory tab: heap snapshots, allocation timeline.
- Lighthouse: automated Core Web Vitals audit.
- `performance.measure()` / `performance.mark()` for custom timing.
- Bundle analyzer (webpack-bundle-analyzer, rollup-plugin-visualizer).

#### Rules

- Never optimize without profiling data.
- Optimize the bottleneck, not the thing you know how to optimize.
- Don't sacrifice readability for micro-optimizations outside hot paths.
- The audio render loop is always a hot path.
- Document why an optimization was applied (not just what).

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

Adapted from kabaka/spc-player, file .github/skills/performance-evaluation/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
