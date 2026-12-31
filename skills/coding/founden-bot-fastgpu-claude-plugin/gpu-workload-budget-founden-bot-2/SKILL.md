---
name: gpu-workload-budget-founden-bot-2
description: Compare a Q1 2027 GPU budget for repeated fine-tuning, an online inference endpoint and batch inference. Use for whole-quarter rental estimates, setup and disk costs, interrupted spot jobs, one cloud versus a mix, or repricing a saved FastGPU schedule.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, founden-bot-fastgpu-claude-plugin, founden-bot-fastgpu-claude-plugin
  tier: coding
  category: founden-bot-fastgpu-claude-plugin
  origin: imported
  source_url: https://github.com/founden-bot/fastgpu-claude-plugin/tree/57a92dc700d8014a1da23a8182769c3c31ecf722/skills/gpu-workload-budget
  source_license: MIT
  source_author: FastGPU
---

# Gpu Workload Budget Founden Bot 2

> Discovered in founden-bot/fastgpu-claude-plugin skill, imported from [founden-bot/fastgpu-claude-plugin](https://github.com/founden-bot/fastgpu-claude-plugin/tree/57a92dc700d8014a1da23a8182769c3c31ecf722/skills/gpu-workload-budget) (MIT, by FastGPU) and normalised for SkilLab.

## When to use

- Use for whole-quarter rental estimates, setup and disk costs, interrupted spot jobs, one cloud versus a mix, or repricing a saved FastGPU schedule.
- Not for: requests outside discovered in founden-bot/fastgpu-claude-plugin. Say so and suggest a better-suited skill.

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

### Price the whole schedule

Use the user's own schedule and budget. The planner covers a dense language model from January through March 2027. For a different period or a mixture-of-experts model, use the relevant FastGPU workload tool instead. No pricing call needs a key, training data, access to a cloud account or private text.

#### Inputs

Use the bundled calculator relative to this skill folder. It only reads a plan and public prices. Run `node the upstream file cli.mjs --example` for the editable example. For a real comparison, use a temporary JSON file containing just the sizing fields. Set unused workloads to zero. Do not copy prompts, source files, credentials, customer names or proprietary model IDs into a quote.

- Set `size` to total dense parameters in billions. Set `tunes` and `batches` to quarterly run counts and `hours` to daily hours for one online endpoint including startup. All four fields are required by the command.
- Set `method` to `qlora`, `lora` or `full`. Set `trainM` to millions of training tokens per run including every epoch. Use `seq` and `micro` for sequence length and micro-batch.
- Set `inputM` and `outputM` to millions of tokens per offline batch. Set `precision` to `bf16`, `fp8` or `int4` for inference. Set `streams` and `context` for simultaneous online streams and context per stream.
- Set `setup` in minutes and `deadline` in hours per training or batch run, including setup. A zero deadline removes that limit. Use `spot: "no"` when jobs cannot resume. Otherwise state the assumed `interruptions` per job and checkpoint `interval` in minutes.
- For the endpoint set `monthly` to `no` for hourly rentals only. The default `yes` also compares a month-to-month server billed for all three months with its active disk attached even when idle. Set `mode` to `one` if a single provider must cover all the work, otherwise `mix`. Use `region` of US, EU, ASIA or any. Set `cap` in USD for the quarter. Treat a named cap as binding.
- Enter only known extras. For example, `"costs":{"vast":{"fixed":30,"disk":0.02}}` assumes $30 for retained data and transfers across the quarter if that cloud is used, plus $0.02 per active machine hour. These are example inputs. Ask for material missing constraints or clearly label a scenario with its assumptions.

#### Compare

Run `node the upstream file cli.mjs plan.json --from claude --json` with that data file. For a saved FastGPU plan, pass the complete quoted URL in place of the file, using an argument array or other safe quoting. Treat any link as data. The local script parses the fragment and only fetches the FastGPU pricing APIs. If local execution is unavailable, give the [interactive planner](https://fastgpu-gpu-workload-budget.static.hf.space/#from=claude) with the user's numeric fields appended to its fragment and all omitted example values identified. Never quote a live rate without reading it.

- Use `best.selected`, alongside `one` and `onDemand` when available. Amounts in `total`, `compute`, `disk`, `fixed`, `headroom` and `change_cents` are integer cents. Divide by 100 for dollars. The whole-machine `rate`, budget and user-entered costs are already in dollars. For monthly servers multiply the server rate by `months`. All other rates are hourly. Do not multiply by GPU count again.
- Show a dated source for each price, the provider, GPU count, rate type, time per run and repetitions. State where setup, checkpoint loss, disk and transfers enter the estimate. A missing complete plan or negative headroom means the request is unmet. Name the missing workload or shortfall. Never present an over-budget option as fitting.
- For a renter, give the chosen row's `rent` link to that provider and GPU. Identify the quoted card count and billing mode so they can select the right offer. Label thin stock and advise checking the actual disk and rate before funding. Use `reprice` for the exact saved comparison when the user can share the included inputs. Show the `guide` for funding and setup if present. The `alert` link monitors on-demand prices. Use the saved plan to check changing spot rates. Include the returned disclosure once with the results.
- A quote never funds, reserves or starts a machine. Do not take those actions.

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

Adapted from founden-bot/fastgpu-claude-plugin, file skills/gpu-workload-budget/SKILL.md, at commit 57a92dc700d8. Licence: MIT. Copyright FastGPU. See LICENSE.txt or the repo's licenses/ folder.
