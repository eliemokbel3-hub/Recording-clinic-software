# Feature Implementation Plan
**Feature:** pick-model (is a stronger model the fix for the complaint-and-plan pick? The frozen measurement is re-run with the model as the only thing that changes: a cloud ceiling test on invented text, then two bigger local models; the pick is built, as version 0.6.0, only if a model that fits this laptop passes every frozen bar)
**Overall Progress:** `22%` (5 of 23 tasks done: 0.1, 0.2, 0.3, 0.11 and 0.12. Skipped on Task 0.11's exit "rethink", and so never to be done: Tasks 0.4–0.10 (7), and Phase 1, Step H and Phase P (11); 18 in all. Nothing is left to build. The codex pass over Phase 0's documents closed at its cap on round 16, on the executor's Cap verdict accept (docs-only; rounds 15–16 applied, 2026-12-03). The completion decision is made (Completed — Follow-ups Retained, leg pmx1p). `/document` ran 2026-12-03 at the composer's seat (`AGENTS.md`, `CHANGELOG.md`, one confirmed lesson in `docs/lessons.md`); the phase's smoke: ruff and mypy clean, 12394 passed / 12 skipped. The close is one local commit, not pushed; the run's `/retro` and run-close record follow)

## Lifecycle State
- Completed — Follow-ups Retained

## Completion Status
- Completion timestamp: 2026-12-03T14:08:47+11:00 (closed with no change: Task 0.11's exit "rethink", the practitioner's "Rethink: what the pick is asked to do (Recommended)")
- Main implementation complete: Yes (Phase 0's measurement, ended at the ceiling; Tasks 0.4–0.10 and Phase 1 not run, by D5's "not reached")
- Ready for archive: No (Retained Follow-Up Items)

## Plan Lineage
- Parent plan: None. It takes up two Retained Follow-Up Items of `plan-complaint-and-plan.md` (closed 2026-12-03 with no change): "The language model on the graphics card, or a larger model" (its trigger fired: quality failed on bar C, time passed) and the unbuilt "two-step pick-then-filter" its Continuation Notes name. It reuses that plan's sets, bars and frozen scratch.
- Follow-up plans: None

## Goal
The practitioner wants Presenting complaint and Management plan filled from the conversation, with no dictation. The complaint-and-plan plan showed the local model (Qwen3-4B) finds the right lines (a complaint line and a plan line in 8 of 8 blind consultations, against today's cue rules' 1 and 0) and fails one bar: it adds small talk (43 chat lines over 8 consultations). Five instruction wordings did not fix that. This plan tests the one thing no plan has tested: whether a stronger model does the same job cleanly. It re-runs the frozen measurement with the frozen instruction, changing only the model, and measures one structural variant beside it (pick, then filter). Phase 1 builds the pick only on a "build" exit.
- [2026-12-03, codex round 16, leg pmx1o] "Changing only the model" here, and "the model as the only thing that changes" in the Feature line above, both stay as written. The time cap also differed between the runs compared: see D1's dated line (PR-LOW-1601).

## Planning Extraction Summary

**Workflow Schema:** v22

**Executor tier:** entirely premium — planned on Fable (`claude-fable-5-2`); executor Opus-class (`claude-opus-5-5`, high) through `/execute-loop`, cross-family peer codex; tier-gap dosing applied (the frozen inputs, the run table, the candidate order, the exit rule, the cloud adapter's custody and the filter's shape are fixed below, so the executor designs only what Tasks 0.2 and 0.9 name; Phase 1 is re-hardened by a scoped `/review-plan` at Task 1.0 before any product code)

Planning sources: the native plan approved 2026-12-03 and its planning conversation (the practitioner's two answers below); the code and records read on 2026-12-03 at `main` `fe5fad5` (clean, equal to `origin/main`): `desktop/src/scribe_desktop/language_model.py`, the frozen scratch `.cursor/loops/cp_lib.py`, `cp-measure.py`, `cp_candidates.py`, `docs/testing/validation-harness.md` ("Targeted-pick measurement"), `docs/testing/exit-gate-options.md`, `plan-complaint-and-plan.md` (Task 0.4, D1–D9, Constraint 3, Retained Follow-Up Items); world-state probes the same day (below, Key Findings). The two `explore-*.md` files in `.cursor/plans/` are about other features and were not used.

**Practitioner decisions (2026-12-03):**
- **0.A — "Yes, synthetic only (Recommended)":** a strong cloud model may run the pick once, as a ceiling test, on the invented tuning scripts only. No real consultation and no check set ever goes to it.
- **0.B — "Two: one that fits, one larger (Recommended)":** two bigger local models are tried, one that fits this laptop's graphics card (6 GB) and one larger.
- Carried from the complaint-and-plan plan: no dictation; these two sections only; a practitioner-run on-screen preview over real kept transcripts is allowed; picked lines arrive marked.

### Agreed Scope (Build Now)
- **Phase 0 (measure; no change under `desktop/src`):**
  - The rules frozen before any number (Task 0.1): the carried bars, the run table, the candidate order and the exit rule.
  - The scratch tooling (`pm_lib.py`, `pm_ceiling.py`, `pm-measure.py`), hardened and frozen by SHA-256, with the frozen engine `cp_lib.py` unchanged.
  - The ceiling test: the frozen instruction through a strong cloud model on the tuning set only.
  - Two bigger local models, measured for what they can do on the tuning set, each as the pick alone and, where the run table allows, as pick-then-filter.
  - For a candidate that meets the tuning thresholds: its shipping configuration and the time bar, a fresh blind check set `validation/talk-check-2/`, and the practitioner's on-screen preview over real kept consultations.
  - The records (`docs/testing/validation-harness.md` "Pick-model measurement") and the exit decision.
- **Phase 1 (only on a "build" exit; re-hardened at Task 1.0):** the closed plan's D9 build (the two-key pick in `note_suggest.py`, picks placed marked, the Re-run includes it, the harness reads it) with the chosen model as a second pinned model; documents, version 0.6.0, Step H and Phase P.

### Deferred — Actionable Later
Carried from `plan-complaint-and-plan.md`, whose Deferral Confirmation Gate the practitioner answered on 2026-12-02; reconciled here on 2026-12-03 with no new disposition needed.
- **The model taking small talk out of the lines today's cue rules place.**
  - Why deferred: it means the model removing a line from the note, which needs its own decision (a removed line must be flagged, never silently lost). This plan only reports a number for it: the frozen report's table of what the model answered for each line the cue rules placed.
  - Trigger for revisit: Task 0.11's exit, with that number in hand.
- **Phrase learning in shadow mode; the wording of a picked line; other sections; treatment presets.** Unchanged from the closed plan's Retained Follow-Up Items; their triggers stand as written there.

### Excluded — Revisit Only If Needed
- **New instruction wordings.** The frozen P4 is the only pick instruction (D1). Tuning words per model would spend the tuning set and repeat the closed plan.
- **A second cloud ceiling from another model family.** One ceiling reading is enough to decide whether downloads are worth it (Accepted Assumption 1).
- **A source build of the runtime, or any change to the repository's pinned runtime wheel or model in Phase 0.**

### Accepted Assumptions — Revalidate Later
1. **The ceiling may be flattered.** The tuning scripts and their labels were written by a Claude session, and the ceiling model is Claude. So "reached" is weak evidence and "not reached" is strong evidence. Trigger: only "not reached" stops the plan; a "reached" ceiling still leaves the local models to decide.
2. **The cloud model's sampling, its token count and its answer allowance are approximations** (D3). The ceiling is one reading, never a bar.
3. **Choosing among at most four local candidates on the tuning set is light.** No wording is tuned to any new model, and the fresh blind set decides.
4. **Every number is at text level on invented consultations.** Real speech is measured only by the practitioner's preview (bar F).
5. **The larger model fits this laptop's memory** (15.6 GB) with other apps closed. Trigger: Task 0.5's one-call premise.
6. **Speed scales roughly with model size** (a model twice the size takes about twice as long a call). It only sets expectations; every time is measured.

### Key Design Decisions
See Design Decisions D1–D8 (state-once).

## Key Findings

### Files / Symbols Involved
- `.cursor/loops/cp_lib.py` (SHA-256 `10f1d1f0…a888`), `cp-measure.py` (`79c04bab…6d54`), `cp_candidates.py` (`d66d32d0…4dc7`, holds P4): git-ignored, frozen, **never edited by this plan**.
- `cp_lib.py` is the engine: `build_prompt`, `parse_answers`, `run_pick(lines, model, instruction, *, max_seconds, clock, on_completion)`, `admitted_picks`, `final_placements`, `baseline_draft`, `score_encounter`, `bar_verdicts`, `TUNING_THRESHOLDS`, `CHECK_THRESHOLDS`, `timing_lines`, `timing_digest`, `timing_verdict`.
- `cp-measure.py` is the frozen command line. Its `open_set` reads a set once, compares `expect` before any script is parsed and enforces the one-read rule for a check set; its `run_encounter` and `render_candidate` score and print one run. Its `main` takes a model factory, but it resolves instructions only from P1–P5, always runs under the 240 s cap and opens whatever set and `--config` the command line names (`--validate`, `--baseline` and `--self-check` never build a model). So this plan's driver is new and reuses those three functions (D1).
- `language_model.LanguageModel` (three calls: `model_id`, `complete(system_text, user_text, max_tokens)`, `count_tokens`). `LocalLanguageModel(model_path, expected_sha256=, expected_size=, context_tokens=, threads=, llama_factory=)` loads any pinned file; `llama_factory` is the seam for a graphics-card load.
- `validation/talk/` (tuning, combined SHA-256 `1d5c7dfd…999f`), `validation/talk/SPEC.md` (`d5da53a1…2c14`), `validation/talk-check/` (spent), `validation/config/` (two tracked files: the synthetic baseline's config), `desktop/tests/test_talk_set.py`.

### Codebase Integration Notes
- `LocalLanguageModel.model_id` always returns the shipped model's id, whatever file was loaded. The registry wraps it so every report names the model actually run (D2).
- `LocalLanguageModel.__init__` calls `assert_offline_env()`; the driver applies the offline environment first, as `cp-measure.py` `_default_model` does.
- **The cap is per job and device speed changes what it leaves out.** `run_pick` stops starting chunks once 240 s have passed on the job's clock. A slower model or device reaches fewer lines of a long consultation, so a capped result belongs to its device (D5, D7).
- **The scorer reads two things.** Bar D's "not answered" comes from the run's answers; "added" comes from the placements. A two-step shape must give both from one effective set of answers (D4).
- The engine budgets prompts against 4096 tokens with the model's own token count and halves a chunk that does not fit. The answer budget is small (16 tokens plus 10 a line) and the frozen parser refuses a completion with a reasoning block left open, so a model that writes its thinking first answers nothing (D2's eligibility rule).
- The engine tells a set's kind by its file names (`tk-` / `tc-`), so a second check set with the ids `tc-01`…`tc-08` in its own folder is admitted by the frozen reader as written (peer round 1, PR-LOW-003).
- `docs/testing/validation-harness.md`, `AGENTS.md` and `CHANGELOG.md` are CRLF in the working tree; plans are LF.

### External / API Findings
Probed 2026-12-03 from the agent shell; each is re-checked on its task.
- The runtime project publishes a Windows graphics-card build of **the pinned version**: `llama_cpp_python-0.3.35-py3-none-win_amd64.whl` on its `whl/cu125` index.
- This computer: i7-13620H (10 cores), 15.6 GB memory, RTX 4050 Laptop (6 GB), 109 GB free on `C:`. The developer environment holds `nvidia-cublas-cu12` and `nvidia-cudnn-cu12` only.
- `bartowski/Qwen2.5-7B-Instruct-GGUF` and `bartowski/Qwen2.5-14B-Instruct-GGUF` exist (Apache-2.0); exact files, sizes and hashes are Task 0.4's.
- The installed Claude CLI is 2.1.333. Its help lists `--model`, `--system-prompt`, `--tools`, `--setting-sources`, `--strict-mcp-config`, `--no-session-persistence`, `--disable-slash-commands`, `--bare` and `--output-format`.
- Speed at the current model: bar E's 80 required lines were answered by the first four of the run's eight calls, which process 140 lines and ended at 91.8 s and 83.4 s. So a 40-line call takes about 25 s on the processor, and a tuning run (48 calls) about 20 minutes. A model twice the size would put a five-call consultation near the 240 s cap, and one four times the size well past it.

## Planned Workflow Summary

### Flow 1 — The ceiling
The frozen instruction runs through a strong cloud model on the 12 invented tuning scripts. Not reached: stop before any download.

### Flow 2 — The local models
The practitioner downloads two models. Each is measured on the processor with the cap off (what the model can do). A candidate that meets the tuning thresholds is then qualified as it would ship (device, cap on, time), frozen, read once on a fresh blind set, and previewed by the practitioner on real consultations.

### Flow 3 — Build, only on a "build" exit
Task 1.0's scoped re-plan, then the closed plan's Phase 1 with the chosen model.

## Design Decisions
- **D1 — Only the model changes; one engine, one new driver.**
  - [2026-12-03, codex round 16, leg pmx1o] Beside the heading, which stays as written (PR-LOW-1601, EX-1601):
    - **The cap.** Beyond the model, the cap differed between the local and cloud runs compared. The local model's P4 row (the parity runs) ran with the 240 s cap on, and it was never reached. The cloud ceiling ran with the cap off, as a capability run (D5). The driver's ability to "run with the cap off" and the parity's "the cap on" (both below) already say so. The instruction, the engine, the tuning set and the bars were held fixed.
    - **Which prompts are the engine's.** "Every prompt … is its function" (below) means the scored pick prompts. The smoke's fixed harmless prompt (D3) is not built by the engine, and neither is a filter call's rows (D4, built by the wrapper; never sent here, since S2 never ran).
  - The pick instruction is P4 exactly as frozen in `cp_candidates.py`. No new pick wording is written.
  - The engine is the frozen `cp_lib.py`, unchanged: every prompt, parse, admission, placement, score, bar and timing verdict is its function.
  - The driver `pm-measure.py` is new. It loads `cp_lib.py`, `cp_candidates.py` and `cp-measure.py` by path, each under its recorded hash, and reuses the frozen `open_set`, `run_encounter` and `render_candidate`. It adds only what the frozen command line cannot do: choose the model, the shape and the instruction, run with the cap off, and fix the set and config folders itself.
    - A capped run calls the frozen `run_encounter`. An uncapped run uses a twin that differs by `max_seconds` alone (the self-check pins the two equal on a fixture the cap never reaches).
    - The driver takes no `--config`: it reads `validation/config`, prints that folder's digest in every report and refuses when it differs from the digest recorded at Task 0.2 (peer round 1, PR-MED-006).
  - **Parity** before any new model is trusted: the driver with the shipped 4B model, P4, the pick alone and the cap on gives the same report as the frozen command line run in the same session, and both agree with the closed plan's P4 tuning row.
    - Build note (peer rounds 2 and 3, PR-LOW-201, PR-LOW-301): the report holds elapsed seconds, which differ run to run, and the driver adds a header and counters the frozen command line does not print. Parity compares the fields both print that do not depend on the clock (counts, verdicts, cap and coverage outcomes); the driver's added fields are checked on their own, and the historical row is compared only on the fields it published.
  - **The format fix**, the one exception, named before it runs: allowed once per model, for the pick instruction only, when that model's first run answers fewer than 80 % of the asked lines. It may change how the answer is asked for (the example, the answer line), never the two definitions. It is recorded as that model's own instruction with its hash, and it replaces P4 for that model in every later run (D5's table).
    - Build note (codex round 8, PR-HIGH-801): the driver enforces this. A fix must equal P4 line for line except for the answer line, which may be any one line starting `Answer ` of at most 600 characters with no control character, and the worked example's answer rows (after `For example:`, one to six lines of `<n> <key>`). Anything else refuses before any call.
      - Narrowed (codex round 9, PR-MED-901, inside this decision's own words): P4's answer line holds the format clause and, after it, P4's selection rule ("Answer none for a greeting, small talk, … Write nothing else."), which says what is picked, not how the answer is asked for. So the fix's answer line must end with that selection text byte for byte, after one space. Only the format clause before it may change: one sentence starting `Answer ` and ending with a full stop, with no other sentence in it and no "Answer none". The whole line is printable ASCII (no Unicode line separator or other non-ASCII character) and at most 600 characters.
  - **The frozen scratch** (2026-12-03, Task 0.2, leg pmx1h): `pm_lib.py` `edea8ec3b9517639e21b0ad3a80cdc2c45de28a905aa9aeaa350b1d19b981a32`, `pm_ceiling.py` `3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2`, `pm-measure.py` `9ad47986d022f19840450c3daff8df8bf7a01d13cea0fba21ebff49f15e76f54`. The composer checks all three with `sha256sum` before every run; a differing hash stops the run before it starts.
  - Rejected: per-model wording (the closed plan already did that five times); driving the frozen command line through its model factory (it cannot turn the cap off, take a repaired instruction or fix the set).
- **D2 — The model registry** (`pm_lib.py`; local models only). Each entry: a short name, the file path under `C:\pm-models\`, size, SHA-256, context 4096, device.
  - An entry is built by `LocalLanguageModel(model_path=…, expected_sha256=…, expected_size=…)` and wrapped so `model_id` reads `<repository>:<file>@<device>`.
  - **Eligibility:** an instruct release that answers directly, with no reasoning block by default; one GGUF file at Q4; a licence that allows shipping (Apache-2.0 or MIT). "Fits the card": a file of 5.2 GB or less. "Larger": 9.5 GB or less. The size limit is a shipping rule for this laptop's card, not a measured speed.
  - Build note (peer round 1, PR-LOW-002): the constructor's own smoke accepts any reply and lets the runtime choose the chat template, so each model's one-call premise (Task 0.5) also checks that it loads, that its template is the model's own and that it answers directly. A model that fails this is recorded "not measurable here"; a low answer rate is never read as quality before it.
    - The premise's outcome is a report with its own summary line, whichever way it goes (a model that does not load included), so the candidate list and the freeze can account for every model (amended 2026-12-03 after codex round 9, PR-HIGH-901; D8).
- **D3 — The ceiling adapter** (decision 0.A; its own module `pm_ceiling.py`). A `LanguageModel` whose `complete` runs one `claude` print-mode call.
  - **One entry point.** Only the driver's `ceiling` command imports `pm_ceiling.py`. That command takes no set and no config argument. It opens `validation/talk/` once through the frozen `open_set` with `expect` set to the tuning set's recorded combined hash, checks the kind is the tuning kind, and builds every prompt from that one snapshot. A changed tuning file, another folder or a check set is refused before any child process starts. `pm_lib.py` and the preview never import the module (the self-check reads their sources for it).
  - **What goes out, and nothing else:** the system text (P4, its format fix, or F1) and the user text the frozen `build_prompt` or the filter makes: call-local numbers, the speaker label and the line's words, and in a filter row the section key the pick answered. No file name, encounter id, target label or path.
  - **The call, frozen at Task 0.2 with its exact argument list:** run from an empty folder outside the repository; the system prompt replaced; no built-in tools; no MCP servers; no project, user or local settings, memory or slash commands; no session saved; the user text on standard input; JSON output. A smoke with a fixed harmless prompt records the resolved settings from the call's own report (one turn, no tool use, the model id), apart from its answer.
  - **Model:** the strongest the CLI offers on the task's day (`claude-fable-5-2`, else `claude-opus-5-5`), recorded with the CLI version.
  - **Limits:** `count_tokens` is bytes divided by 3, rounded up. A reply is cut to four characters per allowed token before it is returned. A call has 300 s; a call that fails (non-zero exit, timeout, empty reply) is tried once more. A call that fails twice is a **transport failure**: it fails its chunk as a local model's error does, and the adapter counts it (a pick call or a filter call alike). A retry that succeeds is counted and changes nothing.
    - Build note (peer round 2, PR-LOW-203): the cut can end inside a row and turn a row the parser would refuse into a valid one. A row cut mid-line is dropped; the over-long-reply fixture checks it.
  - Whether a ceiling run can be interpreted is D5's rule, read before its bars.
  - [2026-12-03, codex round 16, leg pmx1o] Beside "One entry point" and "What goes out, and nothing else" above, which stay as written (PR-LOW-1602): "builds every prompt from that one snapshot" and "the user text the frozen `build_prompt` or the filter makes" describe the scored calls. The smoke's one call sends the fixed harmless prompt named under "The call", not tuning text, as Task 0.3's dated line on its commands also says (PR-LOW-1504).
- **D4 — Pick, then filter (S2) is a model wrapper.** `pm_lib.FilteringModel` wraps any model. Inside one `complete` call it runs the pick call, then at most one filter call, and returns the pick's answers rewritten. The frozen `run_pick` drives it like any model, so the cap, the chunking, the job clock and the scorer are unchanged.
  - **The filter call.** Its rows are the lines of this pick call that the pick answered with a key, under the same call-local numbers, in the same order: `<n>? <key> <speaker label> <words>`. The number, speaker label and words are copied from the pick prompt's own row; the key is the pick's parsed answer for that number. The filter instruction **F1** asks `keep` or `drop` for each number. A call with no such row makes no filter call.
  - **F1** is written once at Task 0.2 from P4's two definitions (the same sentences), a keep-or-drop answer line and a two-line worked example. It is reviewed and frozen by hash before any S2 run. It has no format fix and no second wording.
  - **The filter's parser is strict:** a number and `keep` or `drop`, the first valid answer per number, numbers not shown ignored. A reply with a reasoning block left open or an echoed list marker is refused whole. The filter's answer budget is the engine's `answer_budget` for its rows. A filter prompt that does not fit 4096 tokens is not sent.
  - **The effective answer per line, returned to the engine:** the pick's `none` stays `none`; a key the filter keeps stays that key; a key the filter drops becomes `none`; a key with no filter decision (not answered, refused, not sent, or the call raised) is left out, so the engine counts that line NOT ANSWERED. A pick completion the frozen parser would refuse is returned unchanged.
  - So a missing filter decision can only add less, and it never earns an answered line: a keep-out line the pick proposed scores D FAIL on keep, PASS on drop and INCOMPLETE on no decision (peer round 1, PR-HIGH-004).
  - The wrapper cannot know which picks the ownership rule will refuse or which lines the cue rules already hold, so the filter also sees those. That changes no placement (the engine's admission and add-only rules run afterwards, unchanged). The frozen report's table of the model's answers for router-placed lines then shows the two-step answer: the Deferred item's number, with no extra call.
  - **The cap under S2.** The engine checks the cap once per chunk, before it fits that chunk's prompt. A chunk admitted by that check runs to its end: its fitting, its pick call and its filter call, even where one of them starts after 240 s. No later chunk starts. The same unit holds in capped scoring, bar E, the preview and Task 1.1 (peer rounds 2 and 3, PR-MED-201, PR-MED-301; put to the practitioner at Task 0.1). Bar E is unchanged by this: a required line still counts only when its effective answer arrived by 240 s.
    - Build note (peer round 4, PR-LOW-401): "its end" is the end of the part of the chunk whose prompt fitted. As the frozen engine has it, a split-off remainder goes back to the queue for its own cap check, and a line that cannot fit alone makes no pick call.
  - The wrapper counts, per run: pick lines asked and answered, filter calls, filter rows (every line the pick answered with a key), rows kept, dropped, undecided, not sent, and filter calls failed. The driver prints them under the frozen report.
  - Changed from the native plan (peer round 1): the filter runs per pick call, not once per consultation and section. One schedule then serves scoring, timing, the preview and the build, and bar E times it as written.
- **D5 — The run table, the candidate order and the exit routes.** Frozen at Task 0.1.
  - **Capability runs** are on the tuning set with the cap off (what the model can do, whatever the device): the ceiling, and each local model on the processor.
  - **A run can be interpreted** when, read before any of its bars:
    - it has no transport failure (the ceiling only, D3);
    - the engine's own count of answered lines is at least 80 % of its own count of asked lines (`lines_answered` over `lines_asked`: under S2 these are effective answers, and on a capped run the lines never reached count as asked);
    - and under S2, at least 80 % of the filter rows were decided, counting every line the pick answered with a key, the rows never sent included. A run in which the pick proposed nothing has no rows and meets this one.
    - The format fix's trigger (row 1) reads the same first count on S1, where the pick's answers are the effective answers.
  - **Per model, in this order, each run named before it starts:**
    1. **S1**: the pick alone, P4. With no transport failure and fewer than 80 % of asked lines answered: the one format fix, and S1 is run again. That run is the model's standing S1.
    2. The standing S1 cannot be interpreted: no candidate from this model, and no further run.
    3. The standing S1 **meets the tuning thresholds** (A and B in at least 11 of 12; C with no consultation over one added chat line in a section and at least 8 of 12 with none; D PASS): S1 is a candidate, and S2 is not run.
    4. The standing S1 meets A, B and D and misses C: **S2** is run, its pick stage on the standing instruction. S2 is a candidate when it can be interpreted and meets the tuning thresholds.
    5. Anything else: no candidate from this model.
  - So at most three scored tuning runs a model (S1, S1 again, S2), nine in all. Outside that count, and each listed on its task: the two parity runs, one premise call a local model, the one ceiling repeat below, the shipping and timing runs of D7, the one blind read, the comparison read on the spent set, and a diagnostic re-run on a spent blind set (D8; reported only, through `compare`).
  - **The rows are checked by the tool** (amended 2026-12-03 after codex round 8, PR-HIGH-802). Task 0.6's candidate list is written by the driver from the cap-off capability reports by rows 1–5, and the freeze derives it again (D8's evidence).
    - Every model of the models file is accounted for (amended 2026-12-03 after codex round 9, PR-HIGH-901): by its capability reports, or by its premise report recorded "not measurable here" (which then has no capability run). A list that leaves a model out is refused. When neither model is measurable, the list is written empty.
  - **The ceiling has exactly one outcome:**
    - **not read** when the run that would decide it cannot be interpreted (the standing S1, or S2 when row 4 ran it);
    - **reached** when the cloud model has a candidate by rows 3–4;
    - **not reached** otherwise.
  - **Not reached:** MUST-PAUSE, no download, Task 0.11 offers "rethink".
  - **Not read:** MUST-PAUSE, the practitioner's choice among three: one repeat of the run that was not read (the same shape and standing instruction, no new format fix; once for the whole ceiling), the local models without a ceiling, or stop. After a second "not read" the repeat is no longer offered.
  - **The candidate order** (no tuning to break ties; the frozen `select_attempt` and its fallback are not used): the fits-the-card model's S1, its S2, then the larger model's S1, its S2. Only a run that meets the tuning thresholds is ever a candidate; "best, thresholds not met" never advances.
  - **Shippable or capability.** A fits-the-card candidate must qualify as it would ship (D7); the first that does is frozen as the **shippable candidate**. If none does and a larger candidate exists, the first is frozen as the **capability candidate**: it cannot ship on this laptop, and it can only reach the "hardware" exit.
- **D6 — The bars are carried, not rewritten.** Bars A to G, the check thresholds and the exit rule are those of `plan-complaint-and-plan.md` Task 0.4, as recorded in `docs/testing/validation-harness.md` ("Targeted-pick measurement", "The bars"). That wording governs. What this plan fixes beside them, frozen at Task 0.1:
  - **The configuration a bar is read in.** A candidate's blind read uses its frozen configuration: the shippable candidate with the cap on, on its shipping device and runtime; the capability candidate with the cap off, on the processor.
  - **E under S2** needs no new rule: the filter call runs inside the pick call, so a required line counts as answered only when its effective answer exists, at the job-clock second that call ended.
  - **E** is the two timing runs of D7's admission rule, on the shippable candidate's device and runtime, started at least an hour apart; both must pass before it is frozen. The capability candidate has **E INCOMPLETE** (one timing run on the processor is reported as a reading, never a bar).
- **D7 — The shipping configuration** (fits-the-card candidates only; in D5's order).
  - A candidate's **identity** is its model file (size, SHA-256), shape, instruction hashes, device, runtime (the wheel's hash) and the cap being on. Quality on one device never stands for another: the card's answers and the cap's reach can both differ (peer round 1, PR-HIGH-006).
  - **One admission rule.** A candidate **qualifies** on a device and runtime when, there, all three hold: (1) a capped tuning run can be interpreted (D5) and meets the tuning thresholds; (2) bar E's first run passes; (3) bar E's second run, started at least an hour later, passes. Nothing less freezes a shippable candidate or lets the blind set be written.
    - Every timing report records its start instant and the configuration it ran. The freeze checks two different reports, the same configuration, and starts at least 3,600 s apart (peer round 3, PR-MED-302). The start instants are kept and compared to the nanosecond, never rounded to the second (codex round 8, PR-LOW-804).
  - **The processor first:** an actual capped tuning run on the processor, then E's two runs. No shortcut from the capability run stands in for it (peer round 2, PR-HIGH-201).
  - **Then the graphics card**, when any of the three fails on the processor: its runtime staged into `C:\pm-cuda\` as below (the project's published `0.3.35` `cu125` wheel and the NVIDIA runtime libraries it needs, each from a recorded hash); a one-call smoke; then the same three on the card. The repository's environment and pinned wheel are not touched.
  - **The card runtime is staged from checked downloads, and every file in it has a checked origin** (peer rounds 2 to 4, PR-HIGH-206, PR-HIGH-301, PR-MED-401).
    - The wheels are downloaded into their own folder, each checked against its recorded hash.
    - `C:\pm-cuda\` must not exist beforehand. It is not made by an installer (an installer writes files of its own that no download lists). The driver's staging command unpacks each checked wheel's files into it, each at its path inside the wheel, and nothing else.
    - The expected tree is therefore exactly the checked wheels' contents: every file each archive holds, with the hash of its bytes in the archive. Before the first card import, a verifier run from outside the folder requires every expected file to be present with that hash and refuses any other file. Its output is the manifest: every file's relative path, size and SHA-256.
    - Every later card run, the blind read and the preview check the folder against the manifest before importing anything from it, and refuse on any added, missing or changed file. Card runs write no compiled files into it.
  - A candidate that qualifies on neither device is out, and the next in D5's order is tried. No working card load: recorded, and the card route is closed for this plan (a source build is Excluded).
  - Build note (peer round 1, PR-LOW-001): an import path put first does not prove which runtime ran. The card runs start a fresh process, check the imported wheel's own location, load its native libraries by absolute path, show from the runtime's load report that the layers are on the card, and keep the offline guards on (`LLAMA_CPP_LIB_PATH` stays refused).
- **D8 — The candidate record, the blind read and the preview.**
  - **The candidate record** (`.cursor/loops/pm-candidate.json`, written at Task 0.7's freeze). Its own SHA-256 is written on the task. It holds:
    - the identity (D7, or "capability, processor, cap off");
    - the evidence the candidate earned its read with: for a shippable candidate, the hashes of its qualifying tuning report and both passing timing reports; for a capability candidate, the hash of its capability report;
    - for either kind, the hash of Task 0.6's candidate list and the hashes of the cap-off capability reports the list was derived from (amended 2026-12-03 after codex round 8, PR-HIGH-802). The freeze reads them all, and refuses a candidate that D5's confirmed run table would not have produced:
      - it derives the list again from those reports by D5 rows 1–5 and refuses unless it equals the written list. Rows 1–5 cover: the format fix only after a P4 S1 that triggered it; S2 only after a standing S1 that met A, B and D and missed C; no S2 after a standing S1 that met the thresholds or could not be interpreted; at most one run of each kind a model; and every run D5 requires present (the fix after its trigger, S2 after row 4), one model of each size class;
      - the candidate is the list's entry for its kind: the fits-the-card entry for a shippable candidate, the larger entry for a capability candidate. Its model, shape and instruction hashes equal that entry's;
      - every model of the models file accounted for, by its capability reports or by its premise report recorded "not measurable here" (amended 2026-12-03 after codex round 9, PR-HIGH-901). The freeze reads the premise reports the list was written from, and the record holds their hashes. A list that leaves a model out is refused;
      - D5's and D7's order: a shippable freeze on the card needs a failed qualification of the same candidate on the processor. A capability freeze while the list holds a fits-the-card candidate needs that candidate's failed qualification on the processor, and also on the card, or the composer's record on Task 0.7 that it could not load there or the card route is closed (`--card-out`). A failed qualification is a capped tuning report on its identity (D7's, the runtime included; codex round 9, PR-MED-903) that cannot be interpreted or misses the tuning thresholds, or a timing report on it that does not pass;
      - no bar, threshold or instruction changes.
    - the instructions' exact text with their hashes (P4 or its format fix, and F1 under S2), so a repaired instruction chosen after the tooling's freeze still reaches the blind read and the preview from a checked source (peer round 2, PR-LOW-205);
    - the config digest; the hashes of `cp_lib.py`, `cp_candidates.py`, `cp-measure.py`, `pm_lib.py` and `pm-measure.py`; and on the card, D7's manifest.
  - **The blind set** `validation/talk-check-2/`: 8 consultations, ids `tc-01`…`tc-08`, written by a codex author session from a byte copy of the frozen `SPEC.md` alone, under the closed plan's D7 custody (written outside the repository, hashes recorded unread, validated by codes and counts only, read once, then copied in byte for byte). It is written only once a candidate is frozen.
  - **The one read** is the driver's `check` command. It refuses unless the candidate record verifies hash for hash, holds the evidence its kind needs, and the set passes `expect`.
    - **Nothing is shown while it runs.** `check` has no verbose mode and prints no answer, count or progress figure before the end.
    - **The set's claim** (amended 2026-12-03 after codex round 8, PR-MED-803; the practitioner's words "Amend and fix (Recommended)"). The read-once lock belongs to the blind set itself.
      - The claim file is named by the set's hash alone and holds the hash of the record that read it. Before the start file, `check` creates it by a create that fails if the file exists, and flushes it. It is never replaced or deleted.
      - Once any record has claimed a set, `check` refuses every other record before the set is opened or a model is built.
      - The record that claimed it goes on to the states below, so it can replay its own published result. A claim with no start file is a read cut off before it began: the set is spent, and no model call is made.
      - A set whose claim exists is spent, whatever its read became.
    - **Two files tell its state.** The state belongs to one record and one set: each file's name carries both hashes, so a fresh set starts with neither. Neither file is ever replaced or deleted:
      - the **start file**, created before the first model call by a create that fails if the file exists;
        - Build note (peer round 4, PR-HIGH-402, verified leave-to-build): the start file is flushed to disk before the first model call, and `check` ends without scoring if that flush fails; the published result is flushed the same way before it is shown.
      - the **result file**: the whole report is first written under a private name, flushed and checked (it ends with a fixed last line carrying both hashes), then published under its final name by a rename that fails if that name exists. Only a published result is shown.
    - **Its three states** (peer rounds 2 and 3, PR-HIGH-204, PR-HIGH-303, PR-HIGH-304):
      - no start file: the read may begin, when the set has no claim. A refusal before the claim spends nothing.
      - a start file and a published result: the read is final. `check` shows it again and makes no model call.
      - a start file and no published result: `check` makes no model call and says so. Either the read is still running, or it was cut off.
    - **A cut-off read spends the set.** Nothing of it was seen, but there is no repeat on the same set: a simple rule that a second process can never break. `[decision]`: the practitioner chooses a fresh set (a new author, the same SPEC, a new folder, the same candidate record) or stop. Put to the practitioner at Task 0.1.
  - **A defect found after a final read** that could change the check's numbers, or which candidate earned the read, makes the verdict unusable. That covers the engine, the driver, the filter, the candidate order and the timing, and the evidence that ruled an earlier candidate out as much as the evidence that let this one in (a failed run later found to be invalid), whether or not the winning record pins it (peer round 4, PR-HIGH-401). The preview and every exit that rests on the blind verdict wait for the decision below. The set is spent and a re-run on it is diagnostic only. `[decision]`: the practitioner chooses a fresh blind set, read after everything is qualified again under a new record, or stop (the closed plan's Constraint 3, carried; its timing-only exception is not carried, because here timing helps choose the candidate: peer rounds 2 and 3, PR-HIGH-205, PR-HIGH-305).
  - A defect in the preview script alone, which the record does not pin: a new review, a new hash and a repeat of the preview reading it affected.
  - The spent `validation/talk-check/` may be read once by the frozen candidate through its own `compare` command, as a **reported comparison** with the 4B result. It is never a bar.
    - A diagnostic re-run on a spent blind set (above: "a re-run on it is diagnostic only") goes through the same `compare` command, never through `check` (amended 2026-12-03 after codex round 8, PR-MED-803; the practitioner's words "Amend and fix (Recommended)").
      - `compare` reads a set other than `validation/talk-check/` only when that set's own claim exists and the claiming record's read is final (its result published and verified), so it cannot score an unspent set (narrowed 2026-12-03 after codex round 9, PR-MED-902). A set whose read is still running or was cut off, or whose claim cannot be read, is refused before it is opened: a cut-off read stays unseen, and the practitioner's fresh-set-or-stop decision above stands. `validation/talk-check/` keeps its own exception.
      - It reports numbers only, is never a bar, and keeps its own state files, once per record and set.
  - Amendment record (2026-12-03): after codex round 8 the practitioner amended two rules frozen at Task 0.1, each in the words "Amend and fix (Recommended)":
    - the freeze's evidence and its D5 check (PR-HIGH-802, the record's evidence above);
    - the set's claim and the diagnostic re-run's command (PR-MED-803).
    No bar, threshold or instruction changed.
  - Amendment record (2026-12-03, after codex round 9): the practitioner amended two rules again, each tightening a rule they had confirmed or amended earlier that day, each in the words "Amend and fix (Recommended)":
    - every named model accounted for when the candidate is chosen, by its results or by its recorded "not measurable here" premise report; the evidence gains those reports; a list that leaves a model out is refused, and the list is written empty when neither model can be measured (PR-HIGH-901);
    - the diagnostic `compare` reads a blind set only after its one official read has finished and been checked (its result published and verified); a set whose read is still running or was cut off is refused (PR-MED-902).
    No pass mark, bar, threshold or instruction changed.
  - Build note (peer round 1, PR-LOW-003): `desktop/tests/test_talk_set.py` expects prefixes and ids unique across sets and exactly 20 scripts. With a second check set it identifies scripts by folder and id, holds the SPEC equal in all three folders, and the copied-in set's digest is compared with the accepted author snapshot.
  - **The preview** is the closed plan's D8, built as `pm-preview-kept.py`; that section is its specification, with these changes (peer round 1, PR-HIGH-002):
    - Before any folder named on the command line is read, it checks the candidate record's own hash against the value pinned in the script, then everything the record names (`cp_lib.py`, `cp_candidates.py`, `pm_lib.py`, the model file's size and hash, and on the card every file of D7's manifest), and runs each scratch file from the bytes it checked. Any difference refuses.
    - Its instructions are the record's own text.
    - It builds its model only through `pm_lib.py`'s local registry, from the record's entry. It cannot reach the cloud adapter.
    - It runs the record's shape through the same wrapper and the frozen `run_pick`, in the record's configuration.
    - The practitioner checks the script's own hash.

## Schema / Data Changes
None in Phase 0. Phase 1: none planned (a picked line is an ordinary quoted line; the closed plan's D9).

## Config / Environment / Deployment Impact
- **Phase 0:** nothing in the repository's environment. Outside it, by the practitioner: `C:\pm-models\` (two model files, about 5 and 9 GB) and, only if D7 needs it, `C:\pm-cuda\`. Both are deleted by the practitioner at the close.
  - [2026-12-03, leg pmx1p] By the plan's records neither was made: it closed at the ceiling, before Task 0.4's downloads.
- **Phase 1 (decided at Task 1.0, production-impacting):** a second pinned model in `scripts/setup-models.py` and the model pack (about 5 GB more); if the card is needed, its runtime in the installer and the behaviour on a computer without one.

## Critical Constraints
1. **The agent never reads, plays or describes a kept recording, transcript or note.** Nothing is read under `%LOCALAPPDATA%`, any `past_sessions` folder, or any real `.wav` / `.enc`, with the standing exception that the agent's synthetic runs load the developer build's model files.
2. **The cloud model sees the invented tuning set only**, through the one entry point of D3. No check set, and nothing from a real consultation, is ever sent anywhere. The preview has no path to the cloud adapter.
3. **Model text never reaches the note, a log or a report.** Line numbers and fixed keys only, strictly parsed. Reports hold numbers, ids and section keys.
4. **The rules are frozen before any number (Task 0.1). A blind set is scored once (D8). A failed or incomplete bar is a finding, never a reason to move a bar, and never counts as met.**
5. **The frozen engine, the frozen command line and P4 are not edited.** If a run cannot be made without a change to one, that change is named, hardened by review, re-frozen by hash and recorded before the next run. Tuning runs read under the old hash are repeated; a blind read is never repeated on that ground (D8 says what happens to it). Since 2026-12-03 (Task 0.2's freeze) the same holds for the three scratch files at their hashes in D1: checked with `sha256sum` before every run, and changed only by a named, reviewed re-freeze recorded before the next run.
6. **Only the runs D5 and D7 list**, each named before it runs. A tuning or timing run cut off by standby or a crash is repeated from clean and is not a new run; a cut-off blind read follows D8.
7. **Phase 0 changes nothing under `desktop/src`, `scripts/`, `extension/` or `validation/rules/`**, and nothing in the repository's Python environment, pinned wheel or pinned model.
8. **Shadow mode stays on. Nothing is pushed, built of record or installed without the practitioner's word.** Local commits are authorized; only the composer commits.
9. **Downloads, the card runtime's staging and the preview are the practitioner's**, from a normal terminal, with real paths given in chat. The composer verifies size and hash before any file is loaded.
10. **Phase 1 is not built before Task 0.11's "build" and Task 1.0's scoped `/review-plan`.**
11. **Long runs** go in the background under the keep-awake wrapper, plugged in, lid open.

## Validation / Verification
- **Phase 0:**
  - `pm-measure.py --self-check` (mock models and a fake launcher; no real model, no network, no set): exit 0. It covers:
    - the registry's identity wrap, and the capped and uncapped encounter twins being equal;
    - the ceiling's refusals with zero launcher calls (another folder, altered tuning bytes, a check set), the fields of an accepted call, and an empty reply, a timeout, a partial reply and an over-long reply;
    - the wrapper: keep, drop and no decision for a keep-out proposal giving D FAIL, PASS and INCOMPLETE; a filter prompt that does not fit; no rows; two pick calls with the same local numbers; a chunk admitted just before 240 s whose fitting crosses it still making its pick call and its one filter call, no later chunk starting, and a required line answered late failing E;
      - Build note (peer round 2, PR-LOW-204): that keep-out proposal must be one the ownership rule admits and the cue rules do not already hold; a kept proposal that is refused or already held adds nothing and rightly gives D PASS.
    - timing with a fake clock on the 300-line fixture: the last required filter just before and just after 240 s;
    - D5's rule on mock runs, each giving one outcome: a transport failure; a retry that succeeds; low pick coverage; high effective coverage with low filter coverage; both floors' raw counts met with effective answers under 80 % (90 of 100 answered, 80 proposed, 64 decided: 74 effective); no proposals; a capped run that answers every line it reached and reaches under 80 %;
    - the `check` command: its refusals (no record, a changed hash, evidence missing for its kind, verbose asked for); each of its three states, with the model-call count for a replay and for a second `check` beside a running one; a cut-off while the result is written privately, just after it is published, and halfway through its display;
      - and the set's claim (codex round 8): a second record refused on a claimed set before any model is built; the first record replaying its own result; a claim with no start file spent; `compare` refusing an unclaimed set other than `talk-check` before reading it, and reading a claimed one whose read is final;
      - and (codex round 9) `compare` refusing, unread, a claimed set whose read has no start file, has a start file and no result, or has a result that fails its check, and a claim that cannot be read;
    - the freeze's timing check: one report given twice, two passes 3,599 s apart (both refused), two passes 3,600 s apart on one configuration (accepted); and two starts 3,599.6 s apart whose whole seconds read 3,600 (refused; codex round 8);
    - the freeze's D5 check (codex round 8):
      - an S2 after a standing S1 that failed A, with the S2 passing: refused by the list and by the freeze;
      - a list that differs from its reports: refused;
      - the wrong candidate for its kind: refused;
      - a capability freeze while a fits-the-card candidate is in the list, without its failed qualification: refused;
      - a list derived as D5 gives it: accepted;
      - (codex round 9) a model of the models file left out, or accounted for only by a measurable premise: refused by the list and by the freeze; a model recorded "not measurable here" that has capability runs, or two premise reports for one model: refused; both models not measurable: an empty list written;
      - (codex round 9) a failed qualification counts only on its own runtime: a processor or card failure under another runtime hash does not;
      - (codex round 9) the `freeze` command run end to end on files: refused with no record written for the disallowed S2 history, for a left-out model and for a missing failed qualification; accepted, with its record written, on qualifying evidence;
    - the format fix (codex rounds 8 and 9): one that changes only the answer line's format clause, only the worked example's answer rows, or both, is accepted. One that drops or rewrites any other line of P4, adds a line, puts a line other than `<n> <key>` in the example, drops, rewords or adds to P4's selection text, adds a second sentence to the format clause, or holds a non-ASCII character such as a Unicode line separator is refused;
    - the ceiling's argument list: the literal list recorded on Task 0.2 and the 300 s timeout (codex round 8);
    - the config digest refusal;
    - the card runtime on a synthetic fixture: mock wheels staged by the same command the practitioner will run pass the verifier; then a missing file, an extra file or a changed one before the first manifest, and a file changed after it, each refuse before anything is imported or read.
      - Build note (peer round 5, PR-LOW-501): two mock wheels that hold the same path. The same bytes satisfy both; different bytes refuse before any import, in either staging order (a verifier must not keep only the last hash for a path).
  - The frozen hashes of `cp_lib.py`, `cp-measure.py` and `cp_candidates.py` checked before every run (by the driver itself).
  - The frozen hashes of the scratch `pm_lib.py`, `pm_ceiling.py` and `pm-measure.py` (D1; frozen 2026-12-03, Task 0.2) checked by the composer's `sha256sum` before every run, and read again in each report's header.
  - The parity runs (D1).
  - `desktop/tests/test_talk_set.py`, then from `desktop/`: `ruff check . && mypy && ..\.venv\Scripts\python.exe -m pytest -q < /dev/null`, once after `talk-check-2` lands.
  - The practitioner's preview run, its paste block and their tally in words.
- **Phase 1:** the desktop suite, `ruff`, `mypy`; extension `npm run qa`; the pin changes named at Task 1.0; the practitioner's live smoke.

## Deferred / Out of Scope
See the Planning Extraction Summary's Deferred and Excluded lists (state-once).

## Current State / Handoff Note
- **Closed (leg pmx1p, 2026-12-03T14:08:47+11:00): Completed — Follow-ups Retained.** The plan closed with no change.
  - **What was decided, and by whom.** All of it is the practitioner's, through the composer's questions:
    - the rules frozen at Task 0.1, "Confirm all as written (Recommended)";
    - two amendments after codex rounds 8 and 9, "Amend and fix (Recommended)";
    - Task 0.3's ceiling, read by the frozen D5 as **not reached**: A, B, C and G PASS; D FAIL, one keep-out line in `tk-08`;
    - Task 0.11's exit, "Rethink: what the pick is asked to do (Recommended)";
    - the security wording, "Correct the line now (Recommended)" and then "Make the wording exact (Recommended)".
  - **What happened as a result.** Nothing under `desktop/`, `scripts/`, `extension/` or `validation/` changed. No model was downloaded. No blind set was written. 0.5.1 stays installed with shadow mode on.
  - **Retained** (the Retained Follow-Up Items, with their full context):
    - How the pick handles keep-out lines: `Risk if deferred: ux-degradation` · `Revisit by: the practitioner's choice of the next plan on these two sections`.
    - The two larger local models, never measured: `Risk if deferred: minor` · `Revisit by: a later plan that changes what the pick is asked to do, before any download`.
    - The frozen tooling and sets, kept: `Risk if deferred: minor` · `Revisit by: the next plan on these two sections`.
    - The completion-state decision pass over the 11 deferred, excluded and assumed items is under Follow-Up Continuation Notes. The two Deferred items stay retained on `plan-complaint-and-plan.md`, whose dated lines from Task 0.12 already reconcile them, so no new line was written there.
  - **Sorted passes and their notes.**
    - Codex pass stage-1.p1 (rounds 8–9, Task 0.2's scratch): round 8 left **6 findings accepted as notes** (PR-MED-801, PR-MED-802, PR-MED-804, PR-LOW-801, PR-LOW-802, PR-LOW-803), plus the note half of PR-LOW-804, (b), whose (a) half was applied. Round 9 left 0 notes. The pass accept-closed at its cap.
    - Codex pass stage-1.p2 (rounds 15–16, Phase 0's documents): 0 notes; all 10 + 3 applied. It accept-closed at its cap, recorded by the composer at 14:07:21+11:00.
    - The `/review-loop` passes (rounds 6–7 and 10–14): 0 standing notes. Round 13's LOW-1301, accepted with record, was applied at round 15 on the practitioner's word.
  - **Next, the composer's:** `/document` (`AGENTS.md`, `CHANGELOG.md`, the phase history if it moves a paragraph). Then the Phase 0 commit, with exact paths: `.cursor/plans/plan-pick-model.md`, `.cursor/plans/plan-complaint-and-plan.md`, `docs/testing/validation-harness.md`, `docs/security/data-flow-map.md` and `docs/security/threat-model.md`. Then the run's close. The phase's smoke result is the composer's to record. Not archived: the plan keeps its Retained items. `loop-history-check.py --phase-close` at this leg's end: `16 round entries + 16 findings-log round heading(s), unique + strictly increasing — OK`.
  - **Next, the practitioner's:** their choice of the next plan (Plan Mode, with Fable), on the design question "what the pick is asked to do". Nothing here needs the laptop. The git-ignored ceiling report and scratch stay in `.cursor/loops/`. By this plan's records, neither `C:\pm-models\` nor `C:\pm-cuda\` (Config / Environment / Deployment Impact) was made, and no blind set was written: Task 0.4's downloads and Tasks 0.7–0.8 were skipped. So the close owes them no deletion. If either folder exists on this computer, it is not this plan's and is left alone.
- Last completed step: Task 0.2 DONE — the freeze (2026-12-03, leg pmx1h, fix-free): the composer's self-check (11 groups, PASS), `values` and the parity pair at the final bytes (equal, P4 row matched; no standby event) recorded on Task 0.2, and the three scratch files frozen by SHA-256 (D1: `pm_lib.py` `edea8ec3…981a32`, `pm_ceiling.py` `3aaad771…8521a2`, `pm-measure.py` `9ad47986…e76f54`); pass stage-1.p1 accept-closed at cap 2. Before it codex confirm round 9's fix leg (2026-12-03, leg pmx1g, `/fix`; round 9 closed, 6 applied, two plan amendments on the practitioner's "Amend and fix (Recommended)"; accept-close, no further codex round); before it round 9's LEG 1 verification (leg pmx1f; 6 fix / 0 note / 0 invalid; cap verdict accept); before it codex round 8's fix leg (2026-12-03, leg pmx1e; round 8 closed, 5 applied, 6 noted, two plan amendments on the practitioner's word); before it Task 0.2's `/review-loop` over the three scratch files, rounds 6–7, converged (leg pmx1c); before that the composer's first self-check and parity pair (equal, P4 row matched). Planning: hardened by `/review-plan` and codex plan rounds 1–5 (2026-12-03)
- Last completed step (newest): Task 0.3 DONE (2026-12-03, legs pmx1i and pmx1j). The smoke passed on `claude-fable-5-2`, CLI 2.1.333. Run 1 (S1, P4, cap off; 12:48:37 to 12:54:06): A PASS 12, B PASS 12, C PASS (0 over one, 11 with none), D FAIL (1 keep-out line added, in `tk-08`), G PASS; interpretable, no transport failure, 1,462 of 1,462 lines answered. D5 row 5 applies, so the ceiling is **NOT REACHED** (Task 0.3's pmx1j block).
- Last completed step (newest, leg pmx1o, 2026-12-03): codex confirm round 16's one fix leg (`/fix`). PR-LOW-1601, PR-LOW-1602 and EX-1601 are applied as dated lines beside the frozen text: under D1's heading (the cap settings; which prompts are the engine's), under the Goal (pointing the Goal and Feature line to D1's line), and at the end of D3 (scored calls only; the smoke's fixed prompt). Round 16 is closed. **The codex pass over Phase 0's documents (stage-1.p2) is done:** the cap verdict was accept, and the composer records the accept-close; no further codex round runs. What remains is the composer's: the completion decision, `/document` and the commit. `loop-history-check.py --phase-close`, its last line: `history-check [phase-close]: C:/Recording clinic software/.cursor/plans/plan-pick-model.md: 16 round entries + 16 findings-log round heading(s), unique + strictly increasing — OK`.
- Final list of files changed across Phase 0, for the commit's exact paths (no other tracked file; nothing under `desktop/`, `scripts/`, `extension/` or `validation/`; the scratch files and reports are git-ignored):
  - `.cursor/plans/plan-pick-model.md`
  - `.cursor/plans/plan-complaint-and-plan.md`
  - `docs/testing/validation-harness.md` (CRLF)
  - `docs/security/data-flow-map.md` (CRLF)
  - `docs/security/threat-model.md` (CRLF)
- Previous step (leg pmx1n, 2026-12-03): codex confirm round 16 (pass stage-1.p2, peer round 2 of cap 2, at the cap) appended and verified, LEG 1 verify-only; no document edited. The peer found all ten round 15 fixes sound. Verified: PR-LOW-1601 (Feature line `:2`, Goal `:18` and D1's heading `:104` say only the model changes, but the local P4 row ran with the cap on and the ceiling with it off), PR-LOW-1602 (D3 `:123`–`:124` "every prompt" from the snapshot and "nothing else", against the smoke's fixed prompt), and EX-1601 (D1's body `:106` "every prompt … is its function"). All three are LOW docs-only Fix-now, each a dated line beside frozen text, inside the words the practitioner already gave at Task 0.1, so no new word is needed. The sweep over the five files found no other sibling. Cap verdict: accept, docs-only. For the fix leg: one dated line under D1's heading (the cap settings, and the scored pick prompts against the smoke's and the filter's), the Goal and Feature line pointed to it; one dated line beside D3 (scored calls only; the smoke sends its fixed harmless prompt). Then close round 16.
- Previous step (leg pmx1m, 2026-12-03): codex documents round 15 (pass stage-1.p2, peer round 1 of cap 2) verified and fixed in one activation (verify-then-fix). 10 of 10 applied, all wording; no number, table, hash, rule reading or exit moved. On the practitioner's "Make the wording exact (Recommended)", the security wording is exact:
  - the non-flow bullet names the tuning set and the one fixed smoke prompt (LOW-1301, now applied);
  - the two sibling clauses say "one developer measurement's calls" (PR-LOW-1503, verified: 48 scored calls and the smoke's 1).

  Round 15 is closed.
- Last completed step (leg pmx1l, 2026-12-03): a scope addition on the practitioner's "Correct the line now (Recommended)". The data-flow map's non-flow line "No cloud AI services" is replaced with the wording leg pmx1k proposed. A sibling sweep by search corrected two more lines that list the project's network users outside the app: the data-flow map's opening, and the threat model's "Runtime offline enforcement". Every line looked at and left is listed below. Recorded on Task 0.12; `/review-loop` round 13 onward.
- Last completed step (leg pmx1k, 2026-12-03): Task 0.11 DONE — the exit is **"rethink"**, in the practitioner's words "Rethink: what the pick is asked to do (Recommended)". Task 0.12 DONE (the records). Tasks 0.4–0.10, Phase 1, Step H and Phase P are marked SKIPPED (`[x] ⬜`, the closed plan's convention). This plan's Retained Follow-Up Items are written. The executor's `/review-loop` ran over this leg's writing (Findings Log rounds 10 onward).
- Current in-progress step: none. Phase 0 is closed on the "rethink" route; nothing is left to build. Remaining, the composer's: the codex pass over Phase 0's documents (scope below), the completion decision, `/document` and the commit. Before that, Task 0.3 closed at the MUST-PAUSE that D5's "Not reached" names; the gate closed with the practitioner's words above. Task 0.2's history (codex rounds 8 and 9, their fix legs pmx1e and pmx1g and what each changed) is in its Recorded blocks, "/fix notes — round 8" and "— round 9", and Review History.
- Immediate next action (the composer's):
  1. Verify the legs' files: the exact lists below.
     - `git ls-files --eol` must still read `w/crlf` for `docs/testing/validation-harness.md`, `docs/security/data-flow-map.md` and `docs/security/threat-model.md`. They did at leg pmx1l's end.
     - Both plans must read `w/lf`.
  2. The codex pass over Phase 0's documents (scope below). Round 15 is done and fixed. Next is its confirm round (peer round 2 of cap 2), over the sections round 15 amended (listed below).
     - [2026-12-03, leg pmx1o] Done. Round 16 ran and its fixes are applied (leg pmx1o); the pass closes at its cap on accept. Record the accept-close.
  3. The completion decision and `/document` (`AGENTS.md`, `CHANGELOG.md`, this plan's Lifecycle State and Completion Status, the Retained items' reconciliation).
     - [2026-12-03, `/document`, the composer] Done. The completion decision is leg pmx1p's (Completed — Follow-ups Retained). `/document`: a Current Status paragraph, Last Session and the Documentation Status line in `AGENTS.md`; one `CHANGELOG.md` entry; one lesson in `docs/lessons.md` on the practitioner's "Add the lesson (Recommended)" (the escape check under `isolation=none`); the `AGENTS.md` size guard triggered and its trim is left for a later documentation review on the practitioner's "Not in this commit (Recommended)". The three Retained items were written today and still apply; the plan is not consolidated or archived and stays loadable. The phase's smoke at the composer's seat: ruff and mypy clean (75 files), 12394 passed / 12 skipped.
     - Decided by the run (2026-12-03): the helper's one line stands in for the list, "decisions: not available" for a run that shares the flat log folder (`isolation=none`). The practitioner's own decisions are on Tasks 0.1, 0.11 and 0.12 and in rounds 8, 9 and 13.
  4. The commit.
- Open blockers / open questions: none. The gate leg pmx1j recorded (ceiling not reached; Task 0.11's exit and its design question) **CLOSED** 2026-12-03 with the practitioner's "Rethink: what the pick is asked to do (Recommended)" (Task 0.11).
  - [2026-12-03, leg pmx1l] **Resolved.** The practitioner chose "Correct the line now (Recommended)". The line is replaced with the wording below, as they read it; the sweep is listed after the file lists. Leg pmx1k's note, as written:
  - For the composer, not edited (outside Task 0.12's list): `docs/security/data-flow-map.md`, "Explicit non-flows", says "- No cloud AI services; no telemetry (HF telemetry disabled; onnxruntime telemetry off)." That list covers the project's developer tools too (flow 26 is the validation harness), and this plan's ceiling sent invented tuning text to a cloud model through the Claude CLI, from git-ignored scratch outside the package. The app's own offline contract (the threat model's "Runtime offline enforcement", flow 18) is untouched: the call was outside the package, and the app never imports or runs it.

    Proposed wording, for a later documents task or `/document` to decide:

    > - No cloud AI services in the app, and none ever given clinical data. One developer measurement (the pick-model plan's ceiling, 2026-12-03) sent invented tuning text only, from git-ignored scratch outside the package, to a cloud model through the Claude CLI (`docs/testing/validation-harness.md` "Pick-model measurement"). No telemetry (HF telemetry disabled; onnxruntime telemetry off).
- Files this leg (pmx1k) changed, for the escape check and the commit's exact paths:
  - `.cursor/plans/plan-pick-model.md`
  - `.cursor/plans/plan-complaint-and-plan.md`: three dated lines. Its two earlier "taken up by" lines are leg pmx1's, uncommitted since Task 0.1.
  - `docs/testing/validation-harness.md`

  Nothing else: no scratch file, no report, nothing under `desktop/`, `scripts/`, `extension/` or `validation/`.
- For the composer, from leg pmx1l's review (round 13, LOW-1301, accepted with record):
  - The approved non-flow bullet says the measurement "sent invented tuning text only". The Task 0.3 smoke also sent D3's one fixed harmless prompt, which is invented and not tuning text. The bullet's substance holds: nothing real or clinical was sent.
  - The bullet is left exactly as the practitioner approved it. If a correction is wanted, the smallest is "sent invented text only (the tuning set, and one fixed smoke prompt)". That would be the practitioner's to approve.
  - [2026-12-03, leg pmx1m] Settled. The practitioner chose "Make the wording exact (Recommended)", and the correction above is applied (Task 0.12's dated line; round 13's decision line).
- Files leg pmx1m changed (all already in the lists above and below; no new file):
  - `docs/testing/validation-harness.md` (CRLF kept): the pick-model section's introduction, the cloud call, the smoke, the outcome's last sentence, the exit's added line, "What it means" and "What it cannot show".
  - `docs/security/data-flow-map.md` (CRLF kept): the opening clause and the non-flow bullet.
  - `docs/security/threat-model.md` (CRLF kept): the "Runtime offline enforcement" clause.
  - `.cursor/plans/plan-complaint-and-plan.md`: the pick-then-filter dated line ("neither larger local model was measured").
  - `.cursor/plans/plan-pick-model.md`: the Findings Log's round 15 and round 13's decision line; Review History; the dated lines beside the brief, beside the Task 0.3 commands block and beside Task 0.11's option description; Task 0.1's two "Amended" lines; Task 0.6's skip line; Task 0.12's dated line; the Retained item on keep-out lines; this note.
- For the confirm round, the sections round 15 amended:
  1. `docs/testing/validation-harness.md` "Pick-model measurement":
     - the introduction (what was held fixed, the cap settings, D5's local-model branches, the amendments' timing against the parity runs);
     - "The cloud call" (scored calls only) and "The smoke" (its fixed prompt);
     - the outcome's last sentence (1 smoke call and 48 scored calls, the two larger local models);
     - the exit's added line, the last sentence of "What it means", and "What it cannot show" (neither larger local model).
  2. `docs/security/data-flow-map.md`: the opening clause ("one developer measurement's calls …") and the non-flow bullet ("invented text only (the tuning set, and one fixed smoke prompt)").
  3. `docs/security/threat-model.md`: the "Runtime offline enforcement" clause.
  4. This plan:
     - the dated line after leg pmx1j's brief (PR-MED-1503, PR-LOW-1505, PR-LOW-1506);
     - the dated line in the Task 0.3 commands block (PR-LOW-1504);
     - Task 0.1's two "Amended" lines and Task 0.6's skip line;
     - Task 0.11's dated line beside the option description, and Task 0.12's pmx1m line;
     - the Retained item "How the pick handles keep-out lines";
     - round 13's decision line.
  5. `plan-complaint-and-plan.md`: the pick-then-filter dated line.
- Files leg pmx1l changed (added to the list above for the commit):
  - `docs/security/data-flow-map.md`: two places, both CRLF kept.
    - The opening paragraph's list of network users outside the running app.
    - The "Explicit non-flows" bullet, replaced whole.
  - `docs/security/threat-model.md`: one sentence in "Runtime offline enforcement", the list of network users outside the app, CRLF kept.
  - `.cursor/plans/plan-pick-model.md`: Task 0.12's dated line, this note, Review History and the Findings Log.
- Leg pmx1l's sibling sweep. It searched `docs/security/`, `docs/testing/validation-harness.md`, `AGENTS.md` and `PLAN.md` with `git grep` for:
  - "cloud";
  - "AI", "LLM", "hosted", "remote" and "third-party model";
  - "no cloud", "local-only" and "fully local";
  - "only network", "network use" and "network users";
  - "never sent" or "never leaves", and "off the machine";
  - "offline" in the harness document;
  - "developer tool" and "scratch" in the two security documents.

  Corrected, now untrue in their exhaustive form (each lists the network users outside the running app, and today's call was one more):
  - `docs/security/data-flow-map.md:45-51` ("The other network users are TWO explicit SETUP-TIME steps … the BUILD-time steps"): gains "and once a developer measurement's call to a cloud model on invented text only (2026-12-03; "Explicit non-flows", below)". Reworded at round 15 (leg pmx1m) to "and one developer measurement's calls …".
  - `docs/security/threat-model.md:225-231` ("Outside the app, the network users are two explicit setup-time steps … the BUILD-time steps"): gains the same clause, pointing to the data-flow map's "Explicit non-flows".

  Looked at and left, still true (line numbers as they read after leg pmx1l's edits):
  - `docs/security/data-flow-map.md:2022-2040`, "No network traffic from either desktop process at runtime EXCEPT …". It is about the app's two processes. Its "Model downloads … only in the separate setup-time processes" is about model downloads, and none was made.
  - `docs/security/data-flow-map.md:62`, `:387`, `:523`, `:546`, `:963` and `:1141`: the app's own Copy, network use, fields and requests.
  - `docs/security/intended-use.md:44-53` ("Not a cloud service. The app never sends audio or transcripts off the local machine … no cloud fallback … The app's only network use is Cliniko's own") and `:77`: the app, and audio and transcripts.
  - `docs/security/threat-model.md:222-224`, `:1000`, `:2139`, `:2736`, `:3307` and `:3326`: the app's one network-capable module and its Cliniko traffic.
  - The threat model's clipboard and repository "cloud" lines (`:236`, `:931`, `:971`, `:984`, `:3323`, `:4553-4555`), its Audacity lines (`:5481-5483`) and its backup lines (`:6020`, `:6104`): cloud clipboard, GitHub's plan, Audacity and the backup's location rule, not AI services.
  - `docs/security/retention-schedule.md:45`, `:61`, `:146` and `:266`: the clipboard, the contact email sent to Cliniko, Audacity, and the backup.
  - `docs/testing/validation-harness.md:3` ("An offline batch run of the shipped pipeline") and `:938` ("The offline environment is applied and asserted before any model loads"): both about the validation harness, which made no cloud call. The pick-model section (`:825` on) states its cloud call itself, and its `:839` "never sent to a model" is about F1.
  - `PLAN.md:8`, `:11`, `:12`, `:35`, `:42`, `:97`, `:156`, `:188` and `:222`: the app, audio, transcripts, the patient's consent, a future provider, and the backup. Still true; not edited (not this leg's file).
  - `AGENTS.md:4` ("No cloud processing of audio or transcripts"), `:12` ("Hosting … None (local-only)") and `:45` ("the app's own only network use is the Cliniko API client"): the app, and audio and transcripts. Still true; not edited (`/document`'s file), so no proposal is needed.
- Scope for the codex pass over Phase 0's documents (each section and what it claims):
  1. **`docs/testing/validation-harness.md` "Pick-model measurement (pick-model plan, 2026-12)":**
     - the question and what was held fixed; the rules frozen at Task 0.1 and amended twice with no bar changed;
     - the tooling and its full hashes; parity (0 differing, the P4 row matched); the cloud call's shape (what goes out and nothing else); the smoke (Fable, CLI 2.1.333);
     - the ceiling run: times, counts, the per-encounter table, the bars beside the local P4 row, the selection and reported-only counts, the wrong-role and router-placement tables;
     - D5 applied row by row, giving "not reached"; the exit in the practitioner's words;
     - "What it means", marked as the executor's reading; "What it cannot show".

     Check it against the report `.cursor/loops/pm-ceiling-s1.md` (SHA-256 `64610f24…d328`), the harness section "Targeted-pick measurement" above it (the local P4 numbers) and this plan's D3, D5 and Task 0.2/0.3 Recorded blocks.
  2. **This plan:**
     - Tasks 0.3 (the pmx1i and pmx1j Recorded blocks), 0.4–0.10 (SKIPPED lines), 0.11 (Chosen block) and 0.12 (Recorded block);
     - the SKIPPED lines on Phase 1, Step H and Phase P;
     - the Overall Progress line; Retained Follow-Up Items;
     - this handoff note, including leg pmx1j's brief below (kept as written).

     Check it against D5 and D8 as amended, the Critical Constraints and the report.
  3. **`plan-complaint-and-plan.md`:** the three pmx1k dated lines under its Retained Follow-Up Items and Continuation Notes, against the harness section and the report.
  4. **The security lines, leg pmx1l:**
     - **`docs/security/data-flow-map.md` "Explicit non-flows", the cloud bullet.** It claims:
       - no cloud AI service in the app;
       - none ever given clinical data;
       - one developer measurement on 2026-12-03, the pick-model ceiling, sent invented text only: the tuning set and one fixed smoke prompt (since leg pmx1m);
       - the calls were made from git-ignored scratch outside the package, to a cloud model through the Claude CLI;
       - no telemetry, as before.
     - **The two clauses on network users outside the app:** the data-flow map's opening paragraph and the threat model's "Runtime offline enforcement".

     Check each claim against:
     - the harness section's "The cloud call": the tuning set opened once from `validation/talk` under its combined SHA-256; another folder, a changed file or a check set refused before any process starts; the user text holds line numbers, the speaker label and the line's words only;
     - Task 0.2's Recorded blocks (the tool's own checks, frozen by SHA-256);
     - Task 0.3's record of the one smoke and the one scored run.

  A practitioner-facing text (leg pmx1j's brief, the exit's words) is a record: a correction goes beside it as a dated line, never a rewrite.
- **Brief for the practitioner** (leg pmx1j, 2026-12-03; the composer's question that followed it was answered "Rethink: what the pick is asked to do (Recommended)"; kept as written):

  > **The ceiling test: the strong model did not pass, by one line**
  >
  > **What was measured.** As you agreed, a strong cloud model, Claude Fable, ran the same pick instruction as before (the one chosen in the last plan). It ran once, over the 12 invented tuning consultations only. No real consultation and no check set went to it. The question was whether a much stronger model, given the identical instruction and scored by the identical rules, clears the bars. If even it cannot, downloading bigger local models is not worth it.
  >
  > **What happened, fact by fact.** The run was clean: every one of the 1,462 lines got an answer, with no failed or repeated call, and it took about five and a half minutes. Beside each bar is today's small local model on the same 12 consultations with the same instruction, from the last plan:
  >
  > | Bar | Strong cloud model | Today's local model |
  > |---|---|---|
  > | A — the complaint found | PASS, 12 of 12 | PASS, 12 of 12 |
  > | B — the plan found | PASS, 12 of 12 | PASS, 12 of 12 |
  > | C — small talk kept out | PASS: no consultation had more than one chat line added to a section; 11 of 12 had none | FAIL: 7 consultations had more than one chat line added; 1 of 12 had none |
  > | D — "keep out" lines kept out | **FAIL: 1 line added**, in one consultation | PASS: none added |
  > | G — better than today's note | PASS (complaint and plan each found in 12 consultations; the cue rules alone, 0) | PASS |
  >
  > Also counted, though not bars:
  > - chat lines added: 1 in all, against 27 for today's model;
  > - other clinical lines added beside the expected ones: 78, against 165.
  >
  > A "keep out" line is one the scripts mark as something that must never reach the note. Two of the twelve consultations hold one. The bar allows none at all.
  >
  > **What the frozen rule says, and why.** Before any model ran, you fixed the rules with "Confirm all as written". They say:
  > - A model counts only if it passes A, B, C and D together on these 12 consultations.
  > - A second, two-step try (pick, then check each pick) is allowed only for a model that passes A, B and D and misses C.
  > - Anything else means no candidate. If that happens to the strong model, the outcome is "not reached": stop before any download, and offer "rethink".
  >
  > This model passed C and missed D, the reverse of the pattern that allows the second try. So the rule gives **not reached**, and the only exit it offers is **rethink**. The repeat you approved applies only when a run could not be read; this one could. So no further run is made.
  >
  > **The options under the plan as frozen.** One exit: **"rethink"**. The plan closes with the result recorded, nothing is downloaded, and the note, the app and your clinic setup stay exactly as they are (0.5.1, shadow mode on). The rule asks you to close with the design question in your own words: either that the limit is the model, or that it is what the pick is asked to do. The plan cannot change a bar, add a run, or go on to the local models now. Each would mean moving a rule after seeing a number, which the plan forbids. Any of those would be a new plan with its own dated decision, and this result would be its evidence.
  >
  > **My recommendation: confirm "rethink", and frame the design question as "what the pick is asked to do".** This is my interpretation, not a measured fact. The last plan stopped because the model kept adding small talk. Here the strong model solved that almost completely (1 chat line against 27) and still found every complaint and plan. What stopped it is a different kind of problem: one line the script marks as never to be written down. That points less to "the model is too weak" and more to whether a model should be trusted with a zero-tolerance privacy rule at all, or whether such lines should be kept out by a fixed rule before any model sees them. A next plan could look at that. Whether a fixed rule would catch this particular line is not measured here.
  >
  > **What one run on twelve invented scripts can and cannot show.**
  > - It **can** show that the instruction is not the main obstacle to finding the complaint and plan or to keeping small talk out, since a strong enough model does both.
  > - It **can** show that this model, on this one run, let one keep-out line through.
  > - It **cannot** show how often that would happen: a second run might add it again or might not. It also cannot show how a model that runs on this laptop would do, or anything about real speech, real transcripts or real speaker labels.
  > - The scripts and their answers were written by a Claude session, and this model is also Claude. The plan accepted from the start that this could flatter it. A pass would have been weak evidence, but a fail is not softened by it.
  >
  > **Free for you to decide.** Confirming "rethink" is the rule's only exit, so the choice that is yours is the design question: the limit, or what the pick is asked to do, in your own words. What comes next is also yours, for example a plan on keeping keep-out lines out by a fixed rule, a plan on taking small talk out, or none for now. Shadow mode stays on whatever you choose.
- [2026-12-03, codex round 15, leg pmx1m] Corrections beside the brief above. The brief stays as written.
  - PR-MED-1503: "It **can** show that the instruction is not the main obstacle …" is the executor's reading, not something the run established. Both models had the same instruction, P4. The run shows only that the cloud model met bar C with P4 on this one run; the instruction's own share was not varied or measured.
  - PR-LOW-1505: "still found every complaint and plan" means bars A and B, which count consultations: a reference line reached its section in all 12. Counted line by line, 151 of the 171 reference lines reached their sections.
  - PR-LOW-1506: the practitioner's recorded answer at Task 0.1 is "Confirm all as written (Recommended)".
- Composer commands for Task 0.3 (leg pmx1h hand-back, reason `composer-run`), in order, from the repository root in Git Bash, every call ending `< /dev/null`. `EXE` is the absolute path to `claude.exe` that the run's spawn helper pins (`LOOP_CLAUDE_BIN`), written in `C:/…` form: `exe_refusal` wants an absolute `.exe` file, and a `/c/…` path is not absolute to Windows Python. Never the npm shim or a `.cmd`. Never pass `--verbose`: it would put raw completions in a report, and the driver refuses it when standard output is not a terminal. Never pass a set or config argument: there is none. Nothing here is the practitioner's except the pauses named in step f.
  - **What the tool checks itself before any call**, so decision 0.A (the cloud model sees the invented tuning set only, through D3's one entry point) can be confirmed from its output. `run_ceiling` runs these in order, and any failure prints `[refused] <reason>` and exits 2 with no child process started:
    1. The three `cp` files and P4 under their recorded hashes (`load_scratch`, at start-up).
    2. The developer channel, and `validation/config` usable (not the app's own folder, no learned content); its digest equal to `RECORDED_CONFIG_DIGEST`.
    3. The pick instruction: P4 under its hash, or a format-fix file that passes `format_fix_refusal` under its named hash. Under S2, F1 under `RECORDED_F1_SHA256`.
    4. The tuning set, opened once from `validation/talk` only, under its combined hash `1d5c7dfdf3e8fd36a5dc8c393debb034f293e2a5526e0c51468a4eb09719999f`, with its kind checked as the tuning kind. Every prompt is built from that one snapshot. This happens before `pm_ceiling.py` is loaded.
    5. `EXE`: an absolute path to an existing `.exe` file.
    6. The model: one of `claude-fable-5-2` and `claude-opus-5-5`.
    - [2026-12-03, codex round 15, leg pmx1m] Step 4's "Every prompt" and the paragraph below describe the scored calls. The smoke's one call (step b) sends D3's fixed harmless prompt instead (PR-LOW-1504).

    Then it asks `EXE --version` once. Each call sends only the system text (P4, its fix or F1) and the user text on standard input. The user text holds call-local numbers, the speaker label, the line's words and, in a filter row, the pick's section key. No file name, encounter id, label or path goes out. A report holds numbers, ids and keys only. To confirm 0.A, read the report header's lines `Set: tuning, combined SHA-256 1d5c7dfd…999f`, `Config: validation/config, digest 3becce47…5645708`, `Pick instruction: P4, SHA-256 de2ee0b0…762b614b`, `Model: claude-cli:<model>` and `Scratch: …`. On a refusal, read the `[refused]` line.
  - a. **The hash check, before every step below:** `sha256sum .cursor/loops/pm_lib.py .cursor/loops/pm_ceiling.py .cursor/loops/pm-measure.py` must print `edea8ec3b9517639e21b0ad3a80cdc2c45de28a905aa9aeaa350b1d19b981a32`, `3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2` and `9ad47986d022f19840450c3daff8df8bf7a01d13cea0fba21ebff49f15e76f54` (D1). A difference stops the step before it runs: hand back as is (Constraint 5).
  - b. **The smoke and version check (D3), before the first scored call:**
    - Run `.venv/Scripts/python.exe .cursor/loops/pm-measure.py ceiling --claude-exe EXE --ceiling-model claude-fable-5-2 --smoke-only < /dev/null > .cursor/loops/pm-ceiling-smoke.md`.
    - It must exit 0 and print four lines:
      - `ceiling smoke: OK`;
      - `CLI version: <v>; pm_ceiling.py 3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2`, where `<v>` is a version, not `None`;
      - `argument list: […]`, equal flag for flag to Task 0.2's recorded list;
      - `settings: {…}` with `"model"` starting `claude-fable-5-2`, `"tools": 0`, `"mcp_servers": 0`, `"num_turns": 1`, `"tool_uses": 0` and `"is_error": false`.
    - **Opus fallback:** if the CLI does not offer Fable that day (settings `"model": null` with `"is_error": true` or a non-zero `"returncode"`), run the same command once with `--ceiling-model claude-opus-5-5` into `.cursor/loops/pm-ceiling-smoke-opus.md`. The model that passes is the ceiling model for every run below.
    - Any other `NOT OK` (a tool, an MCP server, more than one turn, a tool use, a timeout), or exit 2, stops Task 0.3: hand it back as is, with no fallback.
    - Hand back the four lines, or the `[refused]` line, and the exit code. The record leg writes them on Task 0.3 as the smoke's settings Task 0.2 left owed.
  - c. **Run 1, the standing S1 candidate (D5 row 1):**
    - Run `.venv/Scripts/python.exe .cursor/loops/pm-measure.py ceiling --claude-exe EXE --ceiling-model <model> --shape S1 < /dev/null > .cursor/loops/pm-ceiling-s1.md`.
    - Run it in the background under the keep-awake wrapper, the same way as `pm-parity-run2.sh` (a new runner script of the composer's own, not one of the six scratch files), plugged in, lid open (Constraint 11). Its length is unknown: 48 or so calls, each up to 300 s and retried once.
    - It is P4 with the cap off. Exit 0 means a report was written. Exit 2 means `[refused]` and no call was made.
    - Hand back:
      - the start and end times and the exit code;
      - the header lines (`Model`, `Shape`, `Pick instruction`, `Config`, `Set`, `Scratch`, `Ceiling: CLI version …; pm_ceiling.py …`);
      - `## Driver counts`: the `engine:` line and the `ceiling adapter:` line (calls, attempts, retries, retries_succeeded, transport_failures, replies_cut);
      - `## Interpretation (D5)`: `interpretable:` with its reasons, and `format fix trigger (S1, first run):`;
      - the bars' table rows as rendered;
      - the `pm-summary:` line;
      - the System log check (Kernel-Power 42, 107, 506, 507) across the run's window.
    - A run cut off by standby or a crash is repeated from clean and is not a new run (Constraint 6).
  - d. **Row 1's format fix, only if run 1 shows `format fix trigger (S1, first run): yes`** (no transport failure, under 80 % of asked lines answered):
    - Not a pause. A fix leg (executor) writes the one fix file `.cursor/loops/pm-fix-ceiling.txt` under D1's narrowed rule and names it before it runs.
    - The composer records its SHA-256, then runs `… ceiling --claude-exe EXE --ceiling-model <model> --shape S1 --instruction-file .cursor/loops/pm-fix-ceiling.txt --instruction-sha256 <hex> < /dev/null > .cursor/loops/pm-ceiling-s1-fix.md`, as in step c, with the same hand-back.
    - That run is the standing S1, and the fix is the standing instruction for S2. With the trigger `no`, run 1 is the standing S1.
  - e. **Row 4's S2, only if the standing S1 is interpretable and its `pm-summary` has `"abd_met_c_missed": true`:**
    - Run `… ceiling --claude-exe EXE --ceiling-model <model> --shape S2 [the fix's two options if step d ran] < /dev/null > .cursor/loops/pm-ceiling-s2.md`, as in step c.
    - Also hand back the `filter wrapper:` line.
    - It is not a pause.
  - f. **The outcome (D5), named by the record leg from the hand-backs:**
    - **reached:** the standing S1 is interpretable with `"meets_thresholds": true` (row 3), or row 4's S2 is interpretable with `"meets_thresholds": true`. Go to Task 0.4. Not a pause.
    - **not read:** the deciding run (the standing S1, or S2 when row 4 ran it) shows `interpretable: no`. A transport failure always makes it so, and so does a run under 80 % answered after the fix. This is a **MUST-PAUSE `[decision]` for the practitioner**, with D5's three choices:
      - one repeat of that run, with the same shape and standing instruction and no new format fix, once for the whole ceiling, into `.cursor/loops/pm-ceiling-repeat.md`;
      - Task 0.4 without a ceiling;
      - Task 0.11, "stop with no change".

      After a second "not read", the repeat is not offered.
    - **not reached:** anything else (row 5, or row 4's S2 interpretable and not meeting the thresholds). This is a **MUST-PAUSE for the practitioner**, then Task 0.11 ("rethink"). No download.
    - No other run is made (Constraint 6). A step in the wrong order (S2 without row 4, a second fix, a second repeat) is refused by the plan, not run.
- What leg pmx1g changed (kept for the record):
  - Plan: D1's narrowed build note; D2's premise report; D5's "every model accounted for"; D8 (the accounting line, the failure on its own runtime, the compare line narrowed, the amendment record); Validation / Verification; Tasks 0.1 (amended block), 0.2 (Recorded pmx1g), 0.5–0.8 (dated lines); Round 9's tuple decisions, `/fix notes — round 9` and Review History.
  - `pm_lib.py`: `SELECTION_START`, `p4_selection_text`, `format_fix_refusal`; `CANDIDATE_LIST_SCHEMA` 2, `PREMISE_MEASURABLE`, `PREMISE_NOT_MEASURABLE`, `PREMISE_KEYS`, `derive_candidates`; `is_failed_qualification`'s `runtime_sha256`; `record_refusal`'s two evidence fields; the module docstring.
  - `pm-measure.py`: the usage docstring; `premise_payload`, `cmd_premise`'s summary line (both branches); `derive_list`, `candidate_refusal`, `cmd_candidates`, `cmd_freeze` (premise reports, the two runtimes, the evidence fields, the `destination` seam); `run_check`'s compare gate and docstring, `cmd_check`'s comment; `build_parser`'s two `--premise-report` options; self-check `_check_format_fix`, `_check_check`, `_check_claim`, `_check_run_table`, `_check_commands_end_to_end` (new).
  - `.cursor/loops/stage-1-handoff.md`: the second correction block at its end only.
- What leg pmx1e changed (codex confirm round 9's scope; kept for the record):
  - Plan: D1's PR-HIGH-801 build note; D5 (the run count's diagnostic re-run, "The rows are checked by the tool"); D7's timing line (nanoseconds); D8 (the evidence's candidate list, capability reports and order checks; "The set's claim"; the fresh state; the diagnostic re-run through `compare`; the amendment record); Validation / Verification (the claim, sub-second timing, D5-list, format-fix and literal-argument fixtures); Tasks 0.1, 0.2 (Recorded pmx1e), 0.6, 0.7, 0.8 (the dated lines); Round 8's tuple decisions, `/fix notes — round 8` and Review History.
  - `pm_lib.py`: `ANSWER_LINE_PREFIX` … `_EXAMPLE_ROW`, `p4_format_fields`, `format_fix_refusal`; `NS_PER_SECOND`, `timing_evidence_refusal`; `CANDIDATE_LIST_SCHEMA`, `CLASS_ORDER`, `CORE_KEYS`, `_readable_verdicts`, `_meets`, `derive_candidates`, `candidate_list_bytes`, `is_failed_qualification`; `record_refusal`'s evidence block; `CLAIM_PREFIX`, `_CLAIM_LINE`, `CheckFiles.claim` / `claim_line` / `claimed_by` / `create_claim` and `state`'s docstring; the module docstring.
  - `pm-measure.py`: the usage docstring; `CANDIDATE_LIST`; `header_lines` (`started_ns`); `cmd_timing`; `read_summaries`, `models_entries`, `derive_list`, `candidate_refusal`, `cmd_candidates`, `cmd_freeze`; `run_check` (the claim), `cmd_check` (`compare SET --expect`); `build_parser` (`candidates`, the freeze options, `compare`'s set), `main`; self-check `_check_format_fix`, `_check_ceiling`, `_check_check`, `_never_listed`, `_check_claim`, `_check_cut_offs`' flush cases, `_check_freeze`, `_check_run_table`, `self_check`'s group list.
  - `.cursor/loops/stage-1-handoff.md`: the correction block at its end only.
- Last plan sync: 2026-12-03 (leg pmx1l: the data-flow map's non-flow line corrected on the practitioner's word, two sibling clauses, the sweep list, Task 0.12's dated line, `/review-loop` rounds 13–14; before it leg pmx1k: Task 0.11 "rethink" in the practitioner's words, Task 0.12's records, skips marked, Retained items, `/review-loop`; before it leg pmx1j: Task 0.3 run 1 recorded, D5 applied, ceiling NOT REACHED, Task 0.3 done, MUST-PAUSE gate and practitioner brief written; before it leg pmx1i: Task 0.3 in progress, steps a and b recorded; before it leg pmx1h: Task 0.2 recorded, frozen and marked done, and Task 0.3's commands)
- Retro report: .cursor/loops/retro-pick-model-20261203-081832-6d08-2026-12-03.md (2026-12-03)
- [2026-12-03 run close] Done on the practitioner's "Close and push (Recommended)": `/retro` written (the pointer above), the composer's run-close record made for run `pick-model-20261203-081832-6d08` (`cell=marker-only verdict=complete`, in `stage-1-probe.log`), and the Phase 0 commit `a75dc82` and this close pushed. The marker is dispositioned and the checkout untouched. Nothing is owed on this run.
- Loop config: executor=claude-p model="claude-opus-5-5" effort=high profile=default; peer=codex model="gpt-6.2-astra" effort=high; architect=off; cadence=every-phase; caps=review:3,peer:2; gates=executor; cap-raise=executor; high-auto=on; peer-max=12; notify=action-only; scope=all; autocommit=on; isolation=none; merge=off; perms=scoped; liveness=10; monitor-delivery=auto; verify=composer; router=off

## Review History
- 2026-12-03 round 1: 0 CRIT / 6 HIGH / 6 MED / 4 LOW; skew=none; action=none — Codex plan peer-review (gpt-6.2-astra high, standalone `/peer-loop plan review`); all 16 verified and applied: 12 build-affecting amended (7 of them settled by two simpler designs: the filter as a model wrapper, and one new driver over the frozen engine), 3 left to the build as build notes, 1 record-only
- 2026-12-03 round 2: 0 CRIT / 6 HIGH / 2 MED / 7 LOW; skew=fix-induced; action=strengthen-siblings — Codex plan peer-review (round 2 of 5, the sections round 1 amended); all 15 verified and applied: 8 build-affecting amended (1 settled by a simpler design: no shortcut for the processor's capped run), 5 left to the build as build notes, 2 record-only; the stop rule did not fire (8, lower than round 1's 12)
- 2026-12-03 round 3: 0 CRIT / 5 HIGH / 2 MED / 2 LOW; skew=fix-induced; action=strengthen-siblings — Codex plan peer-review (round 3 of 5, the sections round 2 amended); all 9 verified and applied: 7 build-affecting amended (3 settled by simpler designs: no repeat of a cut-off blind read, and no timing-only exception after a final read), 2 left to the build as build notes; the stop rule did not fire (7, lower than round 2's 8)
- 2026-12-03 round 4: 0 CRIT / 2 HIGH / 1 MED / 1 LOW; skew=fix-induced; action=none — Codex plan peer-review (round 4 of 5, the sections round 3 amended); all 4 verified and applied: 2 build-affecting amended (PR-HIGH-401, PR-MED-401), 2 left to the build as build notes (PR-HIGH-402 re-labelled from build-affecting, PR-LOW-401)
- 2026-12-03 round 5: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; skew=fix-induced; action=none — Codex plan peer-review (round 5 of 5, the sections round 4 amended); 1 finding, leave-to-build, applied as a build note; converged (no new build-affecting finding at round 5 of 5)
- 2026-12-03 round 6: 0 CRIT / 0 HIGH / 1 MED / 6 LOW; skew=none; action=none — `/review-loop` round 1 of 3 over Task 0.2's scratch (leg pmx1c); all 7 applied (the card runtime's own DLLs preloaded from the checked folder; the blind read's state before the set opens; the spent set refused by hash; freeze evidence by command; the one read's header; split GGUF refused; the record's entry equal to its identity)
- 2026-12-03 round 7: 0 CRIT / 0 HIGH / 0 MED / 2 LOW; skew=mixed; action=none — `/review-loop` round 2 of 3 over Task 0.2's scratch (leg pmx1c); both applied (the recorded F1 hash pinned in the self-check; a published check result is final whatever else is there); converged
- 2026-12-03 round 8: 0 CRIT / 2 HIGH / 5 MED / 4 LOW; skew=none; action=none — Codex peer round (stage-1.p1, peer round 1 of cap 2; gpt-6.2-astra high) over Task 0.2's scratch; LEG 1 verify-only (leg pmx1d): 5 fix / 6 note / 0 invalid, no HIGH stands (PR-HIGH-801, PR-HIGH-802 verified MED); PR-HIGH-802 and PR-MED-803 need a plan change (D8); cap verdict accept; closed by the fix leg (leg pmx1e): 5 applied (PR-HIGH-801, PR-MED-805, PR-LOW-804 (a); PR-HIGH-802 and PR-MED-803 with plan amendments on the practitioner's "Amend and fix (Recommended)"), 6 accepted as notes
- 2026-12-03 round 9: 0 CRIT / 1 HIGH / 3 MED / 2 LOW; skew=fix-induced; action=strengthen-siblings — Codex peer round (stage-1.p1, confirm round, peer round 2 of cap 2; gpt-6.2-astra high) over round 8's fixes; LEG 1 verify-only (leg pmx1f): 6 fix / 0 note / 0 invalid, no HIGH stands (PR-HIGH-901 verified MED, PR-MED-903 verified LOW); plan changes first: PR-HIGH-901 (D8's evidence, Tasks 0.5 and 0.6; the practitioner's decision), PR-MED-902 (D8 line 210 narrowed), PR-MED-901 (D1's build note); cap verdict accept; closed by the fix leg (leg pmx1g): 6 applied (PR-MED-901, PR-MED-903, PR-LOW-901, PR-LOW-902; PR-HIGH-901 and PR-MED-902 with plan amendments on the practitioner's "Amend and fix (Recommended)"); no further codex round (accept-close)
- 2026-12-03 round 10: 0 CRIT / 0 HIGH / 0 MED / 4 LOW; skew=none; action=none — `/review-loop` round 1 of 3 over leg pmx1k's records (the harness's "Pick-model measurement", Tasks 0.4–0.12, the skips, the Retained items, the handoff, the complaint-and-plan lines); all 4 applied (a "never met" claim the closed plan's P1 contradicts; an unbacked "relayed word for word"; a keep-out line not only a patient's request; the smoke left unstated beside "no other cloud run")
- 2026-12-03 round 11: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; skew=fix-induced; action=strengthen-siblings — `/review-loop` round 2 of 3 over round 10's fixes and their siblings; 1 applied (the handoff's "relayed brief … as the practitioner read it", LOW-1002's sibling)
- 2026-12-03 round 12: 0 CRIT / 0 HIGH / 0 MED / 0 LOW; skew=none; action=none — `/review-loop` round 3 of 3, confirm round over round 11's fix; converged
- 2026-12-03 round 13: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; skew=none; action=none — `/review-loop` round 1 of 3 over leg pmx1l's scope addition (the data-flow map's two places, the threat model's clause, Task 0.12's line, the handoff's sweep list); 1 accepted with record (the approved non-flow wording's "invented tuning text only" leaves out the smoke's fixed harmless prompt; kept as approved, raised to the composer)
- 2026-12-03 round 14: 0 CRIT / 0 HIGH / 0 MED / 0 LOW; skew=none; action=none — `/review-loop` round 2 of 3, confirm round over leg pmx1l's records; converged
- 2026-12-03 round 15: 0 CRIT / 0 HIGH / 3 MED / 7 LOW; skew=none; action=none — Codex peer round (stage-1.p2, peer round 1 of cap 2; gpt-6.2-astra high) over Phase 0's documents. The peer verified every number, cell, hash and the D5 reading; all ten findings are wording. Verified and fixed in one activation (leg pmx1m, verify-then-fix): 10 applied (PR-MED-1501 and PR-MED-1502 verified LOW). The security wording was made exact on the practitioner's "Make the wording exact (Recommended)", with LOW-1301 applied. Cap verdict accept; the confirm round is next.
- 2026-12-03 round 16: 0 CRIT / 0 HIGH / 0 MED / 2 LOW; skew=none; action=none — Codex confirm round (stage-1.p2, peer round 2 of cap 2, at the cap; gpt-6.2-astra high). All ten round 15 fixes were checked sound. Two LOW wording siblings in this plan: the Feature line, Goal and D1's heading on the cap; D3 on the smoke prompt. LEG 1 verify-only (leg pmx1n): both verified LOW docs-only Fix-now, plus EX-1601 (D1's body, "every prompt"), each a dated line beside frozen text. Cap verdict accept. Closed by the fix leg (leg pmx1o): all three applied as dated lines beside the frozen text (D1, the Goal, D3). The pass closes at its cap on accept; no further codex round.

## Review Findings Log

### Round 1 — 2026-12-03

Round status: Closed
Source: Codex plan peer-review
Materiality: 12 build-affecting / 3 leave-to-build / 1 record-only / 0 invalid (the peer's labels)
Materiality (verified by the planning session): 12 build-affecting / 3 leave-to-build / 1 record-only / 0 invalid — the peer's labels stand
Recorded by the planning session from the peer's printed block (read-only sandbox; `.cursor/loops/pm-plan-peer-r1.log`, last `### Round 1` header); escape check clean. Every finding verified against the plan and the code it names.

- **[HIGH]** PR-HIGH-001: `.cursor/plans/plan-pick-model.md:104` — The cloud adapter can verify one set while the runner supplies prompts from another.
  - Materiality: build-affecting (costly to undo)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: A wrong-set refusal after the first CLI call cannot recover the disclosed text.
  - Current behaviour: `cp-measure.py:626` opens the set selected by the command line. At `:688` it calls a zero-argument factory. A constructor that independently verifies the tuning folder has no evidence that the chunks passed to `complete` came from that folder. A bare smoke completion and a count of zero tool calls also establish neither the CLI’s permitted context sources nor its local persistence settings.
  - Desired behaviour: Give the ceiling one entry point that fixes the tuning directory and its full digest, verifies the same snapshot from which both S1 and S2 prompts are built, and refuses conflicting set or mode arguments before launching a child. Freeze the CLI invocation and its context, tool, persistence and output settings. Specify the allowed outbound fields for each shape.
  - Pattern to follow: `cp-measure.py:269` hashes and parses one snapshot. `cp_lib.py:181` builds S1 user text from chunk-local numbers, speaker labels and sanitized words. It needs no filename, encounter ID or reference label.
  - Pattern siblings: Ceiling S1, F1 over proposed additions, and F1 over router-held lines for the diagnostic count.
  - Invariant: Every study utterance sent externally is derived from the approved tuning bytes.
  - Verification: A fake launcher records zero calls for a different set, altered tuning bytes or a check-set invocation. Inspect the arguments and input fields of an accepted synthetic call. Use the benign CLI smoke to verify the resolved execution settings independently of its answer.
  - Regression risk: A generic model factory shared with check scoring or the preview can bypass a guard placed only in the ceiling command.
  - /fix decision: Applied — verified (`cp-measure.py:626`, `:688`); amended, fix choice 5 (a mechanism: no wording could bind the factory to the set it is run on): D3's one entry point, its outbound fields and the frozen call; Constraint 2; Validation

- **[HIGH]** PR-HIGH-002: `.cursor/plans/plan-pick-model.md:126` — The inherited preview specification omits the new code that will handle real transcripts.
  - Materiality: build-affecting (costly to undo)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Task 0.10 is the first use of this candidate on real consultations. A wrong backend or substituted helper would receive that content before the practitioner could detect a bad result.
  - Current behaviour: The closed plan’s D8 at `.cursor/plans/plan-complaint-and-plan.md:230` verifies and executes two named scratch files. The new registry, cloud adapter and filter live in `pm_lib.py`. The new plan’s before-every-run hash check at `:151` also names only the old files.
  - Desired behaviour: Extend D8 to bind the practitioner-run preview to the selected local model, device, runtime, instructions and all executed scratch dependencies. Verify those inputs before archive access. Give the preview an exclusively local construction path and use the same post-filter placement and timing rules as the check run.
  - Pattern to follow: The closed D8 executes the actual bytes it verified and refuses early. Its display and paste-block restrictions apply to both shapes.
  - Pattern siblings: S1 preview, S2 preview and the alternate GPU runtime when selected.
  - Invariant: Only the verified local candidate can receive a decrypted transcript.
  - Verification: With synthetic fixtures, a changed helper, instruction, backend or model selection refuses before the archive reader is called. The selected S2 fixture produces the same placements as the measurement driver.
  - Regression risk: Freezing the preview entry script alone leaves its imports and backend selection outside that guarantee.
  - /fix decision: Applied — verified (closed plan D8); amended, fix choice 4: D8's candidate record and the preview's checks before any archive read; the cloud adapter moved to its own module (D3)

- **[HIGH]** PR-HIGH-003: `.cursor/plans/plan-pick-model.md:139` — The blind-read rule conflicts with the mandatory rerun rule.
  - Materiality: build-affecting (operator's choice)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Once a candidate’s check result has been observed, another scoring run on those encounters cannot supply fresh blind evidence.
  - Current behaviour: Constraints 5, 6 and 11 direct the executor to repeat runs after a re-freeze, crash or standby. `cp-measure.py:165` enforces check mode and a matching set digest. It does not establish which candidate qualified on tuning or whether this set has already been scored. A different registered instruction or factory can use the same digest.
  - Desired behaviour: Bind the authorized check read to the successful tuning record, selected candidate, shape, device, instruction hashes and new set digest. Record when scoring begins. Distinguish a refusal before scoring from an interrupted or invalidated read. Restore the previous plan’s disposition for a spent set, including the practitioner’s choice to commission a fresh one.
  - Pattern to follow: `.cursor/plans/plan-complaint-and-plan.md:256` distinguishes scoring or selection defects, timing-only defects and preview-only defects.
  - Pattern siblings: S1 check, S2 check, post-crash restart, and changes to the engine, filter or selection logic. The spent-set comparison needs its own identity.
  - Invariant: A build decision uses one qualified candidate’s first scoring read of the accepted blind set.
  - Verification: Trace a pre-open digest refusal, an interruption after scoring starts, a changed winner, a timing-only repair and a preview-only repair. Each must have a definite next step without reusing exposed evidence as blind.
  - Regression risk: `select_attempt` can return a fallback at `cp_lib.py:876`. That result must never authorize check access. The current tuning baseline finds neither section in any encounter, so a separate router-credit loophole is absent on this fixed set.
  - /fix decision: Applied — verified (`cp-measure.py:165`, `cp_lib.py:862-885`); amended, fix choice 4, carrying the closed plan's Constraint 3 (the practitioner's earlier answer): D8's one read and its outcomes; Constraints 4–6; D5 (the fallback never advances); the cut-off read is put to the practitioner at Task 0.1

- **[HIGH]** PR-HIGH-004: `.cursor/plans/plan-pick-model.md:110` — A missing filter decision can earn a keep-out PASS.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: This can let S2 advance on tuning or satisfy bar D on the blind set when the second stage never answered the keep-out line.
  - Current behaviour: `cp_lib.py:697` reads coverage from `result.answers`, while `:716` reads harm from the final additions. If S1 proposes a keep-out line and F1 omits its number, the final placement excludes it. Passing the original S1 result to the scorer then records zero added and zero unanswered.
  - Desired behaviour: Freeze the effective answer for each S2 line. For a proposed addition requiring F1, an explicit keep or drop completes the decision. A failed, missing or invalid F1 answer leaves it unanswered. Define the terminal treatment of S1 `none`, ownership refusals and already-held lines. Keep raw stage counts separately.
  - Pattern to follow: `cp_lib.py:261` distinguishes an answered `none` from absence. The frozen scorer can use an effective result and post-filter placement.
  - Pattern siblings: Bar D, answered-line reports, filter coverage used by the format-fix rule, and timing endpoints.
  - Invariant: Suppressing an addition because a required stage failed cannot earn credit for an answered line.
  - Verification: For an otherwise admissible keep-out proposal, explicit keep gives D FAIL, explicit drop can give D PASS, and a missing filter decision gives D INCOMPLETE.
  - Regression risk: Changing only `placement.added` leaves a plausible but incorrect PASS in the existing report.
  - /fix decision: Applied — verified (`cp_lib.py:697`, `:716-717`); settled by fix choice 2 (a simpler design): D4's filter as a model wrapper returning one effective answer per line

- **[HIGH]** PR-HIGH-005: `.cursor/plans/plan-pick-model.md:118` — Bar E does not define the S2 job it times.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Timing just the pick, or filtering isolated endpoint chunks, can qualify a job that misses the shipping deadline.
  - Current behaviour: `cp-measure.py:716` runs only `run_pick` on the joined 300-line fixture. `cp_lib.py:890` defines two endpoint **ranges**. With the original 40-line partition, indices 260–299 span chunks 240–279 and 280–299. With the first chunk, that is three original chunks even before any halving. D4 schedules F1 per consultation and section after the pick. D6 refers instead to filters over “those chunks’ picks.”
  - Desired behaviour: Freeze one production-order S2 schedule for quality, timing, preview and build. Use a common job clock and actual segment indices. Define the final decision time for each required line, including lines needing no filter, a failed or incomplete filter, and work still pending at the cap. Place the router-held diagnostic calls explicitly outside the shipping measurement. Require two passing runs on the same device, started at least an hour apart.
  - Pattern to follow: `cp_lib.py:894` already checks all 80 endpoint indices individually. Preserve that check with the effective S2 decision times.
  - Pattern siblings: CPU timing, GPU timing, both timed runs, and ordinary capped S2 encounters.
  - Invariant: E passes only when all required lines reach their defined final decisions within 240 seconds in the job that would ship.
  - Verification: A fake clock places the last required filter just before and just after the deadline. Include an unanswered filter, an empty section and an endpoint in the 240–279 chunk.
  - Regression risk: The historical 91.8 s and 83.4 s are last-required-line timestamps. They do not establish the plan’s estimate of 45 seconds per call. Each historical run made eight calls. `docs/testing/validation-harness.md:816`
  - /fix decision: Applied — verified (`cp_lib.py:891-903`, `cp-measure.py:716-736`); settled by fix choice 2: D4's per-call filter runs inside the frozen job clock; D6's two-run rule; Key Findings' speed line corrected (about 25 s a call, not 45)

- **[HIGH]** PR-HIGH-006: `.cursor/plans/plan-pick-model.md:194` — CPU qualification can authorize a different GPU candidate, or eliminate it before it is tried.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Device speed changes which lines are reached in ordinary quality runs. It can therefore change the tuning verdict even if every individual completion is identical.
  - Current behaviour: Task 0.5 qualifies on CPU, 0.6 freezes before timing, and 0.7 can switch to GPU. The freeze lists the model and instructions but omits the runtime and device. `cp_lib.py:352` stops starting chunks when the job clock reaches its cap. A GPU candidate can reach lines its CPU run omitted. Conversely, a CPU cap that causes an A, B or D miss prevents this model from reaching the GPU step at all.
  - Desired behaviour: At 0.1, decide when a cap-limited CPU result warrants a GPU tuning run and what the run allowance is. Require the final device and runtime to meet the tuning admission rule, or establish a predeclared equivalence criterion covering answers, placements and cap effects. Freeze that identity before the blind read and carry it through F and shipment.
  - Pattern to follow: D2 already includes the device in `model_id`. The quality evidence should identify the same candidate.
  - Pattern siblings: Selection, E, blind scoring, the spent-set comparison, preview and Phase 1.
  - Invariant: A candidate cannot inherit tuning eligibility from a configuration with materially different answers or coverage.
  - Verification: Trace both a CPU quality miss caused by the cap and a CPU quality pass followed by a GPU-only E pass. Identify the qualifying report for the device that would ship.
  - Regression risk: Timing on GPU and scoring the blind set on CPU leaves GPU quality untested. Switching the blind read to GPU without requalification spends the set on a different configuration.
  - /fix decision: Applied — verified (`cp_lib.py:352-357`); amended, fix choice 5 (the device has to be part of what is frozen): D5's capability runs with the cap off, D7's identity, qualifying run and cap-free rule, D8's candidate record

- **[MED]** PR-MED-001: `.cursor/plans/plan-pick-model.md:108` — F1 lacks a reproducible input, numbering, fitting and placement contract.
  - Materiality: build-affecting (wrong build)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: Two executors can implement different filters from D4 and produce different winners while both satisfy the stated parser self-check.
  - Current behaviour: S1 prompt numbers restart at one per chunk (`cp_lib.py:181`). Admitted picks use global segment indices and can include lines held anywhere by the router (`cp_lib.py:428`, `:481`). The frozen driver goes directly from admission to placement (`cp-measure.py:332`). D4 also requires one call per section regardless of whether the whole input and answer reservation fit 4096 tokens.
  - Desired behaviour: Specify F1’s rows, stable number-to-segment map, role and section fields, input sanitation, answer budget, oversized and empty-section behaviour, and handling of duplicates, foreign numbers, echoed markers and reasoning remnants. Feed proposed additions to the live filter and router-held lines to the separate diagnostic. Use a wrapper encounter driver that calls the frozen admission, placement and scoring functions.
  - Pattern to follow: `cp_lib.py:481` already separates proposed additions from held lines. P4 does inherit both section definitions at `cp_candidates.py:22` and `:78`, so F1’s definition text can be checked directly.
  - Pattern siblings: S2 tuning, check, timing, preview and product implementation.
  - Invariant: An F1 answer identifies exactly one proposed addition, and the diagnostic cannot change a placement.
  - Verification: Exercise two original chunks with the same local numbers, a line held in a third section, a duplicate decision, an oversized section and an empty section. Check final `(segment, section)` pairs.
  - Regression risk: Treating every admitted pick as new changes F1 context, call cost and the reported number of router-held lines it would drop.
  - /fix decision: Applied — verified (`cp_lib.py:181-192`, `:428-488`); settled by fix choice 2: D4 (rows, call-local numbers, budget, parser, fit, effective answers); the separate diagnostic call dropped for the frozen report's own table

- **[MED]** PR-MED-002: `.cursor/plans/plan-pick-model.md:107` — An invalid cloud run can trigger the scientific “rethink” exit.
  - Materiality: build-affecting (wrong build)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: Transport failures, unusable output or different prompt and answer budgets can stop the entire local experiment.
  - Current behaviour: Bytes divided by three is an estimate with no established conservative bound. `_fit` uses the estimate to choose the lines in each call (`cp_lib.py:292`). The adapter has no specified enforcement of the supplied output allowance. The parser accepts valid rows from an arbitrarily long reply, while an empty or ordinary prose reply can yield an empty mapping and zero failed calls (`cp_lib.py:195`, `:398`). Task 0.3 treats every threshold miss as “not reached.”
  - Desired behaviour: Freeze the token-count policy and its limits, the output allowance, timeout and error translation, and what makes a ceiling reading interpretable. Define a distinct incomplete outcome for provider or adapter failure, with a bounded retry or practitioner disposition before concluding that model quality missed the ceiling.
  - Pattern to follow: `language_model.py:145` defines bounded completion and token counting as separate parts of the interface. The historical zero-answer run demonstrates why answer coverage and call failures are different measures. `docs/testing/validation-harness.md:793`
  - Pattern siblings: Ceiling S1, ceiling S2 and the format-fix eligibility calculation.
  - Invariant: “Rethink” on quality requires an interpretable measurement under the declared ceiling protocol.
  - Verification: Mock an empty reply, provider refusal, timeout, partial valid reply and over-budget reply. Verify coverage, failure counts, format-fix eligibility and the resulting branch for each.
  - Regression risk: The CLI can return successfully while no usable line decisions are produced.
  - /fix decision: Applied — verified (`cp_lib.py:195-221`, `:292-316`); amended, fix choice 4: D3's limits and "a reading that can be interpreted"; D5's "not read" route; Task 0.3

- **[MED]** PR-MED-003: `.cursor/plans/plan-pick-model.md:114` — The format retry and the run cap do not define a complete attempt order.
  - Materiality: build-affecting (operator's choice)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: Choosing which stage receives the single retry after seeing its scores changes which candidates can advance.
  - Current behaviour: D1 permits one format fix per model, and D4 extends it to F1. Task 0.5 places it after the S2 decision. There is no rule for a repaired S1 that now qualifies for S2, a filter-specific 80% denominator, or eligibility when both stages could use the retry. Task 0.3 omits the retry branch for the ceiling. Constraint 6 caps all runs by D5, which counts scored tuning attempts only.
  - Desired behaviour: Freeze a decision table at 0.1 covering the retry recipient, denominator, successor shape and which named variants enter selection. List parity, premise calls, timing pairs, GPU smoke or qualification, and the spent-set comparison separately from the tuning-attempt allowance. State how a repaired instruction reaches the driver since frozen `CANDIDATES` contains only P1–P5.
  - Pattern to follow: `cp-measure.py:618` resolves only registered instruction names. A wrapper can call the frozen lower-level functions for a separately hashed instruction.
  - Pattern siblings: Ceiling, both local models, S1 format repairs and F1 format repairs.
  - Invariant: The same run history yields one permitted next action before any new result is seen.
  - Verification: Walk through S1 below 80%, repaired S1 passing A/B/D but missing C, then F1 below 80%. The table must yield one candidate set and a bounded run count.
  - Regression risk: An improvised continuation can exceed the approved grid or prematurely stop a viable model.
  - /fix decision: Applied — verified; amended, fix choice 4: D5's per-model run table and run counts; D1 (the format fix is for the pick instruction only, and the new driver takes a repaired instruction); Constraint 6; the fix's placement is put to the practitioner at Task 0.1

- **[MED]** PR-MED-004: `.cursor/plans/plan-pick-model.md:197` — “Hardware” can be reported as a measured requirement when local timing was never measured.
  - Materiality: build-affecting (operator's choice)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: The practitioner could rule out the current laptop, or infer a need for new hardware, on file size alone.
  - Current behaviour: The larger model already runs its quality trial on this laptop’s CPU. Task 0.7 assigns E INCOMPLETE without timing it. Task 0.11 then calls the hardware requirement measured. The 5.2 GB threshold classifies card fit and supplies no CPU timing result. The hardware branch also has no stated disposition if the optional real preview finds a section worse.
  - Desired behaviour: At 0.1 choose either to measure the larger model’s CPU E and allow that evidence into the exit, or to treat size as an explicit shipping exclusion and report timing and hardware need as unmeasured. Define what an adverse optional F result means for that exit.
  - Pattern to follow: The carried rule treats an unavailable measurement as INCOMPLETE. `.cursor/plans/plan-complaint-and-plan.md:1483`
  - Pattern siblings: The larger-model preview choice, Task 0.11’s decision and Task 0.12’s interpretation.
  - Invariant: The exit distinguishes a measured performance limit from a practitioner-imposed size limit.
  - Verification: Trace a larger winner that meets A–D/G, has no timing reading, and then receives either a skipped or adverse preview.
  - Regression risk: The present branch can imply that hardware is the remaining obstacle while both local timing and clinical benefit are unresolved.
  - /fix decision: Applied — verified; amended, fix choice 4: D2 (size is a shipping rule), D6 (E INCOMPLETE, one timing reading), Task 0.11's "hardware" wording; put to the practitioner at Task 0.1

- **[MED]** PR-MED-005: `.cursor/plans/plan-pick-model.md:199` — The task sequence can spend the blind set or request a real preview after its route has ended.
  - Materiality: build-affecting (wrong build)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: A blind set can be spent without affecting the decision, and the practitioner can be instructed to use a preview script that was never built.
  - Current behaviour: D7 says to stop on an unsuccessful card load, but 0.8 has no branch for terminal E failure on the smaller model. Task 0.9 conditionally creates the preview. Task 0.10 instructs the practitioner to run it even after a failed blind bar or a declined larger-model preview.
  - Desired behaviour: At 0.1 freeze explicit next-task destinations for E FAIL, E INCOMPLETE and each blind outcome. Route 0.9 and 0.10 together. Mark the larger-model preview exception `[decision]`, require the practitioner’s answer before building it, and record F INCOMPLETE when the preview is skipped. Route every early exit through the records task.
  - Pattern to follow: Tasks 0.3 and 0.6 already name a MUST-PAUSE and a destination.
  - Pattern siblings: Failed GPU load, failed E pair, failed blind quality, declined optional preview and early rethink.
  - Invariant: Every real-data operator step has an eligible candidate and a verified existing script.
  - Verification: Walk each failure branch from 0.3 through 0.12 and identify exactly one exit, which evidence is still useful, and whether the fresh set remains unread.
  - Regression risk: The numbered task sequence is a plausible execution order for a fresh executor even when the prose elsewhere says to stop.
  - /fix decision: Applied — verified; amended, fix choice 4: every Phase 0 task names its next task; 0.9 and 0.10 are reached only together; the larger model's preview is a `[decision]`

- **[MED]** PR-MED-006: `.cursor/plans/plan-pick-model.md:151` — The synthetic baseline configuration is outside the reproducibility checks.
  - Materiality: build-affecting (wrong build)
  - Triage: Include in plan
  - Fix route: fix-on-fast
  - Why it matters: A configuration change can move a line into or out of the baseline and thereby alter credited additions, chat added and which lines F1 receives.
  - Current behaviour: The plan pins the engine and tuning set. The frozen command also requires `--config` and accepts a usable synthetic configuration (`cp-measure.py:573`, `:598`). `cp_lib.py:541` uses it to compose the draft, construct the request and find the next-patient boundary. Matching four aggregate parity figures once does not establish that later runs used the same config.
  - Desired behaviour: Name and identify the synthetic configuration used for parity and require that same revision or digest on all comparative synthetic runs. Include the configuration identity in the report or run record. Preserve the separately specified practitioner configuration for the real preview.
  - Pattern to follow: The existing report already identifies the set, engine and instruction. `cp-measure.py:696`
  - Pattern siblings: Parity, ceiling, local tuning, fresh check and spent-set comparison.
  - Invariant: A comparison attributed to the model or shape uses the same synthetic baseline inputs.
  - Verification: A different, otherwise valid synthetic configuration is detected before a comparative score is accepted.
  - Regression risk: This can produce valid-looking, internally consistent bar tables and escape a later report review.
  - /fix decision: Applied — verified (`cp-measure.py:573-609`, `cp_lib.py:526`); amended, fix choice 4: D1 (the driver fixes `validation/config` and checks its digest), Task 0.2, Validation

- **[LOW]** PR-LOW-001: `.cursor/plans/plan-pick-model.md:121` — Putting the alternate wheel first on Python’s import path does not establish native DLL resolution or full GPU offload. Use a fresh process, verify the imported wheel’s origin, resolve its pinned native dependencies explicitly, and prove actual layer offload with the offline guards active. `language_model.py:313` accepts the factory, while `benchmark.py:86` documents why `LLAMA_CPP_LIB_PATH` is refused. Materiality: leave-to-build; Triage: Fix-now; Decision: Applied — build note on D7

- **[LOW]** PR-LOW-002: `.cursor/plans/plan-pick-model.md:191` — The constructor’s eight-token smoke accepts any nonempty reply and lets the runtime select the chat template. Add a synthetic premise disposition for load or template incompatibility and direct-answer eligibility before interpreting a low answer rate as model quality. `language_model.py:329`, `:359`, `:125`. Materiality: leave-to-build; Triage: Fix-now; Decision: Applied — build note on D2 (and Task 0.5's premise)

- **[LOW]** PR-LOW-003: `.cursor/plans/plan-pick-model.md:201` — Keeping `tc-01`…`tc-08` is compatible with the frozen runner, but `desktop/tests/test_talk_set.py:142` requires globally unique prefixes and IDs and exactly 20 scripts. Use folder-qualified identities for the two check sets, extend SPEC equality to both, and compare the post-copy digest with the accepted author snapshot. Materiality: leave-to-build; Triage: Fix-now; Decision: Applied — build note on D8; Key Findings (the frozen reader admits the second check folder)

- **[LOW]** PR-LOW-004: `.cursor/plans/plan-pick-model.md:64` — Correct the mode description. `--validate`, `--baseline` and `--self-check` return before factory construction. Candidate scoring, candidate timing and candidate check scoring use the injected factory and report `model.model_id`. `cp-measure.py:555`, `:611`, `:638`, `:688`, `:704`. Materiality: record-only; Triage: Fix-now; Decision: Applied — Key Findings' description of the frozen command line corrected

**/fix notes — round 1 (2026-12-03, the planning session).** All 16 applied; each landed and its siblings were reconciled in the same pass.
- Two simpler designs settled seven findings (fix choice 2; the Goal and every Agreed Scope item unchanged):
  - **The filter is a model wrapper** (D4): PR-HIGH-004, PR-HIGH-005, PR-MED-001. Changed from the native plan: the filter runs per pick call, not once per consultation and section.
  - **One new driver over the frozen engine** (D1), replacing "drive the frozen command line through its model factory": PR-HIGH-001, PR-HIGH-006, PR-MED-003 and PR-MED-006 needed it (the set, the cap, a repaired instruction and the config are not the factory's to fix).
- Sections amended (round 2's scope): Planning Extraction Summary (Executor tier line, Practitioner decisions, Agreed Scope, Deferred, Accepted Assumptions 2, 3 and 6); Key Findings (Files / Symbols, Codebase Integration Notes, External findings' CLI and speed lines); Planned Workflow Summary Flow 2; Design Decisions D1–D8; Critical Constraints 2, 4, 5, 6 and 11; Validation / Verification; Tasks 0.1–0.12 and 1.0–1.1.
- Three rules are the practitioner's to confirm, and are written as proposals for Task 0.1's freeze, which precedes any run: where the format fix goes (PR-MED-003), the larger model's "hardware" exit (PR-MED-004), and a cut-off blind read (PR-HIGH-003).
- Corrected on the way: the speed estimate (a 40-line call is about 25 s at the current model; the earlier "about 45 s" read 91.8 s as two calls, not four); the scored-run count (at most nine, not six).

### Round 2 — 2026-12-03

Round status: Closed
Source: Codex plan peer-review
Materiality: 8 build-affecting / 5 leave-to-build / 2 record-only / 0 invalid (the peer's labels)
Materiality (verified by the planning session): 8 build-affecting / 5 leave-to-build / 2 record-only / 0 invalid — the peer's labels stand
Recorded by the planning session from the peer's printed block (read-only sandbox; `.cursor/loops/pm-plan-peer-r2.log`, last `### Round 2` header); escape check clean. Every finding verified against the plan and the code it names. Stop rule: not fired (8 build-affecting, lower than round 1's 12).

- **[HIGH]** PR-HIGH-201: `.cursor/plans/plan-pick-model.md:151` — The frozen records cannot establish the proposed CPU cap equivalence.
  - Materiality: build-affecting (false fact)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: The shortcut can qualify a run that the capped engine would have stopped. Its other branch can discard a viable CPU configuration without measuring it.
  - Current behaviour: A `CallRecord` stores an end time. The cap is checked before each queue iteration. An oversized singleton can consume job time and continue without producing a record. A subsequent call can therefore start past 240 seconds even when the preceding recorded end was below 240. Conversely, reaching the cap establishes nothing about whether the omitted middle lines change A–D or whether the separate E fixture passes. `.cursor/loops/cp_lib.py:251`, `:354`, `:370`, `:388`, `:894`
  - Desired behaviour: Use an actual capped CPU tuning run before CPU timing. If retaining a shortcut, accept only a condition provably sufficient from the frozen result, such as every encounter finishing below 240 seconds. Send inconclusive cases to capped CPU tuning before ruling on CPU eligibility.
  - Pattern to follow: D7 already requires actual capped tuning on the card.
  - Pattern siblings: S1 and S2 CPU qualification, the `cap-free` report field, Task 0.7 and the D8 qualifying-report hash.
  - Invariant: Every shippable candidate has tuning evidence for the work its capped configuration would perform.
  - Verification: Trace a skipped singleton between two recorded calls across the deadline. Also trace an uncapped run whose late middle chunk can be omitted while capped A–D and E still pass.
  - Regression risk: Checking only recorded end times either admits an unproved candidate or rejects an allowed final call that began within the cap.
  - /fix decision: Applied — verified (`cp_lib.py:354-390`: a skipped line spends job time with no call record); settled by fix choice 2 (a simpler design): the "cap-free" shortcut is removed, the processor always gets an actual capped tuning run (D7; Task 0.2's header list; Task 0.5)

- **[HIGH]** PR-HIGH-202: `.cursor/plans/plan-pick-model.md:150` — Shipping qualification and permission to spend the blind set use different predicates.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: A card run can meet A–D and fail its second timing run. Task 0.7 can still freeze it under the wording “one qualifies,” while Task 0.8 assumes E has passed.
  - Current behaviour: D7 defines a qualifying run by tuning thresholds alone. It orders two card timing runs but gives no explicit successor for a failed card pair. The candidate record checks the tuning report only. D5 also uses answer or filter coverage to determine interpretability, while D7 permits a different device to qualify on A–D alone. A–D do not measure overall coverage. `.cursor/plans/plan-pick-model.md:136`, `:147`, `:152`, `:156`, `:435`, `:442` and `.cursor/loops/cp_lib.py:781`
  - Desired behaviour: Give Task 0.7 one shipping admission rule. Require qualifying tuning on the selected device and runtime, plus two E passes on that same configuration. At 0.1 specify whether D5’s applicable coverage floor carries to capped shipping qualification. Record the evidence required by that rule. A failed or incomplete card pair advances to the next eligible candidate or the no-candidate exit.
  - Pattern to follow: Keep the larger capability candidate’s separate record and E INCOMPLETE disposition.
  - Pattern siblings: CPU timing, card timing, the freeze, blind authorization and Task 0.11’s build exit.
  - Invariant: The fresh author starts only after the shippable candidate has met every pre-blind condition.
  - Verification: Walk card A–D PASS with E PASS/FAIL, card A–D PASS with sub-80% filter coverage, and a larger candidate waiting behind each outcome.
  - Regression risk: Enforcing E only at Task 0.11 still spends the set and can trigger a real preview for an ineligible candidate.
  - /fix decision: Applied — verified; amended, fix choice 4: D7's one admission rule (the capped tuning run that can be interpreted and meets the thresholds, and both timing runs), D6's E line, D8's record evidence, Task 0.7

- **[HIGH]** PR-HIGH-203: `.cursor/plans/plan-pick-model.md:123` — Ceiling failure, coverage and candidate selection can give the same run two outcomes.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: A provider failure or an unreadable filter can trigger the scientific “rethink” exit and cancel both local trials.
  - Current behaviour: D4 intentionally preserves valid pick answers when a filter fails. The frozen parser accepts a partial or empty rewritten completion, so the outer `calls_failed` count can be zero despite a failed inner call. Many explicit pick `none` answers can also put effective coverage above 80% while fewer than 80% of filter rows were decided. D3 then appears to permit an interpretable reading, while D5 calls S2 uninterpretable and gives the model no candidate. An S1 with a failed chunk can likewise meet A–D. `.cursor/plans/plan-pick-model.md:128`, `:131`, `:138`, `:141` and `.cursor/loops/cp_lib.py:195`, `:398`
  - Desired behaviour: Evaluate ceiling interpretability before assigning reached or not reached. Define it for the standing shape using exhausted pick and filter failures, effective answer coverage, and, for S2, the fraction of all proposed rows decided, including rows never sent. Specify how a recovered transport retry counts. Only an interpretable reading may decide the quality exit.
  - Pattern to follow: Keep the frozen outer result for scoring and use D4’s separate filter counters for the ceiling disposition.
  - Pattern siblings: Original S1, repaired S1, S2 and Task 0.3’s three exits.
  - Invariant: Each completed ceiling history yields exactly one outcome.
  - Verification: Check a threshold-passing run with one exhausted failure, an S2 run with high effective coverage but low filter coverage, and a recovered retry followed by a valid response.
  - Regression risk: Reading only the frozen report’s failed-call column silently loses inner failures.
  - /fix decision: Applied — verified (`cp_lib.py:195-221`, `:398-407`); amended, fix choice 4: D5's "a run can be interpreted", read before the bars, and the ceiling's one outcome; D3's transport failure count; D4's counters; Task 0.3; Validation

- **[HIGH]** PR-HIGH-204: `.cursor/plans/plan-pick-model.md:158` — A started marker and the absence of a final report do not establish that blind output stayed unseen.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: A repeat can be authorized after someone has already seen the candidate’s blind answers. The first independent reading cannot then be recovered.
  - Current behaviour: Task 0.2 permits foreground verbose output on synthetic sets, which includes the fresh check set. The frozen callback prints each raw completion as it arrives. A run can expose answers and still stop before printing the report. D8 also refuses every existing marker without defining how the authorized single repeat or replacement set proceeds, or what happens after a second interruption. `.cursor/plans/plan-pick-model.md:159`, `:160`, `:421`, `:440` and `.cursor/loops/cp-measure.py:708`, `.cursor/loops/cp_lib.py:396`
  - Desired behaviour: Refuse verbose mode and all intermediate answer output for `check`. Create the start record exclusively, bind it to the candidate and accepted set, and durably finalize the result before displaying it. Define how the practitioner authorizes one retry, how its use is recorded, and the destination after another interruption. Mark that branch `[decision]`.
  - Pattern to follow: D8 already distinguishes pre-start refusals, interrupted reads and final results.
  - Pattern siblings: A foreground check, redirected report, partial display, authorized repeat and fresh replacement set.
  - Invariant: A retry cannot expose two readings of the same set as blind evidence.
  - Verification: Trace interruption before scoring, during scoring, after finalization but before display completes, and during the authorized repeat. Each state must have one successor.
  - Regression risk: Deleting the marker to allow a repeat also erases the only evidence that the retry allowance was used.
  - /fix decision: Applied — verified (`cp-measure.py:708-714`); amended, fix choice 5 (wording alone cannot show that nothing was seen): D8's `check` shows nothing while it runs, writes its result before showing it, and keeps three never-replaced state files; Task 0.2 (no verbose mode on `check` or `compare`); Task 0.8; Validation

- **[HIGH]** PR-HIGH-205: `.cursor/plans/plan-pick-model.md:162` — A timing-only repair can change which candidate earned the blind read.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: In this plan E selects the shipping device and can select the model. Repeating E for the recorded winner alone can preserve a blind verdict for the wrong candidate.
  - Current behaviour: A false CPU E failure can advance the card configuration. A false failure for the smaller model can advance the larger capability candidate, which has no qualifying E pair to repeat. D8 simultaneously says to rerun timing for the same candidate and to retire a blind verdict when the advancing candidate could change. `.cursor/plans/plan-pick-model.md:151`, `:161`, `:435`. The earlier exception was written for a winner selected before timing. `.cursor/plans/plan-complaint-and-plan.md:256`
  - Desired behaviour: After a timing repair, re-evaluate every affected qualification in the original order. Retain the blind result only if the same frozen candidate identity still earns that read. Otherwise apply the spent-set disposition and the practitioner’s fresh-set choice.
  - Pattern to follow: D8’s existing rule for a defect that changes selection.
  - Pattern siblings: CPU-to-card promotion, shippable-to-capability promotion, and reversal of an erroneous timing pass.
  - Invariant: Blind evidence belongs to the candidate that correctly qualified before the set was opened.
  - Verification: Trace a corrected CPU failure that removes the need for GPU and a corrected small-model failure that displaces a larger blind winner.
  - Regression risk: Rechecking only the eventual winner misses an earlier candidate that should have advanced.
  - /fix decision: Applied — verified; amended, fix choice 4: D8's rule for a timing-only defect (every touched qualification worked through again in order; the blind result stands only for the same candidate identity)

- **[HIGH]** PR-HIGH-206: `.cursor/plans/plan-pick-model.md:166` — Verifying the wheel archive does not verify the runtime that receives a real transcript.
  - Materiality: build-affecting (costly to undo)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: The card preview introduces separately installed Python and native code into the process that handles decrypted consultations.
  - Current behaviour: D7 verifies an import location and evidence of offload. D8 checks the wheel archive. The installed module, native libraries and NVIDIA dependencies loaded from the target directory can change while the archive hash and import location still match. The product calls the supplied runtime factory. `.cursor/plans/plan-pick-model.md:149`, `:152`, `:154`, `:166` and `desktop/src/scribe_desktop/language_model.py:313`
  - Desired behaviour: Bind the alternate runtime and its required native dependencies to the actual installed files that qualification and preview load. Verify those files against the pinned distribution contents before archive access, and resolve the verified paths in the fresh preview process.
  - Pattern to follow: Closed-plan D8 executes each scratch dependency from the bytes it verified. Carry that custody guarantee to the alternate runtime. `.cursor/plans/plan-complaint-and-plan.md:230`
  - Pattern siblings: Card tuning, E, the blind read and the real preview must identify the same runtime.
  - Invariant: Only the verified local candidate and runtime receive the decrypted transcript.
  - Verification: A synthetic preview fixture with an unchanged wheel archive and a changed installed dependency must refuse before the archive reader runs.
  - Regression risk: Checking offload proves where computation occurred while leaving the identity of the executing library unverified.
  - /fix decision: Applied — verified (`language_model.py:313`); amended, fix choice 5 (the installed files must be what is pinned): D7's manifest of the installed card runtime, D8's record and the preview's check, Task 0.7, Validation

- **[MED]** PR-MED-201: `.cursor/plans/plan-pick-model.md:124` — S2 changes when a new model call may start after the deadline.
  - Materiality: build-affecting (operator's choice)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: A pick started just before 240 seconds can finish after the deadline and then launch an entire filter generation. That changes both placements and the maximum overrun of a shipping job.
  - Current behaviour: The carried measurement checks the cap before each model call and permits an in-flight call to finish. The frozen engine checks before the outer `complete`. With the wrapper, both inner generations run before it regains control. The proposed timing fixture checks when the filter ends, which does not establish whether it was allowed to start. `docs/testing/validation-harness.md:772`, `.cursor/loops/cp_lib.py:354`, `:380`, and `.cursor/plans/plan-pick-model.md:197`
  - Desired behaviour: At 0.1 either retain the physical-call deadline and give F1 the same job-clock budget, or explicitly ratify one whole pick/filter pair as the unit allowed to overrun. Carry that decision through capped scoring, E, preview and Task 1.1.
  - Pattern to follow: D4 already defines effective answers when a required filter is never sent.
  - Pattern siblings: CPU and card S2, the blind read, preview and the product job.
  - Invariant: Measurement and shipment agree on whether F1 may start after expiry.
  - Verification: Make the pick end just beyond 240 seconds and assert both the number of inner calls and the resulting answered rows.
  - Regression risk: An E assertion about final timestamps can pass while the shipping job still launches work prohibited by the carried rule.
  - /fix decision: Applied — verified (`cp_lib.py:354`, `:380`); amended, fix choice 4: D4's "the cap under S2" (the pick call with its filter is the unit in flight), Validation's fixture; put to the practitioner at Task 0.1

- **[MED]** PR-MED-202: `.cursor/plans/plan-pick-model.md:140` — The additional ceiling attempt has no bounded run-table entry.
  - Materiality: build-affecting (operator's choice)
  - Triage: Include in plan
  - Fix route: premium-only
  - Why it matters: After seeing an unread result, the executor would have to decide which shape to repeat, which instruction to use and whether the format repair is available again.
  - Current behaviour: D5 limits scored runs to three per model and nine overall. Task 0.3 also offers “once more” after an unread ceiling, including after all three scored runs, then sends a second unread result back to the same choice. The task contains a practitioner choice without its `[decision]` label. `.cursor/plans/plan-pick-model.md:136`, `:140`, `:184`, `:413`, `:427`
  - Desired behaviour: At 0.1 freeze the exact repeatable operation, whether it sits outside the nine-run allowance, the standing instruction and spent format-fix state, and the remaining choices after a second unread attempt. Label the conditional choice at 0.3.
  - Pattern to follow: D3 already puts a finite limit on retrying an individual provider call. The whole-run allowance needs its own limit.
  - Pattern siblings: Unread initial S1, unread repaired S1 and unread S2.
  - Invariant: The observed run history determines the remaining authorized attempts before another result is seen.
  - Verification: Walk S1 under 80%, repaired S1 eligible for S2, unread S2, and one unread repeat. Record the maximum run count and the final destinations.
  - Regression risk: Restarting the whole table can silently grant another format repair or another cloud trial.
  - /fix decision: Applied — verified; amended, fix choice 4: D5's one ceiling repeat and its bounds, the run count, Task 0.3's `[decision]`; put to the practitioner at Task 0.1

- **[LOW]** PR-LOW-201: `.cursor/plans/plan-pick-model.md:110` — Exact report-body parity includes per-encounter wall-clock seconds. Compare every deterministic field, retain cap and coverage outcomes, and exclude elapsed times explicitly. Compare the historical P4 figures only for fields the published row contains. `.cursor/loops/cp-measure.py:429`, `:438`, `docs/testing/validation-harness.md:796` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note on D1 (parity)

- **[LOW]** PR-LOW-202: `.cursor/plans/plan-pick-model.md:119` — Include the parsed model-predicted section key in F1’s outbound field list and fake-launcher assertion. The pick prompt supplies the number, speaker and words. The accepted pick answer supplies the key. `.cursor/loops/cp_lib.py:185`, `:215` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — D3's outbound fields name the section key in a filter row

- **[LOW]** PR-LOW-203: `.cursor/plans/plan-pick-model.md:122` — A character cut through the final response row can turn a rejected row into a valid answer by removing its disqualifying suffix. Discard a row cut mid-line and check that case in the planned overlong-reply fixture. `.cursor/loops/cp_lib.py:84`, `:210` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note on D3 (the cut)

- **[LOW]** PR-LOW-204: `.cursor/plans/plan-pick-model.md:129` — Specify an otherwise admissible, newly addable keep-out proposal in the keep/drop/missing fixture. A kept proposal refused by ownership or already held by the router adds nothing and can legitimately give D PASS. `.cursor/loops/cp_lib.py:428`, `:481`, `:716`, `:806` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note in Validation (the keep-out fixture)

- **[LOW]** PR-LOW-205: `.cursor/plans/plan-pick-model.md:156` — Name the verified input that supplies a repaired instruction’s exact text to check and preview. The repair is chosen after the helper freeze, and its digest alone cannot reconstruct it. Embedding the text in the hash-bound candidate record, or naming a verified instruction file, preserves the tool freeze. `.cursor/plans/plan-pick-model.md:111`, `:423` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — D8's candidate record holds the instructions' exact text

- **[LOW]** PR-LOW-206: `.cursor/plans/plan-pick-model.md:90` — Bar E requires 80 endpoint lines. The first four outside-in calls process 140 lines to cover those 80. The corrected approximate call-time estimate can stand. `.cursor/loops/cp_lib.py:891`, `docs/testing/validation-harness.md:784` — Materiality: record-only — Triage: Fix-now — Decision: Applied — Key Findings' speed line corrected (80 required lines, four calls over 140 lines)

- **[LOW]** PR-LOW-207: `.cursor/plans/plan-pick-model.md:452` — Task 0.12 is the sole Phase 0 task without its promised explicit destination. The phase heading already supplies the intended rule. End 0.12 with “build → 1.0, all other exits → close.” `.cursor/plans/plan-pick-model.md:413`, `:454` — Materiality: record-only — Triage: Fix-now — Decision: Applied — Task 0.12 names its next step

**/fix notes — round 2 (2026-12-03, the planning session).** All 15 applied; each landed and its siblings were reconciled in the same pass.
- Settled by a simpler design (fix choice 2): PR-HIGH-201 — the "cap-free" shortcut is gone; the processor's qualification is always an actual capped tuning run.
- Sections amended (round 3's scope): Key Findings (the External findings' speed line); Design Decisions D1 (parity), D3 (what goes out; limits), D4 (the cap under S2; the counters), D5 (a run can be interpreted; the run table; the ceiling's outcome and its one repeat), D6 (E), D7 (the admission rule; the processor run; the card manifest), D8 (the candidate record; the one read and its file states; a defect after a final read; the preview's checks); Validation / Verification; Tasks 0.1, 0.2, 0.3, 0.5, 0.7, 0.8 and 0.12.
- Two more rules are the practitioner's to confirm at Task 0.1's freeze (five in all): the filter call that may start after the cap when its pick call started before it (PR-MED-201), and the one ceiling repeat (PR-MED-202).

### Round 3 — 2026-12-03

Round status: Closed
Source: Codex plan peer-review
Materiality: 7 build-affecting / 2 leave-to-build / 0 record-only / 0 invalid (the peer's labels)
Materiality (verified by the planning session): 7 build-affecting / 2 leave-to-build / 0 record-only / 0 invalid — the peer's labels stand
Recorded by the planning session from the peer's printed block (read-only sandbox; `.cursor/loops/pm-plan-peer-r3.log`, last `### Round 3` header); escape check clean. Every finding verified against the plan and the code it names. Stop rule: not fired (7 build-affecting, lower than round 2's 8).

- **[HIGH]** PR-HIGH-301: `.cursor/plans/plan-pick-model.md:166` — The first card manifest can certify files that never came from a verified distribution.
  - Materiality: build-affecting (costly to undo)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: The preview loads this runtime into the process that handles decrypted consultation text.
  - Current behaviour: D7 records the hashes of the downloads, then takes a manifest of everything present in `C:\pm-cuda\`. A stale module or native library already there at the first snapshot can pass every later comparison. The fixture at `:227` covers a change after the snapshot. The model uses the supplied runtime factory at `desktop/src/scribe_desktop/language_model.py:313`.
  - Desired behaviour: Start with a clean target. Derive the expected importable and native files from the verified distributions, compare the installed files with those contents, and reject unexplained files before the first card import or smoke. Run that verifier from outside the target. Carry the resulting manifest through qualification, `check` and preview.
  - Pattern to follow: The closed plan establishes the expected digest independently before executing checked bytes. `.cursor/plans/plan-complaint-and-plan.md:230`
  - Pattern siblings: D7’s first smoke, capped card tuning, both E runs, the blind read and D8’s preview.
  - Invariant: Every card-runtime file trusted with a real transcript has a verified origin and matches the qualification runtime.
  - Verification: An extra importable file or changed library present **before** the first manifest must refuse before import. Retain the existing changed-after-freeze fixture.
  - Regression risk: The current fixture can pass even when the initial runtime is wrong.
  - /fix decision: Applied — verified; amended, fix choice 5 (an origin check needs the wheels' own file lists): D7's card runtime (a folder that must not exist before the install, a verifier run from outside it against each checked wheel's file list, then the manifest); Validation

- **[HIGH]** PR-HIGH-302: `.cursor/plans/plan-pick-model.md:140` — Both S2 coverage floors can pass with fewer than 80% effective answers.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: This rule decides both the ceiling outcome and whether a shipping configuration can earn the blind read.
  - Current behaviour: Take 100 asked lines, 90 valid pick answers, 80 keyed proposals and 64 filter decisions. Raw pick coverage is 90% and filter coverage is 80%, but the engine receives only 74 effective answers, comprising 10 explicit `none` answers and 64 decided proposals. Round 2 explicitly required effective coverage at `:484`. There is also a denominator mismatch on capped runs. The wrapper at `:134` sees only submitted windows, while frozen `PickResult.lines_asked` includes partitioned lines skipped or left unreached. `.cursor/loops/cp_lib.py:343`, `:354`, `:370`, `:411`
  - Desired behaviour: Freeze the numerator and denominator at 0.1. For S2, use the effective answer count over the frozen asked-line count, plus the independent decided-row floor over all keyed proposals. Define the zero-proposal case. Retain raw pick counts for diagnosis and S1’s format-repair trigger.
  - Pattern to follow: The frozen engine counts effective answers from its final answer map. `.cursor/loops/cp_lib.py:281`
  - Pattern siblings: D4 counters, D5 interpretability, D7 capped CPU and card qualification, and the fixture at `:225`.
  - Invariant: The same run yields the same coverage verdict in the driver, the report and the admission decision.
  - Verification: Add the 74-of-100 case, its existing low-filter-coverage converse, a zero-proposal run, and a capped run that answers every submitted line while reaching fewer than 80% of the frozen asked lines.
  - Regression risk: A–D can pass on the scored facts while the effective line coverage is below the agreed floor.
  - /fix decision: Applied — verified (`cp_lib.py:281-289`, `:343`, `:411`); amended, fix choice 4: D5's first floor is the engine's own answered over asked (effective answers; unreached lines count as asked), the no-proposal case defined; Validation's fixtures

- **[HIGH]** PR-HIGH-303: `.cursor/plans/plan-pick-model.md:179` — The blind-read markers do not distinguish a live run, an authorized repeat and a spent repeat.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Two scoring processes can consume the same blind set under Constraint 4.
  - Current behaviour: Start plus retry with no result matches both `:181` and `:182`. Start alone also exists throughout a healthy first run. After an interruption, ordinary `check` and the practitioner-authorized repeat see the same files. D8 names the practitioner’s decision but gives the command no distinct input for consuming it.
  - Desired behaviour: Serialize scoring for the accepted set. A live owner yields busy status. With no live owner, a valid final result replays, retry without result means spent, and start alone presents the practitioner’s choice. Only a distinct repeat action bound to the recorded decision, candidate and set may create the retry marker. With no markers, the first read may start.
  - Pattern to follow: Keep D8’s exclusive marker creation and Task 0.8’s two `[decision]` points.
  - Pattern siblings: First `check`, ordinary re-invocation, authorized repeat, interrupted repeat and fresh-set routing.
  - Invariant: Each reachable state permits at most one scoring action, and ordinary inspection cannot consume the repeat.
  - Verification: Walk all six requested states. Also invoke a second `check` while the first owns the run. Assert the model-call count for inspection, replay and repeat.
  - Regression risk: Giving the retry marker precedence fixes the overlapping predicates but still permits a second process to mistake a live run for an interrupted one.
  - /fix decision: Applied — verified; settled by fix choice 2 (a simpler design): no repeat on the same set, so `check` has three states and a second process can never score (D8; Task 0.8; Task 0.1's point reworded)

- **[HIGH]** PR-HIGH-304: `.cursor/plans/plan-pick-model.md:177` — A partially written result can become the permanent blind verdict.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: The practitioner can lose the one completed reading and both permitted recovery paths.
  - Current behaviour: `check` writes the result, closes it, then displays it. A normal exclusive create makes the final filename visible before the last byte is written. An interruption during that write leaves a file that `:180` declares final and `:183` preserves.
  - Desired behaviour: Assemble the complete report privately, validate its completeness and bindings, then durably publish it under the final name in one operation that cannot replace an existing result. Display only the published result.
  - Pattern to follow: D8 already correctly treats an interrupted display as replay of a completed read.
  - Pattern siblings: Finalization of the first attempt and of the authorized repeat.
  - Invariant: Presence of a valid final result means the complete report is available for replay.
  - Verification: Interrupt during private writing, immediately after publication, and halfway through display. The first follows the applicable interruption rule. The latter two reproduce the full report with zero model calls.
  - Regression risk: Testing only before scoring and after display misses the interval in which the final filename exists but the report is incomplete.
  - /fix decision: Applied — verified; amended, fix choice 4: D8's result is written privately, checked, then published by a rename that cannot replace; only a published result is shown; Validation

- **[HIGH]** PR-HIGH-305: `.cursor/plans/plan-pick-model.md:185` — A timing repair that preserves the winner leaves the preview bound to obsolete evidence.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: D8 can correctly retain a blind score after requalification yet leave no verifiable route from that score to preview.
  - Current behaviour: Line `:185` retires the verdict when a defect could change who earned the read. Line `:186` retains it when rechecking timing gives the same identity. A repair in a pinned helper also changes its hash, and the new timing reports have new hashes. The original candidate record still names the old evidence at `:172–174`. Replacing that record breaks the final result’s binding at `:178`. Keeping it can make the preview refuse at `:191`.
  - Desired behaviour: Give the timing-only exception explicit precedence when the defect could not affect blind scores, cap coverage or call order. Preserve the original candidate record and final result. Link corrected helper and report hashes to that record through separately verified requalification evidence for preview. A changed winner or potentially changed blind score follows the spent-set rule, with the fresh-set choice marked `[decision]`.
  - Pattern to follow: The closed plan’s Constraint 3 preserves historical check evidence under its original hashes and distinguishes an E-only defect from a cap or ordering defect. `.cursor/plans/plan-complaint-and-plan.md:256`
  - Pattern siblings: Same-device requalification, CPU displacing card, and a shippable candidate displacing a capability candidate.
  - Invariant: The retained blind score belongs to the originally read candidate, and the preview can verify the corrected evidence that still qualifies it.
  - Verification: Change a pinned helper in a timing-only fixture. Walk both the same-winner and changed-winner outcomes. Also check a cap defect that preserves the winner but could change blind answers.
  - Regression risk: Comparing candidate identity alone neither repairs the evidence chain nor establishes that the scored work was unaffected.
  - /fix decision: Applied — verified; settled by fix choice 2: the timing-only exception is not carried; one rule for a defect after a final read (D8)

- **[MED]** PR-MED-301: `.cursor/plans/plan-pick-model.md:133` — The cap proposal names a later start boundary than the frozen engine uses.
  - Materiality: build-affecting (operator's choice)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Task 0.1 asks the practitioner to approve a condition that capped scoring and the eventual product can implement differently.
  - Current behaviour: The engine checks elapsed time before fitting a chunk, then counts tokens and fits the prompt before calling `complete`. A chunk can start at 239 seconds, finish fitting at 241, and start both physical model calls after the deadline. The current proposal and fixture cover a pick that **starts** before the deadline and ends after it. `.cursor/loops/cp_lib.py:354`, `:365`, `:380`, `:388`
  - Desired behaviour: At 0.1 describe the frozen unit precisely. A chunk admitted before expiry may finish fitting, picking and filtering. Keep bar E’s separate requirement that each effective endpoint answer arrives by 240 seconds.
  - Pattern to follow: `timing_verdict` uses the outer call’s recorded completion time. `.cursor/loops/cp_lib.py:403`, `:894`
  - Pattern siblings: D4, D6, the fixtures at `:222–224`, Task 0.1’s proposal at `:586`, preview and Task 1.1.
  - Invariant: The practitioner approves the same deadline boundary used in measurement and shipment.
  - Verification: Make fitting cross 240 seconds before the pick begins. Check that the admitted pair completes, the next chunk does not start, and a required endpoint completed late fails E.
  - Regression risk: Phase 1 could enforce a fresh clock check immediately before generation while appearing to follow the approved wording.
  - /fix decision: Applied — verified (`cp_lib.py:354-388`); amended, fix choice 4: D4's "the cap under S2" names the engine's own boundary (a chunk admitted before its fitting runs to its end); Validation's fixture; Task 0.1's point reworded

- **[MED]** PR-MED-302: `.cursor/plans/plan-pick-model.md:172` — The qualifying evidence cannot establish that the two E runs started an hour apart.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: fix-on-fast
  - Why it matters: The separation is a precondition for authoring the blind set. Discovering a too-close pair after the read can change which candidate earned it.
  - Current behaviour: D7 requires the separation at `:163`. Task 0.2’s report fields at `:590` and Task 0.7’s evidence at `:608` require verdicts and elapsed seconds, with no run-start instants. Two passing report hashes cannot establish the interval. The frozen timing output likewise reports endpoint and job seconds. `.cursor/loops/cp-measure.py:730`
  - Desired behaviour: Record the start instant and candidate configuration in each timing report. Verify two distinct qualifying runs with starts at least 3,600 seconds apart before freezing the shippable candidate.
  - Pattern to follow: The published bar E record includes both start times. `docs/testing/validation-harness.md:816`
  - Pattern siblings: CPU and card timing pairs, Task 0.7’s candidate freeze and D8’s evidence check.
  - Invariant: The stored evidence independently establishes every pre-blind admission condition.
  - Verification: Reject a duplicated report and two passes 3,599 seconds apart. Accept two distinct passes on the same configuration exactly 3,600 seconds apart.
  - Regression risk: A check for two PASS hashes alone can spend the blind set prematurely.
  - /fix decision: Applied — verified (`cp-measure.py:730-735`); amended, fix choice 4: D7 (each timing report records its start and configuration; the freeze checks two different reports 3,600 s apart), Task 0.2's header, Validation

- **[LOW]** PR-LOW-301: `.cursor/plans/plan-pick-model.md:111` — Limit parity to the common deterministic report fields. Task 0.2 adds a driver header and counters at `:590` that the frozen CLI does not emit. Verify the added fields separately and retain the historical comparison for published fields only. `.cursor/loops/cp-measure.py:696`, `:704`, `:754` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note on D1 (parity) extended

- **[LOW]** PR-LOW-302: `.cursor/plans/plan-pick-model.md:127` — Align D4 with the corrected outbound-field list at `:120`. The number, speaker and words come from the pick prompt. The section key comes from the parsed pick answer for that number. The fake-launcher fixture can assert both sources. `.cursor/loops/cp_lib.py:189`, `:215`, `:220` — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — D4's filter row names where each field comes from

**/fix notes — round 3 (2026-12-03, the planning session).** All 9 applied; each landed and its siblings were reconciled in the same pass.
- Settled by simpler designs (fix choice 2): PR-HIGH-303 — a cut-off blind read spends the set and is never repeated on it, which removes the retry file and its states (round 2's proposal of one repeat is withdrawn; the choice at Task 0.1 is now a fresh set or stop). PR-HIGH-305 — the timing-only exception after a final read is not carried, so one rule covers every defect in what the candidate record pins.
- Sections amended (round 4's scope): Design Decisions D1 (the parity build note), D4 (the filter row's fields; the cap under S2), D5 (a run can be interpreted), D7 (the admission rule's timing evidence; the card runtime), D8 (the one read: its two files and three states, a cut-off read, a defect after a final read); Validation / Verification; Tasks 0.1, 0.2 and 0.8.

### Round 4 — 2026-12-03

Round status: Closed
Source: Codex plan peer-review
Materiality: 3 build-affecting / 1 leave-to-build / 0 record-only / 0 invalid (the peer's labels)
Materiality (verified by the planning session): 2 build-affecting / 2 leave-to-build / 0 record-only / 0 invalid — the peer's labels were 3 / 1 / 0 / 0; PR-HIGH-402 re-labelled leave-to-build, its evidence on the finding
Recorded by the planning session from the peer's printed block (read-only sandbox; `.cursor/loops/pm-plan-peer-r4.log`, last `### Round 4` header); escape check clean. Every finding verified against the plan and the code it names. Stop rule: not fired (2 build-affecting, under the floor of 5).

- **[HIGH]** PR-HIGH-401: `.cursor/plans/plan-pick-model.md:191` — A defect in an earlier candidate’s disqualification can leave the wrong blind verdict usable.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: A capability candidate can reach the hardware exit because the smaller candidate failed a timing run. If that failure was invalid, the blind read may belong to the wrong candidate.
  - Current behaviour: D8 limits invalidation to defects in what the winner’s record pins. A capability record pins its own capability report at `:177`. It need not pin the smaller candidate’s failed timing report. Discovering that the failed run was interrupted would affect which candidate earned the read even if every hash in the winning record still verifies. The carried rule explicitly covers which attempt could advance or win. `.cursor/plans/plan-complaint-and-plan.md:256`
  - Desired behaviour: Apply the existing fresh-set-or-stop rule whenever a defect in qualifying **or disqualifying** evidence could change who earned the read. The earlier reports can stay on Task 0.7. Their inclusion in the winner’s manifest need not determine whether the verdict stands.
  - Pattern to follow: Task 0.7 records every run and freezes the first candidate that qualifies. `.cursor/plans/plan-pick-model.md:726`
  - Pattern siblings: A failed processor run followed by card qualification, and a failed smaller candidate followed by a capability candidate.
  - Invariant: A blind verdict supports an exit only while the evidence establishing which candidate earned the read remains valid.
  - Verification: Walk a capability winner whose own record verifies, then invalidate the smaller candidate’s decisive failed timing run. Preview and the hardware exit must wait for the practitioner’s fresh-set-or-stop decision.
  - Regression risk: Checking only a changed hash in the winning record misses this case.
  - /fix decision: Applied — verified; amended, fix choice 4: D8's rule for a defect after a final read now covers the evidence that ruled an earlier candidate out, whether or not the winning record pins it

- **[HIGH]** PR-HIGH-402: `.cursor/plans/plan-pick-model.md:184` — The start marker can become visible before the spend survives a machine interruption.
  - Materiality: build-affecting (costly to undo — the plan's constraint)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Constraint 4 allows one scoring of a blind set. Losing the start marker after scoring begins makes the same record and set eligible again.
  - Current behaviour: Exclusive creation settles which live process owns the read. D8 permits the first model call as soon as that create succeeds. If the machine loses power before the file creation reaches durable storage, recovery can take the “no start file” branch at `:187`. The interruption fixtures at `:231` begin during result writing and do not exercise that boundary.
  - Desired behaviour: Make durable recording of the spend a precondition of the first model call. If the storage operation cannot confirm that boundary, end the invocation before scoring. Apply the same publication discipline before displaying the final result so a displayed verdict remains replayable.
  - Pattern to follow: D8 already delays display until after private validation and publication. Put the corresponding persistence boundary before scoring.
  - Pattern siblings: First scoring, restart after machine interruption and replay after publication.
  - Invariant: Once any scoring call starts, recovery for that record and set can never return to “read may begin.”
  - Verification: Model a storage operation that acknowledges exclusive creation before confirming persistence. Assert zero model calls until persistence succeeds. Recover after the first call and verify that a second `check` makes zero calls.
  - Regression risk: Concurrent-process and process-termination tests can both pass while restart after power loss still admits a second read.
  - /fix decision: Applied — re-labelled leave-to-build by the planning session (the peer: build-affecting), fix choice 3. Evidence: the gap is the instant between the start file's creation and its reaching the disk, against a first model call of tens of seconds; a read cut off there has shown nothing (D8), so a second read would still be unseen; the fix is one flush the build's code reviews cover, and it is neither costly to undo nor the practitioner's choice. Build note under D8's start file

- **[MED]** PR-MED-401: `.cursor/plans/plan-pick-model.md:170` — The wheel-origin check rejects a legitimate card installation.
  - Materiality: build-affecting (wrong build)
  - Triage: Fix-now
  - Fix route: premium-only
  - Why it matters: Task 0.2 can freeze a verifier that passes every listed fixture. The first genuine install occurs at Task 0.7, where a refusal can close the card route and change which candidate advances.
  - Current behaviour: D7 requires every installed file to have a matching path and listed hash in a checked wheel. A wheel’s `.dist-info/RECORD` has no listed digest for itself. An ordinary pip installation also writes `INSTALLER` and rewrites `RECORD`. Disabling bytecode at `:169` leaves these differences. Validation at `:234` lists rejection cases only.
  - Desired behaviour: Define the runtime tree the verifier accepts. One workable approach is to stage the required Python and native runtime files directly from the hash-checked wheels, with explicit destination paths. Derive the expected contents from those archives, require every expected file, reject additions and keep installer-generated metadata outside the runtime tree.
  - Pattern to follow: D7’s verifier runs outside the target before the first import. The verified tree can still supply the runtime through the existing factory seam. `desktop/src/scribe_desktop/language_model.py:313`
  - Pattern siblings: First card smoke, capped qualification, both timing runs, blind read and preview.
  - Invariant: A correctly prepared runtime passes before first import, and every runtime file subsequently loaded has a checked origin.
  - Verification: Add a passing fixture built from a structurally valid mock wheel whose `RECORD` omits its own digest. Exercise the same preparation path the practitioner will use, then verify rejection of a missing, extra or altered runtime file.
  - Regression risk: Relaxing the check to trust the first installed snapshot would reopen PR-HIGH-301.
  - /fix decision: Applied — verified (a wheel's own file list carries no hash for itself, and an installer writes files no download lists); amended, fix choice 2 (a simpler design): the card runtime is staged by unpacking the checked wheels, so the expected tree is exactly their contents (D7; Constraint 9; Task 0.7; Validation's passing fixture)

- **[LOW]** PR-LOW-401: `.cursor/plans/plan-pick-model.md:133` — Specify that only the fitted prefix of an admitted chunk finishes after the deadline. A split remainder returns to the queue for its own cap check, and a line that cannot fit alone produces no pick call. The frozen engine already enforces both cases at `.cursor/loops/cp_lib.py:354` and `:367–380`. Bar E’s verdict stands as written. — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note on D4 (the cap under S2)

**/fix notes — round 4 (2026-12-03, the planning session).** All 4 applied; each landed and its siblings were reconciled in the same pass.
- Settled by a simpler design (fix choice 2): PR-MED-401 — the card runtime is unpacked from the checked wheels by the driver, not installed, so nothing in its folder lacks a listed origin.
- Sections amended (round 5's scope): Design Decisions D4 (the build note under "the cap under S2"), D7 (the graphics card; the card runtime), D8 (the start file's build note; a defect found after a final read; the preview's manifest wording); Critical Constraint 9; Validation / Verification (the card runtime fixture); Task 0.7.

### Round 5 — 2026-12-03

Round status: Closed
Source: Codex plan peer-review
Materiality: 0 build-affecting / 1 leave-to-build / 0 record-only / 0 invalid (the peer's labels)
Materiality (verified by the planning session): 0 build-affecting / 1 leave-to-build / 0 record-only / 0 invalid — the peer's labels stand
Recorded by the planning session from the peer's printed block (read-only sandbox; `.cursor/loops/pm-plan-peer-r5.log`, last `### Round 5` header); escape check clean. **Converged:** no new build-affecting finding at round 5 of 5.

- **[LOW]** PR-LOW-501: `.cursor/plans/plan-pick-model.md:237` — Exercise two mock wheels sharing one Windows destination. Identical bytes satisfy both archive entries. Different bytes must cause refusal before import in either staging order. This checks D7’s every-file rule at `:172` against a verifier that accidentally keeps only the last digest for a path. — Materiality: leave-to-build — Triage: Fix-now — Decision: Applied — build note in Validation (the card runtime fixture)

**/fix notes — round 5 (2026-12-03, the planning session).** The one finding applied as a build note (Validation / Verification, the card runtime fixture); landed, no sibling to reconcile. The pass ends converged: build-affecting findings by round 12, 8, 7, 2, 0.

### Round 6 — 2026-12-03 — `/review-loop` round 1 of 3 over Task 0.2's scratch (`pm_lib.py`, `pm_ceiling.py`, `pm-measure.py`)

Round status: Closed
Source: Claude Code
Scope: the three scratch files against D1–D8, the Critical Constraints, Validation / Verification and Task 0.2, read as code that decides a measurement (what could change a number, admit a run it should refuse, read the blind set twice, send anything but the tuning set to the cloud, let model text reach a report, or load a card runtime file with no checked origin). Executor leg pmx1c; the composer's self-check and parity runs (Task 0.2's pmx1c Recorded block) were made at the bytes before this round.
Finding verification: 9 candidates; 2 dropped (the ceiling's multi-line `--system-prompt` argument reaching the CLI changed — P4 and F1 hold no double quote or backslash, and the frozen argument list passes them through `CreateProcess` unshelled; the CLI's own `CLAUDE.md` memory under `--setting-sources ""` — not checkable without a run, and it carries no patient data); 0 downgraded
Executor judgment: the three files follow D1–D8; no premium-only route needed.
Structural quality: no change asked; `pm-measure.py` is long, but its self-check groups map one to one to the Validation list.
Post-fix regression: n/a (the first code round).
Missed-issue pass: re-read `pm_ceiling.py` whole (the launcher, the stream parser, the cut, the retry), `pm_lib.FilteringModel.complete` and `interpret` against D4–D5, `cmd_freeze` / `freeze_refusal` / `record_refusal` against D7–D8, and the installed runtime's `llama_cpp/_ctypes_extensions.py` load path; result: MED-001 and LOW-005 / LOW-006 found by it; nothing in the capped S1 path on the shipped model changes a number.

- **[MED]** MED-001: `.cursor/loops/pm_lib.py` `preload_order` / `import_card_runtime` — the card runtime's own native libraries load with the legacy DLL search, so a dependency can come from a folder with no checked origin
  - Triage: Fix-now
  - Fix route: fix-on-fast
  - Why it matters: D7 requires every file the card runtime loads to have a checked origin, and its build note says the native libraries are loaded by absolute path. The installed runtime loads `llama.dll` and `ggml.dll` itself with `ctypes.CDLL(path, winmode=0)` (`.venv/Lib/site-packages/llama_cpp/_ctypes_extensions.py:69`, `:102`), and its implicit dependencies (`ggml-base.dll`, `ggml-cpu.dll`, and on the card wheel `ggml-cuda.dll`) are then resolved by the legacy search order: the interpreter's folder, the system folders, the working folder (the repository root), then `PATH`, before `llama_cpp/lib/`. A same-named DLL in any of those would load unchecked, and a card timing or the blind read would run on it.
  - Current behaviour: only the `nvidia/*/bin/*.dll` files are preloaded by absolute path.
  - Desired behaviour: after the NVIDIA libraries, every `.dll` directly in `llama_cpp/lib/` of the manifest is loaded by absolute path, by name, with ctypes' default flags (dependencies from the library's own folder, the system folders and added DLL folders only), before `llama_cpp` is imported; every later dependency then resolves to a module already loaded (Windows reuses a loaded module of the same name).
  - Pattern to follow: the existing NVIDIA preload loop in `import_card_runtime` (unchanged; only `preload_order`'s list grows).
  - Pattern siblings: the one card import path (`import_card_runtime`, reached by `build_local` on the card, hence `cmd_tune`, `cmd_timing`, `cmd_premise`, `cmd_card_smoke`, `model_from_record`). Searched `WinDLL|CDLL|LoadLibrary|add_dll_directory` across the three files: the one loader only.
  - Invariant: every native library the card runtime's import loads from the card folder has been loaded by absolute path from the manifest-checked folder before `import llama_cpp` runs.
  - Verification: the card group of `--self-check` (its fixture holds `llama_cpp/lib/llama.dll`): the loaded list is the three NVIDIA libraries then `llama.dll`, all absolute; the composer's run.
  - Regression risk: the card smoke (Task 0.7) is the first real load; a runtime DLL whose own dependency is outside its folder and not yet loaded would now fail at the preload rather than at the import — a refusal, not a wrong number.
  - /fix decision: Applied
  - /fix notes: `pm_lib.py`: `RUNTIME_LIB_DIR`; `preload_order` returns the NVIDIA list then the runtime's own DLLs; `import_card_runtime`'s docstring and the loader's comment state the flags. `pm-measure.py` `_check_card`: the expected loaded list gains `llama.dll`. Siblings: none beyond the one loader. Verified by re-reading; the self-check is the composer's (no Python in this leg).
  - /fix date: 2026-12-03
  - /fix applied by: Claude Code
- **[LOW]** LOW-001: `.cursor/loops/pm-measure.py` `run_check` — a replay or a cut-off refusal opened and read the blind set again before reading its state; the state now comes from the record's hash and `--expect` (the set opens only under `--expect`), and the set opens only on a fresh read — Triage: Fix-now — Decision: Applied (the state first, then `open_fixed_set`, then a belt-and-braces hash equality; the self-check's replay and cut-off cases unchanged; applied by: Claude Code)
- **[LOW]** LOW-002: `.cursor/loops/pm-measure.py` `cmd_check` — `check` refused the spent set by folder only, so a byte copy elsewhere could be read as a blind check; it now also refuses `--expect` equal to the spent set's hash — Triage: Fix-now — Decision: Applied (applied by: Claude Code)
- **[LOW]** LOW-003: `.cursor/loops/pm-measure.py` `freeze_refusal` / `cmd_freeze` — a report of another command (`check`, `compare`, `ceiling`) with the same identity was ignored rather than refused, and a capability record took its evidence hash from the first report given; reports must now be tuning or timing runs, and the capability evidence is the tuning report's hash — Triage: Fix-now — Decision: Applied (applied by: Claude Code)
- **[LOW]** LOW-004: `.cursor/loops/pm-measure.py` `run_check` — the one read's report header said "Models file SHA-256: none (shipped)" for a model that is not the shipped one; it now says the model entry is the candidate record's — Triage: Fix-now — Decision: Applied (only `run_check`'s argument changed; `header_lines` untouched; applied by: Claude Code)
- **[LOW]** LOW-005: `.cursor/loops/pm_lib.py` `eligibility_problems` — D2's "one GGUF file" was not enforced: a split model's first part (`…-00001-of-00003.gguf`) passed, and its other parts would load beside it with no size or hash check; a split-part name is now a `file` problem — Triage: Fix-now — Decision: Applied (a registry self-check line added; applied by: Claude Code)
- **[LOW]** LOW-006: `.cursor/loops/pm-measure.py` `model_from_record` — the blind read built the record's model entry without checking that its size and SHA-256 are the identity's (the file the evidence ran); it now refuses a difference — Triage: Fix-now — Decision: Applied (applied by: Claude Code)

Fix-delta self-check: PASS — re-read 9 applied hunks across 2 files (`pm_lib.py`: `_SPLIT_PART`, `eligibility_problems`, `preload_order`, the import docstring and loader comment; `pm-measure.py`: `run_check`, `cmd_check`, `freeze_refusal`, `cmd_freeze`, `model_from_record`, and the two self-check lines); no exit path of the capped S1 run on the shipped model touched by a finding's fix.
Also in this leg (Task 0.2's own step, not a finding): `RECORDED_CONFIG_DIGEST` and `RECORDED_F1_SHA256` written into `pm-measure.py` with the composer's `values` output, `f1_refusal` refusing a differing `--filter-sha256` as `config_digest_refusal` already did, and the ceiling's usage line no longer listing `--config-digest` as needed. `config_digest_refusal` runs on the capped S1 path (`_local_setup`), so the parity runs are owed again (Handoff Note).

### Round 7 — 2026-12-03 — `/review-loop` round 2 of 3 over Task 0.2's scratch

Round status: Closed
Source: Claude Code
Scope: round 6's applied hunks and the recorded values (post-fix regression), then the three files again under round 6's scope.
Finding verification: 4 candidates; 2 dropped (the constructor's own smoke completion before the start file — a fixed harmless prompt that reads nothing of the set, so not a model call on the set in D8's sense; a 40-line premise chunk not fitted by the engine's `_fit` — tk-01's first 40 lines and P4 fit 4096 tokens by a wide margin, and a call that raised is reported by type); 0 downgraded
Post-fix regression: re-read each round 6 hunk against its callers and the self-check: `run_check`'s state first (the self-check's replay and four cut-off cases unchanged), `cmd_check`'s spent hash, `freeze_refusal`'s command rule (a capability record can now hold only its one tuning report), `model_from_record`'s identity equality (`identity()` always writes `model_size` and `model_sha256`), `preload_order` (the fixture's list is cudart, cublasLt, cublas, then `llama.dll`), the split-part pattern (the eligible fixture name does not match it), and the recorded values (`_check_ceiling` passes the actual digest, equal to the recorded one; `_check_config_digest` takes its recorded branch); none regressed.
Round classification: LOW-001 ⚡ (the recorded F1 branch written this leg had no self-check line); LOW-002 🆕.
Missed-issue pass: re-read `CheckFiles` whole, `cmd_timing`, `cmd_premise` and `run_ceiling` against D7, D2 and D3; result: LOW-002 found by it; nothing else.

- **[LOW]** LOW-001: `.cursor/loops/pm-measure.py` `_check_wrapper` — with `RECORDED_F1_SHA256` written, nothing in `--self-check` showed that `pm_lib`'s F1 text still hashes to it or that `f1_refusal` refuses a differing `--filter-sha256`; four lines now pin both (they hold when no hash is recorded) — Triage: Fix-now — Decision: Applied (applied by: Claude Code)
- **[LOW]** LOW-002: `.cursor/loops/pm_lib.py` `CheckFiles.state` — a published result whose start file had gone read as `fresh`, so `check` would score the set again before its publish failed; a published result is now `final` whatever else is there, and a start file alone `cut_off` — Triage: Fix-now — Decision: Applied (D8's three states unchanged where both files obey "never replaced or deleted"; applied by: Claude Code)

Fix-delta self-check: PASS — re-read 2 applied hunks across 2 files (`CheckFiles.state`, `_check_wrapper`'s four F1 lines); neither is on the capped S1 path.
Converged: no CRIT, HIGH or MED at round 2 of 3.

### Round 8 — 2026-12-03

Source: Codex — codex gpt-6.2-astra high — Task 0.2 scratch tooling peer review (stage-1.p1, peer round 1)  
Status: Closed (5 applied, 6 accepted; 0 pending)

Scope:

- job 1: checked the three frozen-file pins, P4 pin, set opening, config digest, encounter runners and renderer. The driver executes the frozen bytes it hashes. The capped path calls the frozen runner, and the uncapped twin changes only the time limit in the scoring call. The composer’s pre-review parity pair matched on all 50 clock-free lines. Final-byte parity is pending. The config has a separate read-consistency issue.
- job 2: checked registry parsing against the product constructor. The registry checks the licence, size class, Q4 naming and split-file suffix. The constructor checks size and SHA-256 before loading the model. The wrapper supplies the repository, filename and device identity. The offline guards precede local construction. Windows filename containment has one gap.
- job 3: checked the ceiling entry point, frozen tuning snapshot, system and user text, CLI arguments, reply cut and retry. The scored CLI path takes its user rows from the hash-checked tuning set. It sends them on standard input, replaces the system prompt, disables tools and session persistence, and retries a failed 300-second call once. The format-fix input and scored response validation have separate defects.
- job 4: checked F1’s recorded hash, call-local numbering, prompt fitting, parser and cap ownership. An undecided filter row is omitted from the effective reply and cannot earn an answer or an addition. An admitted chunk completes its filter. A raising pick call is missing from two wrapper counters.
- job 5: checked both 80% floors, the transport-failure veto, rows 1–5, the format-fix trigger, run limits, ceiling outcomes and candidate order. The per-run arithmetic uses the engine’s effective counts. The freeze can accept a run reached outside the confirmed table.
- job 6: checked capped tuning and the two passing timing reports on one identity, wheel staging, manifest verification and native preload order. The staging directory must be new, and the listed DLLs are passed to the loader by absolute path. The Python package origin check happens after import. Whole-second timestamps also weaken the 3,600-second boundary.
- job 7: checked record verification, exclusive start creation and flush, private result checking, no-replace hard-link publication, replay and spent-set comparison. Concurrent launches for the same record and set cannot both score. A different record can reopen the same blind set, and replay can display a result after its final flush failed. `compare` uses the fixed spent-set hash and its own state files.
- job 8: checked raw-output callbacks, CLI dispatch, report fields and failure output. Raw completions go to the foreground tuning paths. `check` and `compare` expose no verbose option. I found no direct logger call in the three new files. An interrupted blind run can disclose how far scoring progressed.
- job 9: checked the ten self-check groups against the production paths. The model, launcher and card-import fixtures use fakes. The composer reports `PASS (10 groups)` at the current bytes. The ceiling argument assertion shares its implementation with the code under test, and the freeze fixtures exercise the timing helper without exercising candidate selection end to end.

Findings:

- **PR-HIGH-801** (HIGH, cloud input custody, `.cursor/loops/pm_lib.py:303`): A format-fix file can change P4’s selection rules or send unrelated text as the ceiling system prompt. Keeping the two definition lines is sufficient to pass validation even if the file removes the small-talk rule or includes working notes. The caller-supplied hash verifies those same bytes. - Evidence: `if text.split("\n").count(definition) != 1:` is the content check. The driver then uses `pick = Instructions("format-fix", text, None)` at `.cursor/loops/pm-measure.py:316`. Recommendation: Fix-now - Construct the repair from frozen P4 and restrict edits to the answer-format and worked-example fields. Bind the approved per-model repair hash before a cloud call.
- **PR-HIGH-802** (HIGH, candidate selection, `.cursor/loops/pm-measure.py:1007`): A passing S2 run can freeze a candidate even when its standing S1 failed A and D5 therefore required the model to stop. A shippable freeze also accepts capped evidence without the uncapped capability run that first makes the model a candidate. The individual reports cannot establish the one-fix limit, three runs per model, nine overall, ceiling outcome or candidate order. - Evidence: `if len(tunes) != 1:` requires just the final tuning report. Lines 1017–1020 then admit a fits-card entry using the cap and timing reports. Recommendation: Fix-now - Bind the ordered capability reports and standing instruction to the freeze. Check the D5 transitions, limits and candidate priority before accepting D7 evidence, with a fake case where S1 fails A and S2 passes.
- **PR-MED-801** (MED, cloud measurement identity, `.cursor/loops/pm_ceiling.py:259`): A scored call accepts a successful nonempty result even if the CLI reports another model, multiple turns or tool use. Its answers are then credited to the requested model. The separate smoke verifies an earlier call and cannot establish which model answered this one. - Evidence: `if not report.result_seen or report.is_error or not report.result or not report.result.strip():` is followed by `return report.result`. The reported identity at line 235 uses `self.model`. Recommendation: Fix-now - Validate the resolved model, turn count and tool settings on each scored response. Route a mismatch through the existing retry and transport-failure handling.
- **PR-MED-802** (MED, card runtime provenance, `.cursor/loops/pm_lib.py:1152`): A manifest built from an incomplete wheel list can pass tree verification without containing the Python runtime package. Ordinary import resolution can then initialize the repository environment’s installed `llama_cpp` before the location check rejects it. A refused score still leaves an unchecked runtime imported. - Evidence: `import llama_cpp` at line 1152 precedes `if not module_file.lower().startswith(root.lower()):` at line 1159. Recommendation: Fix-now - Require the package entry point in the checked manifest and resolve its import origin inside the staged folder before executing the module. Exercise an incomplete wheel set with a fake importer that must remain uncalled.
- **PR-MED-803** (MED, blind-set custody, `.cursor/loops/pm-measure.py:1152`): The same blind set can be scored again under a different candidate record. This matters after D8 invalidates a final read and the candidate is requalified. Selecting the previous blind folder and its correct hash creates fresh state for the new record, even though the decision requires a fresh set. The fixed spent-hash check covers only the original comparison set. - Evidence: `files = pm.CheckFiles(folder, record_sha256, expect, prefix=prefix)` keys the start marker on both hashes. The spent-hash refusal at line 1203 checks `expect == SPENT_CHECK_SHA256`. Recommendation: Fix-now - Claim the blind set hash exclusively across candidate records. Keep the record hash in that claim so the original record can replay its result and a different record is refused before scoring.
- **PR-MED-804** (MED, blind result durability, `.cursor/loops/pm_lib.py:881`): If the final flush fails, the first invocation reports publication failure, but the result name already exists. The next invocation classifies it as final and displays it without retrying the required flush. - Evidence: `self.link(private, self.result)` at line 871 precedes `self.fsync(fd)` at line 881. Replay calls `text = files.read_checked()` at `.cursor/loops/pm-measure.py:1155`. Recommendation: Fix-now - Require a successful flush of the published file before every display, including replay. Inject a failure specifically at the post-publication flush and verify that scoring remains spent.
- **PR-MED-805** (MED, self-check coverage, `.cursor/loops/pm-measure.py:1787`): The ceiling argument test cannot detect removal of a custody flag such as session persistence protection. Its expected list comes from the same builder that created the actual list, and the fake CLI reports the clean settings independently of those flags. - Evidence: `_expect(argv == ceiling.build_argv(exe, "claude-fable-5-2", sc.p4), "ceiling: the frozen argument list")`. Recommendation: Fix-now - Assert the literal recorded argument sequence independently, along with the 300-second timeout and the separation of standard input from arguments.
- **PR-LOW-801** (LOW, config identity, `.cursor/loops/pm-measure.py:260`): The digest can describe different config bytes from those used for scoring. If a temporary config is restored between parsing and hashing, the recorded digest passes while the in-memory config still contains the temporary values. - Evidence: `config = load_note_config(CONFIG_DIR)` at line 251 precedes the independent read `digest = sc.pm.config_digest(sc.lib, CONFIG_DIR)` at line 260. Recommendation: Fix-now - Parse and hash the same config snapshot, following the frozen set reader’s existing pattern.
- **PR-LOW-802** (LOW, Windows model path, `.cursor/loops/pm_lib.py:217`): The registry’s separator checks accept a Windows drive-qualified relative filename. Joining it to the model root on a different drive does not confine the resulting path to that root. The size and SHA checks still apply to the file opened. - Evidence: `return MODELS_ROOT / entry.file_name` follows the filename checks at lines 148–157, which test slash, backslash and leading dot but do not reject a drive component. Recommendation: Fix-now - Require a single unqualified Windows basename and verify that the resolved parent is the configured model root.
- **PR-LOW-803** (LOW, measurement counters, `.cursor/loops/pm_lib.py:491`): A pick call that raises contributes zero wrapper calls and zero wrapper lines asked, although the engine counts the attempted call. A report for a failing model therefore understates the work attempted. - Evidence: `raw: str = self.inner.complete(` precedes `counts.pick_calls += 1` and `counts.pick_lines_asked += len(rows)` at lines 494–495. Recommendation: Fix-now - Count the attempt and its rows before calling the inner model. Add a raising-pick fixture alongside the raising-filter fixture.
- **PR-LOW-804** (LOW, timing admission and blind output, `.cursor/loops/pm-measure.py:760`): Two starts just under an hour apart can pass admission because each start is rounded down independently. Separately, the shared scoring failure path includes the current encounter ID, so a blind run that aborts before publication reveals which encounter it reached. - Evidence: `started_epoch = int(time.time())` supplies the timing comparison. `raise Refused(f"{script.encounter_id}: the run raised {failure}")` at line 501 reaches the printed refusal at line 1488. Recommendation: Fix-now - Preserve subsecond start instants for the admission comparison and test the just-under boundary. Give blind scoring failures a fixed diagnostic without the encounter ID.

Verification: 11 scoped files read, plus the peer-review skill. All 9 jobs evidenced. Static review only. The self-check and pre-review parity results are the composer’s. No files were written.

PEER-ROUND-8 RESULT: 11 findings (CRIT 0 / HIGH 2 / MED 5 / LOW 4).

#### LEG 1 verified tuples

Leg route: verify-only
Surface: the three files are scratch measurement tooling (git-ignored, never shipped), so every tuple is `surface=test-harness`, as the closed plan's code rounds labelled its `cp` scratch. Reach is read against the runs Tasks 0.3–0.10 make; an author's text, a models file or a wheel list that breaks a rule the plan states is input no step of the plan writes (rare), and is still a fix where it falls under a Critical Constraint.
- PR-HIGH-801: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — `format_fix_refusal` (`pm_lib.py:302-307`) checks only that both definition lines appear once, so a fix that also rewrites the small-talk or unsure sentence, or adds any other line, passes `resolve_instructions` (`pm-measure.py:313-316`) for `tune`, `timing`, `premise` and `ceiling` (`pm-measure.py:912`). That is weaker than D1 ("the example, the answer line" only). Cover: Constraint 5 (P4 not edited: such a fix edits P4's rules for that model) and Constraint 2 (it is the ceiling's system text). Downgraded from HIGH because the fix is the plan's own author's text, named before it runs and recorded with its hash on the task (D1), and a conforming fix runs correctly. On the plan's route no check set exists before Task 0.8 and the agent reads no real text, so foreign text needs the author to write it. Narrow fix inside D1, no plan change: refuse unless the fix equals P4 line for line except the answer line (`Answer one line for each ? number…`) and the lines from `For example:` on. — Decision: Applied (`format_fix_refusal` and `p4_format_fields`: P4 line for line except the answer line and the example rows; self-check group `format fix`; D1's build note; applied by: Claude Code, leg pmx1e)
- PR-HIGH-802: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — verified: `freeze_refusal` (`pm-measure.py:1005-1025`) reads only the one tuning report it is given (plus the two timings for a shippable candidate). It cannot see the cap-off capability run that made the candidate (D5 rows 3–4), the standing S1's A/B/D-met-C-missed state that row 4 needs before S2, or D5's order. It implements D8's evidence list exactly as written (plan line 179: "the hashes of its qualifying tuning report and both passing timing reports"). On the plan's route, D5 is applied by the composer: each run is named before it starts (Constraint 6) and the candidate list is written on Task 0.6 before any shipping run. So the tool is wrong only after a recorded mis-application of D5. Downgraded from HIGH for that reason, and because D8 already makes such a read unusable ("the candidate order … the evidence that ruled an earlier candidate out"). Cover: Constraint 4 (a blind set is scored once) and Constraint 6 (only D5's runs). **Needs a plan change:** D8's evidence list (plan line 179) and Task 0.7's freeze inputs would gain the model's cap-off capability report(s): the standing S1, and under S2 the S2 report. The freeze would check D5 rows 3–4 from them, and Task 0.6's list for order. Whether to change the plan is the composer's or practitioner's call. — Decision: Applied (plan amended on the practitioner's "Amend and fix (Recommended)": D5, D8, Tasks 0.1, 0.6, 0.7; `derive_candidates`, `candidate_list_bytes`, `is_failed_qualification`, `record_refusal`'s evidence, the `candidates` command, `candidate_refusal` in `cmd_freeze`; self-check `_check_run_table`; applied by: Claude Code, leg pmx1e)
- PR-MED-801: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `CeilingModel._attempt` (`pm_ceiling.py:256-261`) does not check `init_model`, `num_turns`, `tool_uses` or `init_tools`, which `parse_stream` already reads (`pm_ceiling.py:161-184`). D3 assigns that check to the smoke (`pm_ceiling.py:334-346`; plan line 121). With the frozen argument list (`--model` given, `--tools ""`, no settings or MCP; `pm_ceiling.py:61-78`), a scored call answered by another model, with tools, or in several turns needs the CLI to override its own flags mid-run, a failure of something depended upon. None of the four consequences. Downgraded from MED because the smoke and the frozen argument list already pin those settings. Keep-as-built option first; a narrow fix (those four fields checked per attempt, a mismatch returning None into the existing retry) is about four lines if the composer prefers.
- PR-MED-802: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `import llama_cpp` (`pm_lib.py:1150-1156`) runs before the location check (`pm_lib.py:1157-1160`). With a wheel list missing the llama-cpp-python wheel, the import falls through to the repository's own pinned, hash-installed runtime, the one every processor run uses, not an unchecked one. The check then refuses, so no score is made. `sys.dont_write_bytecode` (`pm_lib.py:1131`) means nothing is written into the environment (Constraint 7 holds). Downgraded from MED: the outcome is the correct refusal, and the situation needs a wheel list that D7 (the project's published wheel and the NVIDIA libraries) does not give.
- PR-MED-803: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — verified: the state files are named by both hashes (`pm_lib.py:808-813`). The spent-set refusal (`pm-measure.py:1203`) covers only `talk-check`. So a new record given `talk-check-2`'s folder and hash finds `fresh` and scores it (`pm-measure.py:1149-1174`). On the plan's route that needs the composer to name the old folder after D8's "fresh blind set" decision (rare). Cover: Constraint 4 (a blind set is scored once). **Needs a plan change:** D8 (plan lines 185-193) says "the state belongs to one record and one set". The peer's set-wide claim (a third file named by the set hash alone, holding the first record's hash, created exclusively before the start file) changes that rule. It must also say where D8's "a re-run on it is diagnostic only" (plan line 194) goes, which `check` would then refuse. — Decision: Applied (plan amended on the practitioner's "Amend and fix (Recommended)": D5's run count, D8's claim, states and `compare`, Tasks 0.1 and 0.8; `CheckFiles.claim` / `claimed_by` / `create_claim`, `run_check`'s claim order, `cmd_check`'s `compare SET --expect`; self-check `_check_claim` and the two flush cases; applied by: Claude Code, leg pmx1e)
- PR-MED-804: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `publish` links (`pm_lib.py:871`) before the post-link flush (`pm_lib.py:879-885`). After that flush fails, `run_check` reports "could not be published; the read is spent" (`pm-measure.py:1183-1184`). The next `check` finds `final` and displays without a flush (`pm-measure.py:1154-1160`), so it does not meet D8's build note PR-HIGH-402 ("flushed the same way before it is shown"; plan line 187) on that path. No second score is possible (no model call in `final`). The report's bytes were flushed under the private name before the link (`pm_lib.py:862-863`, the same file data), so only the new name's durability is unflushed. Downgraded from MED: it needs a failed flush (failure of a dependency), and none of the four consequences follows. Narrow fix if the composer prefers: the `final` branch re-opens the result read-write and flushes before display, refusing on failure.
- PR-MED-805: materiality=behavioral severity=low surface=test-harness reach=normal rec=Fix-now — verified: `_check_ceiling` compares each argv with `ceiling.build_argv(...)` itself (`pm-measure.py:1787`), so dropping `--no-session-persistence` or `--strict-mcp-config` from `build_argv` would still pass. The fake stream reports clean settings whatever the flags (`pm-measure.py:1709-1710`). It is a test that would stay green with the behaviour broken, protecting every ceiling call (normal; Constraint 2's custody flags). Downgraded from MED: the list is recorded verbatim on Task 0.2 (plan line 854) and, once frozen, pinned by `pm_ceiling.py`'s SHA-256. The fix: assert the literal sequence recorded on Task 0.2 (with `exe`, the model and P4 in their three places) and the launcher's `timeout == 300`. Standard input's separation is already asserted (`pm-measure.py:1789-1791`). — Decision: Applied (`_check_ceiling`: the literal argument list written out, `CALL_TIMEOUT_SECONDS == 300` and every scored call given 300 s, the user text never an argument; applied by: Claude Code, leg pmx1e)
- PR-LOW-801: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `load_note_config` (`pm-measure.py:251`) and `config_digest` (`pm-measure.py:260`) read `validation/config` separately. A different parse under a matching digest needs the folder changed and restored between two reads milliseconds apart: a second actor plus timing. No step of the plan edits `validation/config`, and Constraint 7 bars `validation/rules/`.
- PR-LOW-802: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `eligibility_problems` (`pm_lib.py:148-157`) does not refuse a drive-qualified name such as `D:model-q4.gguf`. `MODELS_ROOT / entry.file_name` (`pm_lib.py:217`) then leaves `C:\pm-models\`. Such a name needs a models file (Task 0.4) with a file name no publisher uses. The constructor still checks that file's size and SHA-256 against the entry (`pm_lib.py:272-277`), so no other bytes load.
- PR-LOW-803: materiality=behavioral severity=low surface=test-harness reach=rare why=none rec=Accept-with-record — verified: `counts.pick_calls` and `pick_lines_asked` increment after `self.inner.complete` returns (`pm_lib.py:491-495`), so a raising pick call is missing from them. They are display counters only: D5's interpretation reads the engine's `lines_asked`/`lines_answered` and the wrapper's filter rows (`pm-measure.py:593-599`), and the engine line beside them counts the call. So no verdict, floor or trigger changes. It needs a pick call that raises (a transport failure or a local error).
- PR-LOW-804: materiality=behavioral severity=low surface=test-harness reach=rare why=cover rec=Fix-now — (a) verified: `started_epoch = int(time.time())` (`pm-measure.py:760`) is floored, and `timing_evidence_refusal` compares the floored values (`pm_lib.py:664`). Two starts 3,599.x s apart can read 3,600 and be admitted. It needs the second run started within the last second below an hour (a timing coincidence). Cover: Constraint 4 (the frozen 3,600 s of D7). The fix: compare sub-second instants and pin the just-under case in the freeze self-check. — Decision (a): Applied (`cmd_timing` records `started_ns` from `time.time_ns()`; `timing_evidence_refusal` compares nanoseconds; the record's timing items carry `started_ns`; self-check: the 3,599.6 s pair whose whole seconds read 3,600, and a whole-second-only start, both refused; D7's line; applied by: Claude Code, leg pmx1e). (b) verified, a note: `score_set`'s refusal names the encounter id (`pm-measure.py:500-501`) and reaches `check`'s output. It needs an unexpected exception type from the frozen `run_encounter` (a model's own error fails its chunk inside `run_pick`). The read is then cut off and the set already spent (D8), so the id shows nothing of a read that can still count.

Decisions (notes, written now; LEG 1):
- PR-MED-801: Decision: Accepted (noted — the CLI answering a scored call on another model, with tools or in several turns despite the frozen argument list that the smoke verified).
- PR-MED-802: Decision: Accepted (noted — a card wheel list without the llama-cpp-python wheel: the repository's own runtime is imported and the location check refuses, nothing scored).
- PR-MED-804: Decision: Accepted (noted — the post-link flush of a published check result failing; the next `check` shows the already-flushed bytes without flushing the new name; no second score).
- PR-LOW-801: Decision: Accepted (noted — `validation/config` changed and restored between the parse and the digest read of one command).
- PR-LOW-802: Decision: Accepted (noted — a models file naming a drive-qualified GGUF file; its size and SHA-256 are still checked before load).
- PR-LOW-803: Decision: Accepted (noted — a pick call that raises; display counters only, every D5 figure is the engine's).
- PR-LOW-804 (b): Decision: Accepted (noted — an unexpected exception inside a blind read names the encounter reached; the read is then cut off and the set spent).

Code triage: 5 fix / 6 note / 0 invalid
Cap verdict: accept — test-harness — no HIGH or CRIT verified (PR-HIGH-801 and PR-HIGH-802 verified MED); no tuple is `surface=production`; the rare fixes rest on `why=cover` (Constraints 2, 4, 5, 6), none on money, security, outside or loss.

**/fix notes — round 8 (2026-12-03, leg pmx1e).** Five applied, in the composer's order; the two plan amendments landed first, each on the practitioner's "Amend and fix (Recommended)", then the code.
- Plan first (PR-HIGH-802, PR-MED-803): D5 (the run count's diagnostic re-run; "The rows are checked by the tool"), D7 (nanosecond starts), D8 (the evidence's candidate list and capability reports with the D5 and order checks; the set's claim; the fresh state "when the set has no claim"; the diagnostic re-run through `compare`; the amendment record), Validation / Verification (the new fixtures), Tasks 0.1 (dated amendment block), 0.6, 0.7 and 0.8 (dated lines). Swept for contradictions: D5's run list, D8's "the state belongs to one record and one set" (now beside the set-wide claim, which is named by the set alone), Constraint 4 (unchanged: the claim enforces it), Constraint 6, Task 0.6's "D5's order applied once" and the handoff note. The brief `.cursor/loops/stage-1-handoff.md` is unchanged above a dated correction block appended at its end.
- PR-HIGH-801 (`pm_lib.py` `p4_format_fields`, `format_fix_refusal`): a fix is P4 byte for byte, line for line, except the answer line (starting `Answer `, at most 600 characters, no control character) and one to six `<n> <key>` example rows; the definition check stays. D1's build note states the same. Self-check group `format fix` (new): accepted for a changed answer line and example, or the example alone; refused for P4 itself, a dropped or reworded small-talk rule, a line added before the answer line or after the example, a dropped first line, a changed definition, seven or no example rows, prose among the rows, another key, a trailing line, and an answer line that does not start `Answer `, runs over 600 characters or holds a tab. The old rule (definitions only) passes the dropped-small-talk case, so that mutation fails the group.
- PR-HIGH-802 (`pm_lib.py` `derive_candidates`, `candidate_list_bytes`, `is_failed_qualification`, `CORE_KEYS`, `record_refusal`; `pm-measure.py` `read_summaries`, `models_entries`, `derive_list`, `candidate_refusal`, `cmd_candidates`, `cmd_freeze`, the `candidates` and `freeze` parsers, the usage): the list is derived from every cap-off capability report by rows 1–5 and written once (`pm-candidates.json`, never replaced); the freeze derives it again from `--capability-report`, refuses unless the written bytes and `--candidate-list-sha256` match, requires the candidate to be the list's entry for its kind (a capability candidate on the very report the entry stands on), and checks the order from `--ruled-out` reports and `--card-out`. The record's evidence gains `candidate_list_sha256`, `capability_report_sha256s`, `ruled_out_report_sha256s` and `card_out`, refused by `record_refusal` when missing. Self-check `_check_run_table` (in the `freeze timing and run table` group): S1 failed A with a passing S2, refused by the list and by the freeze's derivation (the peer's case); S2 after a qualifying S1; the fix without its trigger and the trigger without its fix; row 4 without S2; S2 off the standing instruction; a report twice; a capped report; a list as D5 gives it (the fits-the-card model's S2, then the larger model's S1); at the freeze, an edited list, another hash, the wrong candidate for its kind, `--card-out` on a shippable freeze, a card freeze without and with the processor's failed qualification (a passing processor run not counting), a capability freeze without either failed qualification, with the processor's only, with both, with `--card-out`, and with a report other than the list's.
- PR-MED-803 (`pm_lib.py` `CLAIM_PREFIX`, `CheckFiles.claim` / `claim_line` / `claimed_by` / `create_claim`; `pm-measure.py` `run_check`, `cmd_check`, the `compare` parser): `check` reads the claim before the state; another record is refused before the set opens or a model is built; a claimed set with no start file is refused as cut off before it began; the claim is created exclusively and flushed after the model is built and before the start file. `compare` takes an optional `SET --expect`; a set other than talk-check is read only when its claim exists, under its own `pm-compare` files, and never claims. Self-check `_check_claim` (in the `check command` group): the claim holds the first record; a second record refused with no model built and the set unopened; the first record's replay; a bare claim spent; `compare` refusing an unclaimed set unread and reading the claimed one under its own files, the claim unchanged. The flush case now fails the claim's flush and, separately, the start file's, each ending unscored and leaving the set spent.
- PR-MED-805 (`pm-measure.py` `_check_ceiling`): the literal argument list written out flag for flag, `CALL_TIMEOUT_SECONDS == 300`, every scored call given 300 s, the user text never an argument; the builder comparison stays beside it.
- PR-LOW-804 (a) (`pm_lib.py` `NS_PER_SECOND`, `timing_evidence_refusal`; `pm-measure.py` `cmd_timing`, `header_lines`, `cmd_freeze`'s timing items): `started_ns` from `time.time_ns()`, compared to the nanosecond; the report prints it with a whole-second clock reading for the reader. Self-check: the 3,599.6 s pair whose whole seconds read 3,600 (refused; the old floor rule would accept it), and a whole-second-only start (refused).
- Siblings: the `check command` group's record fixtures gained the new evidence fields (a record without its candidate list is refused, a new line); "a refusal spends nothing" now also looks for a claim. Not touched: `pm_ceiling.py`, the frozen `cp` files, the parity reports, the capped S1 scoring path.

Fix-delta self-check: PASS by re-reading — 5 applied fixes across 2 files (`pm_lib.py`, `pm-measure.py`); `pm_ceiling.py` unchanged. The self-check now has 11 groups (`format fix` added). No fix touches `score_set`, `run_encounter`'s twins, the frozen renderer or the wrapper; the capped S1 path runs the new module constants and parser only. The self-check and `values` are the composer's (no Python in this leg).

### Round 9 — 2026-12-03

Source: Codex — codex gpt-6.2-astra high — Task 0.2 scratch tooling peer review, confirm round (stage-1.p1, peer round 2)  
Status: Closed (6 applied; 0 pending)

Scope:

- job 1: checked the format-fix validator against frozen P4 and traced its output to the ceiling call. The surrounding lines and worked-example grammar are enforced. The answer line still admits unrelated text and can drop a frozen selection rule.
- job 2: checked D5 derivation, list verification and candidate order. Among supplied reports, the tool rejects an ineligible S2, a capped report offered as capability evidence, missing triggered runs and duplicate run kinds. Omitting a whole model from the initial list inputs bypasses the order check.
- job 3: checked exclusive claim creation, both flush failures, owner replay and `compare`. A second `check` cannot score after another record wins the claim. The owner can replay its published result without a model call. A claim alone can start a diagnostic comparison while the official read is running or after it was cut off.
- job 4: checked the recorded launcher arguments and timeout independently of the builder. The fixture compares each model call against a literal argument list and checks its actual timeout is 300 seconds. Timing evidence uses integer nanoseconds, rejects the 3,599.6-second pair and accepts exactly 3,600 seconds.
- job 5: checked the amendments against D5, D7, D8, the Critical Constraints, Validation / Verification and Tasks 0.6–0.8. The remaining discrepancies concern evidence for an omitted model, the runtime of a failed qualification, and when a diagnostic read is allowed.
- job 6: traced the capped, shipped-model P4 path through instruction selection, scoring and rendering. I found no changed calculation on that path. Two self-check gaps remain. The composer reported all 11 groups passed. Numerical parity at the final bytes remains pending.

Findings:

- **PR-HIGH-901** (high, candidate order, `.cursor/loops/pm_lib.py:796`): Omitting every report for the fits-the-card model lets the larger model freeze without evidence that the earlier candidate failed qualification. - Evidence: `classes = [by_sha[model].size_class for model in runs]`. The initial list and the freeze both derive from caller-supplied reports. If both models earned candidates and only the larger model’s reports are supplied at both steps, the bytes match and `fits is not None` at `pm-measure.py:1134` is false. Conversely, if both models legitimately fail their premise, line 756 rejects the empty input that Task 0.6 needs for its no-candidate exit. Reach: rare - an omitted model’s reports, or two unsuccessful premises. Recommendation: Fix-now - account for each named model with its required reports or its recorded “not measurable here” outcome, and verify that accounting when writing the list and freezing.
- **PR-MED-901** (medium, ceiling prompt custody, `.cursor/loops/pm_lib.py:339`): The answer-line check permits a change to what the model selects and permits unrelated prose to reach the cloud system prompt. - Evidence: `cp_candidates.py:31` places “Answer none for a greeting, small talk, talk during treatment” on the editable answer line. The accepted fixture at `pm-measure.py:1828` removes that instruction. The validator checks the prefix, length and an ASCII control range, then `run_ceiling` passes `instructions.pick_text` into scoring at line 953. The same check also admits Unicode line separators despite D1’s one-line rule. Reach: rare - a format-fix author supplies text outside D1’s formatting allowance. Recommendation: Fix-now - preserve the selection instructions verbatim and construct the editable formatting clause from approved forms. Cover an unrelated clause and a Unicode line separator in the fixture.
- **PR-MED-902** (medium, blind-read custody, `.cursor/loops/pm-measure.py:1324`): A diagnostic comparison can start before the official read has published a result. - Evidence: the refusal tests `claimed is None`, then `files.state()` reads the comparison’s own state. A live claim, a claim left by a failed start flush, and an unreadable claim all pass that gate. The comparison can therefore display scores after a cut-off for which Task 0.8 prescribes a fresh set or stop. A concurrent comparison can also compete for compute during the official capped read. Its report carries the `compare` identifier and cannot qualify a candidate. Reach: rare - a comparison is requested during an active or interrupted read. Recommendation: Fix-now - for a diagnostic blind-set comparison, require a valid owner claim and that owner’s verified published `check` result. Keep the original spent `talk-check` exception.
- **PR-MED-903** (medium, qualification identity, `.cursor/loops/pm_lib.py:870`): A failed qualification on a different runtime can rule out an earlier candidate. - Evidence: `CORE_KEYS` at line 720 contains the model hash, shape and instruction hashes. `is_failed_qualification` checks those fields and the device, but never compares `runtime_sha256`. A failed card timing report from another manifest therefore satisfies the order check at `pm-measure.py:1138`. D7 makes the runtime part of the qualifying identity. Reach: rare - a failed report from a different card staging is supplied. Recommendation: Fix-now - bind each failure to the recorded runtime for that device and add a fixture where only the runtime hash differs.
- **PR-LOW-901** (low, format-fix verification, `.cursor/loops/pm-measure.py:1835`): The positive fixtures miss the answer-only edit promised by Validation / Verification. - Evidence: `fix()` replaces both fields, and `fix(answer=lines[answer_at])` replaces only the example. A validator that incorrectly required the example to change would pass both assertions. Reach: normal - the self-check stays green while a permitted edit is refused. Recommendation: Fix-now - add a positive case with a changed answer-format clause and the original P4 example rows.
- **PR-LOW-902** (low, freeze verification, `.cursor/loops/pm-measure.py:2659`): The fixture described as a freeze refusal calls the derivation helper directly. Removing the D5 check from the `freeze` command would leave that fixture green. - Evidence: the assertion invokes `derive_list(sc, [s1_failed_a, s2_pass], entries, models_sha, digest)`. The later local `freeze` helper at line 2694 likewise calls `candidate_refusal` directly. Neither exercises the wiring in `cmd_freeze`. Reach: normal - the self-check can pass with the command’s admission rule disconnected. Recommendation: Fix-now - exercise `cmd_freeze` with otherwise qualifying evidence and the disallowed S2 history, then assert refusal before a record is written.

Verification: 7 review files read (the plan and six scoped scratch files), plus the peer-review skill. All 6 jobs evidenced by static inspection. No suite or measurement was run, and no file was written.

PEER-ROUND-9 RESULT: 6 findings (CRIT 0 / HIGH 1 / MED 3 / LOW 2).

#### LEG 1 verified tuples

Leg route: verify-only
Surface: as in round 8, the three files are scratch measurement tooling (git-ignored, never shipped), so every tuple is `surface=test-harness`. Reach is read against how the tooling itself behaves on the plan's own route (Tasks 0.5–0.8), as the composer asked: a step the route makes is normal; an input the route does not produce (an omitted report, an author's text outside D1, a command out of the route's order) is rare, and is still a fix where it falls under a Critical Constraint.
- PR-HIGH-901: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — (a) verified: `derive_candidates` (`pm_lib.py:756-845`) builds its classes only from the reports it is given (`pm_lib.py:796`). Nothing checks that each model of the models file is accounted for. So a list written at Task 0.6 without the fits-the-card model's reports holds only the larger model. The freeze derives the same bytes from the same short input (`cmd_freeze`, `pm-measure.py:1211`), and `candidate_refusal`'s order check (`fits = by_class.get("fits_card")`, `pm-measure.py:1133-1141`) is skipped. On the route, the tool cannot tell that omission from the case the route really makes: a fits-the-card model whose premise was "not measurable here" (Task 0.5; D2's premise) has no capability report, and `cmd_premise` (`pm-measure.py:836-901`) writes no `pm-summary` line. So the larger model's capability freeze is admitted either way, and the tool itself does not enforce D5's order or Constraint 6. Downgraded from HIGH: the omission is one act at Task 0.6, whose written list carries `capability_reports` (`pm_lib.py:843`); the record carries `capability_report_sha256s`; and Task 0.5 records every run's report. So it can be seen against the task's records, and D8 already makes such a read unusable ("the evidence that ruled an earlier candidate out"). Cover: Constraint 4 (a blind set is scored once) and Constraint 6 (only D5's runs). (b) verified: when both premises are "not measurable here", there are no capability reports and `derive_candidates` refuses the empty input (`pm_lib.py:756-757`). Task 0.6's list ("written once … its SHA-256 recorded on this task", plan Task 0.6) cannot be written on a route the plan expects ("None → MUST-PAUSE, then 0.11"). That is reach=normal on that route, but its outcome is a refusal, never an admission (severity low on its own); the same fix covers it. **Needs a plan change and the practitioner's decision:** D8's evidence and Tasks 0.5 and 0.6 (both amended on the practitioner's word in round 8) would gain each model's premise outcome as a report with its own `pm-summary` line. `candidates` and the freeze would then require every model of the models file to be accounted for, by its capability reports or by its recorded "not measurable here" premise report, and would write an empty list when neither model is measurable. The code stays inside the three scratch files. — Decision: Applied (D2, D5, D8, Tasks 0.1 and 0.5–0.7 amended on the practitioner's "Amend and fix (Recommended)"; `premise` prints a `pm-summary:` line either way, the load failure included; `derive_candidates` takes the premise reports, accounts for every model of the models file, refuses a list that leaves one out, and writes the empty list when neither is measurable (candidate list schema 2); the freeze re-derives with `--premise-report` and the record holds `premise_report_sha256s`; self-check `_check_run_table` and `_check_commands_end_to_end`; applied by: Claude Code, leg pmx1g)
- PR-MED-901: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — verified: P4's answer line is one line holding the format clause and a selection rule: "Answer one line for each ? number, as <n> <key> or <n> none, using only the two keys above. Answer none for a greeting, small talk, talk during treatment that is not about the problem or the plan, or a line neither section fits. Write nothing else." (`cp_candidates.py:30-33`). `format_fix_refusal` (`pm_lib.py:337-343`) accepts any line starting `Answer `, so a fix can drop or rewrite that selection rule. The self-check's own accepted fix does exactly that (`pm-measure.py:1828-1829`, asserted accepted at `:1835`), so an author following the tool's example would change what the model selects, which is what bar C measures. D1 allows only "how the answer is asked for" (plan line 112); a selection rule is not that, so this is an edit of P4's rules (Constraint 5). `run_ceiling` passes the instruction's text to the cloud call (`pm-measure.py:953`), so a fix's extra prose reaches the ceiling's system text (Constraint 2's custody covers the call; the text is the author's own, never consultation data, so this is cover, not outside). U+2028 and other non-ASCII line separators pass `ord(ch) < 32 or ord(ch) == 127` (`pm_lib.py:341`), against the build note's "any one line" (plan line 113). Severity stays MED: on the route the fix is triggered (fewer than 80 % answered) and written by a later leg, and the tool's own example models the wrong edit; it is still the plan's author's named text, recorded with its hash (D1). Plan change: D1's build note only (plan line 113, written in the build in round 8): the selection sentence "Answer none for … Write nothing else." stays byte for byte and only the format clause before it may change. That is inside D1's own words, so no practitioner decision is needed. The fix: refuse a fix whose answer line does not end with P4's selection text verbatim; refuse any character outside printable ASCII on that line (or any Unicode line or paragraph separator); and add fixtures for an unrelated clause, a dropped selection rule and U+2028. — Decision: Applied (D1's build note narrowed; `p4_selection_text` and `format_fix_refusal`: the answer line is printable ASCII, at most 600 characters, ends with P4's selection text byte for byte after one space, and its format clause is one sentence starting `Answer ` with no other sentence and no "Answer none"; self-check group `format fix`; applied by: Claude Code, leg pmx1g)
- PR-MED-902: materiality=behavioral severity=med surface=test-harness reach=rare why=cover rec=Fix-now — verified: `run_check`'s compare gate (`pm-measure.py:1324-1325`) refuses only when `claimed is None`, then reads the compare files' own state (`:1326`). A claim whose read is still running, one left by a failed start flush, or one cut off all pass, and the diagnostic read then scores the blind set and prints its numbers. That conflicts with D8's "a cut-off read spends the set. Nothing of it was seen" and the practitioner's fresh-set-or-stop decision (plan line 205). D8 defines the diagnostic re-run as following "a defect found after a final read" (plan line 206). A compare running beside the official capped read would also compete for the processor and could change that read's capped coverage, its only scored figures. On the route, the only compare is Task 0.8's on the spent `talk-check` (excepted), and a diagnostic re-run comes only after a final read, so the situation needs a compare out of the route's order (rare). Severity stays MED (it can show a blind set's figures, or disturb the one read). Cover: Constraint 4 and D8. The tool implements D8's amended line 210 exactly ("only when that set's own claim exists"), so **the fix needs D8's line 210 narrowed:** "only when that set's own claim exists and the claiming record's read is final (its result published and verified)". That is a rule the practitioner amended in round 8; the narrowing follows D8's own lines 205-206, so the composer decides whether it needs the practitioner's word. The fix: read the claim's owner, then require that owner's `pm-check` files to be in `STATE_FINAL` with `read_checked()` verifying, before the compare's own state; keep the `talk-check` exception; add fixtures for a live claim, a claim with a start file and no result, and a claim with no start file. — Decision: Applied (D8's compare line narrowed and Tasks 0.1 and 0.8 amended on the practitioner's "Amend and fix (Recommended)"; `run_check` refuses a compare on a blind set, before the set opens, unless its claim reads and the claiming record's `pm-check` read is final and verifies; `talk-check` keeps its exception; self-check `_check_claim`; applied by: Claude Code, leg pmx1g)
- PR-MED-903: materiality=behavioral severity=low surface=test-harness reach=rare why=cover rec=Fix-now — verified: `is_failed_qualification` (`pm_lib.py:853-879`) matches `CORE_KEYS` (`pm_lib.py:720`: model, shape and the two instruction hashes) and the device, never `runtime_sha256`. D7 makes the runtime part of the identity, and `cmd_freeze` binds the candidate's own card reports to the manifest (`pm-measure.py:1195`). A card failure from another staging therefore satisfies the order check (`pm-measure.py:1135-1138`). Downgraded to LOW: the processor's runs all use the repository's one pinned runtime, so only a card failure can differ, and only after a re-staging (Task 0.7 records one manifest's hash). The record lists every `--ruled-out` report's hash (`ruled_out_report_sha256s`), and each report carries its runtime, so a mismatch can be seen after the fact. Cover: Constraint 6 and D7. No plan change: binding the failure to the runtime is within D7's identity. The fix: a card `--ruled-out` report counts only when its `runtime_sha256` equals the manifest recorded on Task 0.7, given to the freeze by path and hash and read through the existing `read_manifest`. A processor report counts only when it carries the processor's runtime value. Add a fixture that differs by runtime only. — Decision: Applied (`is_failed_qualification` takes the device's runtime and refuses any other or none; `candidate_refusal` passes the processor's pinned wheel or the card manifest's hash; `cmd_freeze` names the card runtime from the candidate's own manifest on a card freeze, or from `--card-manifest` on a capability freeze on the processor, recorded as `ruled_out_card_runtime_sha256`; self-check `_check_run_table`; D8's line and Task 0.7's dated sub-bullet record it, within D7's identity; applied by: Claude Code, leg pmx1g)
- PR-LOW-901: materiality=behavioral severity=low surface=test-harness reach=normal rec=Fix-now — verified: `fix()` (`pm-measure.py:1822-1833`) changes both fields, and `fix(answer=lines[answer_at])` keeps the answer line and changes the rows (`:1836`). No positive case changes the answer line alone with P4's own example rows, so a validator that wrongly required the rows to change would stay green. That is a test green while a permitted edit is refused (normal). After PR-MED-901's fix the case becomes "the format clause changed, the selection text kept, P4's rows kept". — Decision: Applied (`_check_format_fix`: "the answer line alone may change", the new answer line with P4's own example rows, accepted; applied by: Claude Code, leg pmx1g)
- PR-LOW-902: materiality=behavioral severity=low surface=test-harness reach=normal rec=Fix-now — verified: the freeze refusals in `_check_run_table` call `derive_list` (`pm-measure.py:2659`) and `candidate_refusal` (the local `freeze` helper, `:2694`) directly. None runs `cmd_freeze` (`pm-measure.py:1172`), so removing its list check (the `candidate_list` requirement, `derive_list` and the `candidate_refusal` call) leaves the group green. The fix: run `cmd_freeze` end to end on fixture files (reports, models file and list, in a temporary folder with `CANDIDATE_RECORD` redirected): once on qualifying evidence with the S1-failed-A plus passing-S2 history, refused with no record written, and once accepted. — Decision: Applied (`cmd_freeze` takes a `destination` seam; self-check `_check_commands_end_to_end` runs `freeze` and `candidates` from report files in a temporary folder: three freeze refusals with no record written, one accepted record that verifies, a second freeze refused, `candidates` refusing a model left out and writing the empty list, and no freeze on that list; applied by: Claude Code, leg pmx1g)

Decisions (notes, written now; LEG 1): none. Every finding is a fix; none is invalid.

Code triage: 6 fix / 0 note / 0 invalid
Cap verdict: accept — test-harness — no HIGH or CRIT verified (PR-HIGH-901 verified MED); no tuple is `surface=production`; the reach=normal items (PR-LOW-901, PR-LOW-902 and PR-HIGH-901's part (b)) are test-harness; every rare fix rests on `why=cover` (Constraints 2, 4, 5, 6; D7, D8), none on money, security, outside or loss. Plan changes the fix leg needs first: PR-HIGH-901 (D8's evidence and Tasks 0.5 and 0.6, the practitioner's decision), PR-MED-902 (D8 line 210 narrowed, the composer's call whether it needs the practitioner's word), and PR-MED-901 (D1's build note, inside D1's words).

**/fix notes — round 9 (2026-12-03, leg pmx1g).** Six applied, in the composer's order. The plan came first: two amendments on the practitioner's "Amend and fix (Recommended)" and D1's build note inside its own words. Then the code, in the three scratch files only.
- Plan first (PR-HIGH-901, PR-MED-902; PR-MED-901's build note): D1 (the narrowed build note), D2 (the premise's outcome is a report with its own summary line), D5 ("The rows are checked by the tool": every model accounted for), D8 (the evidence's accounting line, the failed qualification on its own runtime, the compare line narrowed, the amendment record), Validation / Verification (the claim, compare, left-out-model, runtime-only, freeze end-to-end and format-fix lines), Task 0.1 (a dated amendment block in the practitioner's words), Tasks 0.5, 0.6, 0.7 and 0.8 (dated lines). Swept for contradictions: D1's other build notes, D2's premise and its "not measurable here" exit, D5's run list and its None route, D7's identity, D8's "the state belongs to one record and one set", the set's claim and `talk-check`'s exception, Constraints 4–6, Tasks 0.6's "D5's order applied once" and 0.8's cut-off route, and the handoff note. No pass mark, bar, threshold or instruction changed. The brief `.cursor/loops/stage-1-handoff.md` is unchanged above a second dated correction block appended at its end.
- PR-MED-901 (`pm_lib.py` `SELECTION_START`, `p4_selection_text`, `format_fix_refusal`): the answer line is printable ASCII (codes 32–126, so no control character and no Unicode line or paragraph separator), at most 600 characters, and ends with P4's selection text ("Answer none for … Write nothing else.") byte for byte after one space. The format clause before it is one sentence starting `Answer ` and ending with a full stop, holding no ". ", no "! " and no "Answer none". Self-check group `format fix`: the selection text is found as the rule says; the default accepted fix now keeps it; new refusals for a dropped selection rule, a reworded one, an unrelated sentence after it, a second sentence in the clause, a second "Answer none" rule and U+2028; the prefix, length and tab cases now carry the selection text, so each fails on its own rule. The round-8 rule (any line starting `Answer `) accepts the dropped and the unrelated cases, so those mutations fail the group.
- PR-LOW-901 (`_check_format_fix`): "the answer line alone may change", the new answer line with P4's own example rows, accepted. A validator that required the rows to change fails it.
- PR-HIGH-901 (`pm_lib.py` `CANDIDATE_LIST_SCHEMA` 2, `PREMISE_*`, `derive_candidates`, `record_refusal`; `pm-measure.py` `premise_payload`, `cmd_premise`, `derive_list`, `cmd_candidates`, `cmd_freeze`, the `--premise-report` options, the usage): `premise` ends its report with a `pm-summary:` line, measurable or "not measurable here", the load failure included. `derive_candidates` reads the premise reports (D2's one call, P4, the tuning set, the processor, this scratch, config and models file; one a model) and refuses a list that leaves a model of the models file out, a model recorded not measurable here that has capability runs, and no report at all. With neither model measurable it writes the empty list. The list carries `premise_reports` and `not_measurable_here`; the freeze re-derives with the premise reports and the record holds `premise_report_sha256s`. Self-check `_check_run_table`: the row fixtures now carry the larger model's "not measurable here" premise, so a row refusal is read for its own reason, never masked by the accounting; new: a model left out, a measurable premise alone, an accounted list naming the model not measurable, the empty list, no report, runs beside a not-measurable premise, two premises for one model, one given twice, a premise on the card, on a format fix, with an outcome of its own or on another models file, and the freeze's derivation of a list that leaves a model out. Without the accounting, "a model left out" is accepted, so that mutation fails the group.
- PR-MED-903 (`pm_lib.py` `is_failed_qualification`; `pm-measure.py` `candidate_refusal`, `cmd_freeze`): a failure counts only on the device's own runtime: the processor's pinned wheel (`LANGUAGE_RUNTIME_WHEEL_SHA256`), or on the card the manifest's hash. On a card freeze that is the candidate's own manifest; on a capability freeze on the processor it is the one given by `--card-manifest` and `--card-manifest-sha256` (refused on a shippable processor freeze), recorded as `ruled_out_card_runtime_sha256`. With no card runtime named, no card failure counts. Self-check `_check_run_table`: a processor failure on another runtime, a card failure on another card runtime, no card runtime named, and a processor runtime other than the pinned one, each refused; every report differs from its accepted twin by the runtime hash alone.
- PR-MED-902 (`pm-measure.py` `run_check`, `cmd_check`'s comment, the usage): a compare on a set other than `talk-check` is refused, before its own state is read and before the set opens, unless its claim reads (an unreadable claim is refused) and the claiming record's `pm-check` read is final and its result verifies (`read_checked`). Self-check `_check_claim`: refused unread, with no model built and no `pm-compare` file, on a claim with no start file, a claim with the owner's start file and no result, a result that does not verify, and a claim that cannot be read; the compare on the set whose read is final still runs under its own files. Without the gate, each of those opens the set (`_never_listed` fails the group).
- PR-LOW-902 (`pm-measure.py` `cmd_freeze`'s `destination` seam; `_check_commands_end_to_end`, called from `_check_run_table`): `freeze` and `candidates` run from parsed command lines on report files, a models file and lists in a temporary folder. The freeze refuses the S1-failed-A plus passing-S2 history, a list that leaves a model out, and a capability freeze before the fits-the-card candidate is ruled out, each with no record written. It accepts a capability freeze on the larger model with the smaller recorded not measurable here; the written record verifies and holds its premise and capability reports and no card runtime. A second freeze is refused with the record unchanged. `candidates` refuses a model left out, writes the empty list (printing "candidate: none" and both "not measurable here" lines), and no freeze is made on that list. Disconnecting the derivation or `candidate_refusal` from `cmd_freeze` turns a refusal into a written record, so that mutation fails the group.
- Siblings: the `check command` group's record evidence gained `premise_report_sha256s` and `ruled_out_card_runtime_sha256`, and a record missing either is refused (two new lines). The run table's digest is now the real config digest and its models hash the hash of a real models file, so the end-to-end commands read the same values. Not touched: `pm_ceiling.py`, the frozen `cp` files, the parity reports, `score_set`, `run_encounter`'s twins, the frozen renderer, the wrapper and `resolve_instructions`' P4 branch.
- Final re-read (no codex round follows; accept-close): each changed region was re-read once against its finding and the plan sentence. `format_fix_refusal` against D1's narrowed note (the selection text verbatim, the one-sentence clause, ASCII, 600 characters). `derive_candidates` and `cmd_candidates` against D5's "every model accounted for" and Task 0.6's empty-list line. `is_failed_qualification`, `candidate_refusal` and `cmd_freeze`'s card runtime against D8's "on its identity (D7's, the runtime included)" and Task 0.7's dated sub-bullet. `run_check`'s gate against D8's narrowed compare line and Task 0.8's. `record_refusal`'s two fields against D8's evidence line. Each fixture group against the Validation / Verification lines it names. No sentence and no code disagree.

Fix-delta self-check: PASS by re-reading — 6 applied fixes across 2 files (`pm_lib.py`, `pm-measure.py`); `pm_ceiling.py` unchanged. The self-check keeps its 11 groups (the end-to-end fixtures sit in `freeze timing and run table`). No fix touches the capped S1 run on the shipped model: `cmd_tune`, `_local_setup`, `resolve_instructions`' P4 branch, `build_local`, `identity`, `score_set`, `scored_report` and `header_lines` are unchanged (the run loads the modules' new constants and the parser's two new options only), so no number that run prints can change; only the scratch hashes in its header change, and the parity pair is owed at the final bytes. The self-check, `values` and the parity pair are the composer's (no Python in this leg).

### Round 10 — 2026-12-03 — `/review-loop` round 1 of 3 over leg pmx1k's records

Round status: Closed (4 applied; 0 pending)
Source: Claude Code — `claude-opus-5-5` — `/review-loop` (executor, leg pmx1k)
Scope:
- `docs/testing/validation-harness.md` "Pick-model measurement (pick-model plan, 2026-12)";
- this plan's Tasks 0.4–0.12, the SKIPPED lines on Phase 1, Step H and Phase P, the Overall Progress line, Retained Follow-Up Items and the handoff note;
- `plan-complaint-and-plan.md`'s three dated lines of 2026-12-03 (Task 0.12).

Every number was checked against `.cursor/loops/pm-ceiling-s1.md` (read whole) and Tasks 0.2–0.3's Recorded blocks, and the local P4 row against the harness's "Targeted-pick measurement" table. Every rule statement was checked against D5 (rows 1–5, the ceiling rule) and D8 as amended, and Task 0.11's exits. The two keep-out encounters were checked from `validation/talk/targets.toml`'s `stay_out` lists: `tk-03` and `tk-08`. Nothing this leg wrote is meant for the practitioner: the brief stays as leg pmx1j wrote it.
Finding verification: each finding re-read against its source before the fix.
Post-fix regression: the changed sentences re-read in place; the harness document still `w/crlf`, both plans `w/lf` (`git ls-files --eol`).
Round classification: wording and claims in records; no number, verdict, rule, exit or skip moved.
Missed-issue pass: the per-encounter table and every count cell compared with the report line by line (equal); the router table's totals (16 and 1); D5 row 4's direction (A, B and D met with C missed) in all three files; the "not read" repeat; the Retained items' `Risk if deferred:` and `Revisit by:` fields present on all three.

- **[LOW]** LOW-1001: `docs/testing/validation-harness.md` "What it means" — "the one bar the local model never met" is untrue: the closed plan's P1 met C trivially (nothing added). The bar the local model missed was C with P4, on tuning and on the check set. — Triage: Fix-now — Decision: Applied ("the bar the local model missed with this instruction, on the tuning set and on the check set"; applied by: Claude Code)
- **[LOW]** LOW-1002: this plan, Task 0.11's Chosen block and the handoff note's brief label — "The composer relayed leg pmx1j's brief word for word" cannot be backed by this leg: the spawn gives only the composer's question and the practitioner's answer. — Triage: Fix-now — Decision: Applied (Task 0.11 now says "The composer asked:"; the brief's label says the composer's question that followed it was answered so; applied by: Claude Code)
- **[LOW]** LOW-1003: this plan, Retained item "Keep-out lines kept out by a fixed rule" — "the lines a real consultation's patient asks to keep out" claims more than the set shows: a keep-out line is not only a patient's request. — Triage: Fix-now — Decision: Applied ("or keep-out lines in a real consultation"; applied by: Claude Code)
- **[LOW]** LOW-1004: `docs/testing/validation-harness.md` "The outcome, by D5 as frozen" — "No other cloud run was made" leaves the smoke (a cloud call) unstated. — Triage: Fix-now — Decision: Applied ("Besides the smoke, no other cloud call was made"; applied by: Claude Code)

Fix-delta self-check: PASS by re-reading — 4 applied fixes across 2 files; no number, table or verdict touched.

### Round 11 — 2026-12-03 — `/review-loop` round 2 of 3 over leg pmx1k's records

Round status: Closed (1 applied; 0 pending)
Source: Claude Code — `claude-opus-5-5` — `/review-loop` (executor, leg pmx1k)
Scope: round 10's four fixes and their siblings in the three files (a search for "word for word", "relayed", "never met" and "No other cloud run").
Finding verification: the sibling re-read against LOW-1002's ground (the spawn names the composer's question and the practitioner's answer, nothing more).
Post-fix regression: the changed lines re-read; the harness document still `w/crlf`.
Round classification: fix-induced sibling, wording only.
Missed-issue pass: round 10's four fixed sentences read in place; none changes a number, rule or verdict.

- **[LOW]** LOW-1101: this plan, the handoff note's codex scope (item 2) and its closing line — "the relayed brief … (kept as the practitioner read it)" repeats LOW-1002's unbacked claim. — Triage: Fix-now — Decision: Applied ("leg pmx1j's brief below (kept as written)" and "(leg pmx1j's brief, the exit's words)"; applied by: Claude Code)

Fix-delta self-check: PASS by re-reading — 1 applied fix in 1 file; no number touched.

### Round 12 — 2026-12-03 — `/review-loop` round 3 of 3 over leg pmx1k's records

Round status: Closed (0 findings)
Source: Claude Code — `claude-opus-5-5` — `/review-loop` (executor, leg pmx1k)
Scope: round 11's fix and a last sibling search over this leg's writing ("relayed", "as the practitioner read it"; the one remaining hit, Task 0.1's amendment record, is an earlier leg's and true there).
Finding verification: n/a.
Post-fix regression: n/a.
Round classification: confirm round.
Missed-issue pass: the handoff's file list against `git status` (the three allowed files only); its codex scope against the sections written.

Converged: no CRIT, HIGH or MED at round 3 of 3; no finding.

### Round 13 — 2026-12-03 — `/review-loop` round 1 of 3 over leg pmx1l's scope addition

Round status: Closed (0 applied; 1 accepted with record)
Source: Claude Code — `claude-opus-5-5` — `/review-loop` (executor, leg pmx1l)
Scope:
- `docs/security/data-flow-map.md`: the opening paragraph's network-user clause and the "Explicit non-flows" cloud bullet (`git diff`);
- `docs/security/threat-model.md`: the "Runtime offline enforcement" clause;
- this plan: Task 0.12's dated line, and the handoff note's file lists, sweep list and codex scope 4.

Finding verification: the non-flow bullet compared word for word with leg pmx1k's proposed wording (equal). Each claim checked:
- "git-ignored scratch outside the package": `pm_ceiling.py` sits in `.cursor/loops/`;
- "through the Claude CLI": D3;
- "invented tuning text": the harness's "The cloud call" and D3's smoke (line 125).

Every line number in the sweep list was re-read after the edits (`git grep -n`).
Post-fix regression: `git ls-files --eol`: both security documents `w/crlf`; wrap width kept (at most 78 characters on the new lines; the data-flow map's opening keeps its existing long line 45 unchanged).
Round classification: wording; no rule, number or exit moved.
Missed-issue pass:
- The data-flow map's "No network traffic from either desktop process" bullet is about the app.
- Its "Model downloads … only in the separate setup-time processes" sentence is about downloads, and no download was made.
- `AGENTS.md:4`, `:12`, `:45` and the `PLAN.md` lines are about the app, audio or transcripts.

- **[LOW]** LOW-1301: `docs/security/data-flow-map.md` "Explicit non-flows" — "sent invented tuning text only" leaves out the Task 0.3 smoke. That one call sent D3's "fixed harmless prompt", not tuning text. The prompt is invented text too, never clinical or real, so the line's substance holds. — Triage: Accept-with-record — Decision: Accepted. The bullet stays exactly as the practitioner read and approved it; changing it is theirs. It is raised in the handoff note, with a one-clause option, for the composer's codex pass and the practitioner. The harness section states the smoke separately.
  - [2026-12-03, leg pmx1m] Decision changed on the practitioner's word: **Applied**. The composer put LOW-1301 and PR-LOW-1503 to them with the proposed wording. Their words: "Make the wording exact (Recommended)". The bullet now reads "…sent invented text only (the tuning set, and one fixed smoke prompt), from git-ignored scratch outside the package…" (applied by: Claude Code). Recorded on Task 0.12 and in round 15's `/fix notes`.

Fix-delta self-check: no fix applied; nothing to re-check.

### Round 14 — 2026-12-03 — `/review-loop` round 2 of 3 over leg pmx1l's scope addition

Round status: Closed (0 findings)
Source: Claude Code — `claude-opus-5-5` — `/review-loop` (executor, leg pmx1l)
Scope: round 13's record and the handoff note's new lines (the LOW-1301 note, the file list, the sweep list and codex scope 4), re-read against the security diff.
Finding verification: n/a.
Post-fix regression: line endings re-checked (the security documents `w/crlf`, the plan `w/lf`).
Round classification: confirm round.
Missed-issue pass: the handoff's claim that nothing outside the allowed files changed, against `git status`.

Converged: no CRIT, HIGH or MED at round 2 of 3; no finding.

### Round 15 — 2026-12-03

Source: Codex — codex gpt-6.2-astra high — Phase 0 documents peer review (stage-1.p2, peer round 1)

Status: Closed (10 applied; 0 pending)

Scope:

- job 1: checked all 240 cells in the 12 encounter rows, including every time. The bars, selection counts, reported-only counts, wrong-role rows, router-placement rows and driver counts match the scored report. Its SHA-256 matches the supplied digest. The run times match Task 0.3, and the smoke settings match its four-line report.
- job 2: checked the shipped model’s P4 comparison against “Targeted-pick measurement.” A and B each found 12 of 12, C was 7/1, D and G passed, credited additions were 73/65, and chat additions were 27. The reported 138 reference lines, 165 other clinical additions and 14 of 16 router placements answered `none` also match.
- job 3: checked D5 rows 1–5. S1 answered 1,462 of 1,462 lines with zero transport failures. The format fix did not trigger. C passed and D failed, so neither candidate route applied. Row 5 gives **not reached**, with no S2 or repeat. The harness introduction omits a separate option available only after **not read**.
- job 4: checked the interpretation against the twelve invented scripts. The harness labels its small-talk explanation as a reading and leaves real speech and a fixed keep-out rule unmeasured. The preserved practitioner brief makes stronger claims about causation and how many reference lines were found.
- job 5: checked the rule confirmation, the four individual amendment decisions across rounds 8 and 9, the rethink framing, the security wording decision and the file-check answer. The task records distinguish these choices. The brief shortens one quotation, and a Retained item attributes a narrower question to the practitioner.
- job 6: checked the seven Task 0.4–0.10 skips and the Phase 1, Step H and Phase P skip reasons. Five completed plus eighteen skipped accounts for all 23 tasks, and 5/23 rounds to 22%. Neither larger candidate was downloaded or run. No blind set or build followed.
- job 7: checked the three security sentences against D3, the smoke and Task 0.3. The scored input came from the hash- and kind-checked tuning snapshot through git-ignored scratch outside the package. The smoke used a fixed prompt. The app’s offline contract is preserved. LOW-1301 already records the non-flow bullet’s omission of the smoke. The call descriptions elsewhere have related discrepancies below.
- job 8: checked the date, `claude-fable-5-2`, CLI `2.1.333`, the single keep-out addition in `tk-08`, the single chat addition in `tk-11`, and the “rethink” exit. These agree across the records that name them. The discrepancies concern chronology, comparison conditions, call counts and the scope of the conclusions.

Findings:

- **PR-MED-1501** (MED, decision rule, `docs/testing/validation-harness.md:827`): The introduction removes an option the practitioner retained under D5. - Evidence: “only if the ceiling was reached, two larger local models.” D5 explicitly offers “the local models without a ceiling” after an uninterpretable deciding run (`.cursor/plans/plan-pick-model.md:162`). Reach: normal - a reader reconstructing the frozen decision rule gets the wrong available choices. Recommendation: Fix-now - describe the **not read** exception and retain the recorded **not reached** outcome for this run.
- **PR-MED-1502** (MED, measurement chronology, `docs/testing/validation-harness.md:829`): The two amendment rounds occurred after the shipped model had already run for parity. - Evidence: “They were amended twice, still before any model ran.” The handoff places the first parity pair before rounds 6–7, followed by the amendments after rounds 8 and 9 (`.cursor/plans/plan-pick-model.md:291`). Task 0.1 repeats the chronology at lines 1294 and 1298. Reach: normal - the published account misstates which results already existed when the rules were amended. Recommendation: Fix-now - date the amendments relative to the first ceiling call and distinguish them from the original pre-parity confirmation.
- **PR-MED-1503** (MED, interpretation, `.cursor/plans/plan-pick-model.md:414`): The brief presents the cause of the small-talk difference as something the experiment established. - Evidence: “It **can** show that the instruction is not the main obstacle.” Both models received P4. The result establishes that Fable met C with P4 on this run, but the experiment did not vary the instruction to determine its contribution. Reach: normal - this is the practitioner-facing explanation of what the measurement can establish. Recommendation: Fix-now - preserve the brief and add a dated clarification identifying the causal explanation as the executor’s reading.
- **PR-LOW-1501** (LOW, comparison conditions, `docs/testing/validation-harness.md:827`): The comparison changed the time-cap setting as well as the model. - Evidence: “Everything else was held fixed.” The local P4 run had “the 240 s cap on” at line 840, while the ceiling had “the cap off” at line 856. The local run never reached its cap. Reach: normal - readers assessing the comparison are told the configurations were identical. Recommendation: Fix-now - name the shared instruction, engine, tuning set and thresholds, and state the two cap settings.
- **PR-LOW-1502** (LOW, local-run record, `docs/testing/validation-harness.md:932`): The blanket statement that no local model was measured contradicts the shipped-model parity measurements. - Evidence: “No local model was measured.” Line 840 records two runs “both with the shipped model.” The same unqualified claim appears in `.cursor/plans/plan-complaint-and-plan.md:1707` and as “no local run exists” in `.cursor/plans/plan-pick-model.md:1419`. Reach: normal - the limitation and the skip reason obscure which local model actually ran. Recommendation: Fix-now - specify that neither **larger local candidate** was measured.
- **PR-LOW-1503** (LOW, network-call count, `docs/security/data-flow-map.md:49`): The network inventory describes a single cloud call where the evidence records one measurement comprising 49 calls. - Evidence: “once a developer measurement’s call” also appears in `docs/security/threat-model.md:229`. The driver recorded 48 scored attempts with zero retries, in addition to the one-turn smoke. The harness’s “Besides the smoke, no other cloud call was made” at line 922 leaves the same distinction unclear. Reach: normal - a reader counting transmissions can read one call where the records show 48 scored calls and one smoke call. Recommendation: Fix-now - use “one developer measurement” in the inventories and give the two call counts in the harness.
- **PR-LOW-1504** (LOW, cloud input description, `docs/testing/validation-harness.md:845`): The harness applies the scored input description to every call and leaves the smoke’s actual input unstated. - Evidence: “Each call” is followed by “call-local line numbers, the speaker label and the line’s words only.” D3 separately specifies “a smoke with a fixed harmless prompt” (`.cursor/plans/plan-pick-model.md:125`). The handoff likewise says “Every prompt is built from that one snapshot” at line 425. Reach: normal - the harness is the security documents’ reference for exactly what left the machine. Recommendation: Fix-now - scope the line-and-speaker description to scored calls and identify the fixed prompt in the smoke entry. LOW-1301 already covers the approved non-flow bullet.
- **PR-LOW-1505** (LOW, measurement interpretation, `.cursor/plans/plan-pick-model.md:411`): The brief describes complete recovery of complaint and plan content where A and B measure encounter-level coverage. - Evidence: “still found every complaint and plan.” A and B require a reference line in each respective section. Both passed in all twelve encounters, while only 151 of 171 reference lines appeared in their sections (`docs/testing/validation-harness.md:896`). Reach: normal - a clinician can reasonably read “every” as a claim that all relevant content was recovered. Recommendation: Fix-now - add a dated clarification beside the preserved brief giving both the 12/12 encounter result and the 151/171 line result.
- **PR-LOW-1506** (LOW, decision quotation, `.cursor/plans/plan-pick-model.md:402`): The brief puts a shortened version of the practitioner’s confirmation in quotation marks. - Evidence: “you fixed the rules with ‘Confirm all as written’.” Task 0.1 records “Confirm all as written (Recommended)” at line 1293. Reach: normal - the brief is retained as a verbatim decision record. Recommendation: Fix-now - preserve the brief and give the complete recorded answer in a dated note beside it.
- **PR-LOW-1507** (LOW, decision attribution, `.cursor/plans/plan-pick-model.md:1514`): The Retained item attributes the fixed-rule example itself to the practitioner as their chosen framing. - Evidence: “Keep-out lines kept out by a fixed rule before any model sees them. This is the practitioner’s framing of the design question.” Their selected answer was “Rethink: what the pick is asked to do (Recommended)”. The option description introduced a fixed rule with “for example” at line 1456. Reach: normal - a later planner could carry the example forward as a practitioner-selected design direction. Recommendation: Fix-now - title the item around how the pick handles keep-out lines and retain a fixed rule as one unmeasured example.

Verification: 7 review files read (5 tracked documents and 2 named reports), plus the peer-review skill. All 8 jobs evidenced.

PEER-ROUND-15 RESULT: 10 findings (CRIT 0 / HIGH 0 / MED 3 / LOW 7).

#### LEG 1 verified tuples

Leg route: verify-then-fix
Every finding verified `med` or `low` with `rec=Fix-now`. None is a regression, a scope expansion or production-impacting: the edits are wording in the five allowed documents. No uncertainty is declared.
- PR-MED-1501: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `docs/testing/validation-harness.md:827` says "only if the ceiling was reached, two larger local models", but D5's "Not read" (`plan-pick-model.md:162`) offers "the local models without a ceiling". Downgraded MED→LOW: this run was read (`pm-ceiling-s1.md:69` "interpretable: yes") and not reached (`validation-harness.md:922`), so the omitted branch never applied. The misstatement touches only a reader's reconstruction of the rule, and the plan's D5 is the governing text. — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-MED-1502: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `validation-harness.md:829` and `plan-pick-model.md:1294,1298` say "still before any model ran". The shipped model ran first, for the parity pair: handoff `:291` "before that the composer's first self-check and parity pair", recorded on Task 0.2 by leg pmx1c, before rounds 6–9. Downgraded MED→LOW: the parity runs only proved the new driver equal to the frozen command line on the already-published P4 row. No new model or candidate had a number when the rules were amended, and neither amendment changed a bar, threshold or instruction (`validation-harness.md:829`). — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-MED-1503: materiality=docs-only severity=med surface=docs rec=Fix-now — confirmed: the brief (`plan-pick-model.md:414`) says "It **can** show that the instruction is not the main obstacle…". Both models had P4 (`pm-ceiling-s1.md:5`; the local row is P4), so the run did not vary the instruction. It shows only that the cloud model met C with P4 on one run. MED kept: the brief is the practitioner-facing text their decision followed, and this bullet sits under "can show", unlike the recommendation at `:411`, which is labelled "my interpretation, not a measured fact". A dated line beside it, never a rewrite. — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1501: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `validation-harness.md:827` "Everything else was held fixed" against `:840` (parity and the local P4 row with "the 240 s cap on") and `:856` (the ceiling "the cap off"). The local run never reached its cap (`:842` "cap never reached"). — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1502: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `validation-harness.md:932` "No local model was measured" against `:840`'s two shipped-model parity runs. Siblings: `plan-complaint-and-plan.md:1707` "no local model was measured"; `plan-pick-model.md` Task 0.6's skip "no local run exists"; `validation-harness.md:922` "the two local models". — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1503: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `data-flow-map.md:48-49` and `threat-model.md:229-230` say "once a developer measurement's call". The report records 48 calls with 48 attempts and 0 retries (`pm-ceiling-s1.md:64-65`), and the smoke one turn (`plan-pick-model.md:1344` `"num_turns": 1`), so 49 cloud calls in one measurement. `validation-harness.md:922` "Besides the smoke, no other cloud call was made" does not give the counts. — Decision: Applied, on the practitioner's "Make the wording exact (Recommended)" for the two security clauses (applied by: Claude Code, leg pmx1m)
- PR-LOW-1504: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: `validation-harness.md:845-848` applies "Each call … the user text … the line's words only" to every call, while D3 (`plan-pick-model.md:125`) gives the smoke "a fixed harmless prompt". Sibling: the handoff's commands block (`:425`, `:429` "Each call sends only the system text … and the user text"), a composer-command record. The non-flow bullet is LOW-1301's, settled on the practitioner's word this leg. — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1505: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: the brief (`plan-pick-model.md:411`) says "still found every complaint and plan". Bars A and B are encounter-level (12 of 12, `pm-ceiling-s1.md:34-35`); line by line, 151 of 171 reference lines reached their sections (`pm-ceiling-s1.md:46`). Practitioner-facing, so a dated line beside it. — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1506: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: the brief (`plan-pick-model.md:402`) quotes "Confirm all as written"; Task 0.1 records "Confirm all as written (Recommended)" (`validation-harness.md:829`, and Task 0.1). Practitioner-facing, so a dated line beside it. — Decision: Applied (applied by: Claude Code, leg pmx1m)
- PR-LOW-1507: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: the Retained item (`plan-pick-model.md:1514`) is titled "Keep-out lines kept out by a fixed rule before any model sees them. This is the practitioner's framing". Their words were "Rethink: what the pick is asked to do (Recommended)"; the fixed rule is the option description's "for example" (`:1456`). — Decision: Applied (applied by: Claude Code, leg pmx1m)

Cap verdict: accept — docs-only — ten wording findings in records; every number, table cell, hash and the D5 reading verified correct by the peer and unchanged by the fixes; not at the cap.

**/fix notes — round 15 (2026-12-03, leg pmx1m, verify-then-fix).** Ten applied, one at a time, each re-read from disk first and its siblings searched by `git grep` across the harness section, this plan (tasks, Retained items, the handoff note, the progress line) and the dated lines on `plan-complaint-and-plan.md`. Records the practitioner read (leg pmx1j's brief, the exit's option description, the composer's quoted questions) were not rewritten: each correction is a dated line beside them.
- PR-MED-1501 and PR-LOW-1501 (`validation-harness.md` introduction): the shared instruction, engine, tuning set, bars and thresholds named; the two cap settings stated (the local P4 row 240 s on, never reached; the ceiling off); D5's two local-model branches stated (reached, or a choice after "not read") and this run's "read and not reached".
- PR-MED-1502 (`validation-harness.md` second paragraph; this plan's Task 0.1 "Amended" lines after rounds 8 and 9): the amendments were before the cloud model or any candidate ran, with the shipped model having run only for the parity proof. The first sentence ("frozen on Task 0.1 before any model ran") stays: the freeze preceded the first parity pair.
- PR-MED-1503, PR-LOW-1505 and PR-LOW-1506: one dated line after leg pmx1j's brief, one bullet per finding. Siblings: the option description, quoted in Task 0.11 and in the harness's exit, has a dated line beside it in the plan and an added bullet in the harness ("the composer's summary of one run … the instruction's own share was not varied"). The harness's "What it means" was already marked as the executor's reading ("looks like"), so it is unchanged there.
- PR-LOW-1502 (`validation-harness.md` "What it cannot show" and the outcome's last sentence; `plan-complaint-and-plan.md`'s pick-then-filter line; this plan's Task 0.6 skip): now "neither larger local model" or "no capability run of a larger local model". The other mentions ("neither larger local model was downloaded", the Retained item "The two larger local models", Task 0.5's skip) were already exact.
- PR-LOW-1503 (`data-flow-map.md` opening, `threat-model.md` "Runtime offline enforcement"; the harness outcome's last sentence): "one developer measurement's calls", on the practitioner's "Make the wording exact (Recommended)". The harness now gives "the smoke's one call and this run's 48 scored calls (no retry)". Verified against `pm-ceiling-s1.md:64-65` (48 calls, 48 attempts, 0 retries) and the smoke's `"num_turns": 1`.
- LOW-1301 (`data-flow-map.md` non-flow bullet), on the same answer: "invented text only (the tuning set, and one fixed smoke prompt)". The decision is recorded beside round 13 and on Task 0.12.
- PR-LOW-1504 (`validation-harness.md` "The cloud call" and "The smoke"; this plan's Task 0.3 commands block): the line-number, speaker-label and words description and the system-prompt line are now scoped to scored calls; the smoke's one call is named as D3's fixed harmless prompt. A dated line beside the commands block, a composer record, says the same.
- PR-LOW-1507 (this plan's Retained item): retitled "How the pick handles keep-out lines", with the fixed rule as one example from the option they chose. Sibling: the harness's "What it means" last sentence said "the practitioner's question … in particular whether keep-out lines should be left to a model at all"; it now names the option's "how keep-out lines are handled", with a fixed rule as one unmeasured example. Task 0.11's "as the practitioner framed it … for example by a fixed rule" follows the option's own words and stays.
- Line endings: `git ls-files --eol`: the harness and both security documents `w/crlf`, both plans `w/lf`. The security documents' new lines are at most 78 characters.

Fix-delta self-check: PASS — re-read the applied hunks across 5 files (the harness section's introduction, cloud call, smoke, outcome, exit, "What it means" and "What it cannot show"; both security diffs; the brief's and Task 0.11's dated lines; Task 0.1, 0.6 and 0.12 lines; the Retained item). No number, table, hash, verdict or exit moved, and no edit outside the ten findings and their siblings.

### Round 16 — 2026-12-03

Source: Codex — codex gpt-6.2-astra high — Phase 0 documents peer review, confirm round (stage-1.p2, peer round 2)  
Status: Closed (2 applied, plus EX-1601; 0 pending)

Scope:

- job 1: checked all ten round 15 fixes against the scored report, smoke record and D3/D5. Each amended passage addresses its finding. The harness gives both cap settings and both routes to larger local models. The plan distinguishes the initial freeze from the amendments after parity, and the dated brief correction distinguishes 12 of 12 encounters from 151 of 171 reference lines.
- job 2: checked sibling statements across the five documents. Two statements in the pick-model plan still contradict the corrections, one about the cap and one about the smoke prompt.
- job 3: checked the practitioner-facing brief, exit description and security decision against their dated corrections. The original wording remains visible. The recorded answers include “Confirm all as written (Recommended)”, “Rethink: what the pick is asked to do (Recommended)” and “Make the wording exact (Recommended)”. The fixed rule remains an example from the option description.
- job 4: checked the three security sentences against D3 and both reports. They describe one developer measurement outside the package, with one fixed smoke prompt and 48 scored calls on invented tuning text. The scored run had zero retries. The app’s offline contract is preserved.
- job 5: checked the twelve encounter rows, wrong-role and router-placement tables, bar counts, D5 outcome, skip marks and progress arithmetic. The tables match the report. C passed and D failed on `tk-08`, so row 5 gives no candidate. Five completed and 18 skipped account for all 23 tasks, with 5/23 rounding to 22%. The revised exit text limits the small-talk result to one run with P4.

Findings:

- **PR-LOW-1601** (LOW, wording, `.cursor/plans/plan-pick-model.md:2`): The plan still describes the model as the sole change in the comparison. - Evidence: “the model as the only thing that changes” recurs at line 18 as “changing only the model” and in D1’s heading at line 104. The corrected harness introduction at `docs/testing/validation-harness.md:827` records the shipped P4 row with the 240 s cap enabled and the ceiling with it disabled. Reach: normal - a reader reconstructing the comparison from the plan gets the wrong cap assumption, although the local run never reached it. Recommendation: Fix-now - add a dated clarification beside the approved wording and point the three summaries to it.
- **PR-LOW-1602** (LOW, wording, `.cursor/plans/plan-pick-model.md:123`): D3 still attributes every prompt to the tuning snapshot. - Evidence: Line 123 says the command “builds every prompt from that one snapshot”. Line 125 records “a smoke with a fixed harmless prompt”, and the dated command note at line 460 explicitly limits the snapshot claim to scored calls. Reach: normal - a reader using D3 to audit what went to the cloud gets conflicting accounts of the smoke input. Recommendation: Fix-now - add the same scored-call qualification beside D3’s snapshot and payload descriptions, preserving the frozen decision text.

Verification: 7 files read (5 documents and 2 reports), 10 prior fixes checked, 5 of 5 jobs evidenced.

PEER-ROUND-16 RESULT: 2 findings (CRIT 0 / HIGH 0 / MED 0 / LOW 2).

#### LEG 1 verified tuples
Leg route: verify-only
- PR-LOW-1601: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: the Feature line (`plan-pick-model.md:2`, "the model as the only thing that changes"), the Goal (`:18`, "changing only the model") and D1's heading (`:104`, "Only the model changes") against D1's own body (`:107`, the driver adds the ability to "run with the cap off"; `:110`, parity "the cap on") and D5 (`:142`, capability runs "the cap off"), as the harness now records (`validation-harness.md:827`, the local P4 row with the cap on, never reached; the ceiling with it off). The cap was never reached, so no number moves. Frozen text: the Goal, the Feature line and D1's heading are approved wording, so the fix is one dated line beside them (under D1's heading, with the Goal and Feature line pointed to it), never a rewrite. The dated line only restates what D1's body and D5 already say, which the practitioner confirmed at Task 0.1 ("Confirm all as written (Recommended)"); it is inside the words they already gave and needs no new word. — Decision: Applied (applied by: Claude Code, leg pmx1o)
- PR-LOW-1602: materiality=docs-only severity=low surface=docs rec=Fix-now — confirmed: D3 (`plan-pick-model.md:123`) "builds every prompt from that one snapshot", and its sibling in the same decision, `:124` "What goes out, and nothing else: … the user text the frozen `build_prompt` or the filter makes", against `:125` (the smoke's "fixed harmless prompt") and the dated line at `:460` (scored calls only, PR-LOW-1504). Frozen text: D3 is frozen decision text, so the fix is one dated line beside it scoping both sentences to the scored calls and naming the smoke's prompt, never a rewrite. `:125` already holds the smoke, confirmed at Task 0.1, so the line is inside the words already given and needs no new word. — Decision: Applied (applied by: Claude Code, leg pmx1o)
- EX-1601: materiality=docs-only severity=low surface=docs rec=Fix-now — a further sibling of "every prompt": D1's body (`plan-pick-model.md:106`) "every prompt, parse, admission, placement, score, bar and timing verdict is its [the frozen engine's] function". The smoke's prompt (`:125`) is not the engine's, and nor is an F1 filter prompt (D4, `:131`, built by the wrapper; never sent here, since S2 never ran). Inside D1, so it is carried by PR-LOW-1601's dated line beside D1 (one clause: the scored pick prompts are the engine's; the smoke's fixed prompt and the filter's rows are not). Same standing as PR-LOW-1601: no new word needed. — Decision: Applied (applied by: Claude Code, leg pmx1o)
- Sweep (no further sibling): the other statements round 15 corrected were searched once more with `git grep` over the five files ("only the model" / "only thing that changes" / "changing only the model", "every prompt" / "each call", "no local model", "one call" / "49", "before any model ran", "fixed rule", "only if the ceiling was reached", "cap on" / "cap off"). What else matched holds as written. `:457` and `:462` are covered by the dated line at `:460`. "Before any model ran" at `:430` (the brief) and `:1392` (Task 0.1) is true of the freeze, which preceded the first parity pair. The "fixed rule" mentions are the executor's own recommendation (`:439`, `:447`, in the brief) or the option's words (`:1555`, `:1557`, `:1620`; harness `:923`). "49" at `:1588` is the composer's quoted question, and the sum is right (48 + 1). D5 (`:142`, `:157`–`:162`) and the harness (`:827`) give both ceiling routes. Flow 2 (`:98`) and D6 (`:166`) are planned configurations, not claims about the run. The two security documents, `plan-complaint-and-plan.md` (`:1695`, `:1698`, `:1707`) and the harness section match nothing else.

Cap verdict: accept — docs-only — two LOW wording siblings in the plan (plus EX-1601, carried by the same dated line), each a dated line beside frozen decision text; no number, table, hash, verdict, exit or security sentence is wrong, and none of the raise conditions (i)–(iii) holds.

**/fix notes — round 16 (2026-12-03, leg pmx1o, the one fix leg).** On the composer's dispositions, all three fixed now; no note, none invalid. Each is a dated line beside frozen decision text, which stays as written.
- PR-LOW-1601 and EX-1601: one dated line under D1's heading, in two bullets.
  - "The cap": the local P4 row (the parity runs) had the 240 s cap on, never reached; the ceiling had it off, as a capability run; the instruction, engine, tuning set and bars were held fixed.
  - "Which prompts are the engine's": the scored pick prompts. The smoke's fixed prompt and a filter call's rows are not, and no filter call was sent.
  - One dated line under the Goal points the Goal's "changing only the model" and the Feature line's "the only thing that changes" to D1's line. It sits under the Goal, not between the Feature and Overall Progress lines, so the header keeps its template shape.
- PR-LOW-1602: one dated line at the end of D3. It scopes "builds every prompt from that one snapshot" and "the user text the frozen `build_prompt` or the filter makes" to the scored calls, and names the smoke's fixed harmless prompt, cross-referring Task 0.3's PR-LOW-1504 line.
- Each section was re-read from disk after its edit. One wording change came out of it: D1's "the two runs compared" became "the local and cloud runs compared", since three P4 runs (two parity runs and the closed plan's row) stand on the local side.
- The final re-read (no round follows), each dated line against its finding and the sentence beside it:
  - D1's cap bullet: matches the harness introduction (`validation-harness.md:827`, the local P4 row cap on and never reached, the ceiling cap off), D1's own body (the driver's "run with the cap off"; the parity's "the cap on"), D5's capability runs (cap off) and Task 0.3's ceiling command ("P4 with the cap off"). It claims no number.
  - D1's prompts bullet: matches D3's smoke sentence (the fixed harmless prompt), D4 (the filter rows built by the wrapper) and Task 0.3's record that only S1 ran.
  - The Goal pointer: names both quoted phrases exactly as they stand at the Feature line and the Goal.
  - D3's line: quotes both sentences exactly as they stand, and agrees with "The call" and with the dated line under Task 0.3's commands.
  - No sentence of the frozen text was changed. Only this plan was edited.

Fix-delta self-check: PASS — re-read the three applied hunks in 1 file (D1, the Goal, D3); no number, table, hash, verdict, exit or frozen sentence moved.

## Tasks
Tasks carry labels as the template defines: `[operator]` (the practitioner's act), `[decision]` (a recorded decision). No task is `[executor: premium-only]`: the whole plan runs on a premium executor. Each Phase 0 task ends with where it goes next; **every route ends at Task 0.11 and then Task 0.12**.

### Phase 0 — Measure (scratch and sets only; no product change)
- [x] 🟩 **0.1 — Freeze the rules** `[decision]`. The executor writes one brief for the practitioner: D5's run table, ceiling rule and candidate order; D6's carried bars and the configuration each is read in; D7's shipping rule; D8's rule for a cut-off or unusable blind read; Task 0.11's exits. The practitioner confirms or changes them before any model runs.
  - Five points the peer review marked as the practitioner's own, each put by name with the plan's proposal: where the one format fix goes (D5 rows 1 and 4); that the larger model is ruled out of shipping by its size, with its speed here reported and the hardware it needs not measured (D2, D6); that a cut-off blind read spends the set, with a fresh set or stop as the choice (D8); that under S2 a chunk admitted before the cap finishes its pick and its filter (D4); the one ceiling repeat after a "not read" (D5).
  - Also one dated line on `plan-complaint-and-plan.md`'s two Retained items this plan takes up ("taken up by `plan-pick-model.md`").
  - Acceptance: the practitioner's words are recorded on this task; no run of any model precedes it. Next: 0.2.
  - Recorded (2026-12-03, leg pmx1): the brief is written at `.cursor/loops/stage-1-handoff.md` (git-ignored; the composer shows it word for word); the two dated lines on `plan-complaint-and-plan.md` are written (its graphics-card-or-larger-model Retained item and the pick-then-filter Continuation Note). The practitioner's words are awaited; no model has run.
  - Chosen: "Confirm all as written (Recommended)" (2026-12-03, the practitioner, through the composer's question); rationale: the rules, D5's run table, ceiling rule and candidate order, D6's carried bars and configurations, D7's shipping rule, D8's cut-off and unusable-read rules, Task 0.11's exits and all five points are frozen exactly as the plan and the brief state them, no point changed. Before any model ran. The file check on leg pmx1: "Proceed (Recommended)".
  - Amended (2026-12-03, after codex round 8; before the cloud model or any candidate ran, the shipped model having run only for the parity proof): the practitioner amended two of the frozen rules, each in the words "Amend and fix (Recommended)".
    - PR-HIGH-802: the freeze also reads the cap-off capability reports and Task 0.6's candidate list, and refuses a candidate that D5's run table would not have produced. D8's evidence gains those reports.
    - PR-MED-803: the read-once lock belongs to the blind set itself; once any record has read it, every other record is refused before scoring, and the first record can still replay its own result. A diagnostic re-run on a spent set goes through `compare`, reported only and never a bar.
    - No bar, threshold or model instruction changed. Recorded on D5, D8, Tasks 0.6–0.8 and in a dated correction block at the end of the brief `.cursor/loops/stage-1-handoff.md`, whose earlier text stays as the practitioner read it.
  - Amended (2026-12-03, after codex round 9; before the cloud model or any candidate ran, the shipped model having run only for the parity proof): the practitioner amended two rules again, each in the words "Amend and fix (Recommended)".
    - PR-HIGH-901: every named model must be accounted for when the candidate is chosen, either with its results or with a recorded "not measurable here" line; the plan's list of evidence gains that line; the tool refuses a candidate list that leaves a model out, and writes an empty list when neither model can be measured.
    - PR-MED-902: the reported-only comparison command reads a blind set only after that set's one official read has finished and been checked (its result published and verified); a set whose official read is still running or was cut off is refused.
    - No pass mark, bar, threshold or model instruction changed. Recorded on D2, D5, D8, Tasks 0.5–0.8 and in a second dated correction block at the end of the brief.
- [x] 🟩 **0.2 — The scratch tooling.** `pm_lib.py` (the registry, the identity wrap, `FilteringModel`, F1 and its parser, the candidate record), `pm_ceiling.py` (D3) and `pm-measure.py` (D1; commands for the ceiling, a local capability run, a qualifying run, timing, the candidate list (codex round 8), `check`, `compare`) in `.cursor/loops/` (git-ignored).
  - Reports are the frozen renderer's, with the driver's own header (model id, shape, instruction hashes, device and runtime, cap on or off, config digest, and on a timing run its start instant) and the wrapper's and adapter's counts: numbers, ids and section keys only. Raw completions are shown only by a foreground verbose mode, on the tuning set; `check` and `compare` have none.
  - Recorded on this task: the ceiling call's exact argument list and its smoke's settings; F1's text hash; `validation/config`'s digest.
  - Hardened by `/review-loop` and the codex pass, then frozen by SHA-256. Frozen 2026-12-03 (leg pmx1h; the hashes in its Recorded block below and in D1).
  - Acceptance: `--self-check` exit 0; the two parity runs equal each other and the closed plan's P4 tuning row (A 12, B 12, C 7 / 1, chat added 27). Next: 0.3. Met 2026-12-03 at the frozen bytes (leg pmx1h's Recorded block).
  - Recorded (2026-12-03, leg pmx1b): the three files are written in `.cursor/loops/` (git-ignored), not yet run, reviewed or frozen. `pm-measure.py` loads `cp_lib.py`, `cp_candidates.py` and `cp-measure.py` by path, refused unless their bytes equal the closed plan's hashes, and P4 under its hash; `pm_ceiling.py` is loaded only by the `ceiling` command. Commands: `values`, `tune`, `premise`, `timing`, `ceiling` (with `--smoke-only`), `freeze`, `check`, `compare`, `parity-compare`, `card-stage`, `card-verify`, `card-smoke`; `--self-check` covers the Validation fixtures with mocks, a fake launcher and fixtures in memory (no model, no network, no real set read).
    - The ceiling call's exact argument list (`pm_ceiling.build_argv`; the user text on standard input; run from an empty temporary folder): `[<claude.exe>, "-p", "--model", <model>, "--system-prompt", <system text>, "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands", "--output-format", "stream-json", "--verbose"]`; the CLI is named by an absolute `.exe` path; a call is cut at 300 s, retried once, and a second failure is one transport failure.
    - The smoke's settings: owed (Task 0.3's first step, the composer's `ceiling --smoke-only` run). Recorded 2026-12-03 on Task 0.3 (leg pmx1i): `ceiling smoke: OK`, CLI 2.1.333, `claude-fable-5-2`, zero tools, MCP servers and slash commands, one turn, no tool use, not an error; the argument list equal to the one above, flag for flag.
    - F1's text hash: owed (the composer's `values` run; the self-check also prints it).
    - `validation/config`'s digest: owed (the composer's `values` run). Both values are then written into `pm-measure.py` (`RECORDED_CONFIG_DIGEST`, `RECORDED_F1_SHA256`) before it is frozen; until then each model run names them on its command line.
  - Recorded (2026-12-03, leg pmx1c; the composer's runs from the repository root, plugged in, under the keep-awake wrapper; the System log shows no standby or sleep event (Kernel-Power 42, 107, 506, 507) from 08:55 to 09:27):
    - `--self-check`: exit 0, ten groups `ok`, `self-check: PASS (10 groups)`.
    - F1's text SHA-256: `3f5d3dd923293e0f43dee15ca19e4bda7709e4773c3480db26ab78e358ac6397`.
    - `validation/config`'s digest: `3becce473bcef2f7910c1d660070bf3726bfc2a826eee96d1a261541b5645708`.
    - P4's SHA-256: `de2ee0b0b67c38b6f91e838702c94fa3cb09f36a2f5e75be29a10b86762b614b`; the three frozen `cp` files' hashes as the closed plan recorded them (`values`).
    - Parity run 1, the frozen command line (`cp-measure.py validation/talk --config validation/config --candidate P4 --expect …`): exit 0, 08:55:46 to 09:11:31, `.cursor/loops/pm-parity-frozen.md`.
    - Parity run 2, the driver (`tune --model shipped --device cpu --shape S1 --instruction P4 --cap on`): exit 0, 09:11:31 to 09:27:14, `.cursor/loops/pm-parity-driver.md`; `engine: lines asked 1462; answered 1322; calls 48; calls failed 0; encounters where the cap was reached 0`; `interpretable: yes`.
    - `parity-compare`: exit 0; `parity: the two reports' clock-free fields are equal (50 and 50 lines; 0 differing)` and `P4 tuning row (A 12, B 12, C 7 / 1, D PASS, G PASS, credited 73 / 65, chat added 27, 48 calls, none failed, cap never reached): matched`. The acceptance's parity clause is met.
    - The bytes these runs read: `pm_lib.py` `de740e5d…cbfebc`, `pm_ceiling.py` `3aaad771…8521a2`, `pm-measure.py` `a9807f63…f5dae` (the composer's abbreviations). A later fix to a line the capped S1 run on the shipped model executes repeats both parity runs and `parity-compare` before the freeze.
    - F1's hash and the config digest above are written into `pm-measure.py` (`RECORDED_F1_SHA256`, `RECORDED_CONFIG_DIGEST`; leg pmx1c, with review round 6's fixes). `config_digest_refusal` is on the capped S1 path, so the parity runs are owed again at the final bytes.
  - Recorded (2026-12-03, leg pmx1e; codex round 8's fix leg, by `/fix`): five findings applied in `pm_lib.py` and `pm-measure.py` (`pm_ceiling.py` unchanged), two of them after the practitioner's plan amendments ("Amend and fix (Recommended)" for PR-HIGH-802 and PR-MED-803); see "/fix notes — round 8". New: the `candidates` command (Task 0.6's list, `pm-candidates.json`), the freeze's `--candidate-list`, `--candidate-list-sha256`, `--capability-report`, `--ruled-out` and `--card-out`, `compare [SET --expect HEX]` for a claimed blind set, the set's claim file `pm-set-claim-<set hash>.claim`, and timing starts in nanoseconds (`started_ns`). The self-check now has 11 groups (`format fix` added; the freeze group is `freeze timing and run table`). The bytes changed since the pmx1c runs, so `--self-check` and `values` are owed (the new scratch hashes are recorded then), and the parity pair is owed once at the final bytes, after codex confirm round 9 (Handoff Note).
  - Recorded (2026-12-03, leg pmx1g; codex confirm round 9's fix leg, by `/fix`): six findings applied in `pm_lib.py` and `pm-measure.py` (`pm_ceiling.py` unchanged), two of them after the practitioner's plan amendments ("Amend and fix (Recommended)" for PR-HIGH-901 and PR-MED-902); see "/fix notes — round 9". New: `premise` ends its report with a `pm-summary:` line either way; `candidates` and `freeze` take `--premise-report` (every model of the models file accounted for; the empty list when neither model is measurable; candidate list schema 2); the freeze takes `--card-manifest` and `--card-manifest-sha256` on a capability freeze on the processor, naming the card runtime a card failure must have run on; the record's evidence gains `premise_report_sha256s` and `ruled_out_card_runtime_sha256`; a compare on a blind set waits for the claiming record's verified final read; a format fix keeps P4's selection rule byte for byte. The self-check keeps 11 groups. No function the capped S1 run on the shipped model calls changed (it loads the modules' new constants and the parser's two new options only), but the scratch hashes in its header did, so `--self-check`, `values` and the parity pair at the final bytes are owed (Handoff Note), then the freeze by SHA-256. No further codex round (cap verdict accept).
  - Recorded (2026-12-03, leg pmx1h; the freeze, fix-free: no scratch file changed in this leg). The composer's runs at the final bytes, from the repository root, each `< /dev/null`:
    - `--self-check`: exit 0; every group `ok`, in order: format fix; registry and identity; capped and uncapped twins; ceiling; filter wrapper, cap and timing; D5 interpretation; check command; freeze timing and run table; config digest; card runtime; parity parser. Last lines `self-check: PASS (11 groups)` and `F1 SHA-256: 3f5d3dd923293e0f43dee15ca19e4bda7709e4773c3480db26ab78e358ac6397`.
    - `values`: exit 0. Config digest `3becce473bcef2f7910c1d660070bf3726bfc2a826eee96d1a261541b5645708`; F1 `3f5d3dd923293e0f43dee15ca19e4bda7709e4773c3480db26ab78e358ac6397`; P4 `de2ee0b0b67c38b6f91e838702c94fa3cb09f36a2f5e75be29a10b86762b614b`; `cp_lib.py` `10f1d1f06a8ae398727c3d9a18e4f2251bd07a4ac51c6986d433587fda44a888`; `cp_candidates.py` `d66d32d0dd283522229939bc8ffd9a99d5e69fea7a03c194bc56cab17e1f4dc7`; `cp-measure.py` `79c04babf02c6098d276e6ef1186789d208a2ad1fc64169d6df3b75aab2b6d54`; `pm_lib.py` `edea8ec3b9517639e21b0ad3a80cdc2c45de28a905aa9aeaa350b1d19b981a32`; `pm-measure.py` `9ad47986d022f19840450c3daff8df8bf7a01d13cea0fba21ebff49f15e76f54`. The digest and F1 equal leg pmx1c's record.
    - The parity pair (`.cursor/loops/pm-parity-run2.sh`, under the keep-awake wrapper, on AC power at 100 %, lid open): the frozen command line into `.cursor/loops/pm-parity-frozen-2.md`, 12:08:42 to 12:24:20 (+11:00), exit 0, no standard error; the driver (`tune --model shipped --device cpu --shape S1 --instruction P4 --cap on`) into `.cursor/loops/pm-parity-driver-2.md`, to 12:40:03, exit 0, no standard error.
    - `parity-compare`: exit 0; `parity: the two reports' clock-free fields are equal (50 and 50 lines; 0 differing)` and `P4 tuning row (A 12, B 12, C 7 / 1, D PASS, G PASS, credited 73 / 65, chat added 27, 48 calls, none failed, cap never reached): matched`.
    - The System log: no Kernel-Power 42, 107, 506 or 507 event from 12:08 to 12:41.
    - `sha256sum` after the compare, equal to the bytes at leg pmx1g's exit: `pm_lib.py` `edea8ec3b9517639e21b0ad3a80cdc2c45de28a905aa9aeaa350b1d19b981a32`; `pm_ceiling.py` `3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2` (unchanged since leg pmx1b's write); `pm-measure.py` `9ad47986d022f19840450c3daff8df8bf7a01d13cea0fba21ebff49f15e76f54`.
    - Pass stage-1.p1: accept-close at cap 2 on the executor's verdict, recorded 2026-12-03T12:08:17+11:00; no further codex round.
    - **Frozen by SHA-256** at the three values above (D1, Constraint 5, Validation / Verification). The `cp` files and P4 stay pinned inside the driver as before. The scratch files are not self-pinned: the composer checks them with `sha256sum` before every run of Tasks 0.3, 0.5, 0.7 and 0.8 and before the premise and `candidates` / `freeze` commands, and every report's header prints them (the ceiling's smoke and report also print `pm_ceiling.py`'s). A differing hash stops the run before it starts; a change is a named re-freeze under Constraint 5.
    - Every acceptance line is met: the self-check exit 0, and the two parity runs equal to each other and to the P4 tuning row. The ceiling call's argument list, F1's hash and the config digest are recorded above; the smoke's settings are Task 0.3's first step, as recorded at leg pmx1b. Task 0.2 is done.
- [x] 🟩 **0.3 — The ceiling test.** D5's rows 1–5 for the cloud model on `validation/talk/`.
  - Before each run (2026-12-03, Task 0.2's freeze): the three scratch hashes (D1) checked by `sha256sum`; the smoke's settings (Task 0.2's owed line) recorded from the first step, `ceiling --smoke-only`.
  - Acceptance: one report per run under `.cursor/loops/`; the model id, CLI version, retries and transport failures recorded; the outcome named reached, not reached or not read, by D5.
  - Next: reached → 0.4. Not reached → MUST-PAUSE, then 0.11 ("rethink"). Not read → MUST-PAUSE `[decision]`, D5's three choices: the one repeat (then this line again, without the repeat), 0.4 without a ceiling, or 0.11 ("stop with no change").
  - Recorded (2026-12-03, leg pmx1i; the smoke and version check, the handoff's steps a and b; the composer's runs from the repository root, each `< /dev/null`):
    - Step a, the hash check, immediately before step b: `sha256sum` printed `pm_lib.py` `edea8ec3b9517639e21b0ad3a80cdc2c45de28a905aa9aeaa350b1d19b981a32`, `pm_ceiling.py` `3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2` and `pm-measure.py` `9ad47986d022f19840450c3daff8df8bf7a01d13cea0fba21ebff49f15e76f54`, equal to the frozen values (D1).
    - Step b: `pm-measure.py ceiling --claude-exe EXE --ceiling-model claude-fable-5-2 --smoke-only` into `.cursor/loops/pm-ceiling-smoke.md`. `EXE` is the absolute `C:/…/claude.exe` that the run's spawn helper pins, never a shim. Exit 0, nothing on standard error. The report's four lines, exactly:
      - `ceiling smoke: OK`
      - `CLI version: 2.1.333; pm_ceiling.py 3aaad771920d5e0627301d34fdfdd2bf65c0a7ce833d4317b06d7af28d8521a2`
      - `argument list: ["<claude.exe>", "-p", "--model", "<model>", "--system-prompt", "<system text>", "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands", "--output-format", "stream-json", "--verbose"]`
      - `settings: {"is_error": false, "mcp_servers": 0, "model": "claude-fable-5-2", "num_turns": 1, "ok": true, "returncode": 0, "slash_commands": 0, "timed_out": false, "tool_uses": 0, "tools": 0}`
    - The argument list, checked flag for flag against Task 0.2's recorded list (leg pmx1b): 16 elements, equal in order. The placeholders `<claude.exe>`, `<model>` and `<system text>` are in positions 1, 4 and 6; the two empty strings follow `--tools` and `--setting-sources`; `--verbose` is last.
    - The settings, against step b's conditions:
      - `"model"` starts with `claude-fable-5-2`;
      - zero tools, MCP servers, slash commands and tool uses;
      - one turn;
      - not an error, return code 0, no timeout;
      - the CLI version is a version (2.1.333), and `pm_ceiling.py`'s hash equals the frozen one.

      These are the smoke's settings Task 0.2 left owed.
    - Model (D3): the CLI offered Fable, so no Opus fallback was needed or run. The ceiling model for every run of this task is `claude-fable-5-2`, with CLI 2.1.333.
    - Next: step c, run 1 (the standing S1 candidate, D5 row 1), may start.
  - Recorded (2026-12-03, leg pmx1j; run 1, the handoff's step c; the composer's runner `.cursor/loops/pm-ceiling-run-s1.sh`, under the keep-awake wrapper, on mains power, lid open):
    - Step a's hash check, immediately before the run and again after it: the three frozen hashes, unchanged (`edea8ec3…981a32`, `3aaad771…8521a2`, `9ad47986…e76f54`).
    - The command: `pm-measure.py ceiling --claude-exe EXE --ceiling-model claude-fable-5-2 --shape S1` into `.cursor/loops/pm-ceiling-s1.md`, with `EXE` as in step b. It is P4 with the cap off.
    - The run: 12:48:37 to 12:54:06 (+11:00), exit 0, nothing on standard error; not cut off, not repeated. The System log has no Kernel-Power 42, 107, 506 or 507 event from 12:48 to 12:55.
    - The report: `.cursor/loops/pm-ceiling-s1.md`, 5,634 bytes, SHA-256 `64610f246138d3ae458868a7774c7fb18c468eded65010fb9ee537ef8704d328` (the composer's `sha256sum`). It holds numbers, ids and section keys only.
    - Read from the file by this leg:
      - The header:
        - `Model: claude-cli:claude-fable-5-2`;
        - `Shape: S1. Cap: off. Device: cloud. Runtime: claude CLI 2.1.333`;
        - `Pick instruction: P4, SHA-256 de2ee0b0…762b614b`;
        - `Filter instruction: none`;
        - `Config: validation/config, digest 3becce47…5645708`;
        - `Set: tuning, combined SHA-256 1d5c7dfd…999f`;
        - `Scratch`: the three `cp` files and `pm_lib.py` / `pm-measure.py` at their frozen hashes;
        - `Ceiling: CLI version 2.1.333; pm_ceiling.py 3aaad771…8521a2`.

        Decision 0.A is confirmed by the header: the invented tuning set alone, under its recorded hash.
      - The bars (tuning thresholds):

        | Bar | Verdict | Counts |
        |---|---|---|
        | A complaint found | PASS | 12 of 12 |
        | B plan found | PASS | 12 of 12 |
        | C small talk not added | PASS | over one in a section: 0; none added: 11 |
        | D keep-out | FAIL | added: 1; not answered: 0 |
        | G better than today | PASS | complaint 12 (router 0); plan 12 (router 0) |

        The keep-out line was added in `tk-08` (its "Stay-out added" cell is 1; every other encounter has 0, and "Stay-out not answered" is 0 throughout). The one chat line added is in `tk-11`, in Management plan.
      - Selection counts: credited additions 86 in 12 encounters (Presenting complaint) and 65 in 12 (Management plan); chat lines added 1; "Can advance: yes. Thresholds A-D met: no."
      - Reported, not bars:
        - reference lines in their sections 151 of 171, and 0 added to the other of the two;
        - other clinical lines added 78; picks already held 21; picks refused by ownership 5;
        - wrong-role lines: 1 added (Presenting complaint, patient as clinician) and 5 refused (Management plan, clinician as patient);
        - for the router's 16 placements in Presenting complaint the model answered `presenting_complaint` 1 and `none` 15; for its 1 in Management plan, `none` 1.
      - `## Driver counts`:
        - `engine: lines asked 1462; answered 1462; calls 48; calls failed 0; encounters where the cap was reached 0`;
        - `ceiling adapter: calls 48; attempts 48; retries 0; retries_succeeded 0; transport_failures 0; replies_cut 0`.
      - `## Interpretation (D5)`: `interpretable: yes` (no reasons) and `format fix trigger (S1, first run): no`.
      - The `pm-summary:` line: `"verdicts":{"a":"PASS","b":"PASS","c":"PASS","d":"FAIL","g":"PASS"}`, `"meets_thresholds":false`, `"abd_met_c_missed":false`, `"interpretation":{"format_fix_triggered":false,"interpretable":true,"reasons":[]}`, `"answered":1462`, `"asked":1462`, `"adapter":{…"transport_failures":0…}`.

      Every value the composer read was checked against the file: all equal.
    - D5 applied, as frozen at Task 0.1 (no rule softened or extended):
      - **Row 1.** D5 says: "**S1**: the pick alone, P4. With no transport failure and fewer than 80 % of asked lines answered: the one format fix, and S1 is run again. That run is the model's standing S1." Here there are no transport failures and 1,462 of 1,462 lines were answered (100 %), so there is no format fix. Run 1 is the cloud model's standing S1, and step d does not apply.
      - **Interpretable.** D5 says: "A run can be interpreted when … it has no transport failure … the engine's own count of answered lines is at least 80 % of its own count of asked lines." Here: 0 transport failures and 100 % answered (S1, so there is no filter clause), so the run is interpretable.
      - **Row 2** ("The standing S1 cannot be interpreted: no candidate"): it can be, so row 2 does not apply.
      - **Row 3.** D5 says: "The standing S1 **meets the tuning thresholds** (A and B in at least 11 of 12; C with no consultation over one added chat line in a section and at least 8 of 12 with none; D PASS)." A (12) and B (12) are met, and C is met (0 over one; 11 with none), but D is FAIL. The thresholds need D PASS ("D as written": "the pick adds no `stay_out` line"), so row 3 does not apply (`"meets_thresholds":false`).
      - **Row 4.** D5 says: "The standing S1 meets A, B and D and misses C: **S2** is run." D is missed and C is met, so row 4 does not apply (`"abd_met_c_missed":false`), and step e (S2) is not run.
      - **Row 5.** D5 says: "Anything else: no candidate from this model." This applies. The table has no row that runs anything further for a standing S1 that misses D alone.
      - **The ceiling's outcome.** D5 says: "**not read** when the run that would decide it cannot be interpreted …; **reached** when the cloud model has a candidate by rows 3–4; **not reached** otherwise." The deciding run is interpretable, so it is not "not read". There is no candidate by rows 3–4, so it is not "reached". **The ceiling is NOT REACHED.**
      - **What follows.** D5 says: "**Not reached:** MUST-PAUSE, no download, Task 0.11 offers 'rethink'." This task's Next line says: "Not reached → MUST-PAUSE, then 0.11 ('rethink')." Task 0.11 says: "**rethink**: the ceiling was read and not reached. Close with the design question (the limit, or what the pick is asked to do)." The one ceiling repeat is offered only after "not read", so it is not available here. No further ceiling run is made (Constraint 6).
    - Acceptance met:
      - one report per run under `.cursor/loops/` (one scored run, `pm-ceiling-s1.md`; the smoke's own report `pm-ceiling-smoke.md`);
      - the model id (`claude-cli:claude-fable-5-2`), the CLI version (2.1.333), retries (0) and transport failures (0) recorded;
      - the outcome named by D5: **not reached**.

      Task 0.3 is done. Next: MUST-PAUSE for the practitioner (the handoff note's gate and brief), then Task 0.11, in the practitioner's words.
- [x] ⬜ **0.4 — Name and fetch the two local models** `[operator]`. **SKIPPED** (2026-12-03, not reached on this route): the ceiling was read and not reached (Task 0.3, D5 row 5), and D5 says "**Not reached:** MUST-PAUSE, no download, Task 0.11 offers 'rethink'". No model was named, and no download was asked of the practitioner. The executor proposes one model per size under D2's eligibility, each with its repository, exact file, size, SHA-256 from the publisher's record and licence, re-checking what is current. Starting proposals: Qwen2.5-7B-Instruct Q4_K_M and Qwen2.5-14B-Instruct Q4_K_M.
  - The practitioner runs each download from a normal terminal into `C:\pm-models\`; the commands are given in chat with real paths.
  - Acceptance: the composer's size and SHA-256 check of each file equals the recorded values. Next: 0.5.
- [x] ⬜ **0.5 — Capability runs on the tuning set** (the processor, the cap off). **SKIPPED** (2026-12-03, not reached on this route): no local model was downloaded (Task 0.4 skipped), so no premise call or capability run was made. Per model, the fits-the-card model first: D2's one-call premise (one 40-line chunk; over 15 minutes, or a failed load, template or direct answer, means "not measurable here" and no further run), then D5's rows 1–5.
  - Amended 2026-12-03 (codex round 9, PR-HIGH-901): each model's premise report is kept as a file, whichever way it went (its `pm-summary` line names the model, the outcome and, when not measurable, the reasons), and its SHA-256 is recorded on this task. Task 0.6 reads it.
  - Before each run, the premise included (2026-12-03, Task 0.2's freeze): the three scratch hashes (D1) checked by `sha256sum`.
  - Acceptance: every report names its model id, shape, instruction hashes and failed calls, and whether it can be interpreted; Constraint 11 kept; the System log checked for standby across each run's window. Next: 0.6.
- [x] ⬜ **0.6 — The candidate list.** **SKIPPED** (2026-12-03, not reached on this route): no capability run of a larger local model exists, so no candidate list was written. D5's order applied once over the local runs; the list is written on this task before any shipping or timing run.
  - Amended 2026-12-03 (codex round 8, PR-HIGH-802): the list is written by the driver's `candidates` command from every cap-off capability report of the two local models (with the models file).
    - It applies D5 rows 1–5 and refuses a run the table would not have made, such as an S2 after a standing S1 that missed A, or a second run of one kind.
    - Its result is at most one candidate a model, the fits-the-card model's first.
    - It is written once as `.cursor/loops/pm-candidates.json` and never replaced. Its SHA-256 is recorded on this task.
  - Amended 2026-12-03 (codex round 9, PR-HIGH-901): `candidates` also takes both premise reports (`--premise-report`). Every model of the models file must be accounted for, by its capability reports or by its premise report recorded "not measurable here"; a model so recorded has no capability run. A list that leaves a model out is refused.
    - When neither model is measurable, `candidates` writes the list empty (no capability report, both premise reports, `candidate: none`). Its hash is recorded here as for any list, and the route is the None route below. Where only one model is measurable, its distance from the thresholds is recorded; a model not measurable here is recorded as such, with its premise's reasons.
  - Before `candidates` runs (2026-12-03, Task 0.2's freeze): the three scratch hashes (D1) checked by `sha256sum`.
  - Next: at least one candidate → 0.7. None → MUST-PAUSE, then 0.11 ("stop with no change"), each model's distance from the thresholds recorded. No blind set is written.
- [x] ⬜ **0.7 — The shipping configuration, the time bar and the freeze** (D7, D6). **SKIPPED** (2026-12-03, not reached on this route): there is no candidate, so no shipping or timing run was made, no card runtime was staged and no candidate record was written. For each fits-the-card candidate in order until one qualifies by D7's admission rule (all three: the capped tuning run and both timing runs): on the processor, else on the card (the card runtime's download and staging are the practitioner's `[operator]` step, commands given in chat).
  - A candidate that fails any of the three on the card, or cannot load there, is out; the next fits-the-card candidate is tried.
  - One qualifies: it is frozen as the shippable candidate, with E PASS. None, and a larger candidate exists: the first is frozen as the capability candidate, with one timing run on the processor reported and E INCOMPLETE.
  - The candidate record is written and its hash recorded here, before the blind set's author starts.
    - Amended 2026-12-03 (codex round 8, PR-HIGH-802): the freeze's inputs are its qualifying reports, the candidate list with its hash, every capability report the list came from, and, where D8's order asks, the failed qualification reports (`--ruled-out`) or the composer's recorded `--card-out`. It refuses on any check D8 names.
    - Amended 2026-12-03 (codex round 9): the freeze also takes the premise reports the list was written from (`--premise-report`, PR-HIGH-901). A failed qualification counts only on its own runtime (D7's identity, PR-MED-903): the repository's pinned wheel on the processor, and on the card the staged runtime, named by the card manifest and its hash (`--card-manifest`, `--card-manifest-sha256`; for a capability freeze on the processor these name the card runtime of the fits-the-card candidate's failed card qualification).
  - Before each run and the `freeze` command (2026-12-03, Task 0.2's freeze): the three scratch hashes (D1) checked by `sha256sum`.
  - Acceptance: every run's verdicts and seconds recorded, with its device and runtime; on the card, the manifest's hash and the smoke's proof of D7's build note.
  - Next: a frozen candidate → 0.8. None → 0.11 ("stop with no change").
- [x] ⬜ **0.8 — The blind check set and its one read** (D8). **SKIPPED** (2026-12-03, not reached on this route): there is no frozen candidate, so `talk-check-2` was never written, read or pinned. No blind set was spent. The codex author leg writes `talk-check-2` outside the repository; the composer records its hashes unread; the frozen validation passes by codes and counts; the `check` command reads it once; the set is copied in and pinned. Then the `compare` read on the spent set.
  - Amended 2026-12-03 (codex round 8, PR-MED-803): `check` claims the set before its start file, so no other record can read it. A diagnostic re-run on a spent `talk-check-2` goes only through `compare` (its folder and `--expect` named), reported only.
  - Amended 2026-12-03 (codex round 9, PR-MED-902): that `compare` is refused, before the set is opened, unless the claiming record's `check` result is published and verified. After a cut-off read, nothing of the set is read, and the practitioner's fresh-set-or-stop decision (D8) follows.
  - Before `check` and `compare` (2026-12-03, Task 0.2's freeze): the three scratch hashes (D1) checked by `sha256sum`; the candidate record also pins `pm_lib.py`'s and `pm-measure.py`'s and refuses on a difference.
  - Acceptance: bars A to D and G recorded for the one read; `test_talk_set.py` and the full desktop suite pass with the new set.
  - A cut-off read spends the set (D8) `[decision]`: a fresh set → this task again with the new folder; stop → 0.11.
  - Next, the shippable candidate: A to D and G PASS (E is already PASS) → 0.9. Anything else → 0.11.
  - Next, the capability candidate: A to D and G PASS → the practitioner is asked by name whether to preview it `[decision]`: yes → 0.9; no → 0.11 with F INCOMPLETE. Anything else → 0.11.
- [x] ⬜ **0.9 — The preview script** (D8): **SKIPPED** (2026-12-03, not reached on this route; reached only from 0.8). The script was not written. `pm-preview-kept.py`, hardened by `/review-loop`, the codex pass and `/security-review`, then frozen by SHA-256. Reached only from 0.8. Next: 0.10.
- [x] ⬜ **0.10 — The practitioner's preview (bar F)** `[operator]`. **SKIPPED** (2026-12-03, not reached on this route; reached only from 0.9). No kept recording, transcript or note was read, and bar F is unmeasured. Reached only from 0.9, with its frozen script: from a normal terminal with both builds closed, over at least two kept consultations; one paste block of counts and their tally in words. Next: 0.11.
- [x] 🟩 **0.11 — Exit** `[decision]`, by the frozen rule, in the practitioner's words:
  - **build**: the shippable candidate, with A, B, C, D, E and G PASS on the blind set and F PASS. Phase 1 follows.
  - **hardware**: the capability candidate, with A to D and G PASS on the blind set and F PASS or not run. The record says the model is too large for this laptop's card, gives its one timing reading here, and says the hardware it would need is not measured.
  - **rethink**: the ceiling was read and not reached. Close with the design question (the limit, or what the pick is asked to do).
  - **stop with no change**: anything else, a capability candidate whose preview failed included.
  - Next: 0.12.
  - **Chosen: "rethink"** (2026-12-03, the practitioner, at Task 0.3's MUST-PAUSE).
    - The composer asked: "The cloud ceiling test was read and not reached (it passed everything except one keep-out line added). The frozen rule's only exit is "rethink". How do you want to frame the design question the plan closes with?"
    - The practitioner's words: **"Rethink: what the pick is asked to do (Recommended)"**.
    - The option's description, as they read it: "Close this plan with nothing downloaded and nothing changed. The record says a stronger model fixes the small talk, and the open question is how keep-out lines are handled, for example by a fixed rule before any model sees them."
      - [2026-12-03, codex round 15, leg pmx1m] Beside the description, which stays as they read it: "a stronger model fixes the small talk" is the composer's summary of one run. In that run the cloud model met bar C with P4 (1 chat line against 27); the instruction's own share was not varied (PR-MED-1503's sibling).
    - The design question the plan closes with, as the practitioner framed it: **what the pick is asked to do**, the open part being how keep-out lines are handled, for example by a fixed rule before any model sees them. That is a question for a later plan. Whether a fixed rule would catch the line added here is not measured.
    - Why this is the only exit: D5's "Not reached" offers "rethink", and Task 0.11's "rethink" is "the ceiling was read and not reached". "build" and "hardware" need a frozen candidate read on the blind set, and none exists. No rule, bar or threshold moved after the number (Constraint 4).
    - On this route Tasks 0.4–0.10 are skipped (above), and so are Phase 1, Step H and Phase P (no "build"). Nothing under `desktop/`, `scripts/`, `extension/` or `validation/` changed; no model was downloaded; the version stays 0.5.1, installed with shadow mode on.
- [x] 🟩 **0.12 — The records**, on every route. `docs/testing/validation-harness.md` "Pick-model measurement" (CRLF kept): what was run, every table, what it means and what it cannot show; dated lines on `plan-complaint-and-plan.md`'s retained items; if the preview ran, its lines in `docs/testing/kept-recordings.md`, the threat model's "Kept recordings" and flow 27. Next: "build" → 1.0; every other exit → the plan's close.
  - Recorded (2026-12-03, leg pmx1k; the route "rethink"):
    - `docs/testing/validation-harness.md` gains "Pick-model measurement (pick-model plan, 2026-12)", after "Targeted-pick measurement". It covers:
      - what was run: the frozen tooling and its hashes, the parity proof, the cloud call's shape, the smoke and the one ceiling run;
      - every table of the ceiling report: the per-encounter table; the bars beside the local P4 row; the selection counts; the reported-only counts; the wrong-role table; the router-placement table;
      - the outcome by D5, row by row;
      - the practitioner's exit in their words;
      - what it means, marked as the executor's reading;
      - what it cannot show.

      CRLF kept (`git ls-files --eol`: `w/crlf`).
    - `plan-complaint-and-plan.md` gains three dated lines:
      - its Retained item "The language model on the graphics card, or a larger model": measured at the ceiling only, not reached on bar D, the local models never measured;
      - its Retained item "The model taking small talk out of the two sections": the ceiling's router-placement answers as a number (15 of 16 `none`, against P4's 14 of 16), not a bar;
      - its Continuation Note on the two-step pick-then-filter: not run, as D5 runs it only for a model that meets A, B and D and misses C.
    - The preview did not run, so `docs/testing/kept-recordings.md`, the threat model and flow 27 are untouched. One line in the security documents reads wider than the app; it is named in the handoff note with proposed wording, not edited here (not in this task's list).
    - This plan's Retained Follow-Up Items are written for `/document` to reconcile; the Lifecycle State is the composer's.
  - [2026-12-03, leg pmx1l] A scope addition on the practitioner's word.
    - The composer asked: "The data-flow map says "No cloud AI services", but today's developer ceiling test sent invented tuning text to a cloud model (never from the app, never real data). Should that line be corrected now, with the executor's proposed wording, as part of this plan's commit?" The practitioner answered: **"Correct the line now (Recommended)"**.
    - `docs/security/data-flow-map.md` "Explicit non-flows": the whole bullet is replaced with leg pmx1k's proposed wording, as they read it.
    - The sibling sweep, by search, corrected two more lines that list the project's network users outside the app, each with one added clause:
      - the data-flow map's opening paragraph;
      - the threat model's "Runtime offline enforcement".

      Every statement about the app, or about audio, transcripts or clinical data, stays as it was.
    - `AGENTS.md` and `PLAN.md` hold no line this call makes untrue.
    - The lines looked at and left are listed in the handoff note. CRLF is kept in both security documents.
  - [2026-12-03, leg pmx1m] The wording was made exact, on the practitioner's word.
    - The composer asked: "Should the three security sentences be made exact about what was sent (the invented tuning set plus one fixed smoke prompt) and how many calls (one measurement, 49 calls), using the proposed wording? This changes wording you approved an hour ago."
    - The practitioner answered: **"Make the wording exact (Recommended)"**. The option as they read it: "The executor applies the proposed wording to the approved line and, if it verifies the call-count point, to the two sibling sentences. A dated note records that you approved the change."
    - Applied:
      - the non-flow bullet now says "invented text only (the tuning set, and one fixed smoke prompt)" (LOW-1301);
      - the call-count point verified (PR-LOW-1503: 48 scored calls with no retry, plus the smoke's one call), so both sibling clauses now say "one developer measurement's calls".

### Phase 1 — Build (only on Task 0.11's "build"; version 0.6.0)
**SKIPPED** (2026-12-03, Task 0.11's exit "rethink"): there was no "build" exit, so none of Tasks 1.0–1.5 runs. Their text stays as the record of what a "build" would have built.
- [ ] 🟥 **1.0 — Scoped `/review-plan`** over Tasks 1.1–1.5 with Phase 0's numbers: the pin changes, the second model's pin and pack, the card runtime and the behaviour without a card, the filter's place in the job if S2 was selected.
- [ ] 🟥 **1.1 — The pick in `note_suggest.py`**: the two-key prompt and, if selected, the filter call after each pick call; the strict parsers; the model loaded for this stage only.
- [ ] 🟥 **1.2 — Placement**: admitted picks join their section as quoted lines with a `[picked]` mark and one separately acknowledged warning (the closed plan's D9).
- [ ] 🟥 **1.3 — The model**: its pin in `language_model.py` and `scripts/setup-models.py`, the model pack, and Task 1.0's decision on the card.
- [ ] 🟥 **1.4 — The Re-run and the harness** read the new stage; the seen sets re-read for harm, reported beside run 9.
- [ ] 🟥 **1.5 — Documents and version 0.6.0.**

### Step H — Hardening (Phase 1)
**SKIPPED** (2026-12-03): Phase 1 was not built. Phase 0's documents get the executor's `/review-loop` (leg pmx1k) and the composer's codex pass instead.
- [ ] 🟥 **Step H: Hardening pass**
  - [ ] 🟥 H1: `/review-loop` to convergence
  - [ ] 🟥 H2: `/simplify` — log findings; trivial → `/fix`, substantial → scoped `/review-plan`
  - [ ] 🟥 H3: `/security-review` — same routing
  - [ ] 🟥 H4: codex peer pass, code and documents as separate slices

### Phase P — The practitioner (Phase 1 built)
**SKIPPED** (2026-12-03): Phase 1 was not built, so there is nothing to approve, build, install or judge. 0.5.1 stays installed with shadow mode on.
- [ ] 🟥 **P.1 — Approvals and the live smoke on the developer build** `[operator]`.
- [ ] 🟥 **P.2 — Build of record** `[operator]`: push and dispatch `Release` on the practitioner's word.
- [ ] 🟥 **P.3 — Install 0.6.0** `[operator]`: after the re-verify from a normal terminal, shadow mode on.
- [ ] 🟥 **P.4 — Verdicts on real consultations** `[operator]`: words and counts by month, never text.

## Retained Follow-Up Items
Written 2026-12-03 at Task 0.12 (leg pmx1k), on Task 0.11's exit "rethink" (the practitioner's "Rethink: what the pick is asked to do (Recommended)"). Nothing was built and no model was downloaded; 0.5.1 stays installed with shadow mode on. For `/document` to reconcile at the close:
- **How the pick handles keep-out lines.** The practitioner framed the design question as "what the pick is asked to do"; the option they chose names keep-out lines as the open part, with a fixed rule before any model sees them as one example. The ceiling run added one keep-out line, the only bar it failed. It is unmeasured whether a fixed rule would catch that line, or keep-out lines in a real consultation. Not a recommendation: a design question for a later plan, which would need its own dated decision and measurement. `Risk if deferred: ux-degradation` · `Revisit by: the practitioner's choice of the next plan on these two sections`
- **The two larger local models, never measured.** Neither was named, downloaded or run (Tasks 0.4–0.10 skipped). The ceiling says nothing about how a model that runs on this laptop would do. `Risk if deferred: minor` · `Revisit by: a later plan that changes what the pick is asked to do, before any download`
- **The frozen tooling and sets, kept.**
  - `.cursor/loops/pm_lib.py`, `pm_ceiling.py` and `pm-measure.py`, git-ignored and frozen by SHA-256 (D1);
  - the frozen engine `cp_lib.py`, `cp-measure.py` and `cp_candidates.py`, unchanged;
  - `validation/talk/` (tuning), not spent;
  - the ceiling report `.cursor/loops/pm-ceiling-s1.md` (SHA-256 `64610f24…d328`).

  No blind set was written, so `talk-check-2` does not exist. A change to the tooling is a named re-freeze (Constraint 5). `Risk if deferred: minor` · `Revisit by: the next plan on these two sections`

## Follow-Up Continuation Notes
- The record of the measurement is `docs/testing/validation-harness.md` "Pick-model measurement (pick-model plan, 2026-12)". The one-line reading: with the same instruction P4 and the cap off, a strong cloud model met bars A, B, C and G on the 12 invented tuning consultations and failed D by one keep-out line (`tk-08`). By the frozen D5 the ceiling was not reached, so no local model was downloaded.
- The next plan is the practitioner's choice (Plan Mode, with Fable), on the design question they named, "what the pick is asked to do". The first Retained item is its seed. Nothing here needs the laptop.
- The completion-state decision pass (`/execute`, 2026-12-03, leg pmx1p). It walks the Planning Extraction Summary's 11 deferred, excluded and assumed items, by category.
  - **Deferred (2): Re-deferred.** Neither is moved here: both stay where the closed complaint-and-plan plan retains them, and that plan already holds this plan's dated lines (Task 0.12), so no new line is written there.
    - "The model taking small talk out": its trigger here, Task 0.11's exit with the number in hand, fired. The number is recorded beside that plan's Retained item: the ceiling answered `none` for 15 of the router's 16 Presenting-complaint placements and its 1 Management-plan placement. It is still unbuilt and needs its own decision (a removed line flagged, never lost).
    - "Phrase learning in shadow mode; the wording of a picked line; other sections; treatment presets": unchanged, as that plan states.
  - **Excluded (3): Resolved.** Each held for this plan's whole run:
    - "New instruction wordings": P4 was the only pick instruction. A later plan that changes what the pick is asked to do may write a new one, under its own dated decision.
    - "A second cloud ceiling": the one reading decided the route.
    - "No runtime change or source build": nothing under `desktop/` changed.
  - **Accepted Assumptions (6):**
    - 1 (the ceiling may be flattered) and 2 (the cloud model's approximations): **Resolved**, applied as written. "Not reached" was read as strong evidence, and the ceiling was one reading, never a bar.
    - 3 (choosing among local candidates): **Superseded**, since no local candidate was measured.
    - 4 (text level only): **Carried Forward**, inside the first Retained item. Whether keep-out lines in a real consultation behave the same is unmeasured.
    - 5 (the larger model fits memory) and 6 (speed scales with size): **Re-deferred**, inside the second Retained item. Both are untested until a larger model is downloaded.
  - **The choice of continue, retain or fully complete.** The practitioner's exit "rethink" already chose: close this plan with the result recorded, and take the design question to a later plan. That is "retain for later", so the state is Completed — Follow-ups Retained. The plan is not archivable while its three Retained items stand. The category classifications above are the executor's proposal; the composer may put them to the practitioner by category.

---
*Plan saved to: .cursor/plans/plan-pick-model.md*
*To resume in a new session: open a fresh Agent (Ctrl+I), run /start-session, then run /load-plan*
