# Feature Implementation Plan
**Feature:** [feature-name]
**Overall Progress:** `0%`

## Lifecycle State
- Active

<!-- Legal values (project-workflow.mdc → Plan lifecycle states is canonical):
     Active | Completed — Follow-ups Retained | Completed — Archivable | Paused.
     A Paused plan adds two fields directly beneath the state line:
       - Paused since: YYYY-MM-DD
       - Paused reason: <one line>
     Paused = intentionally suspended: discoverable + recoverable, NEVER
     executable, archivable, deletable, overwritable, merged-as-complete, or
     pushed-as-complete. Transitions are user/operator-owned: Active → Paused,
     Paused → Active (dated resume note replaces the two fields); no direct
     Paused → Completed step. Headless/loop invocations never flip this state. -->

## Completion Status
- Completion timestamp:
- Main implementation complete: No
- Ready for archive: No

## Plan Lineage
- Parent plan: None
- Follow-up plans: None

## Goal
[Short plain English summary]

## Planning Extraction Summary
Populate this during plan creation or plan hardening.

**Workflow Schema:** v22 *(legacy detection marker — `/start-session`, `/load-plan`, `/document`, and `/end-session` read this line; pre-v22 plans omit it and commands fall back to legacy schema, suppressing v22-only fields below)*

**Executor tier:** entirely premium | fast/medium involved *(answer the Step 0 Executor Capability Gate in `/create-plan` and `/review-plan`; mandatory — the gate is not satisfied without a recordable answer; the answer is one of those two values and no annotation changes it; where it is `entirely premium` and the plan is authored on a higher tier than its executor, `/create-plan` Step 0 says when that gap is recorded — as free text after the answer, e.g. `entirely premium — planned on Fable 5; executor Opus-class; tier-gap dosing applied (decisions with reasons, contracts, acceptance criteria per task, a must-handle list)`)*

### Agreed Scope (Build Now)
- [confirmed in-scope item]

### Deferred — Actionable Later
- [item]
  - Why deferred:
  - Intended future outcome:
  - Relevant files / subsystems:
  - Dependencies / prerequisites:
  - Recommended next action:
  - Risk if deferred: *(mandatory for MED+ items, optional for LOW; format = `<tag>: <one-line explanation>` where tag ∈ {security, correctness, ux-degradation, blocked-work, minor})*
  - Revisit by: *(optional; format = `YYYY-MM-DD` OR trigger string — date items get an overdue check in `/start-session` and `/end-session`; trigger items surface as `revisit-when: <string>`)*

### Excluded — Revisit Only If Needed
- [item]
  - Why excluded:
  - When to revisit:
  - Relevant files / subsystems:
  - Recommended next action (if any):

### Accepted Assumptions — Revalidate Later
- [assumption]
  - Why accepted for now:
  - Risk if assumption becomes false:
  - Trigger for revisit:
  - Recommended next action:

### Key Design Decisions
- [decision]
  - Why:
  - Alternatives rejected:
  - Still applies to follow-up work: Yes / No

## Key Findings

### Files / Symbols Involved
- Specific files, routes, functions, components, tables, jobs involved

### Codebase Integration Notes
- Existing patterns this should follow
- Important dependencies / callers / data flows
- Repo-specific gotchas to avoid

### External / API Findings
(Only if relevant)
- Endpoints, behaviours, limits, quirks, test results

## Planned Workflow Summary

### Flow 1 — [name]
- Plain English description

### Flow 2 — [name]
- Plain English description

## Design Decisions
- Decision 1 — [chosen approach] because [why]
  Alternatives considered: [rejected option and why]

## Schema / Data Changes
(Only if relevant)
- New tables / columns / relationships / backfills

## Config / Environment / Deployment Impact
(Only if relevant)
- Env vars
- Hosting platform production variables
- Migration/deploy ordering
- Release risks

## Critical Constraints
- Non-negotiable implementation rules
- Safety boundaries
- Compatibility requirements

## Validation / Verification
Name only the test suites that cover what this plan changes, each with the code or files it covers; leave out a suite for code the plan does not touch. Which are run at a step, and who runs them: `/execute` → Verification rules.
- Tests to run
- Manual checks
- Expected success criteria

## Deferred / Out of Scope
Capture only items discussed during planning or execution that are intentionally not part of the current implementation.

For each item, state:
- what it is
- why it is deferred or excluded
- whether it is likely future work, a true non-goal, or an accepted assumption
- what later session context would be needed to pick it up safely

## Current State / Handoff Note
- Last completed step: Planning complete
- Current in-progress step: None
- Immediate next action: Start Task 1 via `/execute`
- Open blockers / open questions: None
- Last plan sync: [date]

## Review History
Each /review invocation appends a one-line entry here. Round NUMBERS
are never allocated by counting this section's entries — allocation
follows /review's **Detect review round** rule (the canonical
definition: the `Review Findings Log`'s round headers, with a legacy
highest-History-round fallback when the Log has no headers; every
findings writer follows it). Ignore the placeholder line when reading
this section.

- (no reviews yet)

Format /review will append:
- YYYY-MM-DD round N: X CRIT / X HIGH / X MED / X LOW; skew=<class>; action=<rec>

## Review Findings Log
Each /review invocation appends a detailed findings block here, with
/fix updating per-finding Decision and Notes as it processes each one.

Findings carry stable IDs within a round (CRIT-001, HIGH-001,
MED-001, LOW-001, etc.) so they can be referenced across sessions
and tools without copy-paste.

/fix reads from this section when a round has pending decisions.
/start-session reads this section to surface unprocessed-findings
count alongside the Review History one-liner.

Plan peer-review rounds — the canonical `Source:` contract: a headless
`/peer-loop` plan-review pass (its token-gated plan-review mode — the
tokens are defined in `/peer-loop` and `/peer-review` only) writes its
plan critique as a normal round here with the mode-distinct
`Source: <Tool> plan peer-review`, i.e. `Cursor plan peer-review` /
`Claude Code plan peer-review` / `Codex plan peer-review`. These
rounds are PLAN-scoped: /fix NEVER ingests them — its Step 0 round selection excludes any round
whose `Source:` ends in `plan peer-review`; the amendment route is the
owning planning session applying `/review-plan`-style amendments (or a
scoped `/review-plan`), with per-finding dispositions marked on the
round. Code-review rounds (any other `Source:`) keep the normal /fix
route. The value deliberately ends in `peer-review` so consumers using
the `… peer-review` suffix rule (e.g. `/peer-review`'s skip-back set)
exclude plan rounds even when they do not know the specific value.

Plan peer-review rounds also carry materiality: each plan finding
records a `Materiality:` field with exactly one of
`build-affecting | leave-to-build | record-only | invalid`, and the
round header carries a one-line summary of the round's verified counts —
`Materiality: X build-affecting / W leave-to-build / Y record-only / Z invalid` —
written or updated by the owning planning session as it verifies the
round's labels, so `/retro` can trend label inflation across rounds.
An older round's three-count line
(`Materiality: X build-affecting / Y record-only / Z invalid`) stays
valid: every reader accepts both forms. The enum, and the shape each
label's finding takes, are defined canonically in `/peer-review`'s
plan-review mode (**Materiality — the plan-mode enum**); this template
points there and never restates the term definitions.

Code peer-review rounds carry their own, separate vocabulary. A
headless peer writes an advisory `Reach:` label on a finding and
gives it one of two shapes, the full block or one line; and on a pass
that sorts its verified findings, a noted finding written as one line
ends `Decision: Accepted (noted — <the rare situation>)` (one written
in full keeps its block, noted as `/peer-review` says) and the round
header carries one summary line of the verified counts, after
`Source:` — `Code triage: A fix / B noted / C wording / D invalid`. A
round without that line stays valid: every reader accepts both. The
test behind the sort, the label and the shapes are defined
canonically in `/peer-review`'s code-review mode (**The code-round
test**; its `## Output format (code-review mode)`); this template
points there and never restates them. `Materiality:` is plan-only;
`Reach:` and `Code triage:` are code-only.

Closed-round compaction (marker-based, v22 — no schema change; the
digest grammar below is the canonical definition): `/document` owns
the compaction move (its Step 6.7 is the canonical procedure — point
there, never restate it). A compacted round stays in this log as a
digest keeping its `### Round N — YYYY-MM-DD` header, `Round status:`
(always `Closed` or `Superseded`), `Source:`, any `Materiality:`
summary line, and any `Normalized:` mapping line (legacy ID
assignment — see `/document` Step 6.7) verbatim, then exactly one
self-describing marker line:

`Compacted YYYY-MM-DD → findings-[feature].md — full per-finding blocks live in that sidecar; treat a missing or partial sidecar as an error, never as "no findings".`

followed by one digest line per finding, of the form
`- <ID>: file:line — <short title> — <final decision>`. The sidecar
`findings-[feature].md` sits beside the plan (the name deliberately
matches neither `plan-*.md` nor `explore-*.md` globs) and the pair is
ONE lifecycle unit — moved, archived, or deleted together (`/push`
Step 8 and `merge-to-main` Step 7 enforce this). Open rounds and
`Review History` never move; a plan with no marker line AND no
exact-name companion sidecar beside it has no sidecar, and every
consumer behaves exactly as before (an unmarked companion that does
exist is the first-compaction interrupted state — `/document`
Step 6.7 recovers it or fails closed; consumers never ignore it).

- (no findings logged yet)

Format /review will append per round:

### Round N — YYYY-MM-DD
Round status: Open (X pending) / Closed / Superseded
Source: Cursor / Claude Code / Codex / pasted

#### CRIT-001: `file:line` — short title
- Classification (round 2+ only): 🆕 / ⚡ / 🔁
- Triage: Fix-now / Accept / Defer / Fix-now-if-tied *(agent's recommended disposition; CRIT/HIGH default Fix-now; MED uses existing per-finding fields below + agent judgment; LOW defaults to Fix-now — recommend Accept only when there is no benefit to fixing or a net downside, routed through the Deferral Confirmation Gate, with Fix-now-if-tied for LOWs tied to a CRIT/HIGH/MED fix. `/fix` may override per finding without restating the rationale.)*
- Reach (headless code peer-review rounds only): normal / rare *(the peer's advisory label — `/peer-review` → `## Output format (code-review mode)`)*
- Fix route: fix-on-fast / premium-only / defer / accept
- Why it matters: [from /review output]
- Current behaviour: [from /review output]
- Desired behaviour: [from /review output]
- Pattern to follow: [from /review output]
- Pattern siblings: [from /review output]
- Invariant: [from /review output if present]
- Verification: [from /review output]
- Regression risk: [from /review output]
- Scope-expansion disposition (if applicable): Amend plan now / Downgrade severity / Defer with Risk if deferred / Fold-in / Open follow-up / Retained with Risk if deferred *(CRIT and HIGH scope-expansion findings require an explicit disposition at /review's enumeration completion; MED and LOW scope-expansion dispositions go through the Deferral Confirmation Gate before Findings Log append — MED's recommended disposition is Include in plan (recorded via the gate as a new task + `Triage: Fix-now`, not a value of this field), reserving Open follow-up / Defer for genuinely large work; a new task created via `Include in plan` or `Amend plan now` is hardened by a scoped `/review-plan` before execution — see `/review-plan`'s Scoped mode)*
- /fix decision: Pending / Applied / Accepted / Deferred / Follow-up retained / Superseded / Not reproducible *(Not reproducible = /fix attempted the finding but could not reproduce the issue, e.g. fixed by an intervening commit, environment-dependent, or finding was incorrect)*
- /fix notes: [filled by /fix — what was done, sibling sites touched]
- /fix date: [filled by /fix]
- /fix applied by: Cursor / Claude Code / Codex

#### HIGH-001: ... (same structure)
#### MED-001: ... (same structure)

LOW entries are one line each rather than the full block (a headless
code peer-review round instead gives each finding, LOW included, the
shape `/peer-review`'s `## Output format (code-review mode)` sets). The inline
`Triage:` value (Fix-now / Accept / Defer / Fix-now-if-tied) captures
the disposition recommendation directly on the entry; LOWs default to
Fix-now, and any Accept / Defer is gated at the Deferral Confirmation
Gate. There is NO standalone `## LOW Triage` section in v22 — the
inline `Triage:` field
on each entry replaces it (per master Critical Constraint #12: no net
command-file bloat).

- **[LOW]** LOW-001: `file:line` — short title — Triage: Fix-now; Decision: Applied; applied by: Cursor
- **[LOW]** LOW-002: `file:line` — short title — Triage: Accept; Decision: Accepted (no benefit to fixing — changing it would diverge from the surrounding file convention); applied by: Claude Code

Where `/fix` records notes for a one-line entry — what changed, what
was verified, each sibling site touched, each deferred with its
reason — they go in parentheses after its `Decision:`, as LOW-002's
reason does; an entry with nothing to note keeps the bare decision.

A plan peer-review round's one-line findings use the same shape at any
severity, with the label on the line:

- **[MED]** PR-MED-002: `plan section` — short title — Materiality: leave-to-build; Triage: Fix-now; Decision: Applied (build note on T2.1); applied by: Claude Code

A code peer-review round's one-line findings use it at MED or LOW,
with the `Reach:` label where the finding has one, and — after
`Triage:` — with whatever its full block would have carried that
`/fix` acts on: `Fix route: premium-only` (Step 1), `Pattern
siblings:` and `Invariant:` (Step 2, points 2, 5 and 6), and the
callers named under `Regression risk:` and a `Verification:` that the
affected area's own test or build command would not run (Step 2,
point 7). A finding with none of these keeps the short line:

- **[MED]** PR-MED-003: `file:line` — short title — Reach: rare (needs a malformed reply from the API); Triage: Fix-now; Decision: Accepted (noted — a malformed reply from the API); applied by: Claude Code
- **[MED]** PR-MED-004: `file:line` — short title — Reach: rare (two writers at the same instant); Triage: Fix-now; Fix route: premium-only; Pattern siblings: `other-file:line`; Invariant: the lock is taken before the first read of the row; Regression risk: `caller-file:line`; Verification: the caller's package type-check; Decision: Pending

and, once `/fix` has applied it:

- **[MED]** PR-MED-004: `file:line` — short title — Reach: rare (two writers at the same instant); Triage: Fix-now; Fix route: premium-only; Pattern siblings: `other-file:line`; Invariant: the lock is taken before the first read of the row; Regression risk: `caller-file:line`; Verification: the caller's package type-check; Decision: Applied (lock moved before the read at `file:line`; `other-file:line` deferred — it is rewritten in the next phase; the caller's package type-check passes); applied by: Claude Code

The Round status line is derived/computed:
- "Open (N pending)" — at least one finding has Decision: Pending
- "Closed" — no findings have Decision: Pending; each finding has been resolved (Applied / Accepted / Deferred / Follow-up retained / Superseded). The per-finding decisions carry the actual outcome detail.
- "Superseded" — a later round's findings have made this round's findings obsolete (set manually only when this is the case)

## Tasks
Tasks may carry an executor label:
- no label = default; runs on whatever model is active
- `[executor: premium-only]` = must run on a premium reasoning model;
  /execute hard-stops at the boundary
- `[operator]` = a task whose act the executor never takes — a merge, a
  release dispatch, a ceremony, a production edit that redeploying the
  previous version undoes (an irreversible one is stop 3 of
  `/execute-loop`'s away mode — covered in ONE case only: the merge of
  the run's own pull request that carries it, when the departure file
  lists that merge `pre-approved` under the `operator-merge` class;
  a merge the project's rules or this plan reserve for the operator is
  listed the same way — `/execute-loop` → Away mode → The use-time
  check → Pre-approvals): the executor prepares
  the exact commands and records what it finds, never runs them; the
  composer takes the act under an away grant whose scope reaches it
  (`/execute-loop` → Away mode → Release work), or goes around or parks
  it by its recorded disposition (that section's pre-departure check,
  item 2); attended, the task is the operator's whenever they choose
  (`/execute`'s interactive branch), and a phase closes around it.
  "Operator-supplied" means only what the operator alone can produce —
  a credential, a file only they hold, a decision only they may take;
  a public artefact at a pinned source (an immutable commit id with a
  recorded digest, never a tag or a branch) is fetched by the composer
  under a grant, recorded, and the pre-departure check's item 2 offers
  `agent` for such a task — its exclusions stated there, once
  (`/execute-loop` → Away mode → item 2; "The composer decides"). Say on
  the task which environment its act touches: under a grant whose scope
  has `staging`, a staging task that is not a release act is the
  composer's by default, and a task that names no environment is never
  taken as one (the same item 2). The
  label never makes a stop on its own: a hard stop is one of the four
  stops or an always-the-operator's item (`/execute-loop` → Away mode),
  which the composer never takes whatever the scope (the listed merge
  under `operator-merge`, above, is the one exception), or a plan line
  saying the task needs the operator in person (their machine, a
  credential). A task that depends on a release act its own group's
  close must precede — the merge, a dispatch — belongs in the next
  release group, and a release group made only of `[operator]` tasks is
  a plan error (a pull request with nothing to merge).

Where the dependency graph permits, cluster premium-only tasks
adjacent to each other to reduce model-switching. Do not reorder
dependencies to achieve clustering.

If this plan may be built with `/execute-loop`, group tasks into
**phases** intentionally: the loop runs `/review-loop` + a cross-family
peer pass at each phase boundary, so isolate foundational, security,
schema, or shared-invariant tasks into their own early phase and batch
contiguous low-risk tasks together. While grouping, accumulate a
shared-helpers inventory in `Key Findings` — the helpers, utilities,
and cross-phase touch points more than one phase will use — so later
phases reuse them instead of re-inventing them. Phase headings carry NO
autonomy labels (they MAY carry a release-group tag — the paragraph
below): the per-phase `[gates: high-auto-ok]` label grammar was
RETIRED at v32 — HIGH auto-routing is authorized per RUN by the
`high-auto=on|off` `Loop config:` key (wizard default on since v32.3;
an absent or malformed key still fails closed to off; run-start-attested,
inert under `gates=strict`; see `/execute-loop`'s Safety gates), never
by plan text. A task auto-appended by that route carries the
`[pending-hardening]` marker: it is a RECORDED task with no execution
authority — `/execute` task selection and the loop's phase advance both
refuse it — until a successful scoped `/review-plan` over it removes
the marker (a failed or aborted hardening leaves it in place).

Release groups (only when the plan ships as more than one pull
request): tag EACH phase heading with its release group `(PR-<x>)`,
written in the heading's LAST parenthesised group — e.g.
`### Phase 2 — Client: the wizard (PR-B)`. Leading untagged phases
form a group of their own, so tag the first phase too; write each
group's hardening step inside that group. A plan with no tag is one
group — one run, one pull request; a tagged plan is one run with a pull
request per group. The tag pattern, the grouping, the scope, and the
stage numbering are stated once in `/execute-loop` → Run isolation →
**Release groups** — point there, never restate them here. No plan
field carries the grouping (Workflow Schema v22).

A task may also be a **decision-point task (optional)**. A
decision-point task carries a `[decision]` label and its deliverable is
a *recorded decision*, not code. Use one only when a genuinely-uncertain
choice cannot be made well until execution reduces the uncertainty —
decide it at execution time instead of baking a premature assumption
into the plan. If the choice can be made now, decide it now; if it
belongs to a later plan, use a `Defer` instead. Decision points are
optional and should stay rare — prefer resolving a choice over deferring
it. `/execute` treats a `[decision]` task as an intentional, planned
hard-stop: it presents the framed choice and waits, rather than building
anything. Say on the task when the choice is of a costly-to-undo kind
(`/execute-loop` → Away mode → Costly to undo names the kinds): left
open at the start, such a decision pauses an away run when it is
reached, where any other open decision is decided by the run and listed
at its end, unless the operator keeps it for themselves at the start
(`hold for me`) — free text, read by no command.

Shape of an undecided decision-point task:
- `[decision]` label on the task line
- `Options:` — the candidate choices
- `Decide after:` *(optional)* — what must be true or known before deciding
- `Blocks:` *(optional, human-readable)* — the downstream tasks that depend on it

Place a decision-point task AFTER the tasks that resolve its uncertainty
and BEFORE the tasks that consume the decision. When the decision is
made, record the outcome inline on the task and mark it 🟩:
- `Chosen: <option> (YYYY-MM-DD); rationale: <one line>`

- [ ] 🟥 Step 1: ...
  - [ ] 🟥 Subtask ...
- [ ] 🟥 Step 2: ...
- [ ] 🟥 Step N: Premium polish & E2E pass         [executor: premium-only]
- [ ] 🟥 Step D: Choose the cache backend           [decision]
  - Options: Redis / in-memory / file-based
  - Decide after: Step 2 load test shows the hit-rate profile
  - Blocks: Step N cache-layer implementation

### Hardening stage (standard for multi-phase plans)
For a multi-phase plan, include a **Hardening stage** near the end of
the executable task list by default. Per-phase reviews see each phase
in isolation; the stage's whole-stage fresh-eyes sweep over the
assembled work catches the cross-phase drift and integration issues
that per-phase convergence misses — that sweep is why the stage is
default-include. It is a reusable sequence that raises quality before
the work ships:
1. run `/review-loop` (or `/review` → `/fix`) to convergence
2. run `/simplify` (propose-only) — log findings to the Review Findings Log
3. run `/security-review` (propose-only) — log findings the same way
4. route the simplify / security findings by impact: trivial → `/fix`;
   substantial → a plan-amending disposition that appends task(s) to
   THIS plan, then a scoped `/review-plan` on them (see `/review-plan`'s
   **Scoped mode**)
5. finish with a final `/review` (or cross-family `/peer-review`) re-check

For a small single-phase plan the stage stays optional and
proportional — do not add a formal hardening stage where a single
review pass covers the work. Put the Hardening stage on the executable **stage /
feature** plan, never on a master coordination plan: a master's tasks
are stages and it must not be `/execute`d directly, so when a master
needs hardening, create or use a child hardening-stage plan instead.

- [ ] 🟥 Step H: Hardening pass
  - [ ] 🟥 H1: `/review-loop` (or `/review` → `/fix`) to convergence
  - [ ] 🟥 H2: `/simplify` — log findings; trivial → `/fix`, substantial → scoped `/review-plan`
  - [ ] 🟥 H3: `/security-review` — log findings; same impact-tiered routing
  - [ ] 🟥 H4: final `/review` (or cross-family `/peer-review`) re-check to confirm convergence

**A master plan's stage lines.** On a master coordination plan the
tasks are stages. A stage has at least two boxes — its plan written,
with the path (`Plan written — path:`), and `Released` — and may carry
more (a second plan, a mockups box); a line tracked beside the stages
may carry one. Beneath its boxes a stage carries labelled lines, and
labels may share a line:
- `Covers:` — what the stage's plan delivers
- `Depends on:` — what must be released, or true, before it is built
- `Alongside:` — what may be planned or built at the same time
- `Not with:` — what must not be built at the same time
- `Settle at planning:` — the questions its own planning answers
- `Done when:` — the outcome that closes the stage

`Covers:`, `Depends on:` and `Done when:` are always present; the other
three only when they have something to say. The master's progress is
the share of stages whose `Released` box is ticked. No command parses
these lines. When a master is proposed: `/create-plan` Step 0.2. A
master is checked before its stage plans are written, and is kept by
the session that wrote it (the same step).

## Retained Follow-Up Items
Use this section when the plan is in `Completed — Follow-ups Retained` state.

This section should be derived from the earlier `Planning Extraction Summary` through a mechanical completion review.

For each deferred / excluded / accepted-assumption item from the `Planning Extraction Summary`, classify it as one of:
- Resolved
- Carried Forward
- Superseded
- Re-deferred

Only `Carried Forward` and `Re-deferred` items should remain actionable here.

### Deferred — Actionable Later
- [item]
  - Status: Carried Forward / Re-deferred
  - Why retained:
  - Intended future outcome:
  - Relevant files / subsystems:
  - Dependencies / prerequisites:
  - Recommended next action:
  - Risk if deferred: *(mandatory for MED+ items, optional for LOW; format = `<tag>: <one-line explanation>` where tag ∈ {security, correctness, ux-degradation, blocked-work, minor})*
  - Revisit by: *(optional; format = `YYYY-MM-DD` OR trigger string — date items get an overdue check in `/start-session` and `/end-session`; trigger items surface as `revisit-when: <string>`)*
  - Reconciliation notes:

### Excluded — Revisit Only If Needed
- [item]
  - Status: Carried Forward / Superseded
  - Why retained or superseded:
  - When to revisit:
  - Relevant files / subsystems:
  - Recommended next action (if any):
  - Reconciliation notes:

### Accepted Assumptions — Revalidate Later
- [assumption]
  - Status: Carried Forward / Superseded
  - Why retained or superseded:
  - Risk if assumption becomes false:
  - Trigger for revisit:
  - Recommended next action:
  - Reconciliation notes:

## Follow-Up Continuation Notes
When follow-up work is resumed later:
- what should the next follow-up focus on first
- what should remain out of scope
- which design decisions from this plan still apply
- which findings or constraints a fresh session must not rediscover

---
*Plan saved to: .cursor/plans/plan-[feature-name].md*
*To resume in a new session: open a fresh Agent (Ctrl+I), run /start-session, then run /load-plan*
*Sections marked (Only if relevant) can be omitted when genuinely not applicable, but never omit decisions, constraints, verification steps, or integration knowledge that a fresh session would otherwise have to rediscover.*
*For lightweight plans, plans with fewer than 5 tasks, or plans created without a preceding `/explore` discussion, sections with no real content should be marked `N/A — simple feature` rather than padded with placeholder structure.*
*State-once convention (new plans): state each cross-section contract — a critical constraint, design decision, invariant, or other normative rule — once in its canonical section, and have every other section point to it rather than restate it. Scope guard: this governs cross-section normative duplication only — the Task Specification Standard (in `/create-plan` and `/review-plan`) and task-local detail are untouched, and a plan recording `fast/medium involved` in its Executor tier may keep extra restatement where it helps the fast executor. It applies to new plans as they are written; never retroactively rewrite an existing plan to conform.*
