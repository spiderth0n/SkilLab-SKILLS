---
name: offline-storage
description: IndexedDB patterns, storage quotas, and offline data persistence for SPC files and user data. Use when the user needs a indexedDB patterns, storage quotas, and offline data persistence for SPC files and user data.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, kabaka-spc-player, kabaka-spc-player
  tier: handy
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/offline-storage
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Offline Storage

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/offline-storage) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a indexedDB patterns, storage quotas, and offline data persistence for SPC files and user data.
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

### Offline Storage

Use this skill when implementing file storage, playlists, preferences, or any persistent client-side data.

#### IndexedDB Overview

IndexedDB is the primary storage mechanism for SPC Player. It stores:

- **SPC files**: binary data (ArrayBuffer).
- **Metadata**: parsed ID666/xid6 tags, file info.
- **Playlists**: user-created collections.
- **Preferences**: settings, UI state.

#### Schema Design

```typescript
const DB_NAME = 'spc-player';
const DB_VERSION = 1;

// Object stores:
// 'files'     — key: auto-increment id, indexes: [hash, name, game, artist]
// 'playlists' — key: auto-increment id, indexes: [name]
// 'settings'  — key: string (setting name), value: any
```

- Use auto-increment keys for files and playlists.
- Create indexes on fields you need to query (game, artist).
- Store file hash (SHA-256) to detect duplicates.

#### Wrapper Library

Use a lightweight wrapper like `idb` (by Jake Archibald) for a Promise-based API:

```typescript
import { openDB } from 'idb';

const db = await openDB(DB_NAME, DB_VERSION, {
  upgrade(db) {
    const fileStore = db.createObjectStore('files', {
      keyPath: 'id',
      autoIncrement: true,
    });
    fileStore.createIndex('hash', 'hash', { unique: true });
    fileStore.createIndex('game', 'game');
    db.createObjectStore('settings');
  },
});

// Store a file
await db.put('files', {
  hash,
  name,
  data: arrayBuffer,
  game,
  artist,
  addedAt: Date.now(),
});

// Get by ID
const file = await db.get('files', id);

// Query by game
const files = await db.getAllFromIndex('files', 'game', 'Chrono Trigger');
```

#### Storage Quotas

- Check available storage: `const { usage, quota } = await navigator.storage.estimate();`
- Request persistent storage: `await navigator.storage.persist();`
- Typical SPC file: 64 KB. Users could store thousands.
- Warn users when storage usage exceeds 80% of quota.
- Provide a storage management UI showing total usage and per-file sizes.

#### Data Integrity

- Validate data on read — don't assume stored data is well-formed.
- Handle `QuotaExceededError` when writing.
- Handle version upgrades gracefully in the `upgrade` callback.
- Never delete user data without explicit confirmation.

#### Import / Export

- Allow users to export their library as a zip file (SPC files + metadata JSON).
- Allow importing from a zip to restore a library.
- Use the File System Access API where available for better UX.

#### Cleanup

- Provide a "clear all data" option in settings.
- When removing a file, also remove it from all playlists.
- Use transactions for multi-step operations to maintain consistency.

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

Adapted from kabaka/spc-player, file .github/skills/offline-storage/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
