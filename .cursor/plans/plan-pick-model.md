# Feature Implementation Plan
**Feature:** pick-model (is a stronger model the fix for the complaint-and-plan pick? The frozen measurement is re-run with the model as the only thing that changes: a cloud ceiling test on invented text, then two bigger local models; the pick is built, as version 0.6.0, only if a model that fits this laptop passes every frozen bar)
**Overall Progress:** `0%` (0 of 23 tasks done)

## Lifecycle State
- Active

## Completion Status
- Completion timestamp: —
- Main implementation complete: No
- Ready for archive: No

## Plan Lineage
- Parent plan: None. It takes up two Retained Follow-Up Items of `plan-complaint-and-plan.md` (closed 2026-12-03 with no change): "The language model on the graphics card, or a larger model" (its trigger fired: quality failed on bar C, time passed) and the unbuilt "two-step pick-then-filter" its Continuation Notes name. It reuses that plan's sets, bars and frozen scratch.
- Follow-up plans: None

## Goal
The practitioner wants Presenting complaint and Management plan filled from the conversation, with no dictation. The complaint-and-plan plan showed the local model (Qwen3-4B) finds the right lines (a complaint line and a plan line in 8 of 8 blind consultations, against today's cue rules' 1 and 0) and fails one bar: it adds small talk (43 chat lines over 8 consultations). Five instruction wordings did not fix that. This plan tests the one thing no plan has tested: whether a stronger model does the same job cleanly. It re-runs the frozen measurement with the frozen instruction, changing only the model, and measures one structural variant beside it (pick, then filter). Phase 1 builds the pick only on a "build" exit.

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
  - The pick instruction is P4 exactly as frozen in `cp_candidates.py`. No new pick wording is written.
  - The engine is the frozen `cp_lib.py`, unchanged: every prompt, parse, admission, placement, score, bar and timing verdict is its function.
  - The driver `pm-measure.py` is new. It loads `cp_lib.py`, `cp_candidates.py` and `cp-measure.py` by path, each under its recorded hash, and reuses the frozen `open_set`, `run_encounter` and `render_candidate`. It adds only what the frozen command line cannot do: choose the model, the shape and the instruction, run with the cap off, and fix the set and config folders itself.
    - A capped run calls the frozen `run_encounter`. An uncapped run uses a twin that differs by `max_seconds` alone (the self-check pins the two equal on a fixture the cap never reaches).
    - The driver takes no `--config`: it reads `validation/config`, prints that folder's digest in every report and refuses when it differs from the digest recorded at Task 0.2 (peer round 1, PR-MED-006).
  - **Parity** before any new model is trusted: the driver with the shipped 4B model, P4, the pick alone and the cap on gives the same report as the frozen command line run in the same session, and both agree with the closed plan's P4 tuning row.
    - Build note (peer rounds 2 and 3, PR-LOW-201, PR-LOW-301): the report holds elapsed seconds, which differ run to run, and the driver adds a header and counters the frozen command line does not print. Parity compares the fields both print that do not depend on the clock (counts, verdicts, cap and coverage outcomes); the driver's added fields are checked on their own, and the historical row is compared only on the fields it published.
  - **The format fix**, the one exception, named before it runs: allowed once per model, for the pick instruction only, when that model's first run answers fewer than 80 % of the asked lines. It may change how the answer is asked for (the example, the answer line), never the two definitions. It is recorded as that model's own instruction with its hash, and it replaces P4 for that model in every later run (D5's table).
  - Rejected: per-model wording (the closed plan already did that five times); driving the frozen command line through its model factory (it cannot turn the cap off, take a repaired instruction or fix the set).
- **D2 — The model registry** (`pm_lib.py`; local models only). Each entry: a short name, the file path under `C:\pm-models\`, size, SHA-256, context 4096, device.
  - An entry is built by `LocalLanguageModel(model_path=…, expected_sha256=…, expected_size=…)` and wrapped so `model_id` reads `<repository>:<file>@<device>`.
  - **Eligibility:** an instruct release that answers directly, with no reasoning block by default; one GGUF file at Q4; a licence that allows shipping (Apache-2.0 or MIT). "Fits the card": a file of 5.2 GB or less. "Larger": 9.5 GB or less. The size limit is a shipping rule for this laptop's card, not a measured speed.
  - Build note (peer round 1, PR-LOW-002): the constructor's own smoke accepts any reply and lets the runtime choose the chat template, so each model's one-call premise (Task 0.5) also checks that it loads, that its template is the model's own and that it answers directly. A model that fails this is recorded "not measurable here"; a low answer rate is never read as quality before it.
- **D3 — The ceiling adapter** (decision 0.A; its own module `pm_ceiling.py`). A `LanguageModel` whose `complete` runs one `claude` print-mode call.
  - **One entry point.** Only the driver's `ceiling` command imports `pm_ceiling.py`. That command takes no set and no config argument. It opens `validation/talk/` once through the frozen `open_set` with `expect` set to the tuning set's recorded combined hash, checks the kind is the tuning kind, and builds every prompt from that one snapshot. A changed tuning file, another folder or a check set is refused before any child process starts. `pm_lib.py` and the preview never import the module (the self-check reads their sources for it).
  - **What goes out, and nothing else:** the system text (P4, its format fix, or F1) and the user text the frozen `build_prompt` or the filter makes: call-local numbers, the speaker label and the line's words, and in a filter row the section key the pick answered. No file name, encounter id, target label or path.
  - **The call, frozen at Task 0.2 with its exact argument list:** run from an empty folder outside the repository; the system prompt replaced; no built-in tools; no MCP servers; no project, user or local settings, memory or slash commands; no session saved; the user text on standard input; JSON output. A smoke with a fixed harmless prompt records the resolved settings from the call's own report (one turn, no tool use, the model id), apart from its answer.
  - **Model:** the strongest the CLI offers on the task's day (`claude-fable-5-2`, else `claude-opus-5-5`), recorded with the CLI version.
  - **Limits:** `count_tokens` is bytes divided by 3, rounded up. A reply is cut to four characters per allowed token before it is returned. A call has 300 s; a call that fails (non-zero exit, timeout, empty reply) is tried once more. A call that fails twice is a **transport failure**: it fails its chunk as a local model's error does, and the adapter counts it (a pick call or a filter call alike). A retry that succeeds is counted and changes nothing.
    - Build note (peer round 2, PR-LOW-203): the cut can end inside a row and turn a row the parser would refuse into a valid one. A row cut mid-line is dropped; the over-long-reply fixture checks it.
  - Whether a ceiling run can be interpreted is D5's rule, read before its bars.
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
  - So at most three scored tuning runs a model (S1, S1 again, S2), nine in all. Outside that count, and each listed on its task: the two parity runs, one premise call a local model, the one ceiling repeat below, the shipping and timing runs of D7, the one blind read, the comparison read on the spent set.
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
    - Every timing report records its start instant and the configuration it ran. The freeze checks two different reports, the same configuration, and starts at least 3,600 s apart (peer round 3, PR-MED-302).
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
    - the instructions' exact text with their hashes (P4 or its format fix, and F1 under S2), so a repaired instruction chosen after the tooling's freeze still reaches the blind read and the preview from a checked source (peer round 2, PR-LOW-205);
    - the config digest; the hashes of `cp_lib.py`, `cp_candidates.py`, `cp-measure.py`, `pm_lib.py` and `pm-measure.py`; and on the card, D7's manifest.
  - **The blind set** `validation/talk-check-2/`: 8 consultations, ids `tc-01`…`tc-08`, written by a codex author session from a byte copy of the frozen `SPEC.md` alone, under the closed plan's D7 custody (written outside the repository, hashes recorded unread, validated by codes and counts only, read once, then copied in byte for byte). It is written only once a candidate is frozen.
  - **The one read** is the driver's `check` command. It refuses unless the candidate record verifies hash for hash, holds the evidence its kind needs, and the set passes `expect`.
    - **Nothing is shown while it runs.** `check` has no verbose mode and prints no answer, count or progress figure before the end.
    - **Two files tell its state.** The state belongs to one record and one set: each file's name carries both hashes, so a fresh set starts with neither. Neither file is ever replaced or deleted:
      - the **start file**, created before the first model call by a create that fails if the file exists;
        - Build note (peer round 4, PR-HIGH-402, verified leave-to-build): the start file is flushed to disk before the first model call, and `check` ends without scoring if that flush fails; the published result is flushed the same way before it is shown.
      - the **result file**: the whole report is first written under a private name, flushed and checked (it ends with a fixed last line carrying both hashes), then published under its final name by a rename that fails if that name exists. Only a published result is shown.
    - **Its three states** (peer rounds 2 and 3, PR-HIGH-204, PR-HIGH-303, PR-HIGH-304):
      - no start file: the read may begin. A refusal before it spends nothing.
      - a start file and a published result: the read is final. `check` shows it again and makes no model call.
      - a start file and no published result: `check` makes no model call and says so. Either the read is still running, or it was cut off.
    - **A cut-off read spends the set.** Nothing of it was seen, but there is no repeat on the same set: a simple rule that a second process can never break. `[decision]`: the practitioner chooses a fresh set (a new author, the same SPEC, a new folder, the same candidate record) or stop. Put to the practitioner at Task 0.1.
  - **A defect found after a final read** that could change the check's numbers, or which candidate earned the read, makes the verdict unusable. That covers the engine, the driver, the filter, the candidate order and the timing, and the evidence that ruled an earlier candidate out as much as the evidence that let this one in (a failed run later found to be invalid), whether or not the winning record pins it (peer round 4, PR-HIGH-401). The preview and every exit that rests on the blind verdict wait for the decision below. The set is spent and a re-run on it is diagnostic only. `[decision]`: the practitioner chooses a fresh blind set, read after everything is qualified again under a new record, or stop (the closed plan's Constraint 3, carried; its timing-only exception is not carried, because here timing helps choose the candidate: peer rounds 2 and 3, PR-HIGH-205, PR-HIGH-305).
  - A defect in the preview script alone, which the record does not pin: a new review, a new hash and a repeat of the preview reading it affected.
  - The spent `validation/talk-check/` may be read once by the frozen candidate through its own `compare` command, as a **reported comparison** with the 4B result. It is never a bar.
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
- **Phase 1 (decided at Task 1.0, production-impacting):** a second pinned model in `scripts/setup-models.py` and the model pack (about 5 GB more); if the card is needed, its runtime in the installer and the behaviour on a computer without one.

## Critical Constraints
1. **The agent never reads, plays or describes a kept recording, transcript or note.** Nothing is read under `%LOCALAPPDATA%`, any `past_sessions` folder, or any real `.wav` / `.enc`, with the standing exception that the agent's synthetic runs load the developer build's model files.
2. **The cloud model sees the invented tuning set only**, through the one entry point of D3. No check set, and nothing from a real consultation, is ever sent anywhere. The preview has no path to the cloud adapter.
3. **Model text never reaches the note, a log or a report.** Line numbers and fixed keys only, strictly parsed. Reports hold numbers, ids and section keys.
4. **The rules are frozen before any number (Task 0.1). A blind set is scored once (D8). A failed or incomplete bar is a finding, never a reason to move a bar, and never counts as met.**
5. **The frozen engine, the frozen command line and P4 are not edited.** If a run cannot be made without a change to one, that change is named, hardened by review, re-frozen by hash and recorded before the next run. Tuning runs read under the old hash are repeated; a blind read is never repeated on that ground (D8 says what happens to it).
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
    - the freeze's timing check: one report given twice, two passes 3,599 s apart (both refused), two passes 3,600 s apart on one configuration (accepted);
    - the config digest refusal;
    - the card runtime on a synthetic fixture: mock wheels staged by the same command the practitioner will run pass the verifier; then a missing file, an extra file or a changed one before the first manifest, and a file changed after it, each refuse before anything is imported or read.
      - Build note (peer round 5, PR-LOW-501): two mock wheels that hold the same path. The same bytes satisfy both; different bytes refuse before any import, in either staging order (a verifier must not keep only the last hash for a path).
  - The frozen hashes of `cp_lib.py`, `cp-measure.py` and `cp_candidates.py` checked before every run.
  - The parity runs (D1).
  - `desktop/tests/test_talk_set.py`, then from `desktop/`: `ruff check . && mypy && ..\.venv\Scripts\python.exe -m pytest -q < /dev/null`, once after `talk-check-2` lands.
  - The practitioner's preview run, its paste block and their tally in words.
- **Phase 1:** the desktop suite, `ruff`, `mypy`; extension `npm run qa`; the pin changes named at Task 1.0; the practitioner's live smoke.

## Deferred / Out of Scope
See the Planning Extraction Summary's Deferred and Excluded lists (state-once).

## Current State / Handoff Note
- Last completed step: Planning complete; hardened by `/review-plan` on 2026-12-03; codex plan peer review rounds 1–5 applied, converged at round 5 of 5 (2026-12-03)
- Current in-progress step: None
- Immediate next action: `/execute-loop` from Task 0.1. Two other runs still claim this checkout (stronger-voice, mode none; past-sessions-backup, its own worktree), so the wizard takes the Custom path as before.
- Open blockers / open questions: None
- Last plan sync: 2026-12-03

## Review History
- 2026-12-03 round 1: 0 CRIT / 6 HIGH / 6 MED / 4 LOW; skew=none; action=none — Codex plan peer-review (gpt-6.2-astra high, standalone `/peer-loop plan review`); all 16 verified and applied: 12 build-affecting amended (7 of them settled by two simpler designs: the filter as a model wrapper, and one new driver over the frozen engine), 3 left to the build as build notes, 1 record-only
- 2026-12-03 round 2: 0 CRIT / 6 HIGH / 2 MED / 7 LOW; skew=fix-induced; action=strengthen-siblings — Codex plan peer-review (round 2 of 5, the sections round 1 amended); all 15 verified and applied: 8 build-affecting amended (1 settled by a simpler design: no shortcut for the processor's capped run), 5 left to the build as build notes, 2 record-only; the stop rule did not fire (8, lower than round 1's 12)
- 2026-12-03 round 3: 0 CRIT / 5 HIGH / 2 MED / 2 LOW; skew=fix-induced; action=strengthen-siblings — Codex plan peer-review (round 3 of 5, the sections round 2 amended); all 9 verified and applied: 7 build-affecting amended (3 settled by simpler designs: no repeat of a cut-off blind read, and no timing-only exception after a final read), 2 left to the build as build notes; the stop rule did not fire (7, lower than round 2's 8)
- 2026-12-03 round 4: 0 CRIT / 2 HIGH / 1 MED / 1 LOW; skew=fix-induced; action=none — Codex plan peer-review (round 4 of 5, the sections round 3 amended); all 4 verified and applied: 2 build-affecting amended (PR-HIGH-401, PR-MED-401), 2 left to the build as build notes (PR-HIGH-402 re-labelled from build-affecting, PR-LOW-401)
- 2026-12-03 round 5: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; skew=fix-induced; action=none — Codex plan peer-review (round 5 of 5, the sections round 4 amended); 1 finding, leave-to-build, applied as a build note; converged (no new build-affecting finding at round 5 of 5)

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

## Tasks
Tasks carry labels as the template defines: `[operator]` (the practitioner's act), `[decision]` (a recorded decision). No task is `[executor: premium-only]`: the whole plan runs on a premium executor. Each Phase 0 task ends with where it goes next; **every route ends at Task 0.11 and then Task 0.12**.

### Phase 0 — Measure (scratch and sets only; no product change)
- [ ] 🟥 **0.1 — Freeze the rules** `[decision]`. The executor writes one brief for the practitioner: D5's run table, ceiling rule and candidate order; D6's carried bars and the configuration each is read in; D7's shipping rule; D8's rule for a cut-off or unusable blind read; Task 0.11's exits. The practitioner confirms or changes them before any model runs.
  - Five points the peer review marked as the practitioner's own, each put by name with the plan's proposal: where the one format fix goes (D5 rows 1 and 4); that the larger model is ruled out of shipping by its size, with its speed here reported and the hardware it needs not measured (D2, D6); that a cut-off blind read spends the set, with a fresh set or stop as the choice (D8); that under S2 a chunk admitted before the cap finishes its pick and its filter (D4); the one ceiling repeat after a "not read" (D5).
  - Also one dated line on `plan-complaint-and-plan.md`'s two Retained items this plan takes up ("taken up by `plan-pick-model.md`").
  - Acceptance: the practitioner's words are recorded on this task; no run of any model precedes it. Next: 0.2.
- [ ] 🟥 **0.2 — The scratch tooling.** `pm_lib.py` (the registry, the identity wrap, `FilteringModel`, F1 and its parser, the candidate record), `pm_ceiling.py` (D3) and `pm-measure.py` (D1; commands for the ceiling, a local capability run, a qualifying run, timing, `check`, `compare`) in `.cursor/loops/` (git-ignored).
  - Reports are the frozen renderer's, with the driver's own header (model id, shape, instruction hashes, device and runtime, cap on or off, config digest, and on a timing run its start instant) and the wrapper's and adapter's counts: numbers, ids and section keys only. Raw completions are shown only by a foreground verbose mode, on the tuning set; `check` and `compare` have none.
  - Recorded on this task: the ceiling call's exact argument list and its smoke's settings; F1's text hash; `validation/config`'s digest.
  - Hardened by `/review-loop` and the codex pass, then frozen by SHA-256.
  - Acceptance: `--self-check` exit 0; the two parity runs equal each other and the closed plan's P4 tuning row (A 12, B 12, C 7 / 1, chat added 27). Next: 0.3.
- [ ] 🟥 **0.3 — The ceiling test.** D5's rows 1–5 for the cloud model on `validation/talk/`.
  - Acceptance: one report per run under `.cursor/loops/`; the model id, CLI version, retries and transport failures recorded; the outcome named reached, not reached or not read, by D5.
  - Next: reached → 0.4. Not reached → MUST-PAUSE, then 0.11 ("rethink"). Not read → MUST-PAUSE `[decision]`, D5's three choices: the one repeat (then this line again, without the repeat), 0.4 without a ceiling, or 0.11 ("stop with no change").
- [ ] 🟥 **0.4 — Name and fetch the two local models** `[operator]`. The executor proposes one model per size under D2's eligibility, each with its repository, exact file, size, SHA-256 from the publisher's record and licence, re-checking what is current. Starting proposals: Qwen2.5-7B-Instruct Q4_K_M and Qwen2.5-14B-Instruct Q4_K_M.
  - The practitioner runs each download from a normal terminal into `C:\pm-models\`; the commands are given in chat with real paths.
  - Acceptance: the composer's size and SHA-256 check of each file equals the recorded values. Next: 0.5.
- [ ] 🟥 **0.5 — Capability runs on the tuning set** (the processor, the cap off). Per model, the fits-the-card model first: D2's one-call premise (one 40-line chunk; over 15 minutes, or a failed load, template or direct answer, means "not measurable here" and no further run), then D5's rows 1–5.
  - Acceptance: every report names its model id, shape, instruction hashes and failed calls, and whether it can be interpreted; Constraint 11 kept; the System log checked for standby across each run's window. Next: 0.6.
- [ ] 🟥 **0.6 — The candidate list.** D5's order applied once over the local runs; the list is written on this task before any shipping or timing run.
  - Next: at least one candidate → 0.7. None → MUST-PAUSE, then 0.11 ("stop with no change"), each model's distance from the thresholds recorded. No blind set is written.
- [ ] 🟥 **0.7 — The shipping configuration, the time bar and the freeze** (D7, D6). For each fits-the-card candidate in order until one qualifies by D7's admission rule (all three: the capped tuning run and both timing runs): on the processor, else on the card (the card runtime's download and staging are the practitioner's `[operator]` step, commands given in chat).
  - A candidate that fails any of the three on the card, or cannot load there, is out; the next fits-the-card candidate is tried.
  - One qualifies: it is frozen as the shippable candidate, with E PASS. None, and a larger candidate exists: the first is frozen as the capability candidate, with one timing run on the processor reported and E INCOMPLETE.
  - The candidate record is written and its hash recorded here, before the blind set's author starts.
  - Acceptance: every run's verdicts and seconds recorded, with its device and runtime; on the card, the manifest's hash and the smoke's proof of D7's build note.
  - Next: a frozen candidate → 0.8. None → 0.11 ("stop with no change").
- [ ] 🟥 **0.8 — The blind check set and its one read** (D8). The codex author leg writes `talk-check-2` outside the repository; the composer records its hashes unread; the frozen validation passes by codes and counts; the `check` command reads it once; the set is copied in and pinned. Then the `compare` read on the spent set.
  - Acceptance: bars A to D and G recorded for the one read; `test_talk_set.py` and the full desktop suite pass with the new set.
  - A cut-off read spends the set (D8) `[decision]`: a fresh set → this task again with the new folder; stop → 0.11.
  - Next, the shippable candidate: A to D and G PASS (E is already PASS) → 0.9. Anything else → 0.11.
  - Next, the capability candidate: A to D and G PASS → the practitioner is asked by name whether to preview it `[decision]`: yes → 0.9; no → 0.11 with F INCOMPLETE. Anything else → 0.11.
- [ ] 🟥 **0.9 — The preview script** (D8): `pm-preview-kept.py`, hardened by `/review-loop`, the codex pass and `/security-review`, then frozen by SHA-256. Reached only from 0.8. Next: 0.10.
- [ ] 🟥 **0.10 — The practitioner's preview (bar F)** `[operator]`. Reached only from 0.9, with its frozen script: from a normal terminal with both builds closed, over at least two kept consultations; one paste block of counts and their tally in words. Next: 0.11.
- [ ] 🟥 **0.11 — Exit** `[decision]`, by the frozen rule, in the practitioner's words:
  - **build**: the shippable candidate, with A, B, C, D, E and G PASS on the blind set and F PASS. Phase 1 follows.
  - **hardware**: the capability candidate, with A to D and G PASS on the blind set and F PASS or not run. The record says the model is too large for this laptop's card, gives its one timing reading here, and says the hardware it would need is not measured.
  - **rethink**: the ceiling was read and not reached. Close with the design question (the limit, or what the pick is asked to do).
  - **stop with no change**: anything else, a capability candidate whose preview failed included.
  - Next: 0.12.
- [ ] 🟥 **0.12 — The records**, on every route. `docs/testing/validation-harness.md` "Pick-model measurement" (CRLF kept): what was run, every table, what it means and what it cannot show; dated lines on `plan-complaint-and-plan.md`'s retained items; if the preview ran, its lines in `docs/testing/kept-recordings.md`, the threat model's "Kept recordings" and flow 27. Next: "build" → 1.0; every other exit → the plan's close.

### Phase 1 — Build (only on Task 0.11's "build"; version 0.6.0)
- [ ] 🟥 **1.0 — Scoped `/review-plan`** over Tasks 1.1–1.5 with Phase 0's numbers: the pin changes, the second model's pin and pack, the card runtime and the behaviour without a card, the filter's place in the job if S2 was selected.
- [ ] 🟥 **1.1 — The pick in `note_suggest.py`**: the two-key prompt and, if selected, the filter call after each pick call; the strict parsers; the model loaded for this stage only.
- [ ] 🟥 **1.2 — Placement**: admitted picks join their section as quoted lines with a `[picked]` mark and one separately acknowledged warning (the closed plan's D9).
- [ ] 🟥 **1.3 — The model**: its pin in `language_model.py` and `scripts/setup-models.py`, the model pack, and Task 1.0's decision on the card.
- [ ] 🟥 **1.4 — The Re-run and the harness** read the new stage; the seen sets re-read for harm, reported beside run 9.
- [ ] 🟥 **1.5 — Documents and version 0.6.0.**

### Step H — Hardening (Phase 1)
- [ ] 🟥 **Step H: Hardening pass**
  - [ ] 🟥 H1: `/review-loop` to convergence
  - [ ] 🟥 H2: `/simplify` — log findings; trivial → `/fix`, substantial → scoped `/review-plan`
  - [ ] 🟥 H3: `/security-review` — same routing
  - [ ] 🟥 H4: codex peer pass, code and documents as separate slices

### Phase P — The practitioner (Phase 1 built)
- [ ] 🟥 **P.1 — Approvals and the live smoke on the developer build** `[operator]`.
- [ ] 🟥 **P.2 — Build of record** `[operator]`: push and dispatch `Release` on the practitioner's word.
- [ ] 🟥 **P.3 — Install 0.6.0** `[operator]`: after the re-verify from a normal terminal, shadow mode on.
- [ ] 🟥 **P.4 — Verdicts on real consultations** `[operator]`: words and counts by month, never text.

## Retained Follow-Up Items
None yet.

## Follow-Up Continuation Notes
None yet.

---
*Plan saved to: .cursor/plans/plan-pick-model.md*
*To resume in a new session: open a fresh Agent (Ctrl+I), run /start-session, then run /load-plan*
