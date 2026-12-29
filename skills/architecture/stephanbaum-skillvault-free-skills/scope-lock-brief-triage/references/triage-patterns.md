# Triage Routing Patterns (EN / DE)

Use only the pattern that fits the input — never stack extra templates unnecessarily.

## 1. Bug / Production Incident Mixed with Refactors
- **Primary Goal:** Always isolate the active revenue/data/outage bug first.
- **Explicitly Deferred:** Migrations, auth swaps, visual refactors, marketing copy.
- **Missing Facts:** Exact error log, reproduction step, affected environment.

## 2. Overloaded Multi-Feature Request
- **Primary Goal:** Smallest shippable slice that validates the core user outcome.
- **Explicitly Deferred:** Secondary dashboards, edge-case polish, future integrations.
- **Success Check:** One testable behavior (not *"make it better"*).

## 3. Long Slack / Meeting Thread Compression
- **Facts:** Only what was directly stated in the text.
- **Decisions:** Only items explicitly agreed (flag tentative opinions as *Open*).
- **Open Questions:** Unresolved trade-offs + owner (if mentioned, else `Unassigned`).

## 4. German / EN-DE Brief Example
Input: *"Unser Checkout-Webhook verliert manchmal Events, wir sollten eigentlich auch den Login umbauen und schreib noch kurz einen Launch-Post."*
- **Primary Goal:** Ursache der verlorenen Checkout-Webhooks finden und minimal beheben.
- **Explicitly Deferred:** Login-Umbau (hohes Risiko), Launch-Post (nicht zeitkritisch).
- **One-Question Unblocker:** *"Soll ich zuerst die Webhook-Logs/Handler prüfen (Standard), oder hast du einen konkreten CI-Fehler?"*
