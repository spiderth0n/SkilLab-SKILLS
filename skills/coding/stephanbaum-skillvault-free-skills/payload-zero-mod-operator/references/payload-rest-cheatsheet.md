# Payload CMS v2 & v3 REST API Reference

## Authentication Headers

- **API Key (Recommended for Agents):**
  `Authorization: users API-Key <YOUR_KEY>` (replace `users` with custom auth collection slug if applicable)
- **JWT Login:**
  `POST /api/users/login` → `Authorization: JWT <TOKEN>`

## Supported `where` Operators

| Operator | Example JSON |
| :--- | :--- |
| `equals` / `not_equals` | `{"status":{"equals":"published"}}` |
| `contains` / `like` | `{"title":{"contains":"Payload"}}` |
| `in` / `not_in` | `{"category":{"in":["news","guides"]}}` |
| `greater_than` / `less_than` | `{"publishedAt":{"greater_than":"2026-01-01"}}` |
| `exists` | `{"featuredImage":{"exists":true}}` |
| Logical `and` / `or` | `{"or":[{"status":{"equals":"published"}},{"featured":{"equals":true}}]}` |

## Payload v3 Field Selection (`select`)

Pass comma-separated paths to `--select`:
- Include nested field: `title,meta.description` → `select[title]=true&select[meta][description]=true`
- Exclude sensitive/heavy field: `-internalNotes` → `select[internalNotes]=false`

## Localization & Drafts

- `--locale de --fallback-locale en` — Fetch German with English fallback
- `--draft` — Read or save draft versions when collection versioning is enabled
