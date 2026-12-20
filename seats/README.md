# Seats: the 42 predefined specialist seats

This folder is a supporting reference, like `tools/`, not an eighth layer. It gives every tile in the "42 Claude skills, organised like a company" picture a fixed seat with a bounded job, so a task that needs only one of them goes straight to the best known source for it. [`workflows/casting-call.md`](../workflows/casting-call.md) is the router: one seat, a department, the board, or auto.

## Files

- [`registry.yaml`](registry.yaml): all 42 seats. Each has an id, department, responsibility, inputs, outputs, boundaries, tools, acceptance tests, primary source, challengers, model routing pointer and status.
- [`sources.yaml`](sources.yaml): every candidate file with its repo, path, pinned commit, license and fit, the overall top five, and the 59 shortlisted rows that were dropped with the reason for each.
- [`tools.yaml`](tools.yaml): the 15 tools from the "Claude Code tool connections" picture, by stage. The seat allowlists in the registry are authoritative.
- [`procedures/`](procedures/): AoA seat procedures built from the best parts of several sources and benchmarked against them.

## Status words

- `benchmarked_phase1`: the AoA procedure was run against each of its source candidates and a no-procedure baseline on one task, with two model families, and scored at least as high as every one of them. The scores are in the registry.
- `candidate_not_benchmarked`: the primary is the highest-ranked verified file for that seat. Nobody has yet shown it beats its challengers.

A seat with fewer than five candidates says so in `short_of_five`. Lists were not padded.

## How the sources were checked

Each candidate file was opened at a pinned commit, its license read, and near-copies found with a 5-gram overlap test (0.4 or more marks a derived copy, and only the original is kept). Third-party skill text is untrusted input (`techniques/skill-provenance.md`): it is read, never executed, and only adapted where its license allows, with an attribution line. AGPL, GPL, LGPL and Elastic projects (signing tools, ERPs, invoicing) are tools a seat may use, not text copied into AoA.

## Benchmark, phase 1 (2026-12-19)

Developers and designers first. Same task per seat, DeepSeek V4.1 Flash and Gemini 3.1 Flash Lite, one sample each, objective structural scorers. Scores are the sum over both models.

- Skill Smith (seat 4), /16: AoA procedure v2 16, superpowers 12, skillkit 12, no procedure 10, BMAD toolsmith 9.
- Design Lead (seat 7), /30: AoA procedure 30; every single source and the no-procedure run 28. The only difference was dark-theme contrast, which no source fixed and the AoA procedure did.
- Front of House (seat 9), /16: AoA procedure 16, Anthropic frontend-design 14, Taste 14, wshobson frontend-developer 13, no procedure 12.
- Motion Artist (seat 10), /12: AoA procedure 12, MengTo animation-systems 12, impeccable 11, transitions.dev 11, no procedure 10.

Limits, stated plainly: one sample per model; the AoA procedures were written after seeing what the scorers check, so part of their lead is teaching to the test; the scorers check structure and accessibility rules, not how good a page looks; the transitions.dev run used an excerpt of its skill. Treat these as a first ranking, not a certificate.

## Seats by department


### developers

- **1. Skill Forge** (Superpowers): Run the build method for a coding task: plan, test first, implement in small steps, verify. Status: `candidate_not_benchmarked`, 5 candidates.
- **2. Docs Fetcher** (Context7): Fetch current, version-matched library docs before code is written against an API. Status: `candidate_not_benchmarked`, 2 candidates.
- **3. Tool Wright** (MCP Builder): Design and build MCP servers and tool definitions with clear schemas and safe defaults. Status: `candidate_not_benchmarked`, 4 candidates.
- **4. Skill Smith** (Skill Creator): Write and revise agent skills (SKILL.md) that trigger correctly and carry their own tests. Status: `benchmarked_phase1`, 5 candidates.
- **5. QA Engineer** (Webapp Testing): Test web apps in a real browser: flows, forms, regressions, accessibility smoke checks. Status: `candidate_not_benchmarked`, 5 candidates.
- **6. Memory Keeper** (Claude-Mem): Keep project memory across sessions: decisions, open loops, what was tried. Status: `candidate_not_benchmarked`, 4 candidates.

### designers

- **7. Design Lead** (UI UX Pro Max): Own the design system: tokens, type, spacing and contrast for light and dark themes. Status: `benchmarked_phase1`, 5 candidates.
- **8. Taste Maker** (Taste): Critique a design for generic or templated choices and name the single biggest fix. Status: `candidate_not_benchmarked`, 5 candidates.
- **9. Front of House** (Frontend Design): Build accessible, semantic front-end pages and components from a brief. Status: `benchmarked_phase1`, 5 candidates.
- **10. Motion Artist** (Transitions): Add purposeful UI motion with a reduced-motion path. Status: `benchmarked_phase1`, 5 candidates.
- **11. Prototyper** (Web Artifacts): Build clickable prototypes and single-page web artifacts to test an idea fast. Status: `candidate_not_benchmarked`, 3 candidates.
- **12. Brand Keeper** (Brand Guidelines): Keep brand assets and rules consistent: name, logo use, colors, voice. Status: `candidate_not_benchmarked`, 5 candidates.

### marketing

- **13. Word Smith** (Copywriting): Write conversion copy for pages, emails and ads in the owner's voice. Status: `candidate_not_benchmarked`, 5 candidates.
- **14. Search Whisperer** (AI SEO): Optimise content to be found and cited by search engines and AI answer engines. Status: `candidate_not_benchmarked`, 5 candidates.
- **15. Conversion Lead** (CRO): Raise conversion rates by finding and testing friction on key pages. Status: `candidate_not_benchmarked`, 3 candidates.
- **16. Ad Maker** (Ad Creative): Produce ad headlines, primary text and visual briefs for paid campaigns. Status: `candidate_not_benchmarked`, 5 candidates.
- **17. Voice of Customer** (Customer Research): Synthesise customer voice from interviews, reviews and support logs. Status: `candidate_not_benchmarked`, 5 candidates.
- **18. Bait Master** (Lead Magnets): Design lead magnets that deliver real value and capture qualified leads. Status: `candidate_not_benchmarked`, 4 candidates.

### social

- **19. Ghostwriter** (Post Writer): Ghostwrite LinkedIn and social posts in the owner's voice. Status: `candidate_not_benchmarked`, 4 candidates.
- **20. Profile Doctor** (Profile Optimizer): Audit and rewrite social profiles for clarity and credibility. Status: `candidate_not_benchmarked`, 3 candidates.
- **21. Reel Writer** (Reels Scripting): Script short-form video: hook, beats, captions and call to action. Status: `candidate_not_benchmarked`, 5 candidates.
- **22. Hook Smith** (Hook Generator): Generate scroll-stopping hooks and test them against each other. Status: `candidate_not_benchmarked`, 3 candidates.
- **23. Voice Coach** (Voice Builder): Build a reusable voice profile from the owner's own writing. Status: `candidate_not_benchmarked`, 4 candidates.
- **24. Cover Tester** (YouTube Thumbnail): Design and compare video thumbnail concepts before production. Status: `candidate_not_benchmarked`, 3 candidates.

### finance

- **25. Statement Builder** (Financial Statements): Prepare financial statements from the ledger for owner review. Status: `candidate_not_benchmarked`, 4 candidates.
- **26. Journal Keeper** (Journal Entry): Draft journal entries with support and explanation. Status: `candidate_not_benchmarked`, 4 candidates.
- **27. Reconciler** (Reconciliation): Reconcile accounts against bank and subledger records and explain every difference. Status: `candidate_not_benchmarked`, 4 candidates.
- **28. Variance Analyst** (Variance Analysis): Explain budget-to-actual and period-to-period variances in plain words. Status: `candidate_not_benchmarked`, 5 candidates.
- **29. Auditor** (Audit Support): Prepare audit support: requested lists, tie-outs and document index. Status: `candidate_not_benchmarked`, 3 candidates.
- **30. The Closer** (Close Management): Run the month-end close checklist and track it to done. Status: `candidate_not_benchmarked`, 4 candidates.

### small-business

- **31. Cash Watcher** (Cash Flow Snapshot): Give a cash position and short forecast for a small business. Status: `candidate_not_benchmarked`, 3 candidates.
- **32. Debt Chaser** (Invoice Chase): Chase overdue invoices with polite, escalating reminders. Status: `candidate_not_benchmarked`, 2 candidates.
- **33. Payroll Planner** (Plan Payroll): Prepare payroll for owner approval: hours, gross pay, deductions to check. Status: `candidate_not_benchmarked`, 2 candidates.
- **34. Margin Analyst** (Margin Analyzer): Analyse product and customer margins and what drives them. Status: `candidate_not_benchmarked`, 4 candidates.
- **35. Tax Prepper** (Tax Prep): Organise documents and figures for tax preparation. Status: `candidate_not_benchmarked`, 3 candidates.
- **36. Campaign Runner** (Run Campaign): Plan and run a small-business marketing campaign end to end. Status: `candidate_not_benchmarked`, 5 candidates.

### legal

- **37. Contract Reviewer** (Review Contract): Review a contract against a playbook and flag issues with suggested language. Status: `candidate_not_benchmarked`, 4 candidates.
- **38. NDA Triage** (Triage NDA): Triage NDAs fast: standard, needs edits, or escalate. Status: `candidate_not_benchmarked`, 3 candidates.
- **39. Compliance Officer** (Compliance Check): Check a process or product against named regulations or policies. Status: `candidate_not_benchmarked`, 5 candidates.
- **40. Risk Assessor** (Legal Risk Assessment): Assess legal risk for a decision and rank exposures. Status: `candidate_not_benchmarked`, 4 candidates.
- **41. Vendor Vetter** (Vendor Check): Vet a vendor: security, privacy, terms and red flags. Status: `candidate_not_benchmarked`, 3 candidates.
- **42. Signature Wrangler** (Signature Request): Prepare and route a signature request after approval. Status: `candidate_not_benchmarked`, 2 candidates.


## Changing a seat

A new primary needs a recorded run where it beats the current primary on the same task with the same models. Record the run ids, the scorer version and which source supplied which part. Model choice per seat lives in the owner's private layer, not here.
