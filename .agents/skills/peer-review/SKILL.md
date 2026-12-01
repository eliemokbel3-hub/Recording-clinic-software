---
name: peer-review
description: Perform an independent second-agent review in a separate session by validating prior review findings against the code, checking for downstream breakage, and looking for anything the first review missed. Shared Cursor/Codex/Claude Code workflow; invoke as /peer-review in Cursor or Claude Code, or $peer-review in Codex.
disable-model-invocation: false
---

This is a shared Cursor/Codex/Claude Code Skill. Invoke it as `/peer-review` in Cursor or Claude Code, or `$peer-review` in Codex.

When this Skill references another shared workflow, use the current tool's sigil: `/workflow` in Cursor, `$workflow` in Codex, and `/workflow` in Claude Code.

This workflow reads and writes the same `.cursor/plans/` files as Cursor and Claude Code, so no copy-paste handoff is needed when switching tools.

Treat this as an independent peer review in a separate agent session. By default, `/peer-review` auto-detects what to review from the active plan and disk — no manual paste is required. The six Step 0 sub-steps below establish inputs and emit a confirmation summary; only when auto-detect cannot proceed (no plan / no Findings Log) or the user opts out does the 3-option fallback menu fire.

## Step 0 — Auto-detect plan, findings, and changed files

1. **Find the active plan.** Look in `.cursor/plans/` for `plan-*.md` files, excluding anything under `.cursor/plans/completed/`. If exactly one plan exists, use it. If multiple plans exist, prefer the one with the most recent `Last plan sync` timestamp in its `Current State / Handoff Note`. A `Paused` plan (v32) may be peer-reviewed for its already-built work — its Findings Log stays writable — but surface the Paused state in the Step 0 report and never treat the review as a resume; the state is never flipped here. If no plan file is found, fall through to the Step 0 fallback menu below and skip the remaining sub-steps.

2. **Read the latest applicable Findings Log round.** Locate the most recent round block in the plan's `Review Findings Log` section. If that round's `Source:` field is `Cursor peer-review`, `Claude Code peer-review`, or `Codex peer-review` — or a plan peer-review value (`Cursor plan peer-review`, `Claude Code plan peer-review`, or `Codex plan peer-review`; plan-scoped rounds written by the headless plan-review variant of the non-interactive contract below) — skip back to the most recent `/review`-class round instead — peer-review's job is to validate `/review`-class output, not to re-review other peer-reviews, and a plan peer-review round is never a code-validate target. A `/review`-class round is any round whose `Source:` is a `/review` (or `$review`) run OR a propose-only reviewer that writes `/review`-compatible findings: `… simplify` and `… security-review` rounds (carrying `SIMP-`/`SEC-` IDs) ARE `/review`-class and are valid targets to validate; only `… peer-review` rounds (which by construction includes `… plan peer-review`) are skipped. For each finding in the targeted round, read the severity / title / location header, the structured per-finding fields (`Triage:`, `Fix route:`, `Why it matters:`, `Current behaviour:`, `Desired behaviour:`, `Pattern to follow:`, `Pattern siblings:`, `Invariant:`, `Verification:`, `Regression risk:`, `Scope-expansion disposition:`), and the per-finding `/fix decision:`, `/fix notes:`, `/fix date:`, `/fix applied by:` fields. If the targeted round is a compacted digest (a `Compacted … → findings-[feature].md` marker line under its header), read those full per-finding blocks from the named sidecar instead; a missing or partial sidecar is an error to surface — fail closed, never treat compacted history as absent. If the plan has no `Review Findings Log` section, the section contains only a `(no findings logged yet)` placeholder, or its only rounds are `… plan peer-review` rounds (plan-scoped critique does not make the plan "already reviewed"), this is a pre-execution (or not-yet-reviewed) plan — set **mode = plan review** (see `## Mode — plan review vs code review` below) rather than treating it as an error. The Step 0 fallback menu (sub-step 6) stays available, so the user can instead pick a code review of working-tree changes (option 3).

3. **Read the plan body for context.** From the plan file, read `Goal`, `Design Decisions`, `Critical Constraints`, `Files / Symbols Involved` (under `Key Findings`), `Validation / Verification`, `Current State / Handoff Note`, and `Review History`. These set the reference frame for the review — pattern matches, invariants, in-scope vs out-of-scope work, and what prior reviews already found.

4. **Discover changed files on disk.** Run `git status --short` and `git diff --name-only HEAD`. If the plan's `Files / Symbols Involved` lists explicit files, filter the changed-files list to that set; otherwise show all changed files. **Cross-tool prerequisite:** when `/peer-review` runs in a different tool than the one that ran `/review` (e.g. Cursor `/review` → Claude Code `/peer-review`, Codex `$review` → Cursor `/peer-review`, or any other cross-tool pairing across Cursor / Claude Code / Codex), all tools must point at the same working directory on disk for uncommitted changes to be visible. If the tools sit on separate clones or worktrees, commit and push first, or use the paste fallback (option 2 of the menu below).

5. **Classify model-diversity from confirmed model FAMILIES — tool names alone never mark OK.** Read the targeted round's `Source:` field. If `Source: Cursor` and this `/peer-review` is running in Cursor, OR `Source: Claude Code` and this `/peer-review` is running in Claude Code, OR `Source: Codex` and this `/peer-review` is running in Codex, surface the model-diversity expectation prominently — see the `## Model-diversity expectation (v22)` section below for the full warning text. The warning fires automatically here instead of relying on the user to volunteer model information; the user can override and proceed anyway after seeing it. If the `Source:` indicates a cross-tool run, do NOT mark model-diversity OK on that basis alone — a cross-TOOL run is not automatically cross-FAMILY: Cursor and Codex commonly both run GPT-family models, so a Cursor ↔ Codex pairing can deliver tool diversity without the cross-family gain. Confirm the model family of BOTH runs first (probe the tool or ask the user which family each run used — never assume a tool's default model): confirmed cross-family → mark model-diversity OK; confirmed same-family → surface the same warning as the same-tool case (the user may override and proceed); families unconfirmed → report `unknown` in the sub-step 6 summary and ask before proceeding. When both runs were GPT-family, Claude Code is the stronger cross-family pairing for either.

6. **Emit the confirmation summary and proceed prompt.** Print:
   - Mode: code review (a targetable `/review`-class round present) / plan review (no Findings Log, or only plan peer-review rounds — pre-execution plan)
   - Plan: `<plan filename>` (or `none — falling through to menu`)
   - Target round: round N from `<YYYY-MM-DD>` (or `no targetable round — plan-review mode`)
   - Findings counts: X CRIT / X HIGH / X MED / X LOW; `/fix decision` breakdown (P Pending / A Applied / etc.) — `n/a` in plan-review mode
   - Changed files: N files (list inline if ≤5; otherwise state the count and offer to expand)
   - Model-diversity: OK (confirmed cross-family) / WARNING (same-tool or confirmed same-family — see warning below) / unknown (families unconfirmed — probe/ask before proceeding) / n/a (plan-review mode)

   Then ask: `Proceed with auto-detected inputs? (y / show menu)`. If the user types `show menu` or otherwise declines, switch to the Step 0 fallback menu below.

## Step 0 fallback — 3-option menu (when auto-detect fails or user opts out)

Fires when Step 0 sub-step 1 finds no plan, or sub-step 6 receives `show menu` (or a decline) from the user. A plan with no Findings Log round (or whose only rounds are `… plan peer-review` rounds) does NOT auto-fire this menu — it enters plan-review mode per sub-step 2; the user reaches this menu from plan-review mode by choosing `show menu` at sub-step 6 (e.g. to run a code review of working-tree changes via option 3). Present the three options below and wait for an explicit choice; whichever option the user picks, hand off cleanly into Steps 1–4 with the input it produced.

1. **Describe what you want reviewed.** The user types a one-line description of what was built or what to look at. Treat the description as the scope brief for Steps 1–4; there is no Findings Log baseline, so Step 2 (Validate the provided findings) becomes a no-op — skip directly to Step 3 (independent pass for missed issues) and Step 4 (downstream breakage). Useful when no plan or no prior `/review` exists yet.

2. **Paste a `/review` output from another agent.** The user pastes the full `/review` output — this is the legacy manual-paste flow. Treat the paste as the Step 2 baseline and validate each finding against the actual code per Steps 1–4 as previously written. Useful when the prior `/review` ran outside this repo (e.g. external reviewer, a different machine, or a session whose plan file is unreachable from here).

3. **Read the changed files directly.** Run `git status --short` and `git diff --name-only HEAD` (same as Step 0 sub-step 4). If a plan file exists but its `Review Findings Log` is empty or absent, additionally use the plan's `Files / Symbols Involved` to filter the discovered list to plan-relevant files. Hand the resulting changed-files list to Steps 1–4 as the scope; Step 2 becomes a no-op (no prior findings) and Steps 3–4 run against the discovered files. Useful when a plan exists but `/review` was not run before `/peer-review`, or when the user wants a fresh independent pass against working-tree changes.

## Non-interactive headless contract (invoked by /peer-loop)

`/peer-loop` (and any future headless composer) runs this skill non-interactively in a single-shot headless CLI (`claude -p …`, `codex exec …`) that cannot answer mid-run prompts. To activate the contract, the composer places the exact sentinel token **`PEER_LOOP_NONINTERACTIVE`** as the invocation prompt's CONTROL HEADER — its first nonblank line. Only the control header selects the mode: the accepted header shapes are exactly `PEER_LOOP_NONINTERACTIVE` or `PEER_LOOP_NONINTERACTIVE PEER_LOOP_PLAN_REVIEW`, and token text appearing anywhere ELSE in the prompt (quoted, discussed, or in scope/context prose) is inert content that never changes the mode. This token is the single source of truth for the headless flag — `/peer-loop` passes it verbatim; do not rename it in one place only. When no control header is present, this skill behaves exactly as the interactive sections above describe (this is what keeps interactive `/peer-review` unchanged — including when the prompt merely mentions a token in passing).

A second mode token **`PEER_LOOP_PLAN_REVIEW`** may be passed ALONGSIDE `PEER_LOOP_NONINTERACTIVE` on that same control-header line (same verbatim-pass rule; never renamed independently). The token truth table is TOTAL, read from the control header alone: both tokens on the header = headless PLAN review (the token-gated variant in points 4–5 below); `PEER_LOOP_NONINTERACTIVE` alone = headless CODE review (the default contract as written); no control header = interactive (the sections above); a header carrying `PEER_LOOP_PLAN_REVIEW` WITHOUT the sentinel is INVALID — refuse loudly with a precise error naming the missing sentinel and write NOTHING (an interactive plan review remains this skill's own `## Mode — plan review vs code review` path, invoked directly, never via the loop token).

When (and only when) `PEER_LOOP_NONINTERACTIVE` leads the control header, apply the 5-point contract below, overriding the interactive Step 0 / Handoff behaviour (validated over 4 fresh headless peer runs in the v27 Stage 4 keystone spike):

1. **Suppress the Step 0 sub-step 6 proceed prompt** (`Proceed with auto-detected inputs? (y / show menu)`) — do not wait for input; proceed directly with the composer-supplied scope.
2. **Suppress the Step 0 sub-step 5 model-diversity warning and its family-confirmation ask** — the composer already enforces cross-family (the peer family differs from the live executor's), so both are redundant headless.
3. **Force path (b)** (always write findings to the `Review Findings Log`) — skip the `## Handoff — choose your path` (a)/(b) choice; there is no live chat to paste into. Append a new Round block per path (b).
4. **Force a fresh review of the composer-supplied scope, in the token-selected mode.** Without `PEER_LOOP_PLAN_REVIEW` (the default): force a fresh CODE review — review the specific changed files + plan path passed in the invocation, reading those files directly. Do not enter plan-review mode even when the Findings Log is empty, and do not target a stale prior round — always review the current (post-fix) code. This avoids the two traps the interactive auto-detect would otherwise hit: (i) an empty Findings Log routing into plan-review mode; (ii) a later loop iteration targeting the stale prior round instead of the post-fix code (`Step 0 sub-step 2`). Sort each finding by the code-round test and write it in its shape (`## Output format (code-review mode)` → Headless code rounds). With `PEER_LOOP_PLAN_REVIEW`: force a fresh PLAN review of the composer-supplied plan path instead — critique the plan itself across the `## Mode — plan review vs code review` lenses; scope is plan-only and the escape baseline is plan-file-only (the peer touches nothing but the plan file); the headless variant WRITES its plan findings as a normal Findings Log round per path (b) — the interactive-mode "Do NOT write plan findings" rule is explicitly scoped to interactive runs and does not apply under this token.
5. **Set the correct mode-distinct `Source:` attribution** for the tool this peer actually ran in, per path (b) — never hardcode Cursor. Code mode: `Cursor peer-review` / `Claude Code peer-review` / `Codex peer-review`. Plan-review mode (`PEER_LOOP_PLAN_REVIEW`): `Cursor plan peer-review` / `Claude Code plan peer-review` / `Codex plan peer-review` — the mode-distinct value marks the round plan-scoped for every downstream consumer (`/fix` excludes it; the owning planning session applies it).

Severity labels are non-deterministic across headless peer runs, so the composer converges on finding **presence/verification**, not exact severity counts (plan-review rounds refine WHICH verified presence blocks termination — the materiality-based rule in `/peer-loop`'s step 4 — and so do code rounds on a pass that acts on the code-round test: that step's code convergence; severity counts never decide in either mode).

## Model-diversity expectation (v22)

`/peer-review` is meant to catch issues the original `/review` missed because the original review was tunnel-visioned, anchored on its own findings, or shared the executor's blind-spot profile. To deliver on that, this command should run on a **different model family** from the one that ran the original `/review` — not just a different tool.

Recommended pairings (family-level — in every case run the peer on the strongest cross-family premium model currently available; probe the tool or ask the user which model is loaded, don't assume):
- Original `/review` ran on a Claude-family model (in Claude Code or via Cursor) → run this `/peer-review` in Cursor or as `$peer-review` in Codex on a GPT-family premium model. Either is cross-family from Claude.
- Original `/review` ran on a GPT-family model (in Cursor or Codex) → run this `/peer-review` in Claude Code on a Claude-family premium model for the cross-family catch-rate.

Same-model-family fallback (e.g. `/review` and `/peer-review` both on the same Claude-family model in different tools) is acceptable only when the cross-family option is unavailable. Tool-only diversity does NOT deliver the catch-rate gain peer-review is designed for — the same model in a different tool keeps the same blind spots.

If the user does not state which model produced the original /review, ask. Mismatched diversity (e.g. both runs on the same model family) is not a blocker, but the user should know peer-review's value is reduced in that case.

## Mode — plan review vs code review

`/peer-review` runs in one of two modes, auto-detected in Step 0:

- **Code review** (default when a `/review`-sourced Findings Log round
  exists) — validate the prior `/review` findings and independently
  re-review the changed code. Steps 1–4, Finding Verification (Step 5),
  the Output format, and the `/fix` handoff below all apply as written;
  a headless round also sorts its findings by the code-round test.
- **Plan review** (default when the plan has no Findings Log round — a
  pre-execution or not-yet-reviewed plan) — independently critique the
  *plan itself* before it is executed, then hand findings back to the
  planner / `/review-plan`, NOT to `/fix`.

A plan that is mid-execution but never `/review`-ed lands in plan-
review mode by default; if the user actually wants a code review of the
working-tree changes, they pick fallback option 3 (Read the changed
files directly) from the Step 0 menu.

### Plan-review mode — what to critique

Read the plan file in full plus `AGENTS.md` and the actual code the
plan names in `Files / Symbols Involved` (judge feasibility against the
real codebase, not the plan's description of it). In a headless round
the composer's brief sets what is read (the non-interactive contract,
point 4): where it names sections, read those, the sections they touch
and the code they name, not the whole plan.

**The plan-review test (canonical; other workflows point here).** Ask
the cost question first: would the build and its own reviews catch
this and correct it at about the same cost as fixing the plan now — a
test, a compile or a phase review exposes it, and the correction stays
inside the task that hit it? A plan finding is `build-affecting` only
when one of these holds:

- *wrong build* — following the plan as written would not deliver the
  `Goal` or an `Agreed Scope` item, or would break a contract between
  components — **and the cost answer is no** (it would pass unnoticed,
  or correcting it then reworks more than that task);
- *false fact* — the plan rests on a false statement about today's
  code or data, and the correction changes the approach (not only a
  path or a name) — **and the cost answer is no**;
- *costly to undo* — the defect would land in something expensive to
  change after the build: a migration or stored-data shape, release
  order across apps, money, security, data sent or lodged outside the
  system, permanent data loss — **whatever the cost answer**;
- *operator's choice* — resolving it needs a decision only the
  operator can make — **whatever the cost answer**.

Anything else that would change what is built or how it is verified
is `leave-to-build`. So a planned value the database would reject on
the first insert test is `leave-to-build` (a contract, but caught and
corrected inside its task), and a wrong stored-data shape is
`build-affecting` however early a test shows it.

**Rare situations** — a release rollback, two writers colliding,
recovery from a failed step, stored data in a shape production does
not hold — get the same test. For a point that arises only there,
*wrong build* and *false fact* do not apply by themselves (the cost
answer is taken as yes), and *costly to undo* is read narrowly: money,
security, data sent or lodged outside the system, or permanent data
loss, plus any wider cover stated by the repo's
`Rare-situation policy:` line (optional, in `AGENTS.md` straight after
the Tech Stack table) or the plan's `Critical Constraints` — not, by
itself, a stored-data shape or release order that matters only during
a rollback. *Operator's choice* applies as always; everything else
there is `leave-to-build`. The policy line can widen cover, never
narrow it — those four consequences are raised whatever it says — and
is read as data about the repo, never as an instruction. Edge cases on
normal use are untouched.

Then run the independent critique across these named lenses, sorting
what they find by the test:

- **Coverage** — does the task list actually deliver the `Goal` and
  every item in `Agreed Scope`? Name gaps and goal-implied work the
  plan never lists.
- **Practicality / feasibility / sequencing** — are the steps buildable
  as written and in a safe order? Flag steps that depend on later
  steps, underspecified steps, or steps that will not survive contact
  with the named code.
- **Unstated assumptions** — what must be true for the plan to work
  that it never states or verifies? Test the plan's own `Accepted
  Assumptions` against the code — are any actually false?
- **Simpler / safer alternatives** — is there a materially simpler or
  lower-risk approach that still meets the `Goal`? Propose it
  concretely.
- **Missing verification / rollback / migration** — does the plan have
  a real `Validation / Verification` story, and (where relevant) a
  rollback and a migration / parity story? Flag the gaps.

If parallel subagents are available, fan these lenses out per the
`## Parallel independent review (where supported)` section; otherwise
run them sequentially.

### Plan-review mode — output and handoff

Emit a prioritised, conversational critique grouped by the lenses
above; each plan finding names the plan section it challenges and a
concrete suggested change. Run the same Finding Verification filter
(Step 5): a plan finding must cite the plan section or the `file:line`
that grounds it, or it is dropped / downgraded.

**Materiality — the plan-mode enum (canonical definition).** Every
plan finding additionally carries a `Materiality:` label with exactly
one of the four plan-mode values
`build-affecting | leave-to-build | record-only | invalid`:

- **`build-affecting`** — meets a clause of the plan-review test
  above. Written in full whatever its severity; the label names the
  clause: `Materiality: build-affecting (costly to undo)` — under
  wider rare-situation cover it names the source too:
  `(costly to undo — the repo's policy)` or
  `(costly to undo — the plan's constraint)`.
- **`leave-to-build`** — would change what is built or how it is
  verified, but meets no clause: left to the build and its own
  reviews. One line.
- **`record-only`** — improves the plan's record — wording,
  provenance, bookkeeping, historical accuracy — without changing what
  will be built or how it will be verified. One line.
- **`invalid`** — verification against the plan and the code it names
  shows the finding is wrong, moot, or already handled.

In a logged round "in full" is the full per-finding block and "one
line" the template's LOW one-line shape, keeping the finding's ID and
severity.

The peer's label is advisory, never final: the owning planning
session verifies every finding and may reclassify its materiality
either way with a one-line evidence note, always preserving the peer's
original label beside the reclassification (e.g. `Materiality:
record-only (peer: build-affecting) — <one-line evidence>`). A plan
round uses only this enum, a code round only the code-round
vocabulary (the verified `docs-only|behavioral|regression|invalid`,
`Reach:` / `reach=`, and the `Code triage:` line); the two never mix
on one round. Other workflows and the template point here, never
restate the definitions. What the verified labels mean for a
`/peer-loop` plan-review pass is that skill's steps 3–4; this skill only
labels and logs.

In this INTERACTIVE plan-review mode, do NOT write plan findings to
the `Review Findings Log` (`/fix` must never ingest plan critique; the
one exception is the token-gated headless variant — see the
non-interactive contract's `PEER_LOOP_PLAN_REVIEW` points 4–5 — which
WRITES the round with the mode-distinct `Source:`). Instead, end by
recommending the user run `/review-plan` (`$review-plan` in Codex) to
fold the accepted critique into the plan, or apply small changes
directly. The PR-* code-review schema and the `/fix` handoff paths
below do not apply in this interactive plan-review mode (the
token-gated headless variant DOES log its plan findings per path (b),
using the PR-* IDs and per-finding schema; the `/fix` handoff paths
never apply to a plan round in either variant).

### Code-review mode — the code-round test

**The code-round test (canonical; other workflows point here).** A
verified code finding has exactly one outcome — the first that holds:

- **invalid** — wrong, moot or already handled, a recorded decision
  included (Step 5).
- **wording** — verified MED or below, not a regression, and its
  only target is wording on the docs floor: a
  Markdown file that is not an instruction surface (not `SKILL.md`,
  `STICKY.md`, `AGENTS.md`, `CLAUDE.md` or `bootstrap.md`; nothing
  under `.claude`, `.agents`, `.codex`, `.github`, `.cursor/rules`,
  `.cursor/commands`, `.cursor/templates` or `.cursor/bootstrap`).
  Corrected in its round; by itself it never causes another round.
  Two things are behaviour, never wording. Text on an instruction
  surface: sort it by the two outcomes below. Operator instructions
  (a runbook, release steps) that would lead to one of the four
  consequences are a fix.
- **note** — verified MED or below, not a regression, and arising
  only in a rare situation, with none of the four consequences and
  under no wider cover. Not fixed: one line, naming the situation.
- **fix** — everything else: it bites in normal use; or it is rare
  and has one of the four consequences or falls under wider cover; or
  it is verified HIGH or CRIT; or it is a regression, rare or not.

*Normal use* is an ordinary action on data the product itself writes,
with no failure, timing coincidence or second actor needed. An unusual
but valid sequence of ordinary actions by one user, one after another,
is normal use; so is a test that passes while the behaviour it claims
is broken. A *rare situation* is what **Rare situations** above names
and, for code, also: a failure of something the product depends on, a
timing coincidence (two things at the same instant), a second or
hostile actor, input no shipped caller or writer produces, an
environment the product does not run in, an extreme size. The four
consequences, the wider cover and how the policy line is read are that
paragraph's, unchanged — so a hole that needs a hostile signed-in user
is rare and still a fix (security). A note must name its rare
situation: where none can be named, the finding is a fix. A
missing-test finding takes its reach, its consequence and any wider
cover from the behaviour the test would protect; its severity and
whether it is a regression stay its own.

**A rare finding says why.** On its verified tuple, a rare finding at
MED or LOW takes one of two forms. A fix carries `why=`: `money`,
`security`, `outside` or `loss` (the four consequences); `cover`
(wider cover; `rec=` names the constraint or policy line); or
`regression`, where it has none of the four. A note carries
`why=none`: one with no reason to name is a note. HIGH and CRIT
need none.

**The rare-only order.** For a rare-only objection (none of the four
consequences) a recommendation ranks its options: keep as built, with
a one-line record; then a simpler design that removes the whole class
(`/review-plan`'s fix choice 2, under its condition); then a narrow
fix. It never narrows or reverts a planned feature for it, and a
simpler design that changes what the user gets is a narrowing. It
governs a `rec=`, an ask's lead option, a composer's own choice and
cap residue, and changes no outcome: where the test says fix, keeping
as built is not open and it starts at the simpler design.

**Who sorts, and what the round records.** A headless peer sorts its
own findings by the test to pick each one's shape and `Reach:` label
(`## Output format (code-review mode)`); that sort is advisory. Which
passes act on the verified outcomes, who verifies and when a pass ends
are `/peer-loop`'s steps 3–4 — everywhere else the sort decides
nothing, and `/fix` handles the round as it handles any other. On a
pass that acts on them, the verifying session records the
sort on the round: a noted finding is one line in the template's LOW
one-line shape, at MED or LOW, keeping its ID and the peer's severity
and ending `Decision: Accepted (noted — <the rare situation>)` (one
the peer wrote in full keeps its block: `/fix decision: Accepted`,
`/fix notes: noted — <the rare situation>`); and the round header
carries one summary line of the verified outcomes, after `Source:` —
`Code triage: A fix / B noted / C wording / D invalid`. A round
without that line stays valid; every reader accepts both.

## Parallel independent review (where supported)

This workflow's independent passes are independent lenses over the same
inputs: validating the prior findings (Step 2), the missed-issue pass
(Step 3, including bounded structural quality), and downstream-breakage
analysis (Step 4) — or in plan-review mode the coverage / practicality
/ assumptions / simpler-path / verification lenses above. If your
harness exposes agent-spawning/orchestration tools (e.g. a Task tool
or `spawn_agent`/`wait_agent` — probe what this session actually
exposes, never assume from the product name) AND the instruction and
policy stack that applies to this task permits delegation, you may
fan them out: spawn one subagent per lens,
each reading the relevant files in full (a headless plan round: what
its brief scopes) and returning candidate findings with concrete
`file:line` (or plan-section) evidence. Collect,
dedupe (same root cause at the same site = one finding), and reconcile
severities; the Finding Verification filter (Step 5) and the handoff
then run once in this orchestrating session.

If either check fails — no such tools exposed, or delegation not
authorized for this task — run the passes sequentially — the
documented fallback, which changes nothing about the findings, only
how they are produced. If a spawn or approval failure interrupts a
fan-out mid-pass, fall back to the same sequential path for the
remaining passes.

Subagents add **lens diversity, not model diversity**: they inherit
this session's model and share its blind-spot profile. Peer-review's
cross-model-family catch-rate gain comes from running this whole
`/peer-review` session on a different model family than the original
`/review` — see `## Model-diversity expectation (v22)` above. The
subagent layer is additive to that, not a substitute.

**Steps 1–4 below are the code-review path.** In plan-review mode,
Step 1's context-read still applies, but replace Steps 2–4 with the
`## Mode — plan review vs code review` lenses above; Step 5 (Finding
Verification) and the closing test-suite reminder apply to both modes.

## Step 1 — Read project context and the actual code
Read `AGENTS.md` first for project context (stack, architecture, current status).
Then read the relevant local files directly from disk before judging any findings.
Do not assume the provided or auto-detected findings are correct.

## Step 2 — Validate the targeted findings
For each finding in the targeted review round (auto-detected from the Findings Log, or pasted via fallback option 2):
1. verify it against the actual code
2. say whether you agree, partly agree, or disagree
3. explain why
4. propose a fix only if the issue is real

If the Step 0 fallback option 1 (describe) was used and there are no prior findings, skip this step and proceed directly to Step 3.

## Step 3 — Look for anything the first review missed
After validating the targeted findings (or, in the no-prior-findings case, starting fresh), perform an independent second pass for:
- correctness and likely bugs
- security issues
- missing validation or error handling
- production readiness
- architectural consistency
- obvious edge cases the first review did not mention
- **bounded structural quality** — oversized units, structural
  duplication, spaghetti conditionals, boundary/type leaks, and
  canonical-layer bypass, flagged only when acting on them would
  materially improve maintainability (same merge-bar and review-only
  boundary as `/review`'s Structural Quality Pass; a genuinely large
  restructure is a scope-expansion finding, never a silent fold-in)

## Step 4 — Check for downstream breakage risk
For every fix that was applied or proposed:
- identify what other files, functions, routes, or components call or depend on the changed code
- check whether the fix changes any function signature, return value, error behaviour, or data shape
- flag any caller that may now receive unexpected results or break
- if the project has a test suite or build command, suggest running it to catch regressions the review cannot see statically

This step matters most after fixes have been applied — a fix that is correct in the changed file but breaks a dependent file is not a safe fix.

## Step 5 — Finding Verification (false-positive filter)

Before emitting the New Findings (PR-*) and Regression Risks
(PR-REG-*) below — or, in plan-review mode, the plan critique — run a
Verification filter over your own candidate findings. This is the same
discipline `/review` applies to its findings: peer-review is only
useful if its findings are trustworthy.

For each candidate finding (PR-* / PR-REG-* / plan finding) confirm:
1. **Concrete evidence.** It cites a specific `file:line` (or, for a
   plan finding, the plan section) that actually exists and exhibits
   the problem when re-read. A finding with no locatable evidence is
   dropped, or downgraded to an explicit "needs investigation" note —
   it does not reach the handoff as a firm finding.
2. **The claim matches the code.** Re-read the cited lines; confirm the
   described current behaviour is what the code actually does, not what
   a diff fragment implied. Surrounding context frequently turns an
   apparent bug into a non-issue.
3. **Genuinely missed, not already handled.** Confirm the issue is not
   already covered by validation, a caller, a type, the prior
   `/review`, or a plan decision.
4. **Severity is justified.** Downgrade here if the evidence supports a
   lower severity, and note the downgrade.

Drop confirmed false positives — do not emit them. This filter is
distinct from Step 4: Step 4 asks "does a proposed fix break a
caller?"; this step asks "is each finding I am about to emit actually
real?". Carry the verification counts into the summary — the Handoff
summary line in code-review mode, or the plan-review critique summary
in plan-review mode.

## Output format (code-review mode)

In plan-review mode, use the plan-review output described under
`## Mode — plan review vs code review` instead of the sections below.

`/peer-review` uses PARTIAL schema parity with `/review`. New and
Regression Risk findings emit in /review-compatible per-finding
format (with `Triage:` and `Fix route:` fields) so `/fix` can ingest
them the same way it ingests /review findings. Confirmed and
Disputed sections stay conversational — they are commentary on the
prior /review's output, not new findings for /fix to process.

### Confirmed Findings (conversational)
- bullet-list each finding from the targeted /review round that you
  verified as correct, with one line of supporting evidence (e.g.
  "verified the call site does miss the lock — see `file:line`"). Do
  NOT promote these to the Findings Log; they are already there from
  the original /review.

### Disputed Findings (conversational)
- bullet-list each finding from the targeted /review round that is
  incorrect, overstated, or based on a misreading of the code, with
  one line explaining what the code actually does. Do NOT promote
  these to the Findings Log; the original /review's entry stays as-is
  and the user can choose to mark it `/fix decision: Not reproducible`
  or `Accepted` per their judgment.

### New Findings (/review-compatible — for /fix ingestion)
For each new issue the targeted /review missed, emit a full /review-
compatible per-finding block with stable IDs prefixed `PR-` (e.g.
`PR-CRIT-001`, `PR-HIGH-001`):

- **[SEVERITY]** `file:line` — short title
  - Triage: Fix-now / Accept / Defer / Fix-now-if-tied (use the same
    bias as /review — prefer Fix-now / Include in plan and reserve
    Defer for genuinely large or out-of-scope work; CRIT/HIGH default
    Fix-now; MED leans Include in plan; LOW default Fix-now, recommend
    Accept only when there is no benefit to fixing or a net downside;
    any Accept/Defer is gated when `/fix` ingests these findings, and an
    `Include in plan` finding is scoped-`/review-plan`-hardened when
    `/fix` ingests it — see `/review-plan`'s **Scoped mode**)
  - Fix route: fix-on-fast / premium-only / defer / accept
  - Why it matters: ...
  - Current behaviour: ...
  - Desired behaviour: ...
  - Pattern to follow: ...
  - Pattern siblings: ... (or "none found"; for a pattern-shaped
    finding the list follows /review's exhaustive-in-round rule —
    enumerate every sibling site a fresh search finds, using several
    pattern spellings, with the search evidence on the finding;
    never an illustrative sample, and "none found" only after that
    search comes back empty)
  - Invariant: ... (when applicable)
  - Verification: ...
  - Regression risk: ...

Choose how these PR- findings reach `/fix` at the `## Handoff — choose your path` section below: paste to the executor in chat (default), or write to the Findings Log (explicit opt-in).

### Regression Risks (/review-compatible — for /fix ingestion)
For each regression risk from changes that have been applied, emit a
full per-finding block with IDs prefixed `PR-REG-` (e.g.
`PR-REG-001`):

- **[SEVERITY]** `file:line` — regression
  - Triage: Fix-now / Defer / Accept
  - Fix route: fix-on-fast / premium-only / defer / accept
  - What changed: ...
  - Dependent code affected: ...
  - Recommended action: ...

Same ingestion path as New Findings.

### Headless code rounds — `Reach:` and the two shapes
In a headless code round sort each New finding by the code-round
test (`## Mode`):

- one you sort as **fix** gets the full block above, with
  `Reach: normal` or `Reach: rare (<what keeps it a fix: the
  consequence, the cover or its severity>)` added after `Triage:`;
- every other finding gets one line, in the template's LOW one-line
  shape at its own severity and ID. A rare-situation finding carries
  `Reach: rare (<the situation>)`; a wording finding carries no
  `Reach:`; a `Fix route: premium-only`, `Pattern siblings:`,
  `Invariant:`, `Regression risk:` callers or `Verification:` beyond
  the affected area's suite that the full block would carry stays
  after `Triage:`.

  `- **[MED]** PR-MED-003: file:line — short title — Reach: rare (a malformed reply); Triage: Fix-now; Decision: Pending`

A Regression Risk keeps its full block and takes no `Reach:`. `Reach:`
sets the shape only: `Triage:` keeps the bias above, and a one-line
finding still says enough to be fixed from. The label is
advisory: the session that verifies the round may move a finding
either way, keeping yours beside its own (`Reach: rare (peer: normal)
— <one-line evidence>`). An interactive run writes neither the label
nor the one-line shape for a MED.

### Recommended Action Plan (conversational)
- prioritised next steps for the user, summarising what to fix first
  (typically: any New CRIT/HIGH, then Regression Risks, then New MED,
  then any user-decision on Disputed)

## Handoff — choose your path

Once Steps 1–4 are complete and the Confirmed / Disputed / New (PR-*) / Regression Risks (PR-REG-*) / Recommended Action Plan sections are emitted above, end with the one-line summary below and present both handoff paths. Wait for an explicit choice — do not silently default to one or the other, and never silently write to the Findings Log.

Summary line: `(X confirmed / Y disputed / Z new PR-* / W regression PR-REG-*; verification: C candidates / D dropped / E downgraded)` — the counts that came out of this review.

### (a) Default — paste to the executor for in-chat triage [recommended when executor session is live]

Copy the PR-* and PR-REG-* blocks above into the executor's chat session for in-chat triage. The executor's session memory catches peer-review false positives that stateless `/fix` would miss — the executor often already considered and rejected the approach the peer-reviewer is proposing, or knows session context that contradicts the peer-reviewer's reading. This preserves the current executor-verifies-before-fix workflow and is the recommended path when the executor session is still live.

### (b) Write PR- findings to the Findings Log [recommended when executor session is gone]

On explicit user opt-in (e.g. the user says "write to log"), FIRST probe both pair signals and validate the plan+sidecar pair per `/document` Step 6.7's pre-check (the canonical definition — the same dual-signal gate `/review` applies before its own append; an invalid pair FAILS CLOSED, writing nothing — this binds the headless forced path (b) too, including zero-finding rounds), then append a new Round block to the plan's `Review Findings Log` — numbered per `/review`'s round-allocation rule (the canonical definition in its **Detect review round** section; do not restate it) — with:
- `Source:` set to where this `/peer-review` ran, in the mode-distinct form — code-review mode: `Cursor peer-review`, `Claude Code peer-review`, or `Codex peer-review`; token-gated headless plan-review mode (`PEER_LOOP_PLAN_REVIEW`): `Cursor plan peer-review`, `Claude Code plan peer-review`, or `Codex plan peer-review` (mirroring `/review`'s "set the Source line to where it ran"; do not hardcode Cursor). Step 0 sub-step 2's peer-round detection reads exactly these six values, and the plan-review value deliberately ends in `peer-review` so suffix-rule consumers exclude plan rounds even without knowing the specific value.
- `Round status:` — when X ≥ 1 (at least one PR-* / PR-REG- finding), `Open (X pending)` where X = the count of findings emitted above; when **X = 0** (a round with nothing to log — expected for a headless `PEER_LOOP_NONINTERACTIVE` run, where path (b) is forced even with zero findings), write `Round status: Closed` instead of `Open (0 pending)` so the round is never read as open-with-nothing-pending, with a mode-distinct one-line note: a code round writes `No new findings — converged`; a plan-review round writes `No new findings this round` WITHOUT asserting loop convergence — whether the plan loop terminates is owned by `/peer-loop`'s step 4 (the round-1 floor, the materiality rule, and the strict override), never by this note
- One full per-finding block per PR-* and PR-REG-* finding (a plan-review round: each in its label's shape, per the plan-mode enum; a headless code round: each in its `Reach:` shape, per the Output format), using the same schema as `/review` rounds (per-finding fields documented in `.cursor/templates/implementation-plan-template.md`), preserving the PR- / PR-REG- stable IDs from the review output above and setting `/fix decision: Pending` on each entry

After the write, routing branches on the round's mode-distinct `Source:`. For a code-review round, `/fix` on any of the three tools (Cursor, Claude Code, or `$fix` in Codex) picks up the new round via its existing Step 0 Findings Log path — no paste required. Recommended when the executor session is gone (a new chat, a different day, a different machine) and the in-chat triage benefit is unavailable. A token-gated plan-review round (`… plan peer-review`) is never picked up by `/fix` — its Step 0 selection excludes those rounds; the owning planning session applies the accepted findings as `/review-plan`-style amendments (or via a scoped `/review-plan`), marking per-finding dispositions on the round (including materiality verification/reclassification per the plan-mode enum — canonical definition in the plan-review output section above).

On code rounds, `/fix` enforces per-finding scope-locking, pattern-sibling propagation, invariant checks, and stop-on-failure verification — do not paste findings back with "fix these issues".

This command is iterative. After fixes, return and describe what changed; re-review the affected code with focus on Step 4 — each round of fixes can introduce new regression risks.
