---
name: review-plan
description: Review an approved native plan against the planning discussion and the real codebase, run a critique gate, propose adjustments, and save a hardened execution plan to .cursor/plans/. Shared Cursor/Codex/Claude Code workflow; invoke as /review-plan in Cursor or Claude Code, or $review-plan in Codex.
disable-model-invocation: false
---

This is a shared Cursor/Codex/Claude Code Skill. Invoke it as `/review-plan` in Cursor or Claude Code, or `$review-plan` in Codex.

When this Skill references another shared workflow, use the current tool's sigil: `/workflow` in Cursor, `$workflow` in Codex, and `/workflow` in Claude Code.

**A master plan**, new or saved: read `references/master-plans.md` in `create-plan`'s folder before any step below. A saved master named for review is itself the planning input — the planning-context rule below and Step 0.1's source stop do not apply (its Paused guard does) — and is reviewed in place: Step 3.5 gates only what this review adds (not what the master already records), Step 4 is skipped, Step 5 takes Update unasked, and under a headless invocation nothing is asked: Step 0.5 takes the exploration the master names, else none, and Step 3 asks nothing. The file governs four things: the check (not Step 1.5's lenses or Step 6's Hardening-stage rule); Step 7's save (no item 4 offer) and peer line (not items 6–7); the session offer (not Step 8's stage pointer).

If running in Codex or Claude Code, harden a saved `.cursor/plans/plan-*.md` file using current or pasted planning context. Cursor-only references to native Plan Mode or `@Past Chats` do not apply in Codex or Claude Code. If running in a fresh Codex or Claude Code session (not the one that produced the plan), continue in the original planning session or paste the most relevant planning context before proceeding.
Execution may happen later in Codex, Cursor, or Claude Code; preserve the executor-tier assumptions in the plan.

Please review and harden the current implementation plan before execution.

This command is used after native Plan Mode has produced a draft plan, or when a plan-like discussion already exists and needs to be turned into an execution-quality saved plan.

Run this command in Agent mode.

Normally run it in the same conversation that produced the native plan so the planning discussion is still available. After approving the native plan in Plan Mode, switch the conversation to Agent mode before running `/review-plan`.

If the planning conversation became long, noisy, or confused, start a fresh Agent chat and use `@Past Chats` to bring the planning discussion back in before running `/review-plan`.

## Step 0 — Executor Capability Gate (required, runs first)

This gate runs BEFORE the planning-inputs check. It is unconditional: every hardened plan must record an Executor tier in its `Planning Extraction Summary` before any reconciliation work happens. The gate is not satisfied without a recordable answer.

If the planning conversation or saved plan has not already stated this, ask:
"Will this plan be executed entirely on a premium model, or will fast
or medium-tier models be involved?"

Record the confirmed answer verbatim; it will be written to the
hardened plan's `Planning Extraction Summary` as:

`**Executor tier:** entirely premium | fast/medium involved`

The recorded tier drives the Critique Gate (Step 1.5) executor-tier-
aware item and any fast-executor hardening additions surfaced as
proposed adjustments at Step 2.

For everything after the recorded answer — the entirely-premium
guidance, the tier-gap paragraph with its worked example and the
`Executor tier:` line grammar, and the fast-executor list — apply
`/create-plan` Step 0 ("Planner/executor tier gap") exactly as written
there: that section is the canonical definition; do not restate it
here. Read it against the SAVED plan rather than a plan being written:
confirm a tier gap from the conversation, the saved plan, or by
asking; preserve any tier-gap free text the saved plan already
carries, and record or enrich the gap as free text appended to the
hardened plan's `Executor tier:` line; and surface anything the saved
plan is missing on these fronts — tier-gap dosing or fast-executor
additions — as a proposed adjustment (Step 2), under "Added for
Fresh-Session Handoff" or "Validation / Deployment / Migration
Additions" as appropriate. Add only what applies; do not pad the plan
with sections that don't apply just because the gate listed them.

## Step 0.1 — Confirm planning inputs exist
Before doing anything else, confirm that at least one planning source exists:
- an approved native Cursor plan
- the current planning conversation
- a referenced prior planning chat (for example via `@Past Chats`)

If none of these exist, stop and tell me:
- to use native Plan Mode first for significant multi-step work
- or to use `/explore` then `/create-plan` if I want the exploration-led path instead

**Paused governing plan (v32 — checked here because this workflow is independently invocable, never only caller-gated):** whenever this run would UPDATE an existing saved plan — the Step 5 "Update existing saved plan in place" default, any overwrite disposition, or **Scoped mode** hardening tasks inside an existing plan — read that plan's `Lifecycle State` FIRST. If it is `Paused`, REFUSE the mutation: surface the `Paused since:`/`Paused reason:` fields and the explicit resume route (`/load-plan`'s `Paused → Active` transition), and proceed only after that transition has actually been recorded. Writing a NEW plan file under a different name is unaffected. Under a headless/loop invocation, record the refusal and end — never flip the state.

## Step 0.5 — Gather all planning sources
Read and compare these sources before proposing any changes:

1. The approved plan
- read the native Cursor plan if one exists
- if multiple candidate plans exist, ask me which one to use

2. The original planning discussion
- review the current conversation and any referenced prior planning chat
- identify scope, constraints, edge cases, non-goals, and design choices that were discussed but may not be captured clearly in the plan

3. The real codebase and docs
- re-read the relevant code before trusting the plan
- check `AGENTS.md` for relevant `Subsystem Documentation` pointers
- consult `docs/lessons.md`, if it exists, for recurring project gotchas relevant to the plan's area
- consult `docs/design-system.md`, or the design doc named in `AGENTS.md`'s Subsystem Documentation, if one exists, for the project's recorded UI design cues when the plan touches UI
- if deeper docs exist for the area, read them before judging the plan
- identify integration points, dependencies, schemas, state changes, caller impacts, config requirements, deployment implications, and validation needs

4. Persisted exploration scratch (optional)
Apply the same **scratch-consumption rule** that `/create-plan` uses:
- discover all `.cursor/plans/explore-*.md` files
- if none exist, proceed with the three sources above
- if one or several exist, present each by its in-file header (area explored + date) and path, and ask the user to choose one, or none
- select by the in-file header date/area the user confirms — never auto-anchor on filesystem "latest by mtime" (a committed scratch travels across machines, where `git checkout` / `pull` does not preserve the original mtime)
- absorb the chosen scratch as an ADDITIONAL planning source only after the user confirms — never silently recognize a scratch, and never mix an unrelated exploration into a native-plan hardening pass
- a scratch's Accepted Assumptions marked "unverified" or "agent-proposed" are reconciliation inputs for Step 1 — never promoted to decisions and never listed in their raw form under Step 2's Proposed Adjustments; a conflict or consequence that Step 1's reconciliation VERIFIES against the code follows the normal Step 2 reporting and confirmation path like any other reconciliation result
- remember whether a scratch was consumed, and which file — Step 7 offers to delete only that file after the plan is saved

Before proposing changes, also run `/create-plan` Step 0.3's
**World-state freshness re-probe + read-only gate dry-run** (the
canonical definition; do not restate it) against the plan being
hardened, so the hardened plan's claims and pinned checks are verified
against the current world state rather than an exploration-time
snapshot.

Do not write code yet.

## Parallel critique (where supported)

The reconciliation pass (Step 1) and the Critique Gate (Step 1.5) are
independent lenses over the same plan + code: coverage, practicality /
feasibility, risk (edge cases, integration, migration, deployment),
and the simpler-path search. If your harness exposes
agent-spawning/orchestration tools (e.g. a Task tool or
`spawn_agent`/`wait_agent` — probe what this session actually
exposes, never assume from the product name) AND the instruction and
policy stack that applies to this task permits delegation, you may fan
these lenses out — one subagent each for coverage, practicality /
feasibility, risk, and simpler-path — each reading the plan plus the
real code it names and returning concrete findings (plan section or
`file:line`). Collect, dedupe, and reconcile in this session; the
Step 2 adjustment summary, Step 3 clarification, and Step 3.5 gate all
run once here, with the user.

If either check fails — no such tools exposed, or delegation not
authorized for this task — run the lenses sequentially through Steps 1
and 1.5 — the documented fallback, which changes nothing about the
critique, only how it is produced. If a spawn or approval failure
interrupts a fan-out mid-pass, fall back to the same sequential path
for the remaining lenses.

Subagents add lens diversity, not model diversity (they inherit this
session's model). For a true cross-model-family check, use the
`/peer-loop` plan review offered by the Step 7 peer-check menu.

## Entry from a `/create-plan` hardening selection

When this pass is started by a selection from `/create-plan` Step 4's
hardening menu, it targets the plan file just saved, skips Step 4 (the
feature-name question), takes Step 5's Update-in-place without asking,
and shows no menu of its own: the selection already decided Step 7's
item 7 — either the `/peer-loop` plan review with the peer settled at
that menu (the menu pick), or, for "`/review-plan` only", one line
naming the `/peer-loop plan review` as available later. The peer leg
runs only after a real Step 7 save, in the same conversation: if this
pass is cancelled, aborted, or refused (a Paused plan), or the
conversation has changed, the peer leg does not run — print the
literal `/peer-loop plan review` command instead. Consent never
carries into a new session. Every other step runs as usual.

## Scoped mode — harden only newly-added task(s)

`/review-plan` has two modes. The default is a **full-plan** hardening
pass (Steps 0–8 below, over the whole plan). **Scoped mode** is a
narrower entry used when a plan-amending disposition has just appended
one or more 🟥 task(s) to an already-hardened, in-flight plan — for
example `/review`'s `Include in plan` or a CRIT/HIGH `Amend plan now`,
the equivalent dispositions in `/fix` and `/execute`, a `/create-plan`
gate's `Include in plan`, or a substantial `/simplify` /
`/security-review` finding. Its job is to harden ONLY the newly-added
task(s) in place, so an addition gets the same review-quality treatment
as the original plan without spawning a separate follow-up plan.

This section is the **single source of truth** for scoped behaviour.
The disposition handlers in `/review`, `/fix`, `/execute`,
`/create-plan`, `/peer-review`, and the plan template point here rather
than restating it.

### Scoped inputs
The invoking command (or the user) supplies:
- the target plan file (the active in-flight plan), and
- which task(s) to harden: the new task line(s), a finding ID from the
  Review Findings Log (e.g. `SIMP-002`, `SEC-001`, `MED-001`), or the
  source command / disposition that added them.

If the target task(s) cannot be identified, ask once — do not silently
fall back to re-hardening the whole plan.

### What scoped mode does
- **Read full plan context, harden only the named task(s).** Read the
  whole plan — `Goal`, `Agreed Scope`, `Design Decisions`, `Critical
  Constraints`, `Integration Notes`, the adjacent tasks, and `Validation
  / Verification` — plus the real code the new task(s) name. The
  addition must fit the existing plan's decisions and constraints; never
  harden it blind. Only the named task(s) are rewritten or expanded —
  existing tasks and their progress markers are left untouched.
- **Remove the `[pending-hardening]` marker on success — scoped mode is
  the marker's ONLY remover (v32).** When a named task carries the
  `[pending-hardening]` marker (a task auto-appended by
  `/execute-loop`'s `high-auto=on` Include-in-plan route: recorded, but
  refused by `/execute` task selection and the loop's phase advance
  until hardened), a SUCCESSFUL scoped pass over that task — context
  read, critique gate run, the task rewritten in place via Step 6 —
  removes the marker from the task line as part of that same Step-6
  write, restoring the task's executability. A failed or aborted scoped
  pass leaves the marker in place (fail-closed), no other workflow ever
  removes it, and it is never removed by hand; duplicate appends are
  idempotent (one task, one marker), so a removal never needs to hunt
  for twins.
- **Consult the design doc for UI-touching added task(s).** When any
  named task builds or changes UI, also read `docs/design-system.md` —
  or the design doc named in `AGENTS.md`'s Subsystem Documentation —
  when one exists, and anchor the task's UI expectations on its
  recorded cues (scoped mode skips the full pass's grounding walk, so
  this consult is explicit here).
- **Run the scope-aware critique on the new task(s) only** (see the
  Scoped-mode notes on Steps 1, 1.5, 3, and 3.5 below), proportional to
  the addition's size and risk (see Proportional depth).
- **Write in place via Step 6's Update-in-place path.** Reuse the
  existing-file, section-by-section edit; preserve all untouched content
  and task markers. Do NOT recreate the skeleton or rewrite the file.
- **Skip the full-pass-only ceremony.** Skip the Step 0 Executor
  Capability Gate re-ask (inherit the `Executor tier:` the in-flight
  plan already records; only flag if a new task plainly needs premium
  while the plan is `entirely premium`), and skip Step 4 (feature-name
  suggestion) and Step 5 (existing-file check) — the file and name
  already exist. Steps 7 (save) and 8 (handoff) still apply, scoped to
  confirming the in-place update.

### Proportional depth
Match effort to the size and risk of the addition:
- **Fast path** — a single trivial added task (localized, low-risk: a
  copy fix, a one-line guard, routing one call through an existing
  helper — a pattern-shaped addition is multi-surface by construction
  and never fast-path eligible; see the Step 1.5 Scoped-mode note) gets
  a bounded checklist instead of the full critique:
  re-read the new task(s) + the adjacent tasks + `Critical Constraints`
  + `Design Decisions` + the `Validation / Verification` line, confirm
  the task is self-contained per the Task Specification Standard and
  correctly ordered, and SKIP the subagent fan-out and the full
  Coverage / Practicality / Simplicity critique — unless the checklist
  surfaces a risk, in which case escalate to the full scoped critique.
- **Full scoped critique** — multiple added tasks, any MED+ severity, or
  a cross-cutting / substantial addition gets the full scope-aware
  Coverage / Practicality / Simplicity critique (Step 1.5), still
  limited to the new task(s) and their interaction with the existing
  plan.

### No-recursion guard (runs once)
Scoped mode does not nest:
1. **Own findings are not re-scoped.** If hardening the named task(s)
   surfaces its own substantial follow-on finding, log it / add it as a
   task per the normal disposition — but do NOT launch a further scoped
   `/review-plan` on that finding within this run. Scoped mode runs
   exactly once per invocation.
2. **A full-plan pass hardens its own `Include in plan` tasks in-pass.**
   When `/review-plan`'s OWN Step 3.5 Deferral Confirmation Gate records
   an `Include in plan` task during a normal FULL-plan pass, that task is
   hardened by that same full pass — it does NOT trigger a nested scoped
   sub-invocation. The scoped hook exists for dispositions recorded by
   OTHER commands against an already-hardened plan, not for a full pass
   amending itself.

## Amendment-application discipline (canonical)

This section is the single source of truth for HOW a plan amendment is
applied and, on a plan-scoped review round, which fix is chosen. It
governs this workflow's own amendment writes (the full-pass
and scoped in-place edits of Step 6) and any plan-scoped review round
applied in the `/review-plan` style — e.g. a `… plan peer-review` round
from `/peer-loop`. Other workflows point here rather than restating it.

**Fix choices, in order — before an amendment is written.** For each
finding of a plan-scoped review round labelled `build-affecting` — by
the peer, or by the session's own re-label on verification (the
labels, the re-label rule and the plan-review test are defined in
`/peer-review`'s plan-review mode — the canonical definition; do not
restate it) — take the first choice that holds:
1. **Re-label** it `invalid` or `record-only`, with evidence.
2. **Simplify** — a simpler design that removes what the finding is
   about, allowed only when the plan still delivers the `Goal` and
   every `Agreed Scope` item with the same behaviour for the user.
3. **Leave to the build** — re-label it `leave-to-build` when, on
   verification, the test's cost question is answered yes and neither
   of its last two clauses (*costly to undo*, *operator's choice*)
   holds.
4. **Amend the text**, without a new mechanism.
5. **Add a mechanism**, with a note saying why choices 1–4 did not
   serve.

Narrowing a promise, accepting a limitation or dropping an item is the
operator's decision through the Deferral Confirmation Gate — never
taken as "simplify". A finding whose fix depends on a decision only
the operator can make is asked of the operator before any amendment
that settles it is written — unless the operator has already answered
it, and then that answer is used; under a headless / loop invocation
it is MUST-PAUSE, surfaced and never decided by the session. The
finding's fix note records the choice taken.

After EACH amendment:
1. **Confirm the edit landed.** Re-read the amended plan section fresh
   from disk and confirm a non-empty, intent-matching diff: the change
   is present and says what the amendment intended. This catches the
   no-op-replace failure class — an edit whose old and new text
   silently matched, or whose target text was not found, leaving the
   plan unchanged while the session believes it amended. After a failed
   or uncertain edit-tool call, re-verify the on-disk state before
   re-applying — never assume the retry starts from the text last seen.
2. **Sweep for contradicted siblings.** Before closing the round (or
   finalising the pass), search the plan for statements the amendment
   just contradicted — the same claim restated in another section
   (Goal, Agreed Scope, Design Decisions, Critical Constraints,
   Validation, task text, the handoff note) — and reconcile each one:
   update it, or record why it stands. An amendment that fixes one
   statement while a sibling still asserts the old contract is how
   hardened plans ship self-contradictions.

Record the outcome per amendment — landed + siblings reconciled — in
the round's `/fix notes` (plan-peer rounds) or the Step 7 save
summary (this workflow's own passes).

## Step 1 — Reconciliation pass
Compare the approved plan against:
- the original planning discussion
- the actual code and docs

Look specifically for:
- anything discussed but missing from the plan
- anything included in the plan that conflicts with the discussion
- anything included in the plan that conflicts with the actual code or documented subsystem behaviour
- ambiguities that would force a fresh session to rediscover material context
- a choice that was discussed but deferred, or recorded as an Accepted
  Assumption, that should instead be hardened into a `[decision]` task
  (decided at execution time) — and conversely a `[decision]` task that
  is actually resolvable now
- simpler, safer, or more consistent approaches than the current plan

**Scoped mode:** reconcile only the newly-added task(s) against the
planning discussion, the real code, and the existing plan's `Design
Decisions` / `Critical Constraints` — confirm the addition fits and is
correctly ordered; do not re-reconcile the untouched tasks.

## Step 1.5 — Critique Gate (required)
Do a short adversarial review before finalising anything.

Check:
- does the plan risk scope creep?
- are any edge cases, caller impacts, integration risks, validation gaps, or deployment risks still open?
- are schema, migration, config, or environment changes fully captured?
- would a fresh session need to rediscover anything material to execute this safely?
- does the plan conflict with the original planning discussion?
- does the plan conflict with the codebase or subsystem docs?
- if `Executor tier: fast/medium involved` is recorded (from Step 0), are tasks that need premium (concurrency, auth, schema migrations, hook ordering, final UX polish) explicitly labelled `[executor: premium-only]`? Whatever the tier: are the release acts the executor must never take labelled `[operator]` (the template's Tasks legend), with no task depending on a release act its own group's close must precede (the merge, a dispatch) and no release group made only of `[operator]` tasks?

**Named critique lenses (Coverage / Practicality / Simplicity).** Run
these three lenses explicitly so the scattered checks above are
auditable rather than ad hoc:
- **Coverage** — does the task list actually deliver the `Goal` and
  every `Agreed Scope` item, with no goal-implied work left unlisted?
  Are all edge cases, caller impacts, integration points, validation
  gaps, and schema / migration / config / deployment changes captured
  (plus premium-only labels when a `fast/medium` executor is recorded)?
- **Practicality** — are the steps buildable as written, in a safe
  dependency order, and grounded in the real code? Name any material
  context a fresh session would have to rediscover, and flag steps that
  will not survive contact with the named files. Is any Accepted
  Assumption or discussed-but-deferred choice really a genuinely-uncertain
  decision that should be a `[decision]` task resolved at execution time
  — and conversely, is any `[decision]` task actually resolvable now and
  better decided during planning?
- **Simplicity** — is there a materially simpler, safer, or more
  consistent approach that still meets the `Goal`? If so, name it
  concretely and route it into Step 2 under "Simpler / Safer
  Alternative".
State the result of each lens (even if "no issue") so the gate is
auditable. Sort what the lenses find by the plan-review test in
`/peer-review`'s plan-review mode (the canonical definition; do not
restate it): a `leave-to-build` item becomes a one-line build note on
its task (on `Validation / Verification` when no task owns it), not a
proposed adjustment.

If you find a real issue:
- raise it now before finalising the plan
- ask clarifying questions only if the issue materially changes implementation
- if the issue can be resolved without user input, refine the plan directly
- make sure any surviving risk is captured in the final plan, not left only in the conversation

**Scoped mode:** run the three named lenses against the new task(s) and
their fit with the existing plan only. On the fast path (a single
trivial added task) skip this gate unless the fast-path checklist
surfaced a risk. For a **pattern-shaped addition** — the new task names
an *instance* of a broader convention (one dropdown made consistent,
one column made sortable; smoke-feedback batches routed here by
`/execute-loop` are typically this shape) — the Coverage lens
enumerates the sibling surfaces app-wide: find every other surface the
same pattern touches and fold them into the hardened task(s), or record
why a surface is exempt, so the addition covers the pattern rather than
just the named instance.

## Step 2 — Show proposed adjustments before writing
Before saving the final plan, present a concise adjustment summary using this format:

### Proposed Adjustments
- [adjustment]
- Why: [reason]
- Source: [discussion / code-docs / critique gate]

Group adjustments under these headings where relevant:
- Missing from Discussion
- Missing from Plan
- Conflicts with Discussion
- Conflicts with Code / Docs
- Added for Fresh-Session Handoff
- Validation / Deployment / Migration Additions
- Simpler / Safer Alternative

If no meaningful adjustments are needed, say so explicitly and proceed.

## Step 3 — Interactive clarification and assumption check
Before saving the hardened plan, do a final interactive clarification pass.

1. Separate what is known from what is assumed.
For each significant implementation decision in the plan:
- mark whether it is grounded in code, docs, or the planning discussion (fact)
- or whether it is an inference or assumption that has not been explicitly confirmed

2. Summarise the remaining uncertainties briefly under:
- Assumptions to confirm
- Ambiguities to resolve
- User preference decisions
- Open questions introduced by the user

3. Ask the user the highest-value clarification questions needed to lock the plan safely.
Use a conversational style. For example:
- "Before I lock this plan, I want to confirm a few things."
- "These are the remaining assumptions I'd like to validate."
- "I have a few follow-up questions so I don't harden the wrong plan."

Batch independent questions, each with a recommended answer; sequence only the questions that depend on an earlier answer. Skip anything the user already resolved — including during `/explore`.

4. Continue asking follow-up questions as long as the answers materially affect:
- implementation
- scope
- architecture
- schema / data changes
- deployment / config
- validation / acceptance criteria
- sequencing or plan structure

Do not stop after a single follow-up batch if material ambiguities still remain.

5. After each user response, reassess whether:
- the ambiguity is resolved
- the user has introduced new constraints, questions, or concerns
- the plan should be updated before asking anything further

6. Before saving, explicitly invite any final user additions:
- "Is there anything else you want to clarify before I lock this plan?"
- "Are there any assumptions you want to confirm, reject, or change?"
- "Do you want anything else reflected in the plan before I save it?"

7. Only proceed to save when either:
- no material questions remain, or
- any remaining uncertainty is explicitly documented in the plan as an accepted assumption, open decision, or deferred item

**Scoped mode:** limit clarification to uncertainties the new task(s)
introduce; inherit already-confirmed plan-wide decisions and
assumptions without re-asking.

## Step 3.5 — Deferral Confirmation Gate (required)
Before saving the hardened plan, run a Deferral Confirmation Gate over every candidate that the about-to-be-saved plan would record as deferred, excluded-with-future-work, accepted, or retained. The purpose of this gate is to stop work from being silently deferred when a deferral would make the user's requested feature incomplete — especially for production-impacting items such as new dependencies, environment variables, migrations, deploy-side config, or dev/prod parity drift.

Headless mode. Under a headless / loop invocation (for example when driven by `/execute-loop`), dispose a candidate without a live prompt ONLY when it is AUTO-DISPOSABLE: its recommended disposition is do-the-work (`Fix now` / `Include in plan`) AND it is not production-impacting — apply the recommended disposition and log it. Everything else is MUST-PAUSE — pause and surface it for a human decision, never auto-deciding: a `Defer` / `Accept` recommendation, anything production-impacting (new dependency, environment variable, migration, deploy-side config, dev/prod parity drift), or genuine uncertainty about the item's impact. These candidates are planning artifacts (the about-to-be-saved plan's deferred, excluded-with-future-work, accepted, and retained items listed below), not severity-tagged findings — so key the branch on the do-the-work-vs-drop recommendation and the production-impact flag, not on a severity label. Interactive behaviour is unchanged — this branch fires only under a headless/loop invocation.

Candidates to gate:
- every Deferred Item in the hardened plan's `Planning Extraction Summary`
- every Excluded Item that implies future work (i.e. intentionally postponed rather than a true non-goal)
- every Accepted Assumption whose underlying question the user could resolve now rather than later
- every retained decision surfaced during Step 1 reconciliation or Step 1.5 critique gate that would otherwise go into Deferred / Excluded / Accepted without explicit confirmation

If no candidates accumulated, the gate is silent — do not fire it on an empty batch.

Do not double-prompt items the user has already explicitly resolved earlier in the planning discussion, in Step 2's Proposed Adjustments, or in Step 3's clarification pass. If the user clearly chose `Fix now`, `Include in plan`, `Defer`, or `Accept` for an item in conversation, record that disposition and skip the gate for that item.

Present each remaining candidate and apply its disposition exactly as `/create-plan` Step 0.6 ("For each remaining candidate, present one at a time using this shape") defines — the presentation shape, the production-impact categories and flag, the **Recommended** preference, the wait-for-reply rule, and the four disposition rules; that section is the canonical definition; do not restate it here. Two dispositions land differently in a hardening pass:
- `Fix now` — resolve the item during this hardening pass, then update the reconciliation so the resolution appears in Agreed Scope or Key Design Decisions before the plan is saved
- `Include in plan` — add the item as a new task in Agreed Scope so it appears in the final Tasks list (during a FULL-plan pass this task is hardened by THIS same pass — it does NOT trigger a nested scoped `/review-plan`; see the Scoped-mode no-recursion guard, case 2)

If the user aborts the gate mid-flow, do not save the hardened plan with the pending dispositions applied. Pending state lives only in the conversation until the gate completes. Only finalise the hardened plan once every gated candidate has a recorded disposition or the user explicitly closes the gate.

Use `Accept` as the audited no-follow-up option; do not introduce an `Ignore` disposition.

Only proceed to Step 4 once every candidate has a recorded disposition.

**Scoped mode:** gate only the candidates the new task(s) introduce.
Per the no-recursion guard, scoped mode runs once — an `Include in
plan` task recorded here is hardened within this same scoped run, not
via a further nested scoped invocation.

## Step 4 — Suggest a feature name
On entry from a `/create-plan` hardening selection, skip this step (see that section).

Suggest 3 short lowercase kebab-case names derived from the feature goal.

Examples:
- stripe-webhook-handler
- payment-webhook
- stripe-integration

Ask me to choose one or provide my own.
Sanitise the chosen name automatically: lowercase, hyphens only, no spaces or special characters.

## Step 5 — Check for an existing saved plan file
On entry from a `/create-plan` hardening selection, take **Update** without asking (see that section).

Check whether `.cursor/plans/plan-[chosen-name].md` already exists.

If it DOES exist:
- show me the existing plan's goal and current progress percentage
- present **Update existing saved plan in place** as the default path
- explain that this is the expected option when the native draft refers to the same feature
- present Rename only as an exception for:
  - a genuinely different feature
  - a deliberate follow-up split
  - a case where the current saved filename is misleading

Suggested wording:
"A saved plan already exists for this feature. Update it in place? (default)
Only rename if this is genuinely a different feature or a deliberate follow-up split."

Do not present Update / Rename / Cancel with equal visual weight when Update is clearly the likely correct path.

Options:
  1. **Update** — revise the existing plan in place using this hardened version (default)
  2. **Rename** — keep the existing plan and choose a different name
  3. **Cancel** — stop here and change nothing

If I choose Rename, go back to Step 4.
If I choose Cancel, stop and confirm nothing changed.

## Step 6 — Write the hardened execution plan
Requirements:
- no extra scope beyond what was confirmed
- include key findings and integration notes so a fresh session can understand the reasoning without re-exploring the codebase
- include enough durable context that a fresh session, review session, or testing session can continue without rediscovering the core reasoning
- include only code-verified findings; do not paste raw exploration notes or speculative ideas
- document design decisions with reasoning and rejected alternatives
- follow the plan template's footer **State-once convention** when placing contracts across plan sections — that footer line is the canonical definition (predicate, scope guard, exceptions, new-plans-only rule); do not restate it here
- keep the `Current State / Handoff Note` short and operational
- modular steps with clear task order
- if the plan ships as more than one pull request, tag EACH phase heading with its release group `(PR-<x>)`, in the heading's last parenthesised group — leading untagged phases form a group of their own — see `/execute-loop` → Run isolation → **Release groups** (the canonical rule; do not restate it)
- include progress tracking using:
  - 🟥 To Do
  - 🟨 In Progress
  - 🟩 Done

Write every task to `/create-plan` Step 3 ("Task Specification
Standard") — the standard itself plus its decision-point and
hardening-stage notes — that section is the canonical definition; do
not restate it here. Both notes have a hardening-pass reading: a
choice discussed but deferred, or an Accepted Assumption that is
really a genuinely-uncertain decision, MAY be hardened into a
`[decision]` task (Step 1 and Step 1.5 already look for these); and
when hardening a multi-phase executable plan, include the Hardening
stage near the end of the task list by default (`/review-loop` →
`/simplify` → `/security-review` → route findings → final re-review),
on the executable stage / feature plan, never a master coordination
plan.

Make sure the saved plan's `Planning Extraction Summary` is complete and reconciled against:
- the approved native plan
- the original planning discussion
- the actual code / docs findings

Use the exact structure from:
`.cursor/templates/implementation-plan-template.md`

Do not simplify or substitute a different format.

The content should reflect:
- the approved native plan
- the original planning discussion
- the reconciled code/doc findings
- the critique gate adjustments

### Skeleton-first incremental write
Write incrementally rather than composing the whole file in one pass:
- for a NEW plan file (no existing saved plan, or a Rename to a new name in Step 5): first write the full section skeleton — every heading from `.cursor/templates/implementation-plan-template.md`, in order — then fill and verify one section at a time
- for the Step 5 **Update in place** path (the default when a saved plan already exists): edit the existing file section-by-section in place; do NOT recreate the skeleton or rewrite the whole file — preserve task progress markers and existing content this hardening pass does not touch

Either way, populate / reconcile `Planning Extraction Summary` first, then the remaining sections.

## Step 7 — Save the plan
1. Create `.cursor/plans/` folder if it does not already exist
2. Save the hardened plan to `.cursor/plans/plan-[feature-name].md`
3. Confirm the saved file path to the user
4. If a `.cursor/plans/explore-*.md` scratch was consumed as a planning source in Step 0.5, offer to delete that one file now — an explicit prompt the user must accept; never delete automatically, and never touch any other scratch. If the user declines, leave it in place.
5. Summarise the most important adjustments that were added during review
6. Tell the user whether the plan now looks ready for `/execute`
7. Recommend a cross-family peer check for every plan before
   `/execute`, through the peer-check menu below — every recorded plan
   peer pass has found something to fix; a `/peer-loop` plan review has
   a different model family critique the plan to convergence.

   Under a headless / loop invocation (for example when driven by `/execute-loop`), and in Scoped mode, print no menu.
   On entry from a `/create-plan` hardening selection the selection
   already decided this item (see that section): run the `/peer-loop`
   plan review with the menu pick it carried, or print its one
   "available later" line.

   Otherwise, show the menu only after item 4's scratch-deletion offer
   has been answered, and have it answered before Step 8 prints. First
   read the remembered pick and apply its check exactly as
   `/peer-loop` → Preflight → "Remembered pick (`plan-peer-last`)"
   defines (the canonical definition; do not restate it here). With a
   valid pick, `<peer>` reads
   `<backend> · <model> · effort <effort> — for a <family>-family session, default login`
   (`<family>` is the pick's `executor_family`, printed `Claude` or
   `GPT`; selecting the option is the user's statement that this
   session is that family) and the menu is:

   ```text
   Peer-check this plan before building? (recommended for every plan)

   1. /peer-loop plan review with <peer>
   2. /peer-loop plan review with a different peer (asks for the peer now)
   3. Not now

   Reply with 1, 2, or 3.
   ```

   With no valid pick, the "different peer" option is left out and the
   menu is:

   ```text
   Peer-check this plan before building? (recommended for every plan)

   1. /peer-loop plan review with a peer you pick now (remembered for next time)
   2. Not now

   Reply with 1 or 2.
   ```

   In Codex the commands print with the `$` sigil. Route a reply by the
   text of the option printed beside that number in the menu just
   shown, never by a fixed number; a reply that names no shown option
   is not a selection — ask again. Everything is settled here, before
   the peer starts:
   - **"… with `<peer>`"** (the remembered peer): run `/peer-loop`
     Preflight step 4 for that peer now — installed, logged in, and the
     billing note when the peer is `claude -p`.
   - **"… with a different peer"**, or **"… with a peer you pick
     now"**: first ask for the peer — `/peer-loop` Preflight steps 2–3,
     by pointer — as one short free-text answer such as
     `codex gpt-6-astra medium` (offer the model probe; never require
     it), then run Preflight step 4 for that peer.
   - When step 4 passes, run the `/peer-loop` plan review on this plan
     with that peer as its menu pick.
   - When step 4 fails, never substitute another peer: print one line —
     the literal `/peer-loop plan review` command for later, plus which
     CLI or login is missing — then go on to Step 8.
   - **"Not now"**: print one line with the literal
     `/peer-loop plan review` command for later, then go on to Step 8.

   Neither a failed check nor "Not now" starts a peer or runs
   `/review-plan` again. The peer leg runs only after this Step 7 save,
   in the same conversation.

## Step 8 — Canonical plan handoff
The hardened saved plan in `.cursor/plans/plan-[feature-name].md` is now the single source of truth for execution.

Tell the user:
- this hardened saved plan replaces any native draft for the purposes of `/load-plan` and `/execute`
- if an earlier saved plan for the same feature was updated in place, that file remains canonical
- if the original native draft still exists in Cursor's plan panel, it may be kept as reference or deleted — it is not the execution plan

Do not leave the user with two active execution plans pointing at the same feature without explicitly explaining which one is canonical.

When a Step 7 peer leg ran (from the peer-check menu or a `/create-plan` hardening selection), state its outcome — converged, cap reached, stalemate, or inconclusive — and, unless it converged, the literal retry command (`/peer-loop plan review`). The execution-pathway offer below is always the last thing shown.

Execution-pathway handoff (the mirror of `/load-plan`'s Continue split): for a **loop-suitable** saved plan — an executable feature/stage plan with buildable tasks — name both pathways by their literal commands: `/execute` (single-session build) or `/execute-loop` (multi-phase autonomous run; it first asks which path — a fast path, or the full setup wizard). A **coordination MASTER** whose buildable tasks live in stage child plans is never offered `/execute` or `/execute-loop` — point at selecting (or creating) the stage child plan instead. A saved plan that is neither loop-suitable nor a master (rare) is handed off with the single `/execute` pathway only.

Menu-selection consent: Selecting an option starts every workflow that option prints: read that skill's file from disk and follow it.

This is still planning only.
Do not implement anything yet — presenting the pathways authorizes nothing until the user explicitly selects one.
