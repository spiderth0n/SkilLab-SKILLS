---
name: audit-log
description: Keeps a local, append-only audit log of SkilLab activity (skill executions, routing decisions, heal attempts and outcomes, MalSkill and quarantine verdicts) as redacted JSONL on this machine, with rotation and retention, an optional hash chain you can verify, and query, filter and export (JSON or CSV) for audits. Use when the user wants local audit logs of skill runs, routing or healing, wants to check, query, verify or export those logs, or asks where SkilLab keeps its audit trail.
license: MIT
metadata:
  version: 1.0.0
  tags: sentinel, security, audit, logging, local
  tier: sentinel
  category: security
  origin: original
---

# Audit Log (Local Sentinel Logging)

> Security Sentinel skill. Original work in SkilLab-SKILLS, MIT licence. A logging Sentinel, not a healer: it records what happened and never changes a skill.

## When to use

- Use when the user wants local audit logs of skill runs, routing or healing, wants to check, query, verify or export those logs, or asks where SkilLab keeps its audit trail.
- Not for: diagnosing or patching a failing skill (the Sentinel healers do that), or scanning a skill for malicious intent (MalSkill does that). This skill records their outcomes.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect, for example a retention period or an export format.
- **log_dir**: Optional log folder, if the user overrides the default.

## How to work

1. Work out what the user wants: record an event, see where the log is, query or filter it, verify the hash chain, export it, or change retention.
2. Use the bundled script `scripts/audit_log.py` (standard library only, every OS) or the matching SkilLab-Router command, HTTP endpoint or MCP tool.
   - Record: `python scripts/audit_log.py record --event skill_execution --skill <id> --outcome ok`
   - Where and how much: `python scripts/audit_log.py status`
   - Query: `python scripts/audit_log.py query --event heal_attempt --skill <id> --since 2026-12-01`
   - Verify: `python scripts/audit_log.py verify`
   - Export: `python scripts/audit_log.py export --format csv --out audit.csv`
3. Report the result plainly: where the log lives, how many entries matched, whether the chain verifies, or which file was exported.
4. Never send log entries anywhere. The log stays on this machine; there is no network call and no telemetry.
5. Never edit or delete log entries by hand. Retention removes old rotated files on its own, and `verify` shows any change.
6. End with the user's next options.

## Expert guidance

### What gets logged

- `skill_execution`: a skill ran; outcome ok, healed, degraded, error or blocked.
- `routing_decision`: which skill the router picked for a request, with the intent and status.
- `heal_attempt` and `heal_outcome`: which healer acted, the failure class, the strategy, and whether the retry fixed it.
- `malskill_verdict`: MalSkill's verdict and risk score before a skill runs, including blocks.
- `quarantine`: an operator's Fix it action and what was quarantined.
- `other`: anything else a caller records; the original name is kept in the details.

Each entry has a sequence number, a UTC timestamp, the event, the source (router, hub, cli...), the skill, the outcome, the session, details, and the previous and current hashes.

### Where the log lives

- `$SKILLAB_AUDIT_LOG_DIR` if set, otherwise the per-user data folder:
  - Linux: `~/.local/share/skillab/audit` (or `$XDG_DATA_HOME/skillab/audit`)
  - macOS: `~/Library/Application Support/skillab/audit`
  - Windows: `%LOCALAPPDATA%\skillab\audit`
- `SKILLAB_AUDIT_LOG=off` turns logging off.

### Privacy and safety

- Secrets are redacted before writing: values under keys such as password, token, api_key, secret, authorization or cookie, and token-shaped text (GitHub, OpenAI, Slack, AWS and Google keys, JWTs, bearer headers, private keys, `password=...`).
- Append-only JSONL. Writers take a lock, so concurrent processes keep the chain in order.
- Rotation by size (default 5 MB per file, `SKILLAB_AUDIT_MAX_BYTES`). Retention drops rotated files older than 90 days (`SKILLAB_AUDIT_RETENTION_DAYS`) or beyond 50 MB in total (`SKILLAB_AUDIT_MAX_TOTAL_BYTES`).

### Tamper evidence

- Every entry stores the SHA-256 of the previous entry, so editing, removing or reordering an entry breaks the chain.
- `verify` walks every file and names the first broken sequence number. If retention removed old files, it says the first kept entry does not start the chain.

### Where it runs

- SkilLab-Router records routing decisions, MalSkill checks, skill executions and heal attempts and outcomes in the same local log (on by default, local only; `SKILLAB_AUDIT_LOG=off` turns it off). Query and verify through `skillab-router audit-log`, `GET /v1/audit-log` and `GET /v1/audit-log/verify`, or the MCP tools `audit_log_query` and `audit_log_verify`.
- SkilLab-hub converts, catalogues and lints skills; it does not run skills or heal, so executions and heals are logged by the router.

## Failure modes this skill guards against

- **secrets-in-log**: A token, key or password ends up in the audit log. Redact secret keys and token-shaped text before writing.
- **logs-leave-machine**: Log entries are uploaded or sent to a telemetry service. Keep logs local only; never make a network call.
- **silent-tampering**: An entry is edited or removed and nobody notices. Keep the hash chain and run verify.
- **unbounded-growth**: The log grows without limit. Rotate by size and apply age and total-size retention.
- **hand-edited-log**: Someone "fixes" the log by editing it. Never edit entries; retention and rotation handle cleanup, and verify reports changes.

## Example output

The response follows this shape:

~~~text
Summary: The local audit log has 128 entries and its hash chain verifies.
Log: /home/you/.local/share/skillab/audit/audit.jsonl (local only, no network)
Entries: 128 (routing_decision 40, skill_execution 38, malskill_verdict 38, heal_attempt 6, heal_outcome 6)
Verify: ok, chain intact, last hash 3f2a...
Next options:
1. Show the heal attempts for one skill
2. Export the log as CSV for an audit
3. Change the retention period
~~~

## Next options

End most replies by offering choices like these:

- Show the heal attempts or MalSkill verdicts for one skill.
- Export the log as JSON or CSV for an audit.
- Verify the hash chain again after new runs.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
