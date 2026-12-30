---
name: otel
description: OpenTelemetry client-side instrumentation — spans, metrics, semantic conventions for browser observability. Use when the user needs a openTelemetry client-side instrumentation — spans, metrics, semantic conventions for browser observability.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/otel
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Otel

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/otel) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a openTelemetry client-side instrumentation — spans, metrics, semantic conventions for browser observability.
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

### OpenTelemetry (Client-Side)

Use this skill when adding observability, performance tracing, or metrics to the SPC Player.

#### Overview

OpenTelemetry (OTel) provides a vendor-neutral standard for traces and metrics. For a client-side app, this means:

- **Traces**: track user interactions, file loading, audio pipeline setup.
- **Metrics**: playback duration, export times, error rates.
- **No logs export**: client-side OTel focuses on traces and metrics, not log shipping.

#### Setup

```typescript
import { WebTracerProvider } from '@opentelemetry/sdk-trace-web';
import { SimpleSpanProcessor } from '@opentelemetry/sdk-trace-base';
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-http';
import { ZoneContextManager } from '@opentelemetry/context-zone';

const provider = new WebTracerProvider();
provider.addSpanProcessor(
  new SimpleSpanProcessor(new OTLPTraceExporter({ url: '/v1/traces' })),
);
provider.register({ contextManager: new ZoneContextManager() });

const tracer = provider.getTracer('spc-player');
```

#### What to Instrument

| Operation          | Span Name            | Key Attributes                     |
| ------------------ | -------------------- | ---------------------------------- |
| Load SPC file      | `spc.file.load`      | `file.size`, `file.name`           |
| Parse metadata     | `spc.metadata.parse` | `spc.format` (id666/xid6)          |
| Init audio context | `audio.context.init` | `audio.sample_rate`                |
| Start playback     | `spc.playback.start` | `spc.game`, `spc.title`            |
| Export audio       | `spc.export`         | `export.format`, `export.duration` |
| WASM init          | `wasm.init`          | `wasm.module_size`                 |

#### Semantic Conventions

Follow OTel semantic conventions where they exist. For SPC-specific attributes, prefix with `spc.`:

- `spc.file.size` — SPC file size in bytes
- `spc.game` — game title from metadata
- `spc.title` — track title from metadata
- `spc.channels.active` — number of active channels

#### Metrics

Use the Metrics API for counters and histograms:

```typescript
const meter = provider.getMeter('spc-player');
const playCount = meter.createCounter('spc.play.count');
const loadDuration = meter.createHistogram('spc.file.load.duration', {
  unit: 'ms',
});
```

#### Privacy

- Never include PII in spans or metrics.
- Don't trace file contents or full file paths.
- OTel data should be aggregated, not per-user.
- If no backend is configured, OTel should be a no-op (no errors, no network requests).

#### Performance Impact

- Use `BatchSpanProcessor` in production (not `SimpleSpanProcessor`) to reduce overhead.
- Sampling: use a fixed-rate sampler (e.g., 10%) if traffic is high.
- OTel should never impact playback performance. If it does, reduce instrumentation.

#### Development Mode

- In development, log spans to the console for debugging.
- Use `ConsoleSpanExporter` for local testing.
- Make OTel opt-in or configurable via settings.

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

Adapted from kabaka/spc-player, file .github/skills/otel/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
