---
name: new-service
description: Scaffolds a new API service with request functions, Zod schemas, URL constants, optional TanStack Query options, and optional MSW mock handlers. Use this skill whenever the user asks to 'add a service', 'create the projects API', 'wire up CRUD for users', or any request implying a new service folder under `app/services/` (`app/services/<layer>/{name}/`) with parsers/types/requests + matching `test/mocks/{name}/` collections.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, gaia-harness-gaia, gaia-harness-gaia
  tier: coding
  category: gaia-harness-gaia
  origin: imported
  source_url: https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/apps/web/.claude/skills/new-service
  source_license: MIT
  source_author: Steven Sacks
---

# New Service

> Discovered in gaia-harness/gaia skill, imported from [gaia-harness/gaia](https://github.com/gaia-harness/gaia/tree/ab81d15d38a4df1cec28d12ed98a2e8324ff8928/apps/web/.claude/skills/new-service) (MIT, by Steven Sacks) and normalised for SkilLab.

## When to use

- Use when the user asks to "add a service", "create the projects API", "wire up CRUD for users", or anything implying a new service folder under `app/services/` (`app/services/<layer>/{name}/`) with parsers/types/requests + matchi.
- Not for: requests outside discovered in gaia-harness/gaia. Say so and suggest a better-suited skill.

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

### new-service

#### Workflow

1. Confirm: name (kebab), endpoints and schema (`name:type` pairs) as free text, then mocks as an `AskUserQuestion` (header `Mocks`): `With mocks` (Recommended) or `Without mocks`.

2. Run from the repo root: `./.gaia/cli/gaia scaffold service <name> --endpoints "..." --schema "..." [--mocks]`. It writes into the domain-layer folder under `app/services/`, found as the one folder there besides `api/`. If it refuses because several folders qualify, ask which one with `AskUserQuestion` (header `Layer`), one option per qualifying folder and no option marked `(Recommended)`, and rerun with `--layer <folder>`. Flags and schema types: `./.gaia/cli/gaia scaffold service --help`.
   The scaffolder writes camelCase mocks. When the layer's `api.ts` passes `stringifyJson` to `create()`, its backend uses other names on the wire: rename the new mocks' keys by Step 5 of `apps/web/.claude/instructions/snake-case-api.md`.
3. Verify: `pnpm typecheck` clean; if `--mocks`, run a single MSW round-trip in a vitest test.
4. Wire the service into the consuming route and page. Which data-loading variant applies is the rule in `apps/web/.claude/the upstream file SKILL.md`; the `new-route` skill scaffolds a route bound to the service. Before wiring by hand, read how an existing service is wired and follow that pattern.

#### Query options

When `@tanstack/react-query` is installed and the service has `get`, the scaffold also writes `queries.ts` (query keys and `queryOptions` factories over the request functions). To add it to an existing service, run `./.gaia/cli/gaia scaffold service <name> --queries-only [--layer <folder>]`; it writes only `queries.ts` and refuses when Query is not installed. Turn Query on with `./.gaia/cli/gaia init configure-data-layer --query true`.

#### A new API domain

A backend with its own base URL or casing needs its own `create()` instance. Ask the backend's casing first with `AskUserQuestion` (header `Casing`): `camelCase` (Recommended) or `snake_case`. Then create `app/services/<new-layer>/api.ts` modelled on the shipped layer's `api.ts`, and scaffold with `--layer <new-layer>`. For a snake_case backend, then follow `apps/web/.claude/instructions/snake-case-api.md`.

For an SDK-client backend (Supabase, Firebase), the Ky layer stays in place for any REST domain. An SDK-backed domain's request functions wrap the SDK's calls instead of `api`, and the data-loading rule applies unchanged.

The `clientLoader` and Query variants suit unauthenticated or cookie-authenticated APIs; a token or secret never goes into the root-loader `ENV`.

#### See

- `wiki/concepts/API Service Pattern.md`, pattern source of truth
- `apps/web/.claude/rules/api-service.md`, quick pointer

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

Adapted from gaia-harness/gaia, file apps/web/.claude/skills/new-service/SKILL.md, at commit ab81d15d38a4. Licence: MIT. Copyright Steven Sacks. See LICENSE.txt or the repo's licenses/ folder.
