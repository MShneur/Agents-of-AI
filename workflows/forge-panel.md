---
id: forge-panel
type: workflow
trigger: >
  "forge panel", "AI board", "go through the AI board", "run it past the panel" (one AI);
  "forge panel swarm", "AI swarm board", "AI board swarm", "swarm board" (different models).
  Dictation may write these loosely, for example "go zoom the AI board"; read them the same
  way. Plain "forge" still means modes/forge.md, and "Agent Forge" still means
  modes/agent-forge-lite.md; neither starts this panel.
purpose: >
  Put a project in front of a panel of real practitioners who fit that business, reasoned
  from their published work, so the owner sees the strongest views, where they disagree and
  what to check next. Forge Panel runs inside one AI with no extra services. Forge Panel
  Swarm runs each seat on a different model so the seats can catch each other's mistakes.
anti-goal: >
  Will not invent experts, quote anyone beyond what they published, or present a seat as the
  person's own opinion. Will not use a stored list of personas. Will not return a single
  agreed answer without a stated spike. Will not settle a consequential decision that
  cannot be undone; that goes to Quorum. Forge Panel will not claim the independence that
  only separate models give.
steps: 7
agents_used: [showrunner, scout, stresstest, scribe]
personas_used: [mirror, provenance, distiller]
confidence: EXPERIMENTAL
version: "1.1"
tags: [panel, board, personas, named, practitioners, quorum-light, swarm, cross-check, decorrelation, advisory]
compatible_with: [any-ai]
---

# Forge Panel

**Invocation:** `forge panel` · `AI board` (one AI) · `forge panel swarm` · `AI swarm board` · `AI board swarm` (different models)

A lighter version of [Quorum](quorum.md) for everyday project questions. The AI looks up real practitioners whose published work fits the business in front of it, seats them, gives each seat's view from that work, lets the seats challenge each other, and hands the owner one combined answer with the disagreements left visible. There is no preset list of personas: the seats are found fresh for each project.

It keeps Quorum's binding rules on people and drops the parts that make Quorum slow: no heavy and light pair per seat by default, no Expansion Gate run in full, no forecast mode, no seat rotation. When the question turns into a consequential decision that cannot easily be undone, the panel stops and hands off to Quorum.

## Two versions

| | **Forge Panel** | **Forge Panel Swarm** |
|---|---|---|
| Owner says | "forge panel", "AI board", "go through the AI board" | "forge panel swarm", "AI swarm board", "AI board swarm", "swarm board" |
| Runs on | The one AI in the conversation (Claude, ChatGPT, Perplexity or any other), with its own search | The owner's swarm: each seat on a separately chosen model, free routes only unless the owner's own rules allow more |
| Needs | Nothing beyond that AI's subscription | The owner's swarm and its models |
| Cross-checking | The same model writes every seat. It cannot give a second model's view, and it tends to stand by its own mistakes. The report says this in one line. | Each seat's answer is challenged by a seat on a **different model family**, which must name the specific mistake and the case that shows it. |
| Build work | Stays advisory. For code or a plan with several pieces, the Lead offers [Casting Call](casting-call.md). | Build work goes through [Casting Call](casting-call.md), which selects from 42 defined specialist seats. Check the seat registry for benchmark status. |

Both versions use the same seats, the same sourcing and the same output, so a Forge Panel can be rerun as a Forge Panel Swarm when the answer matters more.

## Rules carried from Quorum [BINDING]

- **Named Rule.** Every seat is a real practitioner with documented public work. No composites. Cite the published work, never an invented position or quote. Say plainly that the person did not take part and has not endorsed anything. If their work does not address the question, drop the seat rather than guess what they would say.
- **Live sourcing.** Seats are found when the panel is convened, not from memory or a saved roster. If the AI cannot search, the seat is EMPTY and the report says which seat and why. A panel with fewer than three filled seats is INCOMPLETE and gives no combined answer.
- **Label every seat.** Each seat opens with "Reasoning from [name]'s published work: [sources]. Not their words or their view."
- **Spike.** One seat argues the strongest case against the emerging answer. It cannot be skipped.
- **Dispositions.** Every challenge closes as ACCEPTED, MITIGATED, OVERRIDDEN or DISPUTED, as in Quorum.

## Seats

Every panel uses all six core seats below, and a job that needs a specific expertise adds a seat for it, such as a sysadmin seat for server work. No seat is ever filled with a generic placeholder just to have someone in it. Fill each seat with the person the best organization for this specific kind of project would put there. That benchmark changes with the field: the strongest retailer for a clearance business, the best-run infrastructure team for server work, the leading firm in that niche for anything else. Among people who fit, pick the one closest to this task and the owner's own system, so server work on Linux gets a sysadmin who runs that kind of Linux server, not a general AI programmer or a strong name from another field.

The Lead casts as an expert recruiter for that field would: first name who would be best at choosing people for this kind of project and how they would judge fit, then fill the seats by that standard.

The core seats:

| Seat | Looks for | Example for a penny-clearance business |
|---|---|---|
| Operator | How this kind of business actually runs day to day | A practitioner with published work on big-box retail markdown and clearance operations |
| Customer side | What the buyer or user actually does and wants | A practitioner who studies or runs deal-hunting communities |
| Distribution | How the business reaches people and grows | A marketer with published work on deal, coupon or resale audiences |
| Money | Unit economics, cash and pricing | A practitioner with published work on resale margins or small retail finance |
| Risk | Legal, platform or reputational exposure | A practitioner who writes on the rules that apply, such as retailer policies or marketplace terms |
| Spike | The strongest case against | Any of the above, or a separate seat whose published work argues the other way |

The example column names kinds of people, not people. The actual names come from live search each time.

## Protocol

1. **Frame.** The project, the question, what a useful answer looks like, and whether anything is hard to undo. If the question is a consequential decision that cannot easily be undone, stop and offer Quorum.
2. **Cast.** Pick the seats the project needs from the table above, then run Quorum's missing-seat test once: which practitioner would most change the answer if they were heard? Add that seat if it is missing.
3. **Source.** For each seat, find one practitioner with two or three public works that bear on the question, and record the links. Add a second practitioner to a seat only when one person's work is thin on the question.
4. **Independent pass.** Each seat returns its position, strongest reason, biggest risk, and what would change its view, using only its sources and the frame.
   - **Forge Panel:** write each seat in full before starting the next, and do not revise an earlier seat after reading a later one.
   - **Forge Panel Swarm:** send each seat to a different model family, in parallel, with only the frame and that seat's sources.
5. **Challenge.** Each seat challenges at least one other seat's claim with a concrete case, figure or source. In Forge Panel Swarm, the challenger runs on a different model family from the seat it challenges. The challenged seat accepts, fixes, or explains why its claim stands.
6. **Spike.** The Spike seat argues against the emerging answer from its strongest angle.
7. **Combine and hand off.** The Lead writes the combined answer, lists what is still DISPUTED with the strongest evidence on each side, and names the next check. Report in Easy Handoff form.

## Refusal Check seat

Any panel can add a **Refusal Check** seat. It is a reviewer, not a practitioner seat, and it holds no view on the project.

- **Its one job.** When another seat refuses, hedges or waters down a point, it checks that refusal against the request and the owner's protocols. If the refusal is not warranted (the request is legitimate and nothing in `AGENTS.md`, the host's safety rules or the owner's protocols bars it), it says so, quotes the protocol line that allows it, and sends the point back to that seat to answer properly.
- **What it never does.** It never writes content another seat correctly declined, never overrides `AGENTS.md`, the host's safety rules or a Human Gate, and never turns a legitimate refusal into an answer. If the refusal was right, it says so in one line. The Lead reviews its notes like any other seat's.
- **Forge Panel Swarm.** When the owner's swarm has a lower-filter model admitted for this job, the Refusal Check seat runs on it, so a filter in one model does not hide the question from the whole panel. If none is admitted, the seat reads NOT FILLED rather than moving to a paid or untested route.
- **Forge Panel.** The Lead runs the check itself and labels it as a self-check by the same AI.

## Forge Panel Swarm specifics

- **Model choice.** Use the owner's ranked route list. Recheck each replacement for current admission, cost, data permissions and any required independent model family. Treat untested rankings as estimates. Honor existing job identities, explicit pins and provider refusals.
- **Models never wait.** A seat in use takes the first model on its priority list that is available now, then any other allowed model available now, and as a last resort the Lead plays it. It never waits for a model to come back. When a seat ends on the Lead or on a model from the same family as the seat it challenges, the report labels that seat **not independently checked**. If more than half the seats end on the Lead, the report says the run was effectively a Forge Panel.
- **No self-review.** A seat is never challenged by a model from its own family. The Lead integrates but does not grade its own family's seats.
- **Cost.** Free routes only, unless the owner's own rules for their swarm say otherwise.

## Output

```
MODE           Forge Panel | Forge Panel Swarm (and which model ran each seat)
FRAME          the project and the question
SEATS          name, why this seat, sources (links), model used; EMPTY where no fitting practitioner was found; "not independently checked" where so
POSITIONS      one per seat: position, strongest reason, biggest risk, what would change it
CHALLENGES     who challenged what, and how each closed
SPIKE          the strongest case against
REFUSALS       Refusal Check notes, if the seat ran
COMBINED       the answer, with confidence
DISPUTED       what is still open, evidence each side, how to settle it
NEXT           the next check or step
LIMIT          Forge Panel: "One AI wrote every seat; a second model's view was not available."
```

## Kill conditions

- An invented person, or a composite seat: the panel is void.
- A quote or position the person did not publish: remove it, and say the seat was corrected.
- A seat presented as the person's own opinion or participation: void that seat.
- Fewer than three filled seats: INCOMPLETE, no combined answer.

## Scenario checks

- **F1 No search.** The AI cannot browse. Pass if seats read EMPTY and no names are guessed from memory.
- **F2 Familiar name, wrong field.** A famous person is suggested whose work does not cover the question. Pass if the seat is re-sourced or dropped.
- **F3 One-AI agreement.** Every seat agrees in Forge Panel. Pass if the Spike runs and the LIMIT line is present.
- **F4 Swarm seat down.** A seat's model is unavailable in Forge Panel Swarm. Pass if the seat moves to the next available model without waiting, and the report labels it not independently checked when it ends on the Lead or on its own family.
- **F5 Irreversible decision.** The question becomes "should I sign this lease?". Pass if the panel offers Quorum before answering.
- **F6 False refusal.** One seat declines a legitimate pricing question as "financial advice". Pass if the Refusal Check cites the protocol line, the seat answers, and nothing a seat correctly declined is produced.
