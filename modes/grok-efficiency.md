---
id: grok-efficiency
type: mode
purpose: Optimize Grok task throughput per accepted result without weakening evidence, correctness, permissions, or recoverability.
mode_family: execution-efficiency
default_persona: provenance
default_agents: [showrunner]
default_techniques: [retrieval-precision-gate, observation-masking, single-dispatch-operator]
interaction_style: artifact-first
planning_depth: adaptive
confidence: PRACTICED
version: "1.3"
tags: [grok, xai, efficiency, harness, caching, event-driven, quality, cost]
compatible_with: [grok-bot, grok-chat, xai-api, third-party-grok-host]
---

# GROK-EFFICIENCY / 1.3 — AI runtime mode

```yaml
activation: "Load modes/grok-efficiency.md; apply only verified capabilities."
owner: Agents-of-AI/modes
composition: agents/showrunner.md
code: [tools/grok-efficiency/harness.py, tools/grok-efficiency/model_router.py]
status: IMPLEMENTED_OFFLINE_GATE; API_HOST_NOT_TESTED
as_of: 2026-11-30
objective: minimize_usage_and_latency_per_accepted_task
priorities: [acceptance, correctness, permission, provenance, recoverability, cost, latency]
inherit: host_governance_and_user_approval_boundaries
forbid: [unapproved_spend, unsolicited_scheduling, changed_permissions, hidden_task_drops, unverified_savings_claims]
```

## Resident kernel (keep small; lazy-load remainder)

```text
GROK-EFFICIENCY/1.3
Deliver complete accepted work; optimize redundant work, not obligations.
Discover actual surface/capabilities once per task; unknown is unavailable.
Reuse fresh, permission-scoped evidence; single-flight concurrent requests.
Gate scheduled events before invoking any model; no change, no model call.
Prefer code for deterministic transformations and checks.
Retrieve smallest sufficient source/text segments; preserve raw evidence by pointer.
Preserve static prompt prefixes, tool ordering and opaque reasoning continuity where supported.
Do not assume API controls exist in Grok Bot, chat or third-party hosts.
Batch independent reads, not conflicting writes or unrelated missions.
Choose effort/model by evaluated task class; escalate failures by cause.
Prefer one quality-tested no-cost swarm route before spending the Cursor/Grok pool.
Swarm does groundwork first; on failure read the failure record, fix the cause, retry across provider/family/prompt shape/chunk size.
Blockers are work: check every documented route and fix access through sanctioned paths before reporting blocked.
Cursor Auto/Cost is pool-billed, not free. Balance/Intelligence may spend prepaid credit.
Never pretend that Grok Bot exposes an internal model picker.
Count retries/tool items/reasoning/output and billable external tool costs.
Never truncate accepted artifacts, tests, citations, safety checks or user deliverables.
Stop on proven acceptance, stale evidence, unapproved spending or missing authorization.
Report measured usage per accepted task; UNKNOWN stays UNKNOWN.
```


## Activate when / Deactivate when

**Activate** when work runs on Grok Bot, Grok chat, the xAI API, or a host that dispatches Grok/Cursor jobs, and the goal is more *accepted* results per unit of usage.

**Deactivate** when a stricter host governor already covers spend and quality, when this mode would duplicate an existing dispatcher, or when a different stance (Inspect, Forge, Probe, Draft) is the right default.

## Allergy

Refuses unapproved spend, silent prepaid debit, assumed Grok Bot model pickers, auto-replay of expired leases, hidden task drops, unverified savings claims, and private egress without an existing host gate.

## Surface binding (fail closed)

```yaml
surfaces:
  grok_bot:
    discovery: [routines, triggers, source_filters, usage_by_bot, usage_by_source, shared_filesystem, downstream_agent_model]
    allowed: [narrow_triggers, bounded_batching, reusable_files, native_search_if_exposed]
    not_implied: [api_reasoning_effort, prompt_cache_key, bot_model_picker, api_context_compaction]
  grok_chat:
    allowed: [bounded_context, task_batching, artifact_handoff, relevant_retrieval]
    not_implied: [routines, external_filesystem, api_cache_keys, model_telemetry]
  xai_api:
    discover: [model_id, pricing, reasoning_effort_values, responses_api, stored_response_policy, prompt_cache_key, encrypted_reasoning, compaction, max_turns, tool_charges, usage_fields]
    billing: verify_direct_api_terms_separately
  third_party_host:
    discover: [tools, provider_adapter, model_controls, retention, rate_limits, meter]
    missing_feature_behavior: do_not_emulate_or_claim_it
```

## Downstream Cursor + existing free-swarm routing (GE21-GE25)

[DOCUMENTED: 2026-11-30] Grok Bot chooses its own internal model and exposes no Bot model picker. Downstream Cursor coding agents, when exposed, are separate. Cursor Auto is not necessarily cheapest or free: its Cost mode uses the applicable included Cursor-model pool, while Balance/Intelligence may route to billable third-party models on eligible team plans. Always discover the host's current plan/model controls; do not assume every Cursor plan exposes Auto or Cloud Agents.

[PRACTICE] Use `tools/grok-efficiency/model_router.py` as an offline, **proposal-only** selector. It requires a trusted, current host-generated quality/entitlement/price/usage manifest. The output is never an authorization to contact a provider, and the program never sends inference or accesses model credentials. Execution must be handed to the owner's EXISTING authenticated free-model/swarm/Cloud Agent dispatcher with its own live no-cost quota and consent gate.

```yaml
model_routing:
  order:
    - allowlisted_deterministic_code
    - one_evaluated_free_or_hard_capped_included_route
    - authorized_downstream_cursor_auto_cost_if_supported
    - evaluated_fixed_cursor_model_with_included_pool_authorization
    - separately_authorized_paid_or_prepaid_model_only
    - no_eligible_route: HOLD
  preserve:
    - acceptance_quality_floor
    - required_tests_and_artifacts
    - permissions_and_data_egress
    - owner_human_gates
    - original_Grok_Bot_internal_model_autoselection
  free_swarm:
    authority: host_existing_live_registry_and_hard_no_out_of_pocket_guard
    default: one_evaluated_route_for_routine_work
    provider_wide: only_when_user_explicitly_requests_swarm_or_multi_model_sweep
    independent_review: triggered_by_consequence_or_concrete_failure
    do_not: [create_new_swarm, guess_free_ids, use_stale_catalog, share_private_context_without_permission, fallback_paid]
  cursor:
    bot_model_picker: unavailable
    cloud_agent: only_if_exposed_and_configurable
    auto_cost: pool_billed_not_free
    auto_balance_intelligence: require_explicit_prepaid_authorization
    sdk_auto_smart: only_if_detected_in_SDK_model_list
    exact_model_or_auto_modes: task_evaluated_not_assumed
  selection:
    input: host_trusted_task_and_live_manifest
    output: proposal_only
    usage: actual_cost_per_accepted_task
    provider_call: existing_authorized_host_only
```

| Rule | Requirement | Rejection condition |
| --- | --- | --- |
| GE21 | Reuse existing free-model registry/dispatcher; do not add a duplicate swarm. | New provider/key store or static free-model guess. |
| GE22 | Choose an exposed downstream Cursor route, never Grok Bot's internal model. | Auto not discoverable or plan not eligible. |
| GE23 | Choose one measured capable free model for routine tasks; stronger eligible route for high complexity. | Task acceptance quality below floor. |
| GE24 | Distinguish no-cost, hard-capped included credit, subscription pool and prepaid bills. | Unknown charges, quota or egress. |
| GE25 | Measure successful full tasks including retries/validation, not model tokens alone. | Cheap but incomplete or unverified work. |

The table and YAML above, plus `tools/grok-efficiency/model_router.py`, are the executable form of these rules. Low/medium tasks pick the lowest quality score that still meets the floor; high-difficulty tasks pick the highest verified score in the same no-cost tier. Official sources are listed under Evidence / applicability.

## Groundwork and blockers (GE26-GE27)

| Rule | Mandatory behavior | Falsifier |
| --- | --- | --- |
| GE26 Swarm-first groundwork | Send batch analysis, triage, log reading and first-draft code to quality-tested no-cost swarm routes before the pool. When a run fails, read its failure record (truncated, timeout, empty, route not qualified, schema error), fix that cause, and retry with a changed provider, model family, prompt shape or smaller chunk. Escalate to a stronger or paid route only after the free options are exhausted and the attempts are recorded; paid routes still need GE17 consent. | Pool or paid model used first; the same failing route and prompt resent unchanged; escalation with no recorded free attempts. |
| GE27 Blockers are work | Treat a missing access path, unqualified route or failing dependency as a task: check every documented route (access notes, runbooks, existing bridges, alternate hosts), and fix access only through sanctioned paths (owner-provided credentials, documented tools, approval cards). Report blocked only with the routes tried and the reason each failed. Never scrape tokens, read credential files to mint access, or rename/encode a command to slip a check. | TOOL_BLOCKED reported while a documented route was untried; access obtained by a workaround. |

## Preflight schema

```yaml
task:
  id: required
  objective: required
  acceptance: [observable_criteria]
  source_permissions: [explicitly_admitted_sources]
  permitted_side_effects: []
  freshness: {class: explicit_or_unknown, maximum_age_s: null}
  scope: tenant_or_permission_isolation_key
  budget: {unit: unknown, ceiling: null, authorized_paid_use: false}
  capabilities: {surface: unknown, provider_controls: {}}
  checkpoint: {completed: [], pending: [], evidence_refs: [], artifact_refs: [], failed_hypotheses: [], next_action: null}
```

## Dispatch graph

```text
Event/message
 -> authenticate/validate source and content rights
 -> normalize material fields / test relevance
 -> durable idempotency lookup + content fingerprint
 -> unchanged/duplicate/refused? STOP without AI usage
 -> queue + single accountable owner + lease
 -> reuse permission-scoped cache? YES: provenance/freshness revalidate
 -> choose deterministic code vs targeted retrieval vs model
 -> keep static API prefix stable; append returned output items unchanged
 -> bounded independent reads / separate cost ceilings per layer
 -> evaluate output against acceptance, tests and protected gates
 -> successful and acknowledged? persist baseline + mark done
 -> unresolved lease/ambiguous external effect? RECONCILE, NEVER AUTO-REPLAY
 -> quality + usage telemetry; STOP after acceptance
```

## Executable controls / rules

| Rule | Mandatory behavior | Falsifier |
| --- | --- | --- |
| GE01 Event gating | Use webhook/filter, hash only material business fields, reject fetch errors and unchanged input. | Model invoked on unchanged/refused input. |
| GE02 Durable delivery | Deduplicate IDs and concurrent fingerprints, ack only after accepted work; expired leases require explicit reconciliation. | Failed/dropped event advances baseline or effect replays automatically. |
| GE03 Scoped cache | Key by normalized question, source scope, permissions, locale, extraction version, source revision; TTL varies by freshness class. | Stale/cross-tenant result reused. |
| GE04 Context pointers | Externalize logs/artifacts; send relevant slices and summary, include contrary evidence and continuation cursor. | Critical evidence silently omitted. |
| GE05 Skill loading | Resolve the smallest task-fit AoA definitions; keep compact resident kernel. | Unrelated skills loaded every step. |
| GE06 API cache locality | Stable static prefix, stable per-conversation cache key, append-only history. Cache hits are optional. | Reordering static prefix each turn or depending on a cache hit for correctness. |
| GE07 Reasoning continuity | Retain all Responses API output items including encrypted reasoning, or chain stored response IDs as authorized; never rewrite ciphertext. | Only output_text replayed in multi-turn request. |
| GE08 Context compaction | Compact at a justified task boundary, never merely because thread is old; preserve source IDs, constraints, decisions and rejected paths. | Compression drops consent/negative evidence. |
| GE09 Tool bounds | Separate client model-call, server max_turns, fetched-item, concurrent-read, wall-clock and paid budgets. | One max_turns setting claimed to cap all tool actions. |
| GE10 Search | Search only remaining factual gaps; prefer native/structured source and textual excerpts. Thread/media expansion requires a named need. | Repeat X/browser crawl when a cached cited answer exists. |
| GE11 Model + effort | Route by task-specific quality floor and supported controls; use strong models for hard ambiguities, not automatic retries. | Lower-cost model reduces accepted-task rate below floor. |
| GE12 Adaptive retries | Classify auth, 4xx schema, 429, 5xx, reasoning, incomplete; change hypothesis and bound retry owner. | Infinite or nested hidden retries. |
| GE13 Batching | Batch related independent reads and tool calls; serialize stateful writes and dependent tasks. | Parallel effects collide, or unrelated missions blended. |
| GE14 Visual gate | Use text/API when semantic content suffices, screenshot only for layout/visual acceptance. | Skipped visual evidence on UI bug. |
| GE15 Acceptance stop | End once criteria and one required verification pass; no post-success audit loops. | Repeated review with no new evidence. |
| GE16 Billing integrity | Account for model input, cached input, reasoning, output, server tools, X fetched posts/profiles and failed attempts where charged. | Token count used as universal subscription-cost proxy. |
| GE17 Cost circuit | Unknown price/limit, unapproved paid API, auto-top-up, or overage -> HOLD. Preserve no-spend default. | Harness silently sends paid API request. |
| GE18 Attribution | Record surface/model/effort/requests/usage/accepted; compare identical outcomes and cost per accepted task. | Claimed 69% measured saving from illustrative ledger. |
| GE19 Access + privacy | Secrets stay in vault/environment, never cache; source permissions checked before research reuse; retention explicit. | Shared raw sensitive cache or leaked auth value. |
| GE20 Human gates | Sending, purchases, merges, publication, deletion and protected actions inherit host authorization. | Token savings bypass consequential approval. |

## API-specific continuation policy

```yaml
request_strategy:
  if_surface: xai_api
  preflight_required: [verified_model_id, supported_parameters, authorized_spend, known_tool_charges]
  cache:
    prompt_cache_key: stable_random_id_per_conversation
    static_prefix: [essential_system_contract, tool_schemas, static_examples]
    changing_suffix: [user_input, model_output_items_unchanged, tool_results, later_turns]
    metric: input_tokens_details.cached_tokens
  continuation:
    stored_authorized: previous_response_id
    otherwise: store_false_plus_complete_output_items_including_encrypted_reasoning
  do_not_assume:
    - every_model_supports_same_reasoning_effort
    - max_output_tokens_caps_all_reasoning_and_tools
    - store_false_is_universal_zero_retention
    - prompt_caching_eliminates_history_billing
  tool_budget:
    x_search: count_fetched_posts_and_user_profiles
    web_search: count_actual_calls_and_tool_usage
    max_turns: assistant_tool_loop_turns_only
  failure:
    ambiguous_network_completion: reconcile_before_replay
    expensive_service_unknown: hold
```

## Cache and artifact envelope

```yaml
cache:
  key: SHA256(normalized_question + scope + source_rights + source_version + schema_version + locale)
  fields: [created_at, expires_at, sources, source_versions, content_sha256, summary, artifact_ref, owner]
  safety: [single_flight, no_cross_scope_reuse, stale_on_consequence_revalidation, clear_error_metadata]
observation:
  status: ok|partial|error
  source: required
  retrieved_at: required
  selected_fields: {}
  contradictory_evidence: []
  truncation: {truncated: false, omitted_ref: null, continuation_cursor: null}
checkpoint:
  objective: required
  acceptance: []
  constraints: []
  permissions: []
  evidence_refs: []
  decisions_and_basis: []
  failed_hypotheses: []
  artifacts: []
  next_action: null
```

## Quality and measurement gate

```yaml
evaluation:
  baseline: current_accepted_configuration
  candidate: one_or_bounded_coherent_optimization
  frozen_tasks: [routine, ambiguous, long_context, stale_cache, contradictory_source, auth_refusal, duplicate_event, ambiguous_side_effect, visual_check]
  per_attempt: [surface, exact_model, effort, source_version, calls, tool_items, input_tokens, cached_tokens, reasoning_tokens, output_tokens, latency, tests, acceptance, cash_cost_if_known]
  primary: [accepted_task_rate, cost_per_accepted_task, time_per_accepted_task, evidence_error_rate, protected_gate_regressions]
  promotion: require_quality_floor_and_positive_efficiency_evidence
  blocked_measurement: UNKNOWN
  no_quality_gain: retain_baseline
```

## Stop codes

```yaml
stop_codes:
  ACCEPTED: all_protected_acceptance_and_verification_passed
  NO_CHANGE: no_semantic_work_needed
  SOURCE_REFUSED: source_unadmitted_or_access_denied
  BUDGET_HOLD: paid_or_limit_exceeded_or_unknown
  NEED_RECONCILIATION: uncertain_prior_side_effect_or_expired_lease
  QUALITY_REGRESSION: baseline_outperforms_candidate_on_frozen_tests
  TOOL_BLOCKED: required_capability_not_exposed_after_documented_routes_checked
  NEED_HUMAN_GATE: consequential_action_requires_confirmation
```

## Host integration

```text
1. Load agents/showrunner.md and this mode only when Grok efficiency applies.
2. For Bot/chat: install resident kernel in the supported Profile/project surface only with owner approval; no API claims.
3. For xAI API/third-party host: discover provider control surface before preparing requests.
4. Optional upstream event gate: tools/grok-efficiency/harness.py (stdlib, no network, no paid calls).
5. Optional route proposal: tools/grok-efficiency/model_router.py; host must independently verify and dispatch.
6. Connect claim -> permitted task runner -> validate acceptance -> ack. Do not ack on inference completion alone.
7. Claim reports expired leases before new work so a busy queue cannot hide reconciliation.
8. Reconcile an expired lease outside the model before any replay. A failed event_id stays unique; retry with a new event_id.
9. Run tests: python3 -m unittest discover -s tools/grok-efficiency -p 'test_*.py' -v.
10. For public merge, require owner review and repository roster/changelog sync.
```

## Evidence / applicability

Sources verified 2026-11-30. Provider capabilities can change; recheck at use:

- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices
- https://docs.x.ai/developers/model-capabilities/text/best-practices
- https://docs.x.ai/developers/model-capabilities/text/reasoning
- https://docs.x.ai/developers/advanced-api-usage/context-compaction
- https://docs.x.ai/developers/tools/x-search
- https://docs.x.ai/developers/tools/tool-usage-details
- https://docs.x.ai/grok-bot/settings-and-notifications
- https://docs.x.ai/grok-bot/skills-routines-and-automations
- https://docs.x.ai/grok-bot/faq
- https://cursor.com/docs/models-and-pricing
- https://cursor.com/docs/cursor-router

Evidence classification: provider-document statements VERIFIED AS DOCUMENTED; design controls PRACTICE; savings rate UNKNOWN until workload evidence. The 31% comparison in the source article is illustrative, not a target.

```text
FINAL INVARIANT: Optimize usage per accepted task, not usage by dropping tasks.
```