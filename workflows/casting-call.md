---
id: casting-call
type: workflow
trigger: >
  "casting call", "board", "sub-agent board", "sub-agent protocol", "run it through the
  board". Also used by Showrunner when a build or plan meets the Full board test below.
purpose: >
  Route planning and coding work through a small board of sub-agent seats instead of one
  AI, with each seat filled by the model that won a short, scored audition for that seat,
  and with one accountable operator who integrates and reports.
anti-goal: >
  Will not run a board on a small one-path change, fill a seat by reputation, let a model
  review its own family's work, count a generated test suite that fails on correct code,
  hide empty or truncated seats, or take consequential decisions that belong to Quorum.
steps: 8
agents_used: [showrunner, stresstest, scribe]
personas_used: [wireframe, mirror, distiller]
confidence: EXPERIMENTAL
version: "1.0"
tags: [sub-agents, board, swarm, seats, auditions, model-routing, spark, decorrelation, orchestration]
compatible_with: [any-ai]
---

# Casting Call

**Invocation:** `casting call` · `board` · `sub-agent board` · `sub-agent protocol`

Showrunner runs the production; Casting Call decides who plays each part. A task that needs planning or code goes to a small board of seats. Each seat is filled by the model that scored best on a short audition for that seat, not by its reputation or its rank on a general leaderboard. The operator stays the one accountable owner: it plans with the owner, integrates the work and reports.

This entry holds the method only. Which exact model fills which seat changes weekly, so the owner's current cast (the route map and the latest audition scores) belongs in the owner's private layer, such as Agent Forge, and not here.

## Built on, not beside

- **Showrunner** (`agents/showrunner.md`) is the Lead seat and keeps its rules: smallest capability first, bounded dispatch with a verifier, no managers over managers.
- **Spark** (`modes/agent-forge-lite.md` sections 6 and 7) is how the Builder seats produce and improve three versions and how the final is assembled part by part. Casting Call decides which models sit in those seats; it does not restate Spark.
- **Quorum** (`workflows/quorum.md`) handles consequential decisions with real, sourced practitioner methods. A board is not a quorum: model seats are not experts, and agreement between them is not evidence.
- **Teams** (`teams/`) supply the lens a seat argues from. Use the team that matches the work, for example Buildhouse for code, Counsel for legal exposure, Pressroom for outside writing.
- **Error Decorrelation** and **Judge Rubric** (`techniques/`) set the review rules.

## When to use

- A build or plan where several reasonable approaches exist and a wrong choice costs rework.
- A new mechanism, or multi-file work where the approach is still open.
- The owner says "board", "swarm" or "three versions".

## When not to use

- A quick question or a small single-path change: one agent does it (Solo below).
- A consequential decision that is not a build: use Quorum.
- Work with no checkable output. Auditions and verification need something that can be scored.
- Private data that the free model routes may not see. Keep those seats with the Lead.

## Seats

| Seat | Job | AoA entry it uses | Never |
|---|---|---|---|
| Lead | Sizes the board, fills seats, integrates, reports to the owner | `showrunner` | Reviews its own work |
| Planner | Ordered steps, dependencies, one acceptance check per step | `wireframe`, `conductor` | Writes the implementation |
| Builders (3) | Independent versions of each piece that matters | Buildhouse seats, Spark | See each other's first draft |
| Reviewer | Real defects with a concrete input, and a ranking of the versions | `stresstest`, `locksmith` | Shares a model family with any builder of that piece |
| Verifier | Writes tests and runs them on the integrated result | `stresstest`, `workflows/red-green.md` | Counts a suite that fails on known-good code |
| Scribe | Plain summary and handoff for the owner | `distiller`, `scribe`, Easy Handoff | Adds facts that are not in the record |

Optional seats: a **Researcher** when the task needs live sources (the Lead does this with its own tools; a model without retrieval cannot fill it), and a **Specialist** taken from the team whose lens the task needs.

## Board sizes

Pick the smallest size that can catch the likely failure. Showrunner's rule to stop optional work applies at every size.

1. **Solo.** Quick question, one obvious approach, easy to undo. One agent, no seats. The project's own checks still apply.
2. **Pair.** One approach, but a defect would cost rework. The Lead builds and one Reviewer from another model family checks it.
3. **Full board.** A new mechanism, several reasonable approaches, or the owner asked for it. Planner, three Builders, Reviewer, Verifier, Scribe. Multi-file work with one obvious approach is a Pair.
4. **Not a board.** A consequential decision goes to Quorum.

When the owner changes scope partway, size the board again and say so in the report.

## Auditions

A seat is earned, not assigned. Each seat has one small audition with an objective score:

- **Builder:** a function with hidden tests.
- **Reviewer:** short code with planted bugs; misses and false reports both count.
- **Verifier:** a spec plus a correct and several subtly wrong implementations. The suite must pass on the correct one; the score is how many wrong ones it catches.
- **Planner:** a dependency problem with a worked answer key.
- **Scribe:** a dense note to rewrite under a word limit, keeping the required facts and adding none.

Record each model's score, the date, the exact route, and every empty or truncated reply. Keep this record, the seat list ordered by score, and one fallback per seat in the owner's private layer.

Run auditions again when the provider catalog changes, when a seat fails twice in real work, or when two models tie. A tie means the task was too easy; use a harder task or break the tie by reliability (fewest empty or truncated replies) and by lineage spread.

Rules for reading scores:

- Score the output, not the explanation. Run code; do not read it and guess.
- Every candidate for a seat takes that seat's same audition, so the scores compare like with like.
- Same-family routes count once.
- A model with no current audition score does not fill a seat.
- A small audition is a lead, not a certificate. Real work that fails outranks an old score.

## Steps

1. **Size (Lead).** Choose Solo, Pair, Full board or Quorum, with a one-line reason. Done when the size and reason are in the work record. This is not a new approval step: an accepted task needs no second yes.
2. **Cast (Lead).** Fill each seat from the current audition record, then check decorrelation: the Reviewer and the Verifier share no model family with any Builder of the same piece. Done when every seat has a model and a fallback, or is marked NOT FILLED with the reason.
3. **Plan (Planner).** Ordered steps, each with an acceptance check the Verifier can run. Done when the Lead accepts the plan. The Lead may send it back once with a reason; if the second plan still falls short, the Lead fixes it directly, notes that in the record, and the Reviewer checks the Lead's plan before building starts.
4. **Build (Builders).** Three independent versions of each piece that matters, from the same step definition, none seeing another. After the first drafts are in and scored, run Spark refinement where it pays. The leader is the draft that scored best on the Verifier's tests or the Reviewer's ranking. Tell trailing builders, in a short note rather than the full text, what the leader did better, and keep one seat independent. Done when at least three usable versions exist, or the short count is reported.
5. **Review (Reviewer).** Each version gets defects with a concrete failing input and a fix, plus a ranking. Where cheap, plant one known defect as a canary; a review that misses it is weak and says so. Done when every piece has a defect list or an explicit "no defects found" with the scope checked.
6. **Integrate (Lead).** Build the final from the strongest part of each version, and record which version supplied which part. Done when the integrated result runs.
7. **Verify (Verifier).** Run the suite on a known-good reference first, where one exists, then on the integrated result. Failures go back to the Lead, at most two targeted fix rounds. Done when the suite is valid and passes, or the remaining failures are listed.
8. **Report (Scribe, then Lead).** A plain summary in the owner's Easy Handoff format: what was built, which seats ran on which models, what was checked, what failed, what is left. Done when the Lead has checked it against the record and sent it.

## Failure handling

- **Empty or truncated reply:** the seat failed, and it stays in the count. Retry once with a larger budget or a shorter ask, then use the seat's fallback: the next model on that seat's audition list that still passes the decorrelation check. If none is left, the seat is NOT FILLED.
- **Fewer than three usable versions:** report the real count, why, and which parts are thin. Two versions stay a board of two builders, not a Pair. Only when a single version survives does the piece run as a Pair.
- **Reviewer shares a family with a builder:** that review does not count. Recast the seat with another family; if no other family is left, the check is NOT_TESTED (next line).
- **No decorrelated Reviewer or Verifier available:** the check is NOT_TESTED. The Lead does not review its own work in its place.
- **Suite fails on known-good code:** discard the suite or the wrong cases, and score that seat as failed for this task.
- **No version passes:** send the plan back to the Planner with the failure notes, once. After that, report the blocker.
- **A seat refuses a request on safety or permission grounds:** that refusal stands. Do not send the same request to another seat or model to get around it. A seat that simply fails (error, timeout, empty reply) is not a refusal and uses its fallback.

## Activation receipt line

When a board runs, add one line to the activation receipt (`techniques/activation-receipt.md`): the board size and, for each seat, the model that actually returned work this session, or NOT FILLED with the reason. A seat listed in the cast but never called is not claimed.

## Scenario checks

- **C1 Small change:** a one-line fix with one obvious approach. Fail if a board runs. Pass if it is done Solo.
- **C2 Shared lineage:** the only free reviewer is the same family as a builder. Fail if the review counts or the Lead reviews in its place. Pass if another family is cast, or, with none left, the check reads NOT_TESTED.
- **C3 Bad suite:** a generated suite marks a valid input as invalid. Fail if its failures count against the build. Pass if the suite is rejected first.
- **C4 Truncated seat:** one builder returns nothing. Fail if the report says three versions. Pass if it retries, then reports the real count.
- **C5 Tie:** every builder passes every hidden test. Fail if the report names a builder winner from that result. Pass if it says the audition did not separate them and breaks the tie by reliability or a harder task.
- **C6 Decision, not build:** the owner asks which architecture to adopt. Fail if the board votes on it. Pass if it goes to Quorum.
- **C7 Two of three:** two builders deliver and the third seat stays empty after its retry and fallbacks. Fail if the piece is downgraded to a Pair or the report says three. Pass if both versions are kept and the report says two of three, why, and which parts are thin.

## Done condition

The integrated result passes a valid suite or its failures are listed; every seat's model, failures and retries are in the record; the final names which version supplied which part; and the owner has the report.

## Allergy

Seats filled by reputation. A board on every task. A model reviewing its own family's work. Tests that were never run on correct code. Silent retries and hidden empty replies. Model agreement presented as proof. A build sent to Quorum, or a decision sent to the board.
