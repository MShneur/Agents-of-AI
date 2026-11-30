# GROK-EFFICIENCY harness (AoA supporting tools)

Version: 1.2.1. Source mode: [`../../modes/grok-efficiency.md`](../../modes/grok-efficiency.md). No new agent/governor/scheduler. Standard library only. No API key required. No networking, model calls, paid usage, or watcher installation.

## Purpose / entry contract

`harness.py` is a **pre-model event-gating component**, not a complete Grok Bot or API client. The authenticated and source-admitted host supplies a compact JSON event. The gate returns a durable task ID only for new material change. A separate, already-authorized executor may consume it, run the actual task and required verification, then acknowledge success. The harness cannot grant source permissions or infer whether a user authorizes spending, publication, messaging, or merging.

```text
source-admitted event -> ingest -> QUEUED/NO-CHANGE/REFUSED
worker -> claim -> policy + source recheck -> model if authorized
worker -> artifact + acceptance checks -> ack
worker -> failure -> fail
expired lease -> RECOVERY_REQUIRED -> reconcile externally -> recover explicitly
```

## Offline model route selection (v1.2)

`model_router.py` is the second, independent half of this harness. It decides which already-authorized route to **propose**, without connecting to Cursor, calling Grok, starting an AI swarm, touching credentials or spending quota. Upstream `harness.py` remains the event gate.

```bash
python3 tools/grok-efficiency/model_router.py --task-file task.json --manifest-file routes.json
python3 -m unittest discover -s tools/grok-efficiency -p 'test_*.py' -v
```

Sample `task.json` (synthetic):

```json
{"task_id":"example-1","runtime_surface":"grok_bot","difficulty":"medium","data_class":"public","quality_floor":0.88,"required_capabilities":["code"],"external_egress_authorized":true,"weekly_pool_authorized":false,"paid_credit_authorized":false}
```

Sample `routes.json` (INTENTIONALLY INELIGIBLE; host must supply real current capability/price/quota/quality attestations):

```json
{"routes":[{"id":"sample-free-route","surface":"free_swarm","billing_class":"zero_cost","available":false,"owner_authorized":false,"verified_until":"2000-01-01T00:00:00Z","runtime_surfaces":["grok_bot"],"capabilities":["code"],"approved_data_classes":["public"],"evaluated":false,"quality_score":0,"quota_remaining":0,"no_out_of_pocket":false,"host_dispatch_guard":false,"hard_credit_cap":false}]}
```

Inputs MUST be generated and protected by the owning authenticated host. A claimed `no_out_of_pocket`, `quality_score`, or `available` flag in arbitrary JSON is not evidence. The existing host's free-model router must revalidate model eligibility, data-egress permission, actual quota and a hard no-charge boundary immediately before dispatch. The selector does not perform this runtime attestation itself; `ROUTE_PROPOSED` means **not yet executed**.

**Priority:** allowlisted deterministic code, one verified quality-qualified free-swarm route, hard-capped included credit, then downstream Cursor Auto **Cost** when actually supported and included-pool usage authorized; paid routes only after an independent explicit spend grant. Auto **Balance** and **Intelligence** may select third-party billable models. Do not assume Cursor Auto is available on every plan, or attempt to select Grok Bot's internal model. SDK `auto-smart` and `optimize_for` are only proposals; first verify actual SDK/model exposure and plan pricing.

Within the same no-cost tier, **low/medium** tasks choose the lowest verified quality score that still meets the floor (cheapest adequate model). **High** difficulty chooses the highest verified score. String-typed `capabilities`, `runtime_surfaces`, or `approved_data_classes` are invalid manifests, not implicit character lists.

For ordinary work route to **one eligible free worker**, not every model in a swarm. Provider-wide expansion applies only when explicitly requested; expensive/high-risk work retains sufficient model capability, tests, independent checks, and protected human gates. Never route private content to an external provider without explicit host egress approval. Provider failures, missing quotas, or unknown pricing HOLD rather than auto-fallback to prepaid.

Official sources (verified 2026-11-30): https://cursor.com/docs/models-and-pricing ; https://cursor.com/docs/cursor-router ; https://docs.x.ai/grok-bot/faq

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

`claim` returns a short-lived lease token. Store the token in the executor's protected runtime, not in logs/LLM prompts. `ack` updates the last accepted fingerprint only after the *complete task's* acceptance criteria pass, not merely after an API call returns. Failed tasks do not advance the baseline. A leased job never replays itself after expiry; `claim` reports `RECOVERY_REQUIRED` for expired leases *before* claiming other subjects, so a busy queue cannot hide reconciliation. Recover only after an operator/runtime has reconciled whether the external action occurred.

`event_id` is unique per `(scope, source, event_id)` for the life of the database, including after `fail`. Retry the same material change with a new `event_id`. CLI errors print `error_type` and a short `error` message; they never print lease tokens.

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

Included offline positives: new material change queues exactly once; same-subject concurrent jobs serialize; accepted claim updates baseline; new field change queues; high-difficulty routing prefers the best no-cost score. Negatives: refused source never queues; event ID duplicate, identical pending content and unchanged accepted content never queue; invalid event rejected; failed work never advances baseline and cannot reuse the same event_id; expired token cannot acknowledge; expired lease does not auto-replay and is reported before other pending subjects; string allow-lists and string capability fields are rejected.

For a live installation, require one **real source-admitted changed event**, one **real unchanged/no-model** observation, and one **refused-source** observation. Offline tests do not prove Grok Bot integration or API savings.

## Production adapter requirements (not bundled)

- Source adapter: authenticates ingress, validates permission, normalizes stable business fields, rejects failed fetches.
- Scheduler: existing host-owned event/webhook mechanism only; do not add a new background watcher by default.
- Task executor: owns explicit model-call budget, permission and billing checks, evidence retrieval, task-specific validation, safe effect IDs, and human gates.
- Telemetry: measured requests, prompt-cache hits, reasoning/output tokens, server-side tools, X fetched posts/profiles, latency, accepted-task rate and paid costs if authorized.
- Storage: place SQLite state in an owner-controlled private directory, with file ACL/backup and one permitted tenant scope per authorization boundary; exclude files from public commits.
- Provider control: Grok Bot, chat, xAI API and third-party hosts have different feature exposure. Missing feature is `UNKNOWN`/`UNAVAILABLE`, not simulated.

Sources and compact executable rules: `../../modes/grok-efficiency.md`.