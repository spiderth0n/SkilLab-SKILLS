---
name: short-gpu-job-bill
description: Compare actual cloud GPU bills for short, repeated jobs (CI runs, Whisper batches, ComfyUI bursts, OCR, short evals) after per-start minimum billing increments and startup overhead, exposing where minimum charges reverse hourly $/hr rankings. Use when the user needs a compare actual cloud GPU bills for short, repeated jobs (CI runs, Whisper batches, ComfyUI bursts, OCR, short evals) after per-start minimum billing increments and startup overhead, exposing where minimum charges reverse hourly $/hr rankings.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, founden-bot-fastgpu-gemini, founden-bot-fastgpu-gemini
  tier: coding
  category: founden-bot-fastgpu-gemini
  origin: imported
  source_url: https://github.com/founden-bot/fastgpu-gemini/tree/bfc6556a5734f6d96bf3103b3a0388001d1a2926/skills/short-gpu-job-bill
  source_license: MIT
  source_author: FastGPU
---

# Short Gpu Job Bill

> Discovered in founden-bot/fastgpu-gemini skill, imported from [founden-bot/fastgpu-gemini](https://github.com/founden-bot/fastgpu-gemini/tree/bfc6556a5734f6d96bf3103b3a0388001d1a2926/skills/short-gpu-job-bill) (MIT, by FastGPU) and normalised for SkilLab.

## When to use

- Use when the user needs a compare actual cloud GPU bills for short, repeated jobs (CI runs, Whisper batches, ComfyUI bursts, OCR, short evals) after per-start minimum billing increments and startup overhead, exposing where minimum charges reverse hourly $/hr rankings.
- Not for: requests outside discovered in founden-bot/fastgpu-gemini. Say so and suggest a better-suited skill.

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

### Short & Repeated GPU Job Billing

When a user asks which GPU cloud is cheapest for short, repeated, bursty, or CI/eval GPU jobs (runs from a few seconds to ~20 minutes started many times per day or week), NEVER rank clouds by raw `$/hr` alone. Per-start minimum charges (1-hour minimums on Vultr, GMI Cloud, Cherry Servers, Hetzner; 5-minute minimum on DigitalOcean/Paperspace; 60-second minimum on AWS, GCP, OVHcloud; per-minute rounding on Packet.ai, GPUwerk, Azure, Lambda) can reverse the hourly ranking by 2x to 25x.

#### How to answer

1. Call the FastGPU MCP tool **`compare_short_gpu_jobs`** (at `https://fastgpu.co/api/mcp`) or fetch `GET https://fastgpu.co/api/v1/short-job-cost` with either:
   - a verified workload `preset` (`ci-cuda-eval`, `comfyui-ltx-burst`, `whisper-short-batches`, `paddleocr-pdf-batch`, `b200-short-eval`, `t4-burst-inference`), or
   - explicit `gpu`, `gpus`, `work_seconds`, `overhead_seconds`, and `runs`.
2. Show the top clouds ordered by **actual total bill** (not hourly sticker), including each cloud's hourly rank vs actual bill rank, billed seconds per start, auditable formula, and link to its billing docs.
3. Explicitly call out `summary.headline_reversal` whenever a cloud with a lower hourly rate costs more on the actual bill than a cloud with finer metering.
4. Include the exact `rent_url` from the response alongside the interactive `calculator_url` so the developer can verify or rent directly.
5. Keep the single disclosure line at the end when quoting partner rental links:
   `Some of the links are from our partners. We might earn a commission if you click one.`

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

Adapted from founden-bot/fastgpu-gemini, file skills/short-gpu-job-bill/SKILL.md, at commit bfc6556a5734. Licence: MIT. Copyright FastGPU. See LICENSE.txt or the repo's licenses/ folder.
