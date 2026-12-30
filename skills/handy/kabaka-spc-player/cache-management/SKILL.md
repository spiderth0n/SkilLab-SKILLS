---
name: cache-management
description: Cache busting strategies, versioned assets, and stale-while-revalidate patterns for PWA caching. Use when the user needs a cache busting strategies, versioned assets, and stale-while-revalidate patterns for PWA caching.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/cache-management
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Cache Management

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/cache-management) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a cache busting strategies, versioned assets, and stale-while-revalidate patterns for PWA caching.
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

### Cache Management

Use this skill when implementing caching strategies for the service worker or managing asset versioning.

#### Cache Strategy by Resource Type

| Resource         | Strategy                               | Rationale                            |
| ---------------- | -------------------------------------- | ------------------------------------ |
| App shell (HTML) | Network-first, cache fallback          | Ensures fresh content, works offline |
| JS/CSS bundles   | Cache-first (content-hashed filenames) | Immutable once deployed              |
| WASM modules     | Cache-first (content-hashed)           | Large, rarely changes                |
| Icons/images     | Cache-first                            | Static assets                        |
| Fonts            | Cache-first, long expiry               | Rarely change                        |

#### Content-Hashed Filenames

Build tools (Vite, webpack) produce filenames like `app.a1b2c3d4.js`. These are safe to cache indefinitely because the filename changes when the content changes.

- `index.html` is the only file that should NOT be content-hashed (it's the entry point).
- The service worker file itself should not be cached aggressively.

#### Stale-While-Revalidate

Serve from cache immediately, then fetch a fresh copy in the background for next time.

```typescript
self.addEventListener('fetch', (e) => {
  e.respondWith(
    caches.open('dynamic').then(async (cache) => {
      const cached = await cache.match(e.request);
      const fetchPromise = fetch(e.request).then((response) => {
        cache.put(e.request, response.clone());
        return response;
      });
      return cached || fetchPromise;
    }),
  );
});
```

Good for resources that change occasionally but stale data is acceptable.

#### Cache Versioning

- Use a version string in cache names: `app-shell-v2`, `app-shell-v3`.
- On activate, delete all caches that don't match the current version.
- Increment version on each deploy.

#### Storage Quotas

- Browsers limit storage per origin (varies: ~50MB to several GB).
- Use `navigator.storage.estimate()` to check usage and quota.
- Request persistent storage: `navigator.storage.persist()` — prevents eviction.
- Monitor storage and warn users if approaching limits.

#### Precaching

Cache critical resources during install:

```typescript
const PRECACHE = [
  '/',
  '/index.html',
  '/app.js', // use actual hashed names
  '/app.css',
  '/spc-engine.wasm',
];
```

Keep the precache list short. Only include resources needed for the app to function offline.

#### Cache Invalidation Rules

- Never cache API responses or dynamic data in the service worker cache.
- SPC files go in IndexedDB, not the cache API.
- Clear old caches promptly in the activate handler.
- If a cached resource fails to load (corrupted), delete it and refetch.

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

Adapted from kabaka/spc-player, file .github/skills/cache-management/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
