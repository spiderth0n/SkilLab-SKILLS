---
name: full-stack-development
description: 'Builds features end to end across database, API and UI: schema and migrations, typed API contracts, frontend components and state, auth, validation, tests at each layer, and deployment notes. Use when the user wants a feature built or debugged across frontend, backend and database together.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, fullstack, fullstack, api, frontend, database
  tier: coding
  category: fullstack
  origin: original
---

# Full-Stack Development

> Full-stack skill. Original work in SkilLab-SKILLS, MIT licence. Flagship template: copy its structure when writing new skills.

## When to use

- Use when the user wants a feature built or debugged across frontend, backend and database.
- Not for: requests outside full-stack. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the feature as a user story with acceptance criteria; confirm the stack from the repo.
2. Design the data change first: schema, migration, indexes.
3. Define the API contract (route, request, response, errors) and validate input on the server.
4. Build the UI against the contract: loading, empty, error and success states; accessibility basics.
5. Add tests per layer (migration or model, API, component or end-to-end) and run them.
6. Summarise the vertical slice, how to run it, and next options.

## Expert guidance

### Vertical-slice order

1. **Data**: migration plus model. Reversible migrations; index the columns you filter on.
2. **API**: one route at a time, typed request/response (Zod, Pydantic, DTOs), consistent error shape {"error": {"code", "message"}}.
3. **UI**: component plus data hook; handle loading, empty, error and success states.
4. **Auth**: check permissions on the server for every mutation; the UI only hides buttons.
5. **Tests**: model or repository test, API test, one end-to-end happy path.

### Contract example

~~~text
POST /api/projects
request:  {"name": "string 1-80 chars", "visibility": "private|team"}
201:      {"id": "uuid", "name": "...", "visibility": "...", "createdAt": "ISO-8601"}
400:      {"error": {"code": "validation", "message": "name is required"}}
403:      {"error": {"code": "forbidden", "message": "..."}}
~~~

### Stack-specific notes

| Stack | Data | API | UI | Tests |
| --- | --- | --- | --- | --- |
| Next.js + Prisma | prisma migrate | route handlers + Zod | React server/client components | Vitest + Playwright |
| Django + React | Django migrations | DRF serializers | React + TanStack Query | pytest-django + Playwright |
| Spring Boot + Angular | Flyway | @RestController + Bean Validation | Angular services | JUnit + Cypress |

### Edge cases

- Optimistic UI updates need rollback on error.
- Pagination: cursor-based for feeds, offset for admin tables.
- Time zones: store UTC, render in the user's zone.
- File uploads: signed URLs, size limits and content-type checks on the server.

## Failure modes this skill guards against

- **client-only-auth**: Permissions are enforced only in the UI. Check authorisation on the server for every mutation.
- **contract-drift**: Frontend and backend disagree on field names or types. Define the contract first and share types or schemas.
- **missing-states**: UI ignores loading, empty or error states. Implement and test all four states.
- **untested-code**: Layers ship without tests. Add at least one test per layer and give run commands.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.

## Example output

The response follows this shape:

~~~text
Summary: Added "create project" end to end: migration, POST /api/projects with Zod validation, a form with all four states, and tests at each layer.
Code: prisma/migrations/2026..._projects, app/api/projects/route.ts, components/NewProjectForm.tsx
Verification:
- npx prisma migrate dev && npm test  (API and component tests pass)
- npx playwright test e2e/projects.spec.ts  (1 passed)
Assumptions: Next.js 14 App Router with Prisma and Postgres.
Next options:
1. Add edit and delete
2. Add role-based permissions
3. Write the deployment checklist
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
