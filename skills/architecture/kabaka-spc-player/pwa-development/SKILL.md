---
name: pwa-development
description: Progressive Web App development — manifest, service worker lifecycle, install prompts, and offline-first architecture. Use when the user needs a progressive Web App development — manifest, service worker lifecycle, install prompts, and offline-first architecture.
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, kabaka-spc-player, kabaka-spc-player
  tier: architecture
  category: kabaka-spc-player
  origin: imported
  source_url: https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/pwa-development
  source_license: MIT
  source_author: Kyle Johnson <me@kyle.engineer>
---

# Pwa Development

> Discovered in kabaka/spc-player skill, imported from [kabaka/spc-player](https://github.com/kabaka/spc-player/tree/daff67b8c80a5a5b114f6a66796fddc91c18812a/.github/skills/pwa-development) (MIT, by Kyle Johnson <me@kyle.engineer>) and normalised for SkilLab.

## When to use

- Use when the user needs a progressive Web App development — manifest, service worker lifecycle, install prompts, and offline-first architecture.
- Not for: requests outside discovered in kabaka/spc-player. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### PWA Development

Use this skill when implementing service worker, manifest, install experience, or offline capabilities.

#### Web App Manifest

```json
{
  "name": "SPC Player",
  "short_name": "SPC Player",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#000000",
  "theme_color": "#1a1a2e",
  "icons": [
    { "src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png" },
    {
      "src": "/icons/icon-maskable-512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "maskable"
    }
  ],
  "file_handlers": [{ "action": "/", "accept": { "audio/x-spc": [".spc"] } }],
  "share_target": {
    "action": "/share",
    "method": "POST",
    "enctype": "multipart/form-data",
    "params": {
      "files": [{ "name": "spc", "accept": [".spc", "audio/x-spc"] }]
    }
  }
}
```

- Include both regular and maskable icons.
- `file_handlers` enables "Open with SPC Player" on supported platforms.
- `share_target` enables receiving shared SPC files.

#### Service Worker Lifecycle

1. **Install**: cache app shell (HTML, CSS, JS, WASM).
2. **Activate**: clean up old caches.
3. **Fetch**: serve from cache, fall back to network.

```typescript
// Use workbox or manual SW. Key events:
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open('v1').then((cache) => cache.addAll(APP_SHELL)));
  self.skipWaiting(); // Activate immediately
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys.filter((k) => k !== 'v1').map((k) => caches.delete(k)),
        ),
      ),
  );
  self.clients.claim();
});
```

#### Caching Strategy

- **App shell** (HTML, CSS, JS, WASM): cache-first. Update in background.
- **SPC files**: stored in IndexedDB, not service worker cache.
- **User data**: IndexedDB only.
- Use versioned cache names for cache busting on deploy.

#### Install Prompt

```typescript
let deferredPrompt: BeforeInstallPromptEvent | null = null;

window.addEventListener('beforeinstallprompt', (e) => {
  e.preventDefault();
  deferredPrompt = e;
  showInstallButton();
});

async function installApp() {
  if (!deferredPrompt) return;
  deferredPrompt.prompt();
  const result = await deferredPrompt.userChoice;
  deferredPrompt = null;
}
```

- Don't prompt immediately. Wait for user engagement.
- Show install button only when the prompt is available.
- Track install outcome for analytics.

#### Update Flow

- Check for SW updates on page load and periodically.
- When update is found, show an in-app notification: "Update available. Refresh to apply."
- Never force-reload the page. Let the user choose when to update.

#### Offline Indicators

- Use `navigator.onLine` and `online`/`offline` events to detect connectivity.
- Show a subtle offline indicator in the UI.
- All core playback features must work offline.

## Failure modes this skill guards against

- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Design: <the main deliverable, following the workflow above>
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

Adapted from kabaka/spc-player, file .github/skills/pwa-development/SKILL.md, at commit daff67b8c80a. Licence: MIT. Copyright Kyle Johnson <me@kyle.engineer>. See LICENSE.txt or the repo's licenses/ folder.
