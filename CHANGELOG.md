# Agents of AI — Changelog

## 2026-12-30 — Video Director / Continuity 1.0

- New `workflows/video-director.md` 1.0 (experimental): a harness for consistent AI video across clips and tools. Director and Continuity Supervisor roles, a required project bible (characters, empty set master frames, floor plan, lighting, palette, lens), one-action shot cards, a fixed prompt order, image-first frames, last-clean-frame chaining, time jumps as cuts, an 11-point continuity checklist with PASS / TRIM / REGENERATE rules, a multi-account shared shot list, tool notes for Grok Imagine, Flow/Veo, Runway, Kling and Sora, and a worked dog-and-chair example. Sources are listed in the file.

## 2026-12-20 — Forge Panel names in the router

- AGENTS.md now sends "forge panel" and "forge panel swarm" (and the other Forge Panel phrases) to `workflows/forge-panel.md`, ahead of plain "forge" and "Agent Forge". `modes/forge.md` says the same.

## 2026-12-20 — Best fit in every seat, models never wait (Forge Panel 1.1, Casting Call 1.4)

- Every core seat is used, and jobs add specific seats. No seat gets a generic placeholder: each goes to the person the best organization for that kind of project would seat, cast as an expert recruiter in that field would cast it.
- A seat in use takes the first available model on its priority list, then any other allowed model, then the Lead. It never waits, and it is labelled not independently checked when it ends on the Lead or its own family.

## 2026-12-20 — Forge Panel swarm fallback

- Forge Panel Swarm: every seat falls back down its ranked model list, then to any model the person has, then to Forge Panel (one AI). Untested rankings are marked NOT_TESTED.

## 2026-12-19 — Forge Panel 1.0 and Casting Call 1.3

- New `workflows/forge-panel.md` 1.0: a lighter Quorum for project questions. Forge Panel ("forge panel", "AI board") seats real practitioners who fit the business, found live and reasoned from their published work, inside one AI with no extra services. Forge Panel Swarm ("forge panel swarm", "AI swarm board", "AI board swarm") runs each seat on a different model family, and each seat is challenged by a seat on another family. Quorum's Named Rule, live sourcing, labels, Spike and dispositions are binding. An optional Refusal Check seat flags refusals that the request and the protocols do not warrant, without overriding safety rules.
- `workflows/casting-call.md` 1.3 separates its two ways to run work seats: Light (one AI plays each seat) and Swarm ("casting call swarm", or Forge Panel Swarm on build work). Swarm never hands a seat to an untested model silently, and neither mode runs between tasks.
- Seat trials now bar a judge from scoring answers written by its own model family.

## 2026-12-19 — Casting Call 1.2: seat trials

- `workflows/casting-call.md` 1.2 adds Seat trials: how a seat's procedure is chosen, by composing Quorum, the Human Gate rule, R&Duck's BENCH panel and Stresstest (hidden pass/fail scoring, several runs, canary-validated judges, red team, spike, dispositions). New scenario checks C10 (weak judge) and C11 (panel disagreement).
- `seats/trials/<n>/config.json` for all 42 seats: task, hidden rubric with sources, arms, canaries and red-team attacks.

## 2026-12-19 — Seat registry: 42 predefined specialist seats

- New supporting folder **`seats/`** (not a layer): a fixed seat for each of the 42 tiles in the "whole company" skills picture, each with a bounded job, inputs, outputs, boundaries, tools, acceptance tests, a primary source, up to four challengers and a status. `sources.yaml` lists 166 candidate files across 47 repositories, each opened at a pinned commit with its license read, plus 59 shortlisted rows dropped with reasons (derived copies, full applications that belong in the tool layer, no license, no seat-specific file). `tools.yaml` maps the 15 tools from the "Claude Code tool connections" picture to the seats allowed to use them.
- Four seats (Skill Smith, Design Lead, Front of House, Motion Artist) have AoA procedures in `seats/procedures/` built from the best parts of three sources each, with attribution, and benchmarked against every source and a no-procedure baseline on two model families. The other 38 are marked `candidate_not_benchmarked`.
- **Casting Call v1.1** routes work to one seat, one department, the full board, or auto (smallest route that covers the task). Two new scenario checks: a named seat runs alone, and an unbenchmarked seat is never presented as proven.

## 2026-12-19 — Casting Call workflow

- New workflow **Casting Call** (`workflows/casting-call.md`, EXPERIMENTAL), also started by "board" or "sub-agent board": planning and code go through a small board of sub-agent seats instead of one AI. Showrunner stays the Lead; the Planner, three Builders, Reviewer, Verifier and Scribe seats each go to the model that won a short scored audition for that seat (hidden tests, planted bugs, faulty implementations a suite must catch, an answer key, a word-limited rewrite). Board size is chosen smallest first (Solo, Pair, Full board), and consequential decisions still go to Quorum. It points to Spark in Agent Forge Lite for producing and combining three versions rather than restating it. Rules drawn from a first audition run: a generated test suite counts only after it passes on known-good code, empty or truncated replies stay in the count, a tie means the audition was too easy, and a missing decorrelated reviewer is NOT_TESTED rather than self-review. Seven scenario checks.
- AGENTS.md gains a short pointer. Snapshot `2026.12.19`: 100 entries (24 workflows). No code, spend or permission change.

## 2026-12-18 — Agent Forge Lite mode and Buried Question failure

- New mode **Agent Forge Lite** (`modes/agent-forge-lite.md`, EXPERIMENTAL): the public, generic harness agents load on a long-running owner project, started by saying "Agent Forge". It first looks for the owner's private personal layer, Agent Forge, loads it when reachable, and otherwise tells a new owner that this layer is where their personal tools, connections and oracles belong. Plain "forge" still means the Forge mode. On start it shows an activation receipt where each system line carries this session's evidence or reads NOT LOADED or NOT CONNECTED, and it loads only what the task needs. It points to the entries that already own each behavior (Showrunner, Outcome Reconciliation Spirit Pass, Judge Rubric, Error Decorrelation, Grok Efficiency, Easy Handoff) and adds the owner rules that had no entry: post every question in the chat as well as the record, judge by long-term project health rather than the literal prompt, say so when the owner is wrong, and verify the owner's facts before agreeing (pointing to the Anti-Sycophant persona and to CTRL-AI as governor). Alternatives go through a Spark roundtable, the final is assembled from the best parts of at least three versions, (Selection, Parallel discovery, Adversarial review, Refinement, Knowledge retention), and every start or resume goes through Backstitch. Thirteen scenario checks come with the mode.
- New failure **Buried Question** (`failures/buried-question.md`): a question written into a ledger, handoff or worker report but never asked in the chat.
- AGENTS.md gains a short boot pointer to the mode. Snapshot `2026.12.18`: 99 entries (6 modes, 8 failures). No code, spend or permission change.

## 2026-12-15 — External mechanism intake and prompt handoffs

- Skill Provenance now covers static archive review and minimum-data review packets. Repository Intelligence records an isolated difference and a keep/reject check in the existing assimilation receipt.
- Scribe validates the evidence handoff before downstream prompts consume it. Judge Rubric reports failed or unverified requirements separately from graded quality and records the scope of a clean claim check.
- The research-intake failure now uses the existing process classification so library validation accepts it.

## 2026-12-09 — Grok efficiency harness 1.6

- GROK-EFFICIENCY 1.6 writes in three owner standing rules as GE46-GE48, with matching resident-kernel lines: when a long job has a known rate, estimate the finish, tell the owner when to come back, set one wake and stop (no polling); wait for a whole swarm, then send one combined summary; a failure or blocker is not a stop point, so re-read the goal, adjust and continue (stop codes end only the current attempt). Adds a kernel line for "do not re-read material already read unless its source changed" (already in GE03/Showrunner). Clarifies that merging a protocol document is not activating it on a host (GE44). Mode text plus this changelog entry only; no code, spend or permission change.

## 2026-12-07 — Grok efficiency harness 1.5 (draft)

- GROK-EFFICIENCY 1.5 adds seven operating rules (GE39-GE45) and matching resident-kernel lines: no unsourced numeric parameters (cite or label as a proposal); when a remote service refuses, suspect your own request pattern first and compare with the historically working method using numbers; a downstream hold must not stop a safe upstream producer; alert on a pipeline halted past a configured threshold and give supervisors a restart policy that survives OS auto-updates; do not add or remove monitors without cost/benefit data; "live" means installed and verified with a note in the tracking issue; bounded autonomous improve-loops go through review gates, have a STOP switch and keep running while the human is away. Adds a "Relation to Showrunner" note, and a short Showrunner pointer to this mode placed after section 5 so it does not overlap other open Showrunner edits. Mode and agent text plus this changelog entry only; no code, spend or permission change.

## 2026-12-06 — Showrunner: solve first, triage by profit and loss

- Added "Bring solutions, not problems" to Showrunner: before solving an issue, the only step is a priority call (does it block or cripple the main run? compare the cost of pausing now with running degraded). Blocking issues get fixed first; minor ones are recorded and revisited at the next checkpoint. "It stopped working" is not a finished report.
- Added "Report numbers the user can judge": every reported number sits next to the project's usual baseline and best on record, and times use the user's own time zone.

## 2026-12-02 — Grok efficiency harness 1.4 (draft)

- GROK-EFFICIENCY 1.4 adds eleven operating rules (GE28-GE38) so later agents do not repeat common failure modes: cite sources before stating methods; treat a preference as a preference, not a default; label inherited config limits separately from owner policy; run long jobs as watched units; check version-pin drift in CI; send the whole free-swarm backlog proactively, then a system-wide optimization and leak review; fix failed providers and keep multi-lineage review; confirm documented code is on the live path; route failing resources to repair rather than setting them aside; write handoffs into the existing ledger before a context limit; and propagate corrections immediately. Mode text plus this changelog entry only; no code, spend or permission change.

## 2026-11-30 — Grok efficiency harness 1.3 (draft)

- GROK-EFFICIENCY 1.3 adds two rules and two kernel lines. **GE26 Swarm-first groundwork:** batch analysis and first drafts go to no-cost swarm routes first; a failed run is diagnosed from its failure record and retried across provider, family, prompt shape or chunk size before any escalation (paid routes still need GE17 consent). **GE27 Blockers are work:** check every documented route and fix access only through sanctioned paths before reporting `TOOL_BLOCKED`. Mode text only; no code, spend or permission change.

## 2026-11-30 — Grok efficiency harness review (v1.2.1, draft)

- Tightened the unmerged GROK-EFFICIENCY gate and router: expired-lease visibility, safer input validation, clearer CLI errors, and a shorter mode brief (activate/deactivate/allergy; removed duplicated downstream rules). Behavior of spend, quality floors, and no-model guarantees is unchanged. Still no live provider call or public merge.

## 2026-11-30 — Grok efficiency runtime mode and guarded pre-model harness (draft release)

- Extended GROK-EFFICIENCY to v1.2 with host-gated Cursor Auto Cost and existing free-swarm routing. Added offline `model_router.py` selector and 12 regression tests; all 18 combined offline tests pass, and GitHub blobs match tested Python source. Cursor Auto is pool-billed (not intrinsically free); Balance/Intelligence and third-party routes require independent spend consent. No model/provider call or account installation performed.

- Added `modes/grok-efficiency.md` 1.1: source-surface separation, quality-per-accepted-task budget accounting, API cache/reasoning continuity, data freshness, scoped caches, event-driven gating and fail-closed cost/source/approval rules.
- Added stdlib-only `tools/grok-efficiency/harness.py` and six offline tests: durable event deduplication, no-model unchanged/refused cases, claim/ack/fail, explicit reconciliation before expired-lease replay. The gate never calls an AI model or external network.
- Registered the new mode in README and generated research prompt rosters (96 entries / five modes). No runtime deployment, API call, subscription usage or measured savings is claimed.


## 2026-10-20 — Reddit Guardian prepublication workflow

- Added `workflows/reddit-guardian.md` as a 7-step, task-specific Reddit writing review workflow composing Scribe, Scout, Auditor, and Distiller rather than creating another general ghostwriter.
- Added a public source register at `origin/research/reddit-guardian-moderation-notes-2026-10-20.md`, separating current Reddit policy links from illustrative community-maintained moderation software and explicitly marking unknown enforcement causes.
- Refreshed curated README and generated research-prompt rosters for **23 workflows / 95 entries**; advanced the dated public snapshot to `2026.10.20`.
- Release claim limited to the reviewed repository content; no promise that stylistic rewriting defeats Reddit enforcement, and no user-specific ban evidence published.

## 2026-10-13 — Harness consolidation and agent-protocol discovery

- **Reduced the public composable roster from 93 to 91** without removing compatibility paths: `human-gate-committee.md` now aliases canonical Quorum, and `repo-prd.md` now aliases the REPO/BROWNFIELD profile in PRD v2.0.
- Upgraded **Showrunner to v2.0 Agent Harness / Superuser profile**: one accountable operator, just-in-time Skills/methods/tools/subagents, bounded dispatch, context pruning, durable checkpoints, hooks as triggers rather than agents, and explicit separation between capability and authority.
- Upgraded **PRD to v2.0 Typed Spec** with PRODUCT/requirements-first, REPO/brownfield, BUGFIX/surgical, and DESIGN-FIRST profiles instead of one requirements-first shape for every task.
- Added **Agentic Resource Discovery (ARD)** to Repository Intelligence v1.1 as the preferred discovery lane for missing callable resources when available; GitHub Wheel Check remains the mechanism/source-discovery lane.
- Refreshed the public API/protocol shelf for ARD, Agent Skills, MCP 2026-07-28, A2A, AG-UI and A2UI. These remain runtime/interoperability layers, not new AoA reasoning layers.
- Added `origin/research/agent-harness-protocol-landscape-2026-10-13.md` with clean-room dispositions across Kiro harness/specs/hooks, Anthropic context engineering, LangGraph durable execution, Agent Skills, ARD, MCP, A2A and agent-UI protocols.
- Updated roster tooling so **compatibility aliases do not inflate composable counts**, while structural validation still checks their canonical targets.
- Decision: keep the seven-layer model. Harnesses compose the layers; protocols connect runtimes; Skills package reusable procedures; ARD discovers resources. None merits an eighth AoA composable layer today.

## 2026-10-13 — Trajectory Quorum and Spirit Pass

- Extended existing `workflows/quorum.md` to v1.1 with **Trajectory Mode** (aliases: `trajectory quorum`, `forecast quorum`, `predictive quorum`). The mode forecasts branching actor/system paths from live-sourced practitioner **methods**, never by role-playing named people, and keeps consensus separate from probability.
- Extended `workflows/scenario-falsification.md` to v1.1 with blind historical rollback, future-outcome exclusion, stronger simple baselines, probabilistic calibration scoring, and an explicit replication/prospective gate before predictive authority.
- Extended `workflows/outcome-reconciliation.md` to v1.1 with **Spirit Pass**, invoked by **"take the spirit of what I'm saying"**. It reconstructs project-level intent across relevant turns/current project truth, tolerates likely speech-to-text or spelling errors, expands terminology, and checks conversational inertia while preserving literal permission boundaries.
- Updated repository boot and README routing so the coined phrases activate these existing workflows without adding duplicate catalog entries.
- This sub-release adds no new composable entry; the later same-day consolidation reduces the final public roster to **91**.
- Terminology/mechanism review incorporated current multi-turn intent, instruction-inference, ASR robustness, Delphi/foresight and expert-elicitation research. External researchers/practitioners did not participate or endorse this implementation.

## 2026-10-13 — Evidence Assembly and Quorum execution continuity

- Added `workflows/evidence-assembly.md`: live professional-method provenance, competing hypotheses, authorized test-and-repair, independent acceptance and short evidence-backed closeout.
- Extended existing Quorum without changing the seat minimum, source integrity, dissent or Human Gate; portfolios and question attribution now have an explicit depth test.
- Activated Easy Handoff as the default substantial-task operator status and recorded the research-to-execution transition in repository boot.
- Roster changes to 23 workflows and 93 seven-layer entries; no additional standalone Skill installation is required for this method.


## 2026-10-12 — Outcome routing, simulation integrity and selective activation

- Added `workflows/outcome-reconciliation.md`: bounded intent resolution for improvement requests, preserving explicit scope and live authority.
- Added `workflows/scenario-falsification.md`: null-baseline and heldout checks that distinguish agent simulation from empirical validation.
- Added `techniques/activation-receipt.md`: method activation counts reflect fetched-and-applied definitions, never suggested or simulated agents.
- Updated `workflows/easy-handoff.md` to v2.1: clear separation of host refusals before execution from failed in-execution verification, without inflating completion claims.
- Updated the existing Scribe to v1.1: prompt refinement is explicitly limited to requests for prompt artifacts; ordinary tasks proceed without a rewrite detour.
- Updated routing guidance, roster documentation and snapshot counts to 22 workflows, 18 techniques and 92 total catalog entries.
- Companion single-Skill packaging may route the library on demand; the catalog does not represent 92 separate Skill installations, external engines or automatically active agents.


## 2026-10-07 — Direct Status / Verifier Integrity

- Strengthened `workflows/easy-handoff.md` to v2.0 instead of creating another reporting workflow.
- Routine chat no longer exposes cast, model, progress, receipts, handoff schemas, or tool logs by default.
- Operator status now defaults to `Fixed`, `Broken`, and `Recommendation`, with empty lines omitted and unfamiliar blockers explained in plain language.
- A routine task completion is no longer treated as a handoff; durable transfer artifacts are reserved for actual transfer/interruption or explicit request.
- Added a repair-first verifier gate: required browser/test/validator/connector/runtime failures make dependent checks `NOT_TESTED` or `BLOCKED`, never `PASS`.
- Localized, reversible verifier defects inside current scope are repaired and rerun before downstream work continues.
- Strengthened Stall Guard with a `VERIFIER_PATH` stall class so failed evidence infrastructure cannot be hidden behind sibling passing tests.
- Mechanism-level comparison incorporated public patterns from obra/superpowers, artyomboyko/Agent_Handoff, and openai/codex without copying their implementation text.


This log tracks material public changes to the Agents of AI repository. It is intentionally higher-level than Git history: the goal is to let someone rebuilding or revisiting the project understand what changed without reading every commit.

For fast-moving tool/API changes, also see [`tools/CHANGELOG.md`](tools/CHANGELOG.md).

## 2026-10-06 — Repository Intelligence Boot

- Added `workflows/repository-intelligence-boot.md` as the default repo-orientation and capability-gap workflow for substantial repository-backed work.
- Made repository intelligence a mandatory `AGENTS.md` boot after project authority is loaded: map the live repo first, inventory existing AoA/project/tool capabilities, and search outside only for a named gap.
- Added a progressive repository-context ladder: docs/tree -> AST/symbol map -> symbolic/semantic retrieval -> context graph when warranted -> bounded packed fallback -> generated wiki/codemap as non-authoritative orientation.
- Added a **Repository Candidate Board** for comparing materially different GitHub implementations without pretending repositories are Quorum participants.
- External discovery now terminates in one explicit disposition: `USE | ASSIMILATE | RECOMMEND | DEFER | REJECT`.
- Strengthened third-party instruction handling by requiring Skill Provenance before loading/running external skills, prompts, hooks, manifests, or setup scripts.
- Added behavior-oriented acceptance for assimilated capabilities: baseline/with-capability tests, trigger/regression cases, independent checks, and reversal conditions where practical.
- Added `origin/research/repository-intelligence-landscape-2026-10-06.md` with clean-room mechanism extraction across repository packing, repo maps, LSP/SCIP code intelligence, semantic retrieval, context graphs, generated wikis, MCP access, repo-local instructions, tool bundles, and skill-forge/evaluation systems.
- Repaired pre-existing roster drift: `signal-before-verdict.md` and `stall-guard.md` were already live but absent from the public count/list.
- Public roster is now **89 entries**: 23 personas, 13 agents, 20 workflows, 17 techniques, 4 modes, 6 teams, 6 failures.

## 2026-09-19 — Easy Handoff / Zero Handoff

- Added `workflows/easy-handoff.md` as the default AoA reporting/continuity layer for substantial work.
- Split long-task reporting into a compact AI-readable execution/state trace and a one-screen operator handoff.
- Added evidence-backed progress rules: fixed denominators, explicit scope deltas, nested milestones, and no progress credit for failed attempts.
- Added compact status semantics for success, failure, halt, recommendation, defer, and next action.
- Added a Human Gate bridge so consequential forks are resolved through Human Gate/Quorum before interrupting the operator when existing authority permits.
- Made Easy Handoff the first mandatory repository-agent boot rule in `AGENTS.md`.
- Added design provenance from a live named-practitioner Quorum-style review; practitioners are method references only and did not participate or endorse.
- Library roster is now **86 entries**: 23 personas, 13 agents, 17 workflows, 17 techniques, 4 modes, 6 teams, 6 failures.

## 2026-09-14 — Pathwise causal diagnosis and repair refinement

### Root Cause v2.0

- Refined the existing Root Cause workflow rather than adding a duplicate debugging workflow.
- Changed the unit of diagnosis from a generic component label to the **complete execution path** when hosts, providers, runtimes, browsers, queues, webhooks, workers, state lifecycles or network paths materially differ.
- Added a causal-evidence ladder: `OBSERVED -> REPRODUCED -> FACTOR_MAPPED -> ISOLATED -> TRANSFER_TESTED -> CERTIFIED`.
- Added natural baselines, wide path signatures, bidirectional ablation, evidence-driven interaction tests, perturb-and-restore checks, transfer testing, and explicit boundary-cause language for opaque external dependencies.
- Added route preservation and ranking: a working primary path no longer erases useful fallbacks, verifiers, specialists, blocked routes or research paths.
- Added compact progress-reporting guidance so detailed evidence can remain in durable project state without overwhelming operator-facing updates.

### Tracker v1.1

- Added path-local causality: a cause demonstrated on one path cannot be transferred to a sibling host/provider/runtime path without reproduction.
- Added handoff/queue/network/runtime context to the default debugger path signature.
- Added subtractive + additive ablation, interaction testing after narrowing, A -> B -> A restoration, and clean-state/transfer tests.
- Added explicit escalation to Root Cause v2.0 for multi-path, shared-infrastructure, interacting-factor or architecture-shaping defects.

The seven-layer roster count is unchanged; this release strengthens existing entries rather than adding a new composable item.

## 2026-08-21 — Public tools, APIs, walkthroughs, and documentation sync

### Library state

- Current live composable roster: **85 entries** across seven layers:
  - 23 personas
  - 13 agents
  - 16 workflows
  - 17 techniques
  - 4 modes
  - 6 teams
  - 6 failures
- Corrected README drift: the repository had 16 workflows while the README still reported 14.
- Added repository snapshot/versioning guidance in [`VERSIONING.md`](VERSIONING.md).
- Refreshed the root README structure and counts so Failures and the supporting `tools/` shelf are visible.
- Synchronized both `AoA-QUICK-PROMPT.md` and `AoA-RESEARCH-PROMPT.md` to the seven-layer model and current 16-workflow roster.
- Replaced the old July roadmap snapshot with a current `2026.08.21` roadmap that separates composable-library gaps from supporting-tools gaps.

### Tools and software

- Added a public supporting-tools layer without turning tools into an eighth composable AoA layer.
- Added [`tools/README.md`](tools/README.md) as the public landing page for the tools area.
- Added [`tools/software-recommendations.md`](tools/software-recommendations.md) with public, reusable software recommendations grouped by use case.
- Added [`tools/api-catalog.md`](tools/api-catalog.md) with public API, MCP, webhook, event-stream, and integration surfaces useful to AI workflows.
- Kept [`tools/free-tool-ledger.md`](tools/free-tool-ledger.md) as the quota/free/student evidence ledger and [`tools/publication-safety.md`](tools/publication-safety.md) as the privacy gate.
- Added [`tools/CHANGELOG.md`](tools/CHANGELOG.md) so fast-changing tooling history can evolve independently from the core library log.
- Updated `TOOLS.md` into the routing hub for recommendations, APIs, quotas, walkthroughs, safety, and contribution flow.
- Expanded `CONTRIBUTING.md` with tool/API/walkthrough evidence rules, privacy rules, versioning, and drift maintenance.
- Added a GitHub issue template so community members can recommend a tool, API, or walkthrough without publishing personal account data or secrets.

### CTRL Walkthrough

- Added the public responsive CTRL Walkthrough runner under [`tools/ctrl-walkthrough/`](tools/ctrl-walkthrough/).
- Moved walkthrough distribution to public, data-only JSON so ordinary walkthroughs do not require access to a private repository.
- Added a compact mobile UI and larger desktop UI that adapt to the available viewport.
- Added walkthrough selection, Start/Resume behavior, page-control finding/highlighting, success checks, custom JSON imports, and public HTTPS custom walkthrough loading.
- **v0.2.2:** added a visible `+` header button that directly opens the local custom-walkthrough file picker. This gives private/project-specific walkthroughs a download-then-import path without giving the public userscript private-repository credentials.
- Added canonical public walkthroughs for Termius, Cloudflare, F5Bot, Zyte, and Firecrawl → ChatGPT.
- Walkthrough content is public-safe only: no credentials, account IDs, private infrastructure, private repository paths, affiliate identifiers, or personal setup state.

### Supporting workflows

- Added `workflows/large-artifact-handoff.md` for provider-neutral large binary/file movement without stuffing files into AI context windows.
- Added `workflows/new-ai-workspace-bootstrap.md` for rebuilding a capable AI workspace without repeating connector/setup mistakes.
- Added/expanded the public Repo Nanny maintenance agent and public tooling/privacy guidance.

## 2026-08-10 — Reliability and language discipline

- Added the Controlled Vocabulary technique: one approved term per concept and one instruction per sentence.
- Added/strengthened failure classification and shared failure vocabulary.
- Expanded repository-maintenance and drift-detection patterns.

## 2026-07-16 — Teams and roster drift protection

- Added the Teams layer with Buildhouse, The Lab, Warroom, Pressroom, Frontline, and Counsel.
- Added mandatory-dissent/cross-examination patterns to team composition.
- Added `scripts/sync-roster.py` so research prompts are generated from live directory contents and README count drift can be detected.

## 2026-07-15 — Techniques and workflow expansion

- Added the Techniques layer.
- Added PRD, Root Cause, and Issue to Patch workflows.
- Expanded the repository from a persona/agent collection into a multi-layer reusable AI component library.

## 2026-07-09 — Initial public release

- Initial release with personas, agents, schemas, and the provider-agnostic library model.

## Maintenance rule

A material public change should update this file when it changes how users discover, compose, install, or maintain the library. Individual entry revisions still keep their own frontmatter version; do not mass-bump unrelated entries just because the repository changed.

## 2026.10.14 — reconciliation candidate

Reconciles Razor 1.1, requested-target continuity validation, semantic capability routing, genealogy backtrace, Origin and Alt-ssembly under the existing harness. Adds thin ecosystem responsibility bridges. 94 composable IDs plus two compatibility aliases; no legacy Origin runtime is installed. Source/contract verification does not establish cross-provider field behavior.
