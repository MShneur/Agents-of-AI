# GROK-EFFICIENCY harness (AoA supporting tools)

Version: 1.1.0. Source mode: [`../../modes/grok-efficiency.md`](../../modes/grok-efficiency.md). No new agent/governor/scheduler. Standard library only. No API key required. No networking, model calls, paid usage, or watcher installation.

## Purpose / entry contract

`harness.py` is a **pre-model event-gating component**, not a complete Grok Bot or API client. The authenticated and source-admitted host supplies a compact JSON event. The gate returns a durable task ID only for new material change. A separate, already-authorized executor may consume it, run the actual task and required verification, then acknowledge success. The harness cannot grant source permissions or infer whether a user authorizes spending, publication, messaging, or merging.

```text
source-admitted event -> ingest -> QUEUED/NO-CHANGE/REFUSED
worker -> claim -> policy + source recheck -> model if authorized
worker -> artifact + acceptance checks -> ack
worker -> failure -> fail
expired lease -> RECOVERY_REQUIRED -> reconcile externally -> recover explicitly
```

## CLI contract (all operations local)

```bash
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite ingest \
  --event-file ./event.json --allow-source permitted-feed
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite claim --lease-seconds 300
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite ack \
  --job-id 1 --lease-token '<token-from-claim>'
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite fail \
  --job-id 1 --lease-token '<token-from-claim>'
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite status
```

`event.json` format:

```json
{"scope":"example-tenant","source":"permitted-feed","subject":"item-1","event_id":"e1","fields":{"price":100,"status":"open"}}
```

`fields` MUST include only material, stable business fields selected by the source adapter, not a whole page with timestamps, markup, tokens or private messages. The event must come from an authorized source and a verified upstream signature/auth check; a CLI `--allow-source` value alone cannot establish those facts. Do not place private data or secrets in event files, repository fixtures or tool output.

`claim` returns a short-lived lease token. Store the token in the executor's protected runtime, not in logs/LLM prompts. `ack` updates the last accepted fingerprint only after the *complete task's* acceptance criteria pass, not merely after an API call returns. Failed tasks do not advance the baseline. A leased job never replays itself after expiry; `RECOVERY_REQUIRED` holds it until an operator/runtime has reconciled whether the external action occurred.

Optional safe replay **after actual reconciliation**:

```bash
python3 tools/grok-efficiency/harness.py --db ./state/grok.sqlite recover \
  --job-id 1 --reconciled-safe-to-replay
```

**Limitation:** `--reconciled-safe-to-replay` is a caller assertion, not a server-verified proof. A real host must enforce this approval and record reconciliation evidence. This tool does not implement durable external effect idempotency or source authentication, and does not automatically invoke Grok.

## Tests and acceptance

```bash
python3 -m unittest discover -s tools/grok-efficiency -p 'test_*.py' -v
```

Included offline positives: new material change queues exactly once; same-subject concurrent jobs serialize; accepted claim updates baseline; new field change queues. Negatives: refused source never queues; event ID duplicate, identical pending content and unchanged accepted content never queue; invalid event rejected; failed work never advances baseline; expired token cannot acknowledge; expired lease does not auto-replay.

For a live installation, require one **real source-admitted changed event**, one **real unchanged/no-model** observation, and one **refused-source** observation. Offline tests do not prove Grok Bot integration or API savings.

## Production adapter requirements (not bundled)

- Source adapter: authenticates ingress, validates permission, normalizes stable business fields, rejects failed fetches.
- Scheduler: existing host-owned event/webhook mechanism only; do not add a new background watcher by default.
- Task executor: owns explicit model-call budget, permission and billing checks, evidence retrieval, task-specific validation, safe effect IDs, and human gates.
- Telemetry: measured requests, prompt-cache hits, reasoning/output tokens, server-side tools, X fetched posts/profiles, latency, accepted-task rate and paid costs if authorized.
- Storage: place SQLite state in an owner-controlled private directory, with file ACL/backup and one permitted tenant scope per authorization boundary; exclude files from public commits.
- Provider control: Grok Bot, chat, xAI API and third-party hosts have different feature exposure. Missing feature is `UNKNOWN`/`UNAVAILABLE`, not simulated.

Sources and compact executable rules: `../../modes/grok-efficiency.md`.