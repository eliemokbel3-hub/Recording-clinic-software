# Feature Implementation Plan
**Feature:** third-voice (a second non-practitioner voice gets its own speaker label — measured first, built only on the numbers; version 0.5.1 only on a "build" exit — amended from 0.4.4 on 2026-11-28, after the Past-sessions backup reached `origin/main` as 0.5.0)
**Overall Progress:** `38%` (10 of 26 tasks done: 0.1 to 0.6, 0.8 to 0.10, and C.1. Skipped, and so never to be done: Task 0.7, and on Task 0.9's "No change (Recommended)" Phases 1, 2, 3 and P, 15 tasks; 16 in all. Nothing is left in this plan.)

## Lifecycle State
- Completed — Follow-ups Retained

## Completion Status
- Completion timestamp: 2026-11-29 (Task 0.9, the practitioner's "No change (Recommended)"; the plan side of C.1 by leg tvx17, 2026-11-29T08:51+11:00; `/document` by the composer). The Phase 0 close commit carries Tasks 0.10 and C.1, made on the practitioner's "Commit now (Recommended)".
- Main implementation complete: Yes (nothing was to be built on "no change"; the measurement, its records and their review are done)
- Ready for archive: No (the plan holds Retained Follow-Up Items; the run's close is the composer's)

## Plan Lineage
- Parent plan: None. It takes up decision D-S1 (`plan-phase3a-note-pipeline.md` D-S1 and Task 2.3; the Deferred items of `plan-practitioner-profile.md`, `plan-phase2-recording-transcription.md` and `plan-clinic-smoke.md`; `plan-stronger-voice.md`'s Excluded "A third voice in the room").
- Follow-up plans: None

## Goal
With the practitioner's voice enrolled, every segment that is not theirs is one label, `speaker_2`, so a parent, carer, interpreter or partner is merged into the patient's label without a word. Measure, on synthetic speech and on the practitioner's own recordings, whether a rule can give a second non-practitioner voice the label `speaker_3` without ever splitting one voice in two. Build it (version 0.5.1, on top of the backup's 0.5.0) only if a rule meets every bar fixed here before any number; otherwise close with no change and record D-S1 as measured and not built. Shadow mode stays on either way.

## Planning Extraction Summary

**Workflow Schema:** v22

**Executor tier:** entirely premium — planned on Fable (`claude-fable-5-2`); executor Opus-class (`claude-opus-5-5`) through `/execute-loop`, cross-family peer codex; tier-gap dosing applied (the split rule, the row table and its order, the bars, the measurement set's specification, the named test pins and per-task acceptance criteria are fixed below so the executor designs nothing)

Planning sources: the native plan approved 2026-11-28 and its planning conversation (three read-only explorations of the speaker code, the earlier plans' decisions and the measurement tooling); the code re-read on 2026-11-28 at `main` `0f8d987`; the practitioner's five answers of that day (decisions 0.A–0.E below). The two `/explore` scratches that exist were offered and declined ("Neither (Recommended)").

### Agreed Scope (Build Now)
- **A measurement-only synthetic set** `validation/third-voice/` (20 invented scripts, D8): 16 in which a third person takes a real part, 4 long two-voice ones. Never a validation gate set.
- **Phase 0, the measurement** (scratch tooling under `.cursor/loops/`, plus the set and its one test): every row of the fixed table (D5) evaluated against bars A–E (D7) on the seven seen sets and the new set; the practitioner's stitched-recordings check; the practitioner's decision of D-S1.
- **On a "build" decision only:** `transcription.split_remainder` and its one call (D1–D4), for a family-V row the in-memory vector owner (D6), the tests, the regression phase, the merge of `origin/main` (the backup's 0.5.0) into this checkout, version 0.5.1, the documents, hardening, a build of record and the install.
- **On "no change":** the records and the close (Task C.1).
- **Dated lines on D-S1's homes** at the start (the evidence decision) and at the close (the outcome).

### Deferred — Actionable Later
- **More than one extra label (a fourth voice).**
  - Why deferred: three installed synthetic voices are all that can be measured (D3).
  - Intended future outcome: the remainder split into up to three labels.
  - Relevant files / subsystems: `transcription.split_remainder`; `validation_set.py` (`MIN_VOICES`, the voice baseline).
  - Dependencies / prerequisites: a fourth installed voice and a new set.
  - Recommended next action: none until a real four-voice consultation is seen.
  - Risk if deferred: ux-degradation: a fourth voice joins the nearer of the two other labels and the clinician corrects it on review.
  - Revisit by: the first real consultation with four people speaking.
- **The no-profile path and the no-match branch.** They still run the two-way clustering over every segment (`transcription.py:983`, `:1746`).
  - Why deferred: clinical use is enrolled; an unenrolled recording has no anchor for "the practitioner", so the remainder cannot be defined.
  - Intended future outcome: an estimated count for an unenrolled recording.
  - Relevant files / subsystems: `_cluster_embeddings`, `attribute_speakers`' no-match branch.
  - Dependencies / prerequisites: this plan's exit; its own measurement.
  - Recommended next action: none.
  - Risk if deferred: minor: an unenrolled recording keeps today's two labels.
  - Revisit by: a second practitioner using the app without enrolling.
- **Letting the clinician relabel a line's speaker on the Review screen.** No such control exists today (the only speaker control is the "which label is the clinician" choice, `ui/transcript.py:589-625`).
  - Why deferred: a new review control with its own custody and learning consequences; not needed to measure or build the split.
  - Intended future outcome: a per-line speaker correction.
  - Relevant files / subsystems: `ui/transcript.py`, `ui/review.py`, `ui/models.py`.
  - Dependencies / prerequisites: the UI refresh's Phase 6 timing; this plan's exit.
  - Recommended next action: plan it if the pilot's findings register gains a second `speaker-labels` row.
  - Risk if deferred: ux-degradation: a wrong label is seen but cannot be corrected in the app.
  - Revisit by: the clinic 1 exit gate.
- **Naming the other labels' roles, and withholding the "Pt reports" frame for a third label.** The prose stage frames every non-clinician line as the patient's (`prose_style.py:181-184`, `:397`; threat-model residue (r3)).
  - Why deferred: a third label says "another voice", not who is the patient; choosing the patient among the others is a new decision and a new control.
  - Intended future outcome: the patient frame only for the label confirmed as the patient.
  - Relevant files / subsystems: `prose_style.py`, `note.section_other_voice`, `ui/transcript.py`.
  - Dependencies / prerequisites: a built split.
  - Recommended next action: decide with the two-tier clinician label (`plan-stronger-voice.md` Deferred), before shadow mode is turned off.
  - Risk if deferred: correctness: a carer's first-person line can still be written as the patient's in a prose style; shadow mode and the clinician's review are the controls.
  - Revisit by: the decision to turn shadow mode off.
- **A real three-voice recording.** `plan-clinic-smoke.md` P.6 still measures one "if the clinic yields it".
  - Why deferred: none exists, and none can be made without every person heard having signed.
  - Intended future outcome: one real-speech number for finding a third voice.
  - Relevant files / subsystems: `scripts/measure-speakers.py` (its `enrolled` condition includes the split once built).
  - Dependencies / prerequisites: clinic use; consent of everyone heard.
  - Recommended next action: measure it at P.6 as that plan says.
  - Risk if deferred: correctness: how well two real same-gender voices are told apart is unmeasured (decision 0.A).
  - Revisit by: `plan-clinic-smoke.md` P.6.

### Excluded — Revisit Only If Needed
- **A mock recording with two consenting adults.** Offered twice on 2026-11-28 and not chosen (0.A, 0.D).
  - Why excluded: the clinic smoke retired mock recordings on 2026-10-09; a one- or two-take sample decides little.
  - When to revisit: if this plan closes on bar B alone and the practitioner wants a real-voice reading.
  - Relevant files / subsystems: `docs/testing/speaker-measurement.md`.
  - Recommended next action (if any): none.
- **Any change to matching the practitioner** (the pass mark, the recovery mark, `attribute_speakers`, `enrolled_cluster`). Owned by `plan-stronger-voice.md` C5 and C6.
  - Why excluded: frozen there; a change repeats that plan's measurement.
  - When to revisit: only by its own dated decision.
  - Relevant files / subsystems: `speaker_embedding.py`, `transcription.py:908-1031`.
  - Recommended next action (if any): none.
- **A new model, a new Python dependency, or a gated model** (pyannote, scipy, scikit-learn).
  - Why excluded: the local-only, SHA-pinned, no-torch posture; neither scipy nor scikit-learn is in the build lock (`desktop/requirements-build.txt`).
  - When to revisit: never under this plan.
  - Relevant files / subsystems: `packaging/`, `scripts/setup-models.py`.
  - Recommended next action (if any): none.

### Accepted Assumptions — Revalidate Later
- **Synthetic voices are easier to tell apart and steadier than real ones.** Bars A and B on computer voices are an upper bound for finding a voice and a weak guard against splitting one.
  - Why accepted for now: decision 0.A; the stitched check (bar C) is the real-speech guard for the practitioner's own voice.
  - Risk if assumption becomes false: a real patient's voice is split in two, which breaks the same-speaker carries and the reply flag within their speech and shows a person who is not there.
  - Trigger for revisit: the first shadow consultation on a built 0.5.1 where a two-person consultation shows three labels; `plan-clinic-smoke.md` P.6.
  - Recommended next action: a findings-register row and a new dated decision on the split's constants.
- **The kept two-person consultations are an optional sanity word, not a bar** (decision 0.C, the practitioner's words "Optional sanity only").
  - Why accepted for now: the practitioner's choice; two or three recordings.
  - Risk if assumption becomes false: as the item above.
  - Trigger for revisit: as the item above.
  - Recommended next action: run the optional check at Task 0.7 if time allows; its word is recorded beside bar C and gates nothing.
- **The practitioner's thirteen script recordings still exist in the measurement folder** (decision 0.B, "Yes, still there").
  - Why accepted for now: the practitioner's answer; the agent never opens that folder.
  - Risk if assumption becomes false: Task 0.7 cannot run until they are recorded again with the stronger-voice reading script (about 20 minutes).
  - Trigger for revisit: Task 0.7's script reports a missing file.
  - Recommended next action: re-record, then run.
- **`C:\sv-sets` (built 2026-11 for the stronger-voice plan) is still a faithful build of the seven seen sets.** The scripts have not changed since (`git log --since=2026-11-19 -- validation/` is empty, checked 2026-11-28).
  - Why accepted for now: Task 0.3 checks every script copy there byte for byte against the repository before any use.
  - Risk if assumption becomes false: a set is rebuilt, about an hour.
  - Trigger for revisit: Task 0.3's check.
  - Recommended next action: rebuild the differing set with `scripts\build-validation-set.py`.

### Key Design Decisions
Each is stated once in `## Design Decisions`; the practitioner's decisions of 2026-11-28 are:
- **0.A — evidence:** "Synthetic + your recordings (Recommended)". D-S1 is decided from synthetic sets and the practitioner's stitched recordings, not from the clinic smoke's P.6. Still applies to follow-up work: Yes.
- **0.B — voice vectors:** "Measure both, prefer none held (Recommended)" (D4, D5, D6). Still applies: Yes.
- **0.C — kept recordings:** "Optional sanity only". Still applies: Yes.
- **0.D — the third-voice evidence:** "New synthetic set (Recommended)", after the hardening pass found that no third voice in the existing sets says more than 37 words (D8). Still applies: Yes.
- **0.E — old exploration notes:** "Neither (Recommended)". Still applies: No.

## Key Findings

### Files / Symbols Involved
All under `desktop/src/scribe_desktop/` unless a path says otherwise; line numbers as of `0f8d987`.
- `transcription.py`
  - `SPEAKER_1`, `SPEAKER_2`, `SPEAKER_3` (`:322-327`); `SPEAKER_3` is defined and never emitted.
  - `_segment_embedding` (`:707`): 24 mean log-mel values and a low-band centroid per segment; the features family S uses.
  - `_kmeans_two(features, np)` (`:787-813`): two-way clustering, 10 seeded restarts, deterministic; **reused by the split**.
  - `_cluster_embeddings` (`:816-827`): the column standardisation family S copies.
  - `enrolled_cluster` (`:908`), `attribute_speakers` (`:945-988`), `recover_practitioner_labels` (`:991-1031`): **not edited** (D2).
  - `assemble_transcript` (`:1703-1765`): the one place labels are decided for the batch and live paths; the attribution branch is `:1741-1744`.
  - `transcribe_session` (`:1768`): collects the spectral features (`:1894`) and reduces each voice-model vector to one number (`:1899-1906`).
  - `LiveTranscriber._transcribe_window` (`:2785-2830`, the same two steps at `:2813`, `:2817-2821`); `LiveResult` (`:2314`) and `LiveResult.assemble` (`:2331`).
  - `transcript_before` (`:1451`): works for any number of labels.
- `speaker_embedding.py`: `OnnxSpeakerEmbedder` (`:445`, 256-number unit vectors), `ATTRIBUTION_THRESHOLD = 0.50` (`:83`), `RECOVERY_MARK = 0.35` (`:92`). Not edited.
- Readers of the label (none needs a change): the "is this the clinician?" readers — `note.spoken_by_confirmed_clinician` (`note.py:1688`), `admissible_sections` (`:1715`), `note_check.py`, `ui/note_review.py`'s two learners, `note_suggest.py:236-250`, `prose_style.py`. The "same speaker as the line before?" readers, whose behaviour a third label changes — the answer hop's later lines (`note.py:2395-2408`), the comma and correction carries (`:2410-2423`), the hedge join (`:479`), `joined_run` (`:1960`), `ui/models._reply_turn` (`:2858`) and `replies_after` (`:2915`).
- Display: one radio per label (`ui/transcript.py:595-604`); raw labels in `ui/models.format_transcript_text` (`:1864`).
- `speaker_eval.py`: `cluster_metrics` (`:463`, any number of labels; its `confusion_seconds` gives each labelled segment's whole duration to that segment's majority role, and its `mapping` is a best one-to-one pairing, not a majority). `_score_condition`'s `merged` test (`:751`) is live logic for the unenrolled conditions and is **not** edited. `replay_kept.label_agreement` maps up to six labels; its comment "the shipped pipeline emits at most three" (`replay_kept.py:170-172`) becomes true with a build and is not edited.
- `validation.py`: `ScriptLine` (`:302`), `SyntheticConditions` (`:350`), `EncounterScript` (`:387`), `read_label_track`, `attribution_seconds` (`:3125`). `validation_set.py`: `label_track` (`:324`), `MIN_VOICES` (`:87`).
- Tests: `desktop/tests/test_attribution.py` (`TestAttributeSpeakers` `:203`, `TestAttributedPipeline` `:534`, `TestRecoveryInAssembly` `:829`), `test_live_transcription.py` (`TestAssembleTranscript` `:301`, `TestLiveParity` `:611`), `test_ui_screens.py` (`:10608-10867`), `fixtures/answer_hops.py` (already uses a third label).

### Codebase Integration Notes
- **Nothing rejects `speaker_3`.** `TranscriptSegment.speaker` is a plain string (`transcription.py:395`); the transcript is schema v1 on every build, so an older build reads a 0.5.1 transcript and this plan adds no rollback rule. The only validator is that `enrolled_speaker` names a segment with text (`:468-485`), and the split never touches `speaker_1`.
- **The measurement evidence, counted 2026-11-28 from the scripts:** 121 two-voice seen encounters (the 50 scripts and 71 held-out); 62 three-voice held-out encounters, every third voice on slot 1 — 46 next patients, 9 partners, 6 receptionists, 1 previous patient — and **no third voice says more than 37 words or three lines** (median about 16 words). They test only the negative.
- **Shared helpers to reuse, not re-invent** (all git-ignored scratch under `.cursor/loops/`): `sv-measure.py` — `Models` (`:803`), `encounter_pass` (`:866`), `CapturingEmbedder` (`:372`); `sv_lib.py` — `VectorOwner` (`:241`), `vector_free_problems` (`:995`); `sv_stitch.py` (the stitched dialogues, in memory); `sv_trace.py` and `ffl_lib.replay_encounter` (the paired before/after note trace); `sv-measure-kept.py` (the kept-recordings custody shape). Several are frozen by SHA-256 for their own plans: **import or copy, never edit them**.
- **Gotchas** (`docs/lessons.md`, `AGENTS.md` Last Session): the agent shell reads the developer models folder but its writes there are virtualised; every agent Python call ends `< /dev/null`; a long run needs the laptop plugged in with the lid open; a report written by PowerShell's `>` is UTF-16; `AGENTS.md`, `CHANGELOG.md`, `docs/testing/validation-harness.md`, `docs/security/threat-model.md` and `docs/security/data-flow-map.md` are CRLF in the working tree; a `rm -rf` of a top-level `C:\` folder is refused from the agent shell; a practitioner command with a placeholder path is refused — give the real path in chat.
- **The backup run** (`loop/past-sessions-backup-20261126-063148-9edc`, its own worktree) has edited `transcription.py` only near `read_transcript` (about `:1441`) and `ui/models.py` only for a message constant; it has also edited `AGENTS.md`, `CHANGELOG.md` and the threat model, which meet this plan's edits at its merge.
  - [2026-11-28, leg tvx3, composer-verified with `git ls-remote`] That merge has happened on GitHub: `origin/main` is `aef738e`, the backup at version 0.5.0 on top of 0.4.3, merged and pushed by the backup run's session on the practitioner's word (2026-11-28 19:50). This checkout's `main` and HEAD stay `0f8d987` (0.4.3) until Task 3.1's merge. So a build exit here is 0.5.1 (0.4.4 would sort below 0.5.0), and the merge's conflicts are expected in the six version fields, `AGENTS.md`'s Current Status, `CHANGELOG.md`'s Unreleased list and possibly the threat model. Per this bullet the backup did not touch the labelling code, so the "identical to 0.4.3" baselines of Flow 2 and Tasks 1.1–1.2 are expected to hold on 0.5.0 too; Task 3.1's check confirms it rather than assuming it.

## Planned Workflow Summary

### Flow 1 — A consultation with a third person (after a build)
The recording is transcribed as today. The practitioner's segments are found by the voice match and the recovery mark, exactly as now. The rest is then examined once: if it holds two clearly separate voices, each with enough speech, the second to appear is labelled `speaker_3`; otherwise everything stays `speaker_2`. The Review screen shows a third speaker in the transcript and a third choice in "which speaker is the clinician", which stays confirmed from the voice profile.

### Flow 2 — An ordinary two-person consultation
Nothing changes: the rest is one voice, the separation test fails, and every label, note line and stored number is identical to 0.4.3.

### Flow 3 — The measurement (Phase 0)
The agent builds the new set, decodes every synthetic encounter once, evaluates all 32 rows in memory and writes vector-free results; the practitioner runs one frozen script over their own stitched recordings and pastes a words block; the fixed order names at most one row; the practitioner decides D-S1.

## Design Decisions
- **D1 — One new function, one call.** `transcription.split_remainder(labels, features, durations, np) -> list[str]`, called once in `assemble_transcript` after `recover_practitioner_labels`, in the attribution branch only, and only when the labels before recovery hold a direct match that `enrolled_cluster` confirmed as `speaker_1` (the recovery mark's own condition). It may only turn `speaker_2` into `speaker_3`. The set of `speaker_1` segments, `enrolled_speaker`, `enrolment_similarity` and `speaker_model_id` are identical with and without it. It never runs in the single-speaker shortcut, the no-match branch or the no-profile path.
  Alternatives considered: clustering every segment again (splits the practitioner's voice, practitioner-profile D13); editing `attribute_speakers` (frozen, D2).
- **D2 — Not edited.** `attribute_speakers`, `enrolled_cluster`, `recover_practitioner_labels`, `transcript_before`, `ATTRIBUTION_THRESHOLD`, `RECOVERY_MARK`, the VAD constants, the profile schema, the frozen phrase lists, any harness credit, any rule file, the seven seen sets. A docstring that cites D-S1 is updated in a build.
- **D3 — At most one extra label.** The remainder becomes one or two labels. Of the two groups, the one holding the earliest remainder segment is `speaker_2`, the other `speaker_3`.
  Alternatives considered: up to four labels (D-S1's original k ∈ {1..4}): three installed voices are all that can be measured.
- **D4 — The split rule.** With `L`, `T`, `M` from the row and `N = 3`:
  1. The remainder is every segment labelled `speaker_2`. The eligible segments are those of the remainder with a feature and a duration of at least `L` seconds. Fewer than `2 × N` eligible → no split.
  2. Family **S**: stack the eligible segments' spectral features. Fit ONE transform on those eligible rows only: keep the columns whose spread (standard deviation) over the eligible rows is above `1e-6` and drop the others from every later step; for a kept column subtract the eligible mean and divide by the eligible spread plus `1e-9`. No column kept → no split. Family **V**: stack their unit voice-model vectors; the transform is the identity. The fitted transform is never refitted: step 6 applies it unchanged.
  3. Partition with the existing `_kmeans_two`. One group empty → no split.
  4. Each group must hold at least `N` eligible segments and at least `M` seconds of eligible speech, or no split.
  5. The mean silhouette of the partition over the eligible rows (Euclidean distance; a row whose two mean distances are both zero scores 0) must be at least `T`, or no split.
  6. On a split, every remainder segment with a feature — short ones too, passed through step 2's fitted transform (the same kept columns, the same eligible mean and spread) — takes the group whose centre (the group mean) is nearer by squared Euclidean distance; when the two distances are exactly equal (`==`, no tolerance) it takes the group that holds the earliest eligible segment. Then a remainder segment without a feature takes the group of the nearest earlier remainder segment that has one, else the nearest later. D3's naming is applied last.
  Alternatives considered: new agglomerative clustering code (more code for no measured gain; the existing deterministic two-way clustering is reused); an inertia test (practitioner-profile Task 2.6 option (c)) — the silhouette is scale-free, so one threshold grid serves both families.
- **D5 — The row table and its fixed order.** A row id is `<family>-T<T×100>-M<M>-L<L>`. `T` ∈ 0.50, 0.40, 0.30, 0.20; `M` ∈ 20, 10 seconds; `L` ∈ 2.0, 1.0 seconds: 16 rows per family, 32 in all. Order: every S row, then every V row; within a family by `T` descending, then `M` descending, then `L` descending (first `S-T50-M20-L2`, last `V-T20-M10-L1`). The first row in that order that meets bars A, B, C, D and E is the candidate; no row → no change. A V row is built only with the practitioner's approval at Task 0.9 (0.B).
  Alternatives considered: choosing the row with the best table (a choice made after the numbers; stronger-voice D9 rejected the same).
- **D6 — Vector custody (a family-V build only).** The contract is `plan-stronger-voice.md` Critical Constraint C4, adopted whole and not restated: one clearable owner with one slot per segment in segment order; one collection helper that hands back a number; the batch driver's `finally` covering collection, assembly and every failure between them; in the live path, ownership moving only at a successful `drain`, the receiver (`ui/models._live_transcript`, whose header read sits between `drain` and `assemble`, `ui/models.py:5000-5002`) clearing the owner in its existing `finally` beside `worker.stop()`, `assemble` clearing it on return or raise, `buffers_cleared` inspecting the owner, a window that returns after Stop adding nothing, a join timeout claiming nothing cleared, and traceback frames cleared where the helper and the split are called. `assemble_transcript` receives the owner; `LiveResult` carries the owner, never a list. No vector is written, logged, pickled, compared in an assertion message, or placed in a transcript, audit row, report or scratch file. In scratch the same holds: `tv-out` is checked with `vector_free_problems` before it is written.
- **D7 — The bars, fixed before any number.**
  - **A — no false split.** 0 of the 121 two-voice seen encounters and 0 of the 4 long two-voice scripts (`tv-17`…`tv-20`) gain a third label. Reported, not scored: how many of the 62 short-third-voice encounters gain one.
  - **B — finds the third voice.** Scored per script `tv-01`…`tv-16` from `speaker_eval.cluster_metrics(...).confusion_seconds` over `align_segments`' truths — so a second is a labelled segment's whole duration given to its majority role, and a segment with no majority role is left out, as that function does; `mapping` is never used. Write `conf(p, t)` for the seconds under predicted label `p` and true role `t` (0 when absent). The script's **third label** is the one of `speaker_2` and `speaker_3` for which `conf(p, third role)` is strictly greater than `conf(p, t)` for every other role `t`; if neither label or both labels satisfy that, the script has no third label. A script is **supported** when `cluster_metrics` scores it (it raises when no segment has a majority role) and both `Σ conf(p, third role)` and `Σ conf(p, patient)` over its labels are above zero; an unsupported script stays among the 16, is never found, and is listed by id. A script is **found** when it is supported, its transcript holds `speaker_3` and it has a third label. If either pooled denominator below is zero the bar is not met. The bar: at least 13 of 16 found; pooled, `Σ conf(third label, third role)` over the found scripts divided by `Σ conf(p, third role)` over every label of all 16 scripts is at least 0.80; and `Σ conf(third label, patient)` over the found scripts divided by `Σ conf(p, patient)` over every label of all 16 is at most 0.05.
  - **C — real speech.** The evidence is fixed: the ten dialogues `sv_stitch.build_dialogues` lays out from the practitioner's script recordings and the computer-voice file — the four mixed dialogues (preambles included) and the six part dialogues — labelled by the product's own `assemble_transcript` under profile P1 as `sv_stitch.py` builds it (take a through the guided enrolment), then by the row. Per row the word is `met` when all ten dialogues were built, the split's condition (D1: a confirmed direct match) held in all four mixed dialogues, and no dialogue gains a third label; `not met` when any dialogue gains one; `incomplete` when a dialogue is missing (`DialoguePlan.missing_parts` not empty) or the condition did not hold in a mixed dialogue. Only `met` meets the bar; after `incomplete` the practitioner records the missing part again and re-runs. Words only. Reported, not gating: in how many part dialogues the condition held; when a third label does appear, whether most of its seconds are the practitioner's own; and the optional kept-consultations word (0.C).
  - **D — note effect.** A paired trace, with suggestions off, of the product's own note path (`factory=validation.extractive_provider_from_config`, as `sv_trace.evaluate_side` does) over the seven seen sets, before (today's labels) and after (the row's labels). A note line is identified as `sv_trace.placements` identifies it (section key and source coordinates). The row **meets D** when all of these hold: (i) every one of the 121 two-voice encounters has identical placements; (ii) on no encounter is there a **harm** — a fact, keyed by encounter id and `fact_index`, whose `FactOutcome.material_wrong_v2`, `silent_omission_v2` or `uncertainty_missed_v2` is false before and true after, or an encounter whose `unsupported_clinical_lines` or `wrongly_present` count is higher after than before; (iii) every traced encounter gave a note on both sides, and an error or an unavailable result on either side is never read as "unchanged": it makes the row **not meet D**; (iv) an encounter whose harness outcome is `role_unresolved` carries no fact metrics (`validation.py:3440-3449`), so its harm cannot be scored: for it the stored-clinician fallback note is composed on both sides as `sv_trace.evaluate_side` does, and the row meets D only if that encounter's placements are identical before and after — any difference there makes the row not meet D. A harm makes the row not meet D; there is no pause inside the selection. Changed lines that are no harm are listed by synthetic id and section key for the practitioner's brief at Task 0.9. Harness verdicts are reported and are never a gate reading. Bar D is traced only for rows that met A, B, C and E, in D5's order, until one meets it or the rows are exhausted; a row not traced is reported "not evaluated".
  - **E — time.** One complete call of the split takes at most 2.0 seconds, the median of five, (i) on the real inputs of the longest encounter — the built WAV with the most frames across the eight sets, a tie going to the earlier set name and then the earlier encounter id, chosen before any decode — timed for every row inside `--sets` while that encounter's inputs are still held, with only the timings saved; and (ii) on this fixture: 1,500 segments, all `speaker_2`, each 3.0 seconds long; features from `numpy.random.default_rng(0)`, rows 0–749 drawn from a normal distribution of mean +1 and spread 1 in every column and rows 750–1,499 of mean −1 and spread 1; 25 columns for family S, 256 columns then each row divided by its length for family V. Before timing, the fixture is checked to reach D4's step 5 (all 1,500 eligible, both groups past `N` and `M`), so the clustering and the silhouette both run.
  A bar is never adjusted after a number is seen (Critical Constraint 2).
- **D8 — The measurement set `validation/third-voice/`.** 20 invented scripts in the harness's script schema with synthetic `conditions`, ids `tv-01`…`tv-20`, plus a `SPEC.md` holding this decision.
  - `tv-01`…`tv-16`: three roles — `clinician`, `patient` and one of `partner`, `parent`, `carer`, `interpreter` (four scripts each). The third role says at least 80 words over at least 5 lines spread through the encounter (never one block); the patient says at least 120 words. Voice slots, four scripts each, one of each third role per pattern: `{clinician 0, patient 2, third 1}`, `{clinician 0, patient 1, third 2}`, `{clinician 2, patient 1, third 0}`, `{clinician 1, patient 0, third 2}`. One script of each pattern carries the steady hiss eight of the 50 scripts use (`snr_db`).
  - `tv-17`…`tv-20`: two roles, at least 1,200 words each, the patient on slot 2, 2, 1, 1.
  - Musculoskeletal consultations in the manner of the held-out scripts; invented, no real person, no name; no fact is scored on this set, so each script is the smallest the schema admits beyond its lines and conditions.
  - It is a measurement set: no rule file names it, it is not in `HELD_OUT_SETS`, and it is never run as a gate.
  Alternatives considered: the 62 existing three-voice encounters alone (cannot test finding a voice, Key Findings); a mock recording (Excluded).

## Schema / Data Changes
None. A transcript may hold a third label value in an existing plain-string field; every build reads it.

## Config / Environment / Deployment Impact
- No new dependency, model, setting, environment variable or store. The split is written in numpy, already in the build.
- Version 0.5.1 only on a build exit (amended from 0.4.4 on 2026-11-28: `origin/main` holds the backup's 0.5.0); the release path is unchanged (`scripts/README.md` "Making a release", `docs/release/pilot-builds.md`). This plan needs no rollback rule of its own below 0.5.1; rolling back below 0.5.0 follows whatever the backup recorded in `docs/release/pilot-builds.md`.
- A family-V build keeps patients' voice-model vectors in process memory for the length of one transcription pass (in the live path, the length of the recording). Nothing reaches disk. The documents name it (Task 3.2).
- The backup's 0.5.0 is already on `origin/main` (`aef738e`, 2026-11-28; Key Findings). On a build exit this checkout merges `origin/main` at the start of Phase 3 (Task 3.1), before the version and the documents change, and again before the push if `origin/main` has moved (Task P.2); its edits meet this plan's in `AGENTS.md`, `CHANGELOG.md`, the threat model and the version files at that merge.

## Critical Constraints
1. The agent never reads, plays or describes a kept recording, transcript or note, and never opens the measurement folder. Real-speech results reach the repository only as the words of a pasted block.
2. The bars (D7), the row table and its order (D5), the split rule (D4) and the set (D8) are fixed by the freeze commit of Task 0.2 before any candidate number exists, and are never adjusted afterwards. After a build, a change of any split constant is a new dated decision with this plan's measurement repeated.
3. No voice-model vector is written anywhere, in product or scratch (D6).
4. The split never removes or adds `speaker_1` and never changes the stored clinician or similarity (D1); D2's list is not edited.
5. A scratch file frozen by SHA-256 for another plan is never edited.
6. Long runs start only on the practitioner's "start now". Nothing is committed, pushed, built of record or installed without the practitioner's word. Shadow mode stays on.
7. Practitioner-run scripts are run from a normal terminal with both builds closed, never an agent shell.
8. Stay clear of the backup run's files (Key Findings); do not merge or rebase its branch. The one merge this plan makes is of `origin/main` (which since 2026-11-28 holds the backup's 0.5.0) into this checkout, by the composer on the practitioner's word, at Task 3.1 and, if `origin/main` has moved, again at Task P.2. On the no-change exit nothing is merged unless the practitioner asks for C.1's commits to be pushed; that push needs the same merge first.
9. `test_shadow_exits.py`, `TestAttributeSpeakers`, `TestEnrolledCluster` and `TestRecoveryMark` stay unedited; the one named pin change is in Task 1.2.
10. Tracked documents hold synthetic ids, counts and words only; nothing per kept recording.

## Validation / Verification
- **Baseline, dry-run 2026-11-28 (read-only):** the role counts in Key Findings (121 / 62, no third voice above 37 words); `C:\sv-sets` holds the seven set folders; `validation/` unchanged since 2026-11-19; the scratch helpers named above exist; `plan-third-voice.md` did not exist before this save. The suite's pass count is recorded by the executor at the start of Phase 0 (`ruff check . && mypy && pytest` in `desktop/`; expected clean, as at the 0.4.3 close).
- **Phase 0:** `tv-measure.py --self-test` passes; `--premise` shows 0 differences between the capture's reassembled labels and the product's own on all 203 encounters; every table is reproduced from the frozen scripts' hashes.
- **A build:** `ruff check . && mypy && pytest` in `desktop/`; `npm run qa` in `extension/` (the version files change).
- **Phase 2:** 0 differences, product against scratch, over the eight sets; bar D's trace on the product equal to Phase 0's.
- **Live (Phase P):** a mock with the practitioner's voice and two computer voices shows three labels; a two-voice take shows two; the clinician line still reads "confirmed from your voice profile".

## Deferred / Out of Scope
See `Planning Extraction Summary` (Deferred, Excluded, Accepted Assumptions); nothing further.

## Current State / Handoff Note
- Last completed step: C.1, the no-change close (2026-11-29). The plan side was written by leg tvx17, and the composer ran `/document`. Tasks 0.10 and C.1 are marked 🟩 (leg tvx18), carried by the Phase 0 close commit on the practitioner's "Commit now (Recommended)". Progress is 10 of 26 (38%), with 16 skipped.
- Current in-progress step: none.
- Immediate next action:
  1. Done 2026-11-29: the composer's run-close record for run `third-voice-20261128-192347-444e` (verdict complete). On the practitioner's "Merge origin/main and push", `origin/main` was merged into `main` and pushed with this plan's commits (CI green).
  2. Done 2026-11-29: the practitioner deleted `C:\sv-sets\third-voice` (synthetic only; Retained Follow-Up Items).
  3. The next plan is the practitioner's choice (Plan Mode, with Fable).
- Retro report: .cursor/loops/retro-third-voice-20261128-192347-444e-2026-11-29.md (2026-11-29)
- Executor handoff (leg tvx2, 2026-11-28T19:53+11:00), shortened: Task 0.1 done, Task 0.2's set, `SPEC.md` and test authored and verified (102 passed; suite 11445 passed, 9 skipped; ruff and mypy clean); the record is on the two task lines.
- Executor handoff (leg tvx3, 2026-11-28T20:08+11:00), shortened: every "0.4.4" naming this plan's build became "0.5.1", and Task 3.1 became "Merge `origin/main`, then version 0.5.1" (siblings swept; D4, D5, D7, D8 untouched). Open for the composer at Phase 3: `merge=off` in the `Loop config:` line read as the run-close setting, not a ban on Task 3.1's merge.
- Executor handoff (leg tvx4, 2026-11-28T23:48+11:00), shortened: the `validation/README.md` entry for `third-voice/` (CRLF kept) and the 30-file freeze list; the freeze landed as `91edfc1`.
- Executor handoff (leg tvx5, 2026-11-29T00:20+11:00), shortened to what Task 0.5's reviewers need (Task 0.3's check and the self-test commands are on the task lines):
  - **Written (Task 0.4):**
    - `.cursor/loops/tv_lib.py`: D5's 32 rows and their order; D1's condition (literal 0.50); D4 with D3 as one function over plain arrays (`split_remainder`), with the product's `_kmeans_two` by default and an injectable partition for the self-test; the bar arithmetic of D7 (A, B, C, D, E); the longest-encounter choice and the selection.
    - `.cursor/loops/tv-measure.py`: `--self-test`, `--sets`, `--premise`, `--time`, `--trace`. Its checked loader refuses `sv_lib.py`, `ffl_lib.py` and `sv_trace.py` before they run unless their SHA-256 is the frozen value. `tv_lib.py` is not pinned until Task 0.5; its digest is printed as `[provenance]`.
    - `.cursor/loops/tv-stitched.py`: bar C (positional folder) and `--kept` (the optional word), plus `--self-test`. Its chain checks six files before any runs (sv_lib, ffl_lib, ffl-measure-kept, sv_stitch, sv-measure-kept at their frozen values; `tv_lib.py` a placeholder, so a measuring run refuses with `scratch-unpinned` until Task 0.5 fills it). It reuses `sv-measure-kept.py`'s capture classes and, in kept mode, its `RealEnv`.
    - Every `tv-out` write passes `sv_lib.vector_free_problems` first. The timings are integer microseconds (rounded up since peer round 8 PR-LOW-801).
  - **The self-tests** (re-run after every hardening fix, each `< /dev/null`): `.venv/Scripts/python.exe .cursor/loops/tv-measure.py --self-test --config validation/config` and `.venv/Scripts/python.exe .cursor/loops/tv-stitched.py --self-test`. `tv-stitched.py`'s self-test uses the product's encrypted temporary store in `%TEMP%` (as `sv_stitch.py`'s own does). Both build their fake folders under `tv-out/` and remove them.
  - **Later, the long runs** (not now; Constraint 6: on the practitioner's "start now", laptop plugged in, lid open):
    - Task 0.6: `--sets --built C:/sv-sets`, then `--premise`, then `--time`.
    - Task 0.8: `--trace --rows <ids> --built C:/sv-sets --config validation/config`, with the ids of the rows that met A, B, C and E.
    - Task 0.7 (practitioner, after Task 0.5's freeze): `tv-stitched.py <stronger-voice folder>`, optionally `tv-stitched.py --kept <past_sessions folder> --enrolment <enrolment WAV>`.
  - **Interpretations, recorded for Task 0.5's review** (none changes a frozen figure):
    1. The features. Family S is the spectral feature the batch driver hands `assemble_transcript`. Family V is the voice-model vector as the embedder returned it. "Without a feature" means no spectral feature (the shortcut) or no vector (a slice too short to score).
    2. The silhouette uses Euclidean distance through the Gram matrix. Bitwise-identical rows are set to exactly 0, so D4's both-zero rule is exact.
    3. Step 6's "nearest earlier remainder segment that has one" never counts a segment that was itself filled. D3's "earliest remainder segment" is read after step 6.
    4. Bar E's fixture draws both blocks from one generator seeded 0, rows 0–749 first. The longest-encounter tie goes to the lexically earlier set name, then id.
    5. Bar C's precedence: a gain gives `not met` even on an incomplete run. Otherwise a missing part dialogue, or a mixed dialogue whose condition failed, gives `incomplete`.
    6. The "part dialogues" line counts the six part dialogues built: "K of N".
    7. Bar C's baseline (the product's own labels, which include the recovery mark) is checked against the reassembly, and a difference stops the run.
    8. The kept word is one word per row (the plan says "the one optional sanity word"; 32 rows need one each): `not met` when any kept recording gains a third label; `met` when none does and the split's condition held in at least one; `unmeasured` when it held in none. It decodes with P0 (the `--enrolment` WAV, as the app would), and assumes the practitioner points it only at two-person consultations. Decided 2026-11-29 by the practitioner, "Keep as written (Recommended)" (round 5 MED-001).
    9. `--sets` refuses unless all eight built folders exist, even with `--only`, because bar E's longest encounter is chosen over all eight before any decode. The choice is kept in `tv-out/longest.json`, and a later run must agree with it.
    10. A record's `voices` is the number of roles in the script's `voice_slots`. Bar A prints whether the counts are 121, 62 and 4 as the plan states.
  - No must-pause: nothing in the plan contradicted the code in a way that changes what is measured.
- Executor handoff (leg tvx6, 2026-11-29T00:27+11:00; the plan only):
  - Recorded the composer's results for the three commands. The `third-voice` build gave 20 built, 0 errors. `tv-measure.py --self-test` passed 24 of 24, with the three frozen imports `frozen: equal`. `tv-stitched.py --self-test` passed 8 of 8.
  - Marked Tasks 0.3 and 0.4 🟩 (progress now 4 of 26). Task 0.4's line holds the three self-tested SHA-256 values, marked as not yet frozen.
  - Shortened leg tvx5's bullet to the file summary, the self-test commands, the long-run commands and the ten interpretations (the composer's brief said nine; there are ten, numbered 1–10, all kept). Set "Last completed step", "Current in-progress step" and "Immediate next action" (Task 0.5).
  - Nothing is running; nothing was committed; no ref moved; no tracked file changed except this plan (still LF).
- Executor handoff (leg tvx7, 2026-11-29T00:38+11:00), shortened: review round 5 (0 / 0 / 1 MED / 1 LOW): `tv-measure.py`'s type-only hooks (check 25), and MED-001 on interpretation 8 put to the practitioner; the ten interpretations classified, an eleventh added.
- Executor handoff (leg tvx8, 2026-11-29T01:03+11:00), shortened: round 5 closed on the practitioner's "Keep as written (Recommended)"; review round 6 (0 / 0 / 0 / 1 LOW): `tv-stitched.py`'s early kept-mode flag takes `--kept=FOLDER` (`_kept_requested`).
- Executor handoff (leg tvx9, 2026-11-29T01:06+11:00), shortened: review round 7 (0 / 0 / 0 / 1 LOW, `main`'s kept spelling), cap verdict accept-close; the composer's re-run was green (8 of 8 at `02281bf0…`, 25 of 25) and the `/review-loop` pass closed at its cap.
- Executor handoff (leg tvx10, 2026-11-29T01:20+11:00), shortened: peer round 8's three findings verified and applied (bar D clause (iv) on placements alone, timings rounded up, the self-test refusal's kept blocks); the composer's re-run was green (25 of 25, 8 of 8, the smoke).
- Executor handoff (leg tvx11, 2026-11-29T01:30+11:00), shortened: peer round 9's PR-LOW-901 applied as a correction under round 5 (the peer pass converged, docs-only-low-close); `/security-review` round 10's SEC-001 applied (`tv-measure.py` pins `tv_lib.py`); the composer's re-run was green (25 of 25, four pins equal; 8 of 8).
- Executor handoff (leg tvx12, 2026-11-29T01:33+11:00), shortened: `tv-stitched.py`'s `tv_lib.py` pin filled (`eadefc74…`); the composer's run was green (25 of 25, 8 of 8, the smoke's expected line) and gave the three freeze hashes.
- Executor handoff (leg tvx13, 2026-11-29T01:36+11:00), shortened: Task 0.5's freeze record written and the task marked 🟩; Task 0.6's commands put in the next action.
- Executor handoff (leg tvx14, 2026-11-29T04:10+11:00), shortened: Task 0.6 recorded (🟩, tables copied exactly) and Task 0.8 🟩 with no trace (bar B 0 of 32); Task 0.7's OPEN DECISION raised as must-pause.
- Executor handoff (leg tvx15, 2026-11-29T08:40+11:00), shortened: Task 0.7 SKIPPED and Task 0.9 🟩 recorded (8 of 26); Task 0.10's harness section and the ten dated D-S1 lines written; `/review-loop` rounds 11–12 converged; eight documents changed (five CRLF, three LF).
- Executor handoff (leg tvx16, 2026-11-29T08:47+11:00), shortened: peer round 13's three LOW verified against the frozen D7 and a `D-S1` search, and all applied (bars C and D restored in the harness section; Task 0.10's inventory widened, current against historical). No figure, decision or approved wording moved.
- Executor handoff (leg tvx17, 2026-11-29T08:51+11:00), shortened: round 13's pass close recorded. The plan side of C.1 written: 15 tasks skipped, the Retained Follow-Up Items and Continuation Notes, the lifecycle Completed — Follow-ups Retained. The `/document` list was given to the composer, and the composer has since applied it.
- Executor handoff (leg tvx18, 2026-11-29T08:58+11:00; the plan only):
  - Marked Tasks 0.10 and C.1 🟩, each with one dated line: the reviews (rounds 11–13), the composer's `/document` and its files, the 16 passed, the practitioner's "Commit now (Recommended)", and the Phase 0 close commit.
  - Progress is 10 of 26 (38%), with 16 skipped. The Completion Status says the close commit carries Tasks 0.10 and C.1, and nothing is owed.
  - Set this handoff note's next action: the run-close record, the deletion of `C:\sv-sets\third-voice`, and the next plan.
  - Changed this leg: this plan only (still LF). No Python was run, nothing was committed, no ref moved, and nothing is running.
- Open blockers / open questions: none in this plan. The practitioner deleted `C:\sv-sets\third-voice` on 2026-11-29 (Retained Follow-Up Items). Several other plans are Active (`plan-pilot.md`, `plan-clinic-smoke.md`, `plan-stronger-voice.md`, `plan-ui-refresh.md`, `plan-past-sessions-backup.md`), so the loop wizard's plan choice is made by name.
- Last plan sync: 2026-11-29
- Loop config: executor=claude-p model="claude-opus-5-5" effort=high profile=default; peer=codex model="gpt-6-astra" effort=high; architect=off; cadence=every-phase; caps=review:3,peer:5; gates=executor; cap-raise=executor; high-auto=on; peer-max=12; notify=action-only; scope=all; autocommit=on; isolation=none; merge=off; perms=scoped; liveness=10; monitor-delivery=auto; verify=composer
- COMPOSER RUN-STATE: `/execute-loop` run `third-voice-20261128-192347-444e` (isolation none, builds on `main`; read root `C:\sv-sets` read-only; logs `.cursor/loops/stage-<N>-*`; spawn helper `.cursor/loops/tv-spawn.sh`, peer runner `.cursor/loops/tv-peer-run.sh`). Preflight done 2026-11-28; Phase 0 = `stage-0`. STOPPED by the practitioner 2026-11-28 19:31 ("Stop"): executor leg tvx1 (Tasks 0.1–0.2) was stopped about 26 s after it started, before any edit (escape-check clean, refs unchanged). Nothing is running and nothing is committed. Resumed on the practitioner's "Resume" (2026-11-28): fresh leg `tvx2` from `.cursor/loops/stage-0-tvx2-prompt.txt` (tvx1's brief, leg name only changed).

## Review History
- 2026-11-28 round 1: 0 CRIT / 0 HIGH / 5 MED / 1 LOW; plan peer-review (codex `gpt-6-astra`, high); all six verified and applied as plan amendments; action=round 2
- 2026-11-28 round 2: 0 CRIT / 0 HIGH / 7 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); all seven verified and applied as plan amendments; action=round 3
- 2026-11-28 round 3: 0 CRIT / 0 HIGH / 2 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); both verified and applied as plan amendments; action=round 4
- 2026-11-28 round 4: 0 CRIT / 0 HIGH / 0 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); no finding; the plan peer pass CONVERGED (4 rounds, cap 5)
- 2026-11-29 round 5: 0 CRIT / 0 HIGH / 1 MED / 1 LOW; `/review-loop` over the three scratch files (Task 0.5, leg tvx7, headless); skew=none; action=LOW-001 applied (scratch; both self-tests re-run green by the composer: 25 of 25, 8 of 8), MED-001 decided by the practitioner "Keep as written (Recommended)" (no code change); round 6
- 2026-11-29 round 6: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; `/review-loop` (Task 0.5, leg tvx8, headless); skew=none; action=LOW-001 applied in `tv-stitched.py` (scratch; the composer re-runs both self-tests); round 7, the confirm round, after them
- 2026-11-29 round 7: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; `/review-loop` (Task 0.5, leg tvx9, headless; the cap of rounds 5–7); skew=none; action=LOW-001 applied in `tv-stitched.py` (round 6's sibling in `main`); Cap verdict: accept-close, conditional on both self-tests green on the composer's re-run; the pass closes there (3 rounds, cap 3), next the codex peer pass and `/security-review`
- 2026-11-29 round 8: 0 CRIT / 0 HIGH / 1 MED / 2 LOW; codex peer review (`gpt-6-astra`, high; pass stage-0.p1, peer round 1 of cap 5), verified by leg tvx10; skew=none; action=all three applied in scratch (`tv_lib.py` bar D clause (iv); `tv-measure.py` the timings rounded up; `tv-stitched.py` the self-test refusal's blocks); the composer re-runs both self-tests, then peer round 9
- 2026-11-29 round 9: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; codex peer review (`gpt-6-astra`, high; pass stage-0.p1, peer round 2 of cap 5), verified by leg tvx11; skew=none; action=PR-LOW-901 applied as a dated correction under round 5 (plan text only); the peer pass CONVERGED (docs-only-low-close, 2 rounds, no confirm round)
- 2026-11-29 round 10: 0 CRIT / 0 HIGH / 0 MED / 1 LOW; `/security-review` (Claude Code, portable checklist; Task 0.5, leg tvx11); skew=none; action=SEC-001 applied in `tv-measure.py` (`tv_lib.py` pinned); the composer re-runs both self-tests, then the freeze step (`tv-stitched.py`'s pin)
- 2026-11-29 round 11: 0 CRIT / 0 HIGH / 0 MED / 4 LOW; `/review-loop` over Task 0.10's documents and the plan's Tasks 0.6–0.10 records (leg tvx15, headless; round 1 of cap 3); skew=none; action=all four applied in `docs/testing/validation-harness.md` (wording only, no figure moved); round 12, the confirm round
- 2026-11-29 round 12: 0 CRIT / 0 HIGH / 0 MED / 0 LOW; `/review-loop` confirm round (leg tvx15, headless; round 2 of cap 3); skew=none; action=none; the pass CONVERGED (2 rounds, cap 3), next the composer's codex pass over the documents
- 2026-11-29 round 13: 0 CRIT / 0 HIGH / 0 MED / 3 LOW; codex peer review (`gpt-6-astra`, high; pass stage-0.p2, peer round 1 of cap 5), verified by leg tvx16; skew=none; action=all three applied (documents only: bars C and D in the harness section restored to D7's frozen clauses, Task 0.10's inventory widened for C.1); every finding a verified LOW in documents, applied; the composer's re-run of the harness document test gave 3 passed; the peer pass CONVERGED (docs-only-low-close, 1 round of cap 5, no confirm round)

## Review Findings Log

### Round 1 — 2026-11-28
Round status: Closed
Source: Codex plan peer-review
Materiality: 5 build-affecting / 1 record-only / 0 invalid

Composer-recorded round: the peer ran in a read-only sandbox and printed its block; it is transcribed here from the last `### Round 1` header of `.cursor/loops/third-voice-plan-peer-r1.log` (plan hash and `git status` unchanged across the run). Reviewed against `0f8d987`. Each finding was verified by the planning session against the code and the plan before it was applied, and its Materiality label confirmed. The peer also reported that its suspected spectral-feature alignment and schema or reader incompatibilities were not substantiated.

#### MED-001: plan D6, Task 1.3 — the V-family custody left out the receiver's failure path before assembly
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `drain()` drops the worker's reference to its result (`transcription.py:2574-2575`) and the receiver reads the audio header before it calls `assemble` (`ui/models.py:5000-5002`); if that read raises, a clean-up tied to assembly never runs, and the receiver's `finally` calls only `worker.stop()` (`:5013`).
- Desired behaviour: adopt `plan-stronger-voice.md` C4's ownership contract whole; add `ui/models._live_transcript` to Task 1.3 with its cases; reconcile the threat model's "no model embedding outlives an iteration".
- /fix decision: Applied (plan amendment)
- /fix notes: verified at the cited lines. D6 now adopts C4 by pointer and names the receiver; Task 1.3 lists every site and ten test cases; Task 3.2 adds surface 6's sentence. Landed; siblings (Config / Deployment's V sentence, Critical Constraint 3) read and still true.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-002: plan D7 bar B — the score was not one reproducible number
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `cluster_metrics`' `mapping` is a best one-to-one pairing, not a majority, and its `confusion_seconds` gives a segment's whole duration to its majority role (`speaker_eval.py:473-481`, `:488-519`); "the label whose majority is the third role" left absent, double and tied cases open.
- Desired behaviour: freeze the per-script label choice, ties, the absent case, numerators, denominators and pooling.
- /fix decision: Applied (plan amendment)
- /fix notes: verified. Bar B is rewritten in terms of `confusion_seconds` with a strict-majority third label, "found" defined, and both ratios' numerators and denominators stated; `mapping` excluded. Task 0.4's self-test gains the five hand-calculated cases. Landed; the Key Findings line on `cluster_metrics` now says the same.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-003: plan Tasks 0.6–0.9 — selection stopped before bar C could remove the provisional winner
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: the trace for bar D stopped at the first row meeting A, B, E and D, and bar C arrived afterwards; a provisional winner failing C left later rows with no D result.
- Desired behaviour: obtain C before deciding where D's evaluation stops; report untraced rows as not evaluated.
- /fix decision: Applied (plan amendment)
- /fix notes: verified by reading the tasks. The long run (0.6) now gives A, B and E for all 32 rows; 0.7 gives C for all 32; a new Task 0.8 traces D in D5's order over rows meeting A, B, C and E; the decision is 0.9 and the records 0.10. `--sets` saves the documents so the trace needs no second decode. Every "Task 0.8 / 0.9" reference was swept and renumbered (D5, D7, Task 0.1, the Tasks note, 2.2, C.1); the progress count is 26.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-004: plan D4 step 6 — equal distances to the two centres were undefined
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: a short segment exactly between the centres belongs to neither "nearer" group, and its label spreads to featureless neighbours and to the same-speaker note rules.
- Desired behaviour: a frozen tie rule and whether equality is exact.
- /fix decision: Applied (plan amendment)
- /fix notes: verified (`_kmeans_two`'s own assignment uses `argmin`, `transcription.py:798`, which does not govern this later step). Step 6 now says squared Euclidean distance, exact equality, the group holding the earliest eligible segment, then the featureless rule, then D3's naming. Task 0.4's self-test gains the tie fixture with reversed internal group numbers.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-005: plan D7 bar E — the timing fixture could miss the expensive step
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: D4 returns early when eligibility or group size fails; "1,500 segments of random features" fixed no durations, seed, distribution or dimensions.
- Desired behaviour: complete S and V fixtures and a check that the clustering and the silhouette run.
- /fix decision: Applied (plan amendment)
- /fix notes: verified. Bar E now fixes the labels, the 3.0-second durations, the seed, both distributions, 25 and 256 columns, the row normalisation for V, and a pre-timing check that step 5 is reached; the complete call is timed.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

- **[LOW]** LOW-001: plan Key Findings, Task 1.4 — `speaker_eval.py:751` is live logic for the unenrolled conditions, not stale text — Materiality: record-only — Triage: Fix-now; Decision: Applied (the edit is removed from Task 1.4 and Key Findings; the sibling `replay_kept.py:170-172` comment, "emits at most three", was re-read and becomes true with a build, so it is removed from Task 1.4 too); applied by: Claude Code

### Round 2 — 2026-11-28
Round status: Closed
Source: Codex plan peer-review
Materiality: 7 build-affecting / 0 record-only / 0 invalid

Composer-recorded round, transcribed from the last `### Round 2` header of `.cursor/loops/third-voice-plan-peer-r2.log` (plan hash and `git status` unchanged across the run); a fresh reviewer, reviewed against `0f8d987`. Each finding was verified by the planning session before it was applied; every Materiality label confirmed. The peer's checks that produced no finding: the 203-encounter count, a clinician on voice slot 1 or 2, empty facts, the long scripts, the measurement folder's exclusion, the named test pin, complete-document replay, the amended timing fixture, and further C4 custody coverage.

#### MED-001: plan D4 steps 2 and 6 — the spectral transform for short segments was not fixed
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: "transformed the same way" did not say whose mean and spread; `_cluster_embeddings` fits on whatever matrix it is given (`transcription.py:818-822`), and with `std + 1e-9` a column constant over the eligible rows turns a short row's small deviation into a huge common distance term that can round the real difference away and fire the tie rule.
- /fix decision: Applied (plan amendment)
- /fix notes: verified at the cited lines. Step 2 now fits ONE transform on the eligible rows, drops columns whose eligible spread is not above `1e-6` from every later step, and is never refitted; step 6 applies it unchanged. Two self-test fixtures added (Task 0.4) and carried into Task 1.2.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-002: plan D7 bar D — no outcome the selection could use
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: a lost or wrong counted fact was a "must-pause" at the decision task, but the selection had to stop at the first row "meeting D" before that; and "changed note line" had no identity.
- /fix decision: Applied (plan amendment)
- /fix notes: verified (`FactOutcome.material_wrong_v2`, `silent_omission_v2`, `uncertainty_missed_v2` at `validation.py:982-1009`; `unsupported_clinical_lines` `:1057`; `wrongly_present` `:2800`; `sv_trace.placements`). Bar D now defines a harm by those fields per encounter id and `fact_index`, makes a harm fail the row with no pause inside the selection, and identifies a line as `sv_trace.placements` does. Sibling: Task 2.2's gate-configuration pause now cites the same definition.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-003: plan Task 0.4 — the trace named a helper whose default measures a scratch provider
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `ffl_lib.replay_encounter` defaults to `factory_for(BASE)`, a copied `FollowProvider` (`ffl_lib.py:581-592`, `:1447`), and an unmeasured outcome gives no note, so two empty placement lists could pass as "unchanged".
- /fix decision: Applied (plan amendment)
- /fix notes: verified; `sv_trace.evaluate_side` (`:1425-1444`) passes `factory=validation.extractive_provider_from_config` and composes the unresolved-role case from the stored clinician. Bar D and Task 0.4 now require that factory, that fallback, and that an error or unavailable result never counts as unchanged (the row does not meet D). Self-test cases added.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-004: plan D7 bar C — no fixed evidence and no incomplete outcome
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `sv_stitch.build_dialogues` gives four mixed dialogues and up to six part dialogues, skipping a part with no usable turn (`sv_stitch.py:457-503`); the same word `met` could stand for different coverage.
- /fix decision: Applied (plan amendment)
- /fix notes: verified. Bar C now fixes the ten dialogues, profile P1, the product's own assembly as the baseline, three words (`met`, `not met`, `incomplete`), and that only `met` meets the bar; the number of part dialogues where the split's condition held is reported. Task 0.4's script output and self-test and Task 0.7's words follow.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-005: plan D7 bar B — missing support and zero denominators
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `align_segments` can leave truths unlabelled and `cluster_metrics` raises when none is labelled (`speaker_eval.py:479-480`); a script with no observed patient seconds cannot show the patient bound.
- /fix decision: Applied (plan amendment)
- /fix notes: verified. Bar B now defines a supported script (scorable, third-role and patient seconds both above zero), keeps unsupported scripts among the 16 as not found and listed, and fails on a zero denominator. Three self-test cases added.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-006: plan Tasks 0.4 and 0.6 — the premise ran before its evidence existed
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `--premise` was first in the long run, but the documents and labels are saved by `--sets`; the precedent's premise mode reads completed records (`sv-measure.py:1062-1091`).
- /fix decision: Applied (plan amendment)
- /fix notes: verified. `--sets` now makes and saves the premise comparison in the same decode; `--premise` reads the completed records and refuses an incomplete set; Task 0.6 runs `--sets`, then `--premise`, then `--time`. The Validation section's wording was re-read and still holds.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-007: plan Tasks preamble, 0.9, C.1 — the no-change branch skipped its record
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: "no change" went straight to C.1, which relies on Task 0.10's records.
- /fix decision: Applied (plan amendment)
- /fix notes: verified by reading the tasks. The preamble and Task 0.9's `Blocks:` now send both outcomes through Task 0.10 first.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

### Round 3 — 2026-11-28
Round status: Closed
Source: Codex plan peer-review
Materiality: 2 build-affecting / 0 record-only / 0 invalid

Composer-recorded round, transcribed from the last `### Round 3` header of `.cursor/loops/third-voice-plan-peer-r3.log` (plan hash and `git status` unchanged across the run); a fresh reviewer, reviewed against `0f8d987`; the peer verified 5 candidates and dropped 3. Both findings were verified by the planning session before they were applied; both Materiality labels confirmed.

#### MED-001: plan D7 bar D — the unresolved-role fallback gives no harm metrics
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: a `role_unresolved` outcome carries no metrics (`validation.py:3440-3449`), and `sv_trace.evaluate_side` composes the fallback note and its placements but returns the original outcome (`sv_trace.py:1440`, `:1455`); bar D's fact-level harm test had nothing to read for such an encounter.
- Desired behaviour: either score the fallback note, or say what an unscored fallback means for the row.
- /fix decision: Applied (plan amendment)
- /fix notes: verified at the cited lines. The plan takes the refusing form rather than adding a scoring path: for an unresolved-role encounter the row meets D only if the fallback note's placements are identical before and after, and any difference there fails the row (bar D clause (iv)). The split never changes `speaker_1`, so the role is unresolved on both sides or on neither. Task 0.4's self-test and Task 2.2 follow.
- /fix correction (2026-11-29, peer round 8 PR-MED-801; the words above kept as written): the sentence "the role is unresolved on both sides or on neither" is not true. The harness's role answer (`validation.clinician_speaker`, `:3044-3081`, through `enrolled_clinician`) weighs every label's clinician seconds, so splitting `speaker_2` can turn a tie into a confirmed clinician or the reverse with `speaker_1` unchanged. D7(iv)'s frozen text is unaffected: it decides on placements alone, on either side.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

#### MED-002: plan D7 bar E, Tasks 0.4 and 0.6 — the later timing command could not have the real inputs
- Materiality: build-affecting
- Triage: Fix-now
- Why it matters: `--time` ran after `--sets`, whose encounter pass clears its owner before returning (`sv-measure.py:927-928`), and D6 forbids keeping vectors; "the longest encounter measured" had no measure or tie-break.
- /fix decision: Applied (plan amendment)
- /fix notes: verified. Bar E now names the encounter (most WAV frames, ties by set name then id, chosen before any decode) and times every row on it inside `--sets` while its inputs are held, saving timings only; `--time` runs the generated fixture and reads those timings. Task 0.4's mode contract and self-test follow; Task 0.6's order is unchanged.
- /fix date: 2026-11-28
- /fix applied by: Claude Code

### Round 4 — 2026-11-28
Round status: Closed
Source: Codex plan peer-review
Materiality: 0 build-affecting / 0 record-only / 0 invalid

Composer-recorded round, transcribed from the last `### Round 4` header of `.cursor/loops/third-voice-plan-peer-r4.log` (plan hash and `git status` unchanged across the run); a fresh reviewer, reviewed against `0f8d987`. No finding: the peer considered 3 candidates and dropped all 3 (resolved by the fallback rule of bar D clause (iv), by the explicit contract that `--sets` saves the synthetic documents, or by dependencies inside one build phase). The plan peer pass converged at this round (no new build-affecting finding on a round after the first).

- (no findings)

### Round 5 — 2026-11-29
Round status: Closed
Source: Claude Code
Materiality: 0 build-affecting / 2 record-only / 0 invalid

Task 0.5's first `/review-loop` round, over the three scratch files (`tv_lib.py`, `tv-measure.py`, `tv-stitched.py`, git-ignored, as self-tested at the digests on Task 0.4's line), Tasks 0.4–0.8 and leg tvx5's ten interpretations, against the freeze `91edfc1`. Reviewer: the executor (leg tvx7), headless; no Python run (verify=composer).
- Checked, no finding: D1's condition equals the product's (`transcription.py:1019-1023`, `assemble_transcript`'s attribution branch; the shortcut and the no-match branch never split); D4's six steps, N = 3, the `1e-6` / `1e-9` constants, the exact-tie rule and D3's naming applied last; D5's 32 ids and their order; bars A–E's numerators, denominators, ceilings and words as frozen (bar D's `wrongly_present` is `SuggestionCounts.wrongly_present`, `validation.py:2800`, 0 on both sides with suggestions off — interpretation 11 below); the owner cleared in a `finally` on every encounter path (`encounter_pass`), failures included, and `tv-out` checked by `vector_free_problems` before every write; both checked loaders digest the bytes once and execute those same bytes (`tv-measure.py` `_CheckedLoader.exec_module`, `tv-stitched.py` `load_modules`), so no second disk read decides what runs; no frozen file is edited; the kept mode's order is `sv-measure-kept.py`'s (channel, crash-report exclusion, both builds closed, the lock, the folder's checks, then the chain, all before any decryption), every failure prints its type name only and no id, path or text is printed; the stitched mode's refusals (a placeholder pin, a missing folder, a missing part) all come before any audio is read; the premise, bar C's baseline check and bar D's paired trace each stop or fail on a real difference; the self-test's D4 fixtures fail on a broken step (each numbered step has its own case); bar E times only the one chosen encounter, inside its single decode; `--sets` refuses while any of the eight folders is missing, even with `--only` (interpretation 9). The `enrolments` dict held across one set matches `sv-measure.py:978` and `:1267` and holds the enrolment inputs in memory only (Constraint 3 governs files, logs, pickles and prints).
  - Correction (2026-11-29, peer round 9 PR-LOW-901; the words above kept as written): the kept mode's refusal order is listed wrongly above. The code's order (`tv-stitched.py` `kept_main`) is the channel, the chain (its checked load), the enrolment WAV, the folder (is a folder, can be listed, holds entries), the crash-report exclusion, then the lock (both builds closed). That is `sv-measure-kept.py` `_main`'s applicable order (`:987-1029`; its take-a and config checks have no counterpart here). All of them still come before any decryption (`kept_run`), so the bullet's conclusion stands.
- The interpretations: 1, 2, 3, 6, 7, 9 and 10 are the only reading the plan allows (or numerically equal to it); 4 (one generator for both fixture blocks, rows 0–749 first; "earlier set name" read lexically) is a choice that changes no frozen figure and needs no decision; 5 (bar C: a gain gives `not met` even on an incomplete run) fails closed, so it needs no decision; 8 needs the practitioner (MED-001). Interpretation 11, added: bar D's `wrongly_present` count is the harness's suggestion count (`SuggestionCounts.wrongly_present`), the only field of that name; with suggestions off it is absent on both sides and counts as 0, and a material wrongly-present fact is caught by `material_wrong_v2` (its verdict covers `wrongly_present`).
- Finding verification: 4 candidates; 2 dropped (`tv-measure.py`'s own provenance digest is a second read of its own file, but it is provenance only — Constraint 5 governs the files frozen for other plans, which are checked on the bytes run — and the composer's freeze hashes the file itself; `--premise` printing `NOT COMPLETE` for an unfinished set rather than a `[refused]` line meets Task 0.4's "refuses an incomplete set": it reads no further and exits non-zero); 0 downgraded.
- Missed-issue pass: re-read `tv-measure.py`'s module head, `main` and `sets_mode`, `tv-stitched.py`'s hooks and kept order, and Task 0.4's mode contract; result: none.

#### MED-001: plan Task 0.4 and D7 bar C, interpretation 8 — the kept word's shape and profile are not decided by the plan
- Materiality: record-only (it changes no bar, row, constant or figure; it changes what the practitioner pastes at Task 0.7)
- Triage: Decision (must-pause)
- Why it matters: Task 0.4 says `--kept` "prints the one optional sanity word", but no row is selected until Task 0.9, so one word cannot say which of the 32 rows it is about; and the plan does not name the voice profile the kept recordings are labelled under (bar C fixes P1 for the stitched dialogues; `sv-measure-kept.py`, whose custody rules the kept mode follows, decodes with the `--enrolment` WAV, P0).
- As written (leg tvx5): one word per row id (32 lines), `not met` when any kept recording gains a third label under that row, `met` when none does and the split's condition held in at least one, `unmeasured` when it held in none; labelled under P0 (the `--enrolment` WAV, as the app would label them and as `sv-measure-kept.py` does); the practitioner points it only at two-person consultations.
- Options: (a) keep it as written: per-row words under P0 (Recommended — Task 0.9's brief shows "the reported-only figures" for the row D5's order names, which needs that row's own word, and P0 is the profile the practitioner's own consultations were labelled with); (b) one word over all 32 rows (`not met` if any row gains a third label), under P0; (c) per-row words under P1 (the guided profile bar C uses), which needs the stronger-voice enrolment WAV as the `--enrolment` input instead.
- Recommendation: (a). No code changes on (a); (b) or (c) are small edits to `tv-stitched.py`'s kept mode, re-self-tested before the freeze. It is a reported-only word (0.C), never a bar, on every option.
- /fix decision: Applied (decision recorded, no code change)
- /fix notes: decided 2026-11-29 by the practitioner, in their words "Keep as written (Recommended)": option (a), the kept word stays one word per row under P0 (interpretation 8 as written). `tv-stitched.py` is unchanged.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (the decision recorded; leg tvx8)

- **[LOW]** LOW-001: `.cursor/loops/tv-measure.py` (module head, `main`) — an uncaught failure printed Python's traceback (a path, a message or a synthetic line could reach the console), unlike `tv-stitched.py` and `sv-measure.py`'s stitched-product mode — Materiality: record-only (no figure, no row, no printed table changes) — Triage: Fix-now; Decision: Applied (the same `_type_only_excepthook` / `_quiet_hook` pair as `sv-measure.py:194-212`, installed before any package or scratch import when run as a script and again at the start of `main`; self-test check 25 pins the one type-only line and the four hooks; `SELF_TEST_CHECKS` 24 → 25); applied by: Claude Code

### Round 6 — 2026-11-29
Round status: Closed
Source: Claude Code
Materiality: 0 build-affecting / 1 record-only / 0 invalid

The second `/review-loop` round of Task 0.5 (leg tvx8, headless; no Python run). Over the files as the composer re-ran them (`tv-measure.py` `a6c58dbb…`, 25 of 25; `tv_lib.py` `250cc747…`; `tv-stitched.py` `409f7f7e…`, 8 of 8; the `--sets` refusal smoke exit 2), round 5's change first.
- Checked, no finding: round 5 LOW-001 as applied — the hooks are set before any package or scratch import when run as a script and again at the start of `main`, the ScratchRefused path still prints its one fixed line and exits 2, and check 25 is counted. A second pass over `tv_lib.py`'s D4 against the frozen text: step 1's eligibility (`>= L`, a feature present) and its `2 × N` floor; step 2's spread floor and divisor, fitted on the eligible rows only and applied unchanged at step 6; step 3's empty group; step 4 per group on eligible members only (count `N`, seconds `M`); step 5's silhouette (a singleton group cannot reach step 5, so its convention never applies; a NaN fails the threshold); step 6's squared distances, the exact tie to the group of the earliest eligible segment (`groups[0]`, `eligible` in segment order), the featureless fill from featured segments only, and D3 last on `remainder[0]`; only `speaker_2` changes. Bars A, B (the strict-majority third label over every true role; the absent label never qualifies), C (one pooled third-label line, as Task 0.4 says "one line"), D (clauses (i)–(iv) in that order; a missing fact set is "not evaluated", never unchanged), E (five calls, the median, both readings needed) and the selection (a bar not evaluated is not met) as frozen.
- Finding verification: 2 candidates; 1 dropped (bar C's third-label line pooled over all rows rather than per row: Task 0.4 asks for "one line", so pooling is the plan's own reading); 0 downgraded.
- Missed-issue pass: re-read `tv-stitched.py`'s module head (the hooks before any import, the import-failure blocks) and its parser; result: LOW-001.

- **[LOW]** LOW-001: `.cursor/loops/tv-stitched.py:69` — the kept-mode flag that picks the failure format before the parser runs matched only `--kept FOLDER`, while the parser also takes `--kept=FOLDER`; with that spelling an import failure or an uncaught error printed the stitched mode's one `[error]` line instead of the kept mode's two blocks (type name only either way; no id, path or text) — Materiality: record-only (no figure, row or record-block wording changes) — Triage: Fix-now; Decision: Applied (`_kept_requested` takes both spellings, as `sv-measure.py`'s `stitched_product_requested` does; self-test case 1 gains the expectation `kept-spellings`; the case count stays 8); applied by: Claude Code

### Round 7 — 2026-11-29
Round status: Closed
Source: Claude Code
Materiality: 0 build-affecting / 1 record-only / 0 invalid

The third `/review-loop` round of Task 0.5 and the cap of this pass (rounds 5–7; leg tvx9, headless; no Python run). Over the files as the composer re-ran them (`tv-stitched.py` `b110ed93…`, 8 of 8; `tv-measure.py` `a6c58dbb…`, 25 of 25; `tv_lib.py` `250cc747…`), round 6's change first.
- The refusal smoke's wording (`tv-stitched.py C:/no-such-folder` printed `[refused] tv_lib.py: its SHA-256 is not filled in (Task 0.5 fills it)`, exit 2, one line): NOT a defect — leg tvx8's expectation was wrong. The stitched mode prints the chain refusal's own detail (`stitched_main`, `print(f"[refused] {exc.detail}")`, from `load_modules`); the sentence leg tvx8 quoted is the kept mode's `REASONS["scratch-unpinned"]`, printed only inside the kept mode's two blocks. Neither the plan nor `sv-measure-kept.py`'s custody rules fix the stitched mode's wording: they require one `[refused]` line before any audio is read and no path of the measurement or past_sessions folder, and the line names a scratch file only. The placeholder is refused before the folder is looked at, as intended.
- Checked, no finding: round 6 LOW-001 as applied (`_kept_requested` decides the early hooks and the import-failure blocks; `kept-spellings` is counted inside case 1); `tv_lib.py` and `tv-measure.py` are unchanged since round 6.
- Finding verification: 1 candidate; 0 dropped; 0 downgraded.
- Missed-issue pass: a search of the three files for every other test of the kept spelling; result: LOW-001 (the one sibling); no other remains.

- **[LOW]** LOW-001: `.cursor/loops/tv-stitched.py:892` (`main`) — round 6's sibling: `main` still chose the kept mode's command-line refusal with `"--kept" in argv`, so `--kept=FOLDER` with an unreadable command line printed the stitched mode's one plain line instead of the kept mode's two blocks (no id, path or text either way) — Materiality: record-only — Triage: Fix-now; Decision: Applied (`kept = _kept_requested(argv)`; the kept-refusals case gains `command-line-equals`, `--kept=<folder> --no-such-flag` → the two blocks with `reason: command-line`, no decryption; still 8 cases); applied by: Claude Code

Cap verdict: accept-close — the one fix is a one-line use of a helper already pinned by round 6's self-test, now pinned on this path too; it changes no measured figure, row or record-block wording. Conditional on the composer's re-run of both self-tests passing (8 of 8, 25 of 25); a failure there is a new round, not a close. The codex peer pass and `/security-review` read the file next.

### Round 8 — 2026-11-29
Round status: Closed
Source: Codex — codex gpt-6-astra high — Phase 0 tooling peer review (stage-0.p1, peer round 1)
Materiality: 1 build-affecting / 2 record-only / 0 invalid

Composer-recorded round: the peer ran read-only (rc 0, escape-check clean, refs unchanged), over the files at `tv_lib.py` `250cc747…`, `tv-measure.py` `a6c58dbb…`, `tv-stitched.py` `02281bf0…`; transcribed from `.cursor/loops/stage-0-peer-r8-block.txt` by leg tvx10. Its Scope, verbatim:
- job 1: checked D1, every D4 step, D3 naming, D5 ordering and bars A–E. D1 matches the product; eligibility, eligible-only statistics, clustering, acceptance and assignment match D4 (`tv_lib.py:268–339`). All 32 rows follow D5. Found extra bar-D rejection and bar-E rounding below; no measurement figures were generated or adjusted.
- job 2: checked all eleven interpretations against the plan and callers. Interpretations 1–3, 6–7 and 9–11 are consistent; 4 fixes generator/tie ordering, 5 resolves incomplete-run precedence, and 8 has the practitioner’s recorded approval (`plan-third-voice.md:245–254,455–467`). None authorizes the additional bar-D condition.
- job 3: checked vector ownership, returns, serialization and failure cleanup. Owners clear in `finally` (`tv-measure.py:715–716`; `tv-stitched.py:417–418,722–723`), with traceback cleanup through the frozen boundary. Output records pass `vector_free_problems`; no vector-to-file, log, pickle or print path found.
- job 4: checked stitched/kept preflight order, measurement failures, interrupts, thread/unraisable hooks and Python warnings. Actual kept ordering follows the predecessor; preflight precedes recording decryption. No sensitive-output path found in these controls. One command-line branch violates the kept refusal format.
- job 5: checked current hashes, checked-byte execution and later imports. Current hashes match the supplied results and loader pins; both loaders execute the bytes they hashed. The permitted placeholder remains a refusal. Historical owning plans were outside scope, so originating freeze provenance was checked against allowed precedent declarations, not independently against those plans.
- job 6: checked premise comparison, bar-C baseline, paired trace, single-decode capture, saved replay inputs, timing and self-test assertions. Comparisons detect differences; the trace uses the shipped factory with suggestions off. D4 fixtures exercise the specified branches. Found the bar-D status condition and timing-boundary defects below.
- job 7: checked repository state, permitted fixtures and I/O. `git status --short` names only the plan; `git diff 91edfc1 -- desktop/ scripts/ validation/ extension/` is empty. Frozen imports match their pins. Self-test fixtures are synthetic; no stdin reads or new application-data writes found. This review wrote nothing and accessed no user data.

The peer's Verification, verbatim: "42 scoped files read across the review, including all three new files; 7/7 jobs evidenced. Current hashes match the composer’s 25/25 and 8/8 self-test results. No tooling, tests or network commands were run; findings were verified statically."

Executor verification (leg tvx10, against the code and `91edfc1`'s D7; no Python run): 3 candidates; 0 dropped; 0 downgraded. All three applied; the composer re-runs both self-tests.

#### PR-MED-801: `.cursor/loops/tv_lib.py:615` — bar D's unresolved-role test also required equal harness statuses, a condition D7(iv) does not have
- Peer, verbatim: "(MED, measurement correctness, `.cursor/loops/tv_lib.py:615`): Bar D rejects a harness-status change even when note placements remain identical, adding a condition absent from frozen D7(iv). Splitting the remainder can change the label-track clinician ranking and resolve attribution without changing `speaker_1` or note placements; such a row is incorrectly rejected. Evidence: `"if before.status != after.status or not placements_equal:"`, followed by `"failures.append(\"unresolved-changed\")"`. The resolver compares clinician-majority totals across labels (`validation.py:3063–3081`); D7(iv) specifies placement equality for unresolved encounters (`plan-third-voice.md:185`). Recommendation: Fix-now — remove the extra status-equality requirement and cover an unresolved-to-measured transition with identical placements."
- Verified tuple: Materiality build-affecting (it could reject a row that meets the frozen bar, and so change which row is selected); Triage Fix-now; verified severity MED.
- Why it matters: D7 says "The row **meets D** when all of these hold: (i) … (iv)". Its frozen clause (iv) reads, verbatim: "(iv) an encounter whose harness outcome is `role_unresolved` carries no fact metrics (`validation.py:3440-3449`), so its harm cannot be scored: for it the stored-clinician fallback note is composed on both sides as `sv_trace.evaluate_side` does, and the row meets D only if that encounter's placements are identical before and after — any difference there makes the row not meet D." No clause asks for equal statuses. The statuses can differ: `enrolled_clinician` (`validation.py:3098-3122`) requires `clinician_speaker` (`:3044-3081`), which weighs every label's clinician seconds and refuses a tie within `ROLE_TIE_SECONDS`. Splitting `speaker_2` can therefore turn a tie into a confirmed clinician, or a patient-led `speaker_2` into a clinician-led part that ties `speaker_1`, with `speaker_1` unchanged. Round 3's note that "the role is unresolved on both sides or on neither" is wrong (a dated correction is under it).
- Can removing the condition let a row pass bar D with a changed note? No. The placements test stays, and D7 identifies a note line by its placement (section key and source coordinates), so identical placements mean an unchanged note. In the mixed case the two sides are the same composition: `sv_trace.compose_unresolved` is "the harness's own composition with the role answered by the stored clinician" (`validation._compose_note(document, clinician, …)`), and a measured side's clinician is `enrolled_clinician`, which returns that same `enrolled_speaker`. Clauses (i) (two-voice placements) and (iii) (errors, unavailable results, no note) still run before (iv). The fix only removes a rejection the frozen text does not make, so it is within D7.
- /fix decision: Applied
- /fix notes: `bar_d_encounter` now decides an encounter that is `role_unresolved` on either side by its placements alone (`unresolved-changed` only when they differ), with a comment giving the evidence above. The bar D case in `tv-measure.py`'s self-test (check 17) gains four expectations: unresolved → measured with identical placements meets; measured → unresolved with identical placements meets; unresolved → measured with a moved line fails `unresolved-changed`; a two-voice mixed encounter with a moved line fails both `two-voice-changed` and `unresolved-changed`. Still 25 checks.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (leg tvx10)

#### PR-LOW-801: `.cursor/loops/tv-measure.py:462` — both timing paths rounded the elapsed time down before bar E's 2.0 s ceiling
- Peer, verbatim: "(LOW, measurement boundary, `.cursor/loops/tv-measure.py:462`): Both timing paths round elapsed time down before applying the frozen 2.0-second ceiling. A five-call median of 2,000,000,500 nanoseconds becomes exactly 2.0 seconds and passes despite exceeding the ceiling. Evidence: `"taken.append((time.perf_counter_ns() - tick) // 1000)"`, repeated at line 1005; lines 1048–1050 convert those truncated values to seconds before `bar_e` compares them. Recommendation: Fix-now — retain integer nanoseconds through the verdict comparison and add an immediately-above-ceiling case."
- Verified tuple: Materiality record-only (it moves the verdict only within one microsecond of the ceiling); Triage Fix-now; verified severity LOW.
- Why it matters: D7 bar E says "at most 2.0 seconds, the median of five"; a true median of 2.0000005 s is above it and was read as 2.0. Confirmed at both sites (`time_rows` and `fixture_timings`) and in `time_mode`'s `value / 1e6`.
- /fix decision: Applied
- /fix notes: a different form from the peer's that gives the same verdict: `elapsed_microseconds` rounds UP to the microsecond, and both sites use it. A stored value is then never below the true one, so anything over 2.0 s stays over it, and exactly 2.0 s still meets. For five values, the median of the rounded values equals the rounded median. This keeps `tv-out`'s integer-microsecond fields unchanged. Check 19 of the self-test (bar E's fixture) gains `round-up`, `above-ceiling` (2,000,000,500 ns on either reading is not met) and `on-ceiling` (exactly 2,000,000,000 ns meets). Still 25 checks.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (leg tvx10)

#### PR-LOW-802: `.cursor/loops/tv-stitched.py:900` — `--self-test` with kept-mode arguments printed a plain refusal, not the kept mode's two blocks
- Peer, verbatim: "(LOW, refusal contract, `.cursor/loops/tv-stitched.py:900`): Combining self-test and kept-mode arguments produces a plain refusal instead of the required kept-mode blocks and incomplete status. It discloses no sensitive content, but bypasses the same output contract repaired in rounds 6–7. Evidence: `"if args.self_test:"` followed by the conflicting-argument check and `"print(\"[refused] --self-test takes no other argument\")"` at line 902. The predecessor routes this conflict through its command-line outcome (`sv-measure-kept.py:981–985`). Recommendation: Fix-now — use `render_kept` when kept mode was requested and extend the existing refusal fixture."
- Verified tuple: Materiality record-only (no id, path or text printed either way); Triage Fix-now; verified severity LOW.
- Why it matters: `sv-measure-kept.py:981-985` answers `--self-test` with any other argument as `command-line` in its blocks. `tv-stitched.py`'s kept mode follows that contract, and this branch was the third place the kept spelling was decided (rounds 6 and 7 fixed the other two).
- /fix decision: Applied
- /fix notes: in `main`'s self-test branch, a conflicting argument gives `render_kept(KeptOutcome(code="command-line"), ())` when the kept mode was asked for (`kept`, from `_kept_requested`). Without `--kept` the plain line is unchanged. The kept-refusals self-test case gains `self-test-kept` (`--self-test --kept <folder>`) and `self-test-kept-equals` (`--self-test --kept=<folder> --enrolment <wav>`): each gives the two blocks with `reason: command-line`, exit 2, nothing decrypted. Still 8 cases.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (leg tvx10)

### Round 9 — 2026-11-29
Round status: Closed
Source: Codex — codex gpt-6-astra high — Phase 0 tooling peer review (stage-0.p1, peer round 2)
Materiality: 0 build-affecting / 1 record-only / 0 invalid

Composer-recorded round: the peer ran read-only (rc 0, escape-check clean, refs unchanged), over `tv_lib.py` `eadefc74…`, `tv-measure.py` `fe85c6e1…`, `tv-stitched.py` `379aefce…` (25 of 25 and 8 of 8, the round-8 smoke green); transcribed from `.cursor/loops/stage-0-peer-r9-block.txt` by leg tvx11. Its Scope, verbatim:
- job 1: checked D1, all six D4 steps, D3 naming, D5’s 32-row order and bars A–E; implementation matches the frozen rules. Round 8’s bar-D fix correctly removes the extra status-equality condition (`tv_lib.py:614–623`). Both timing sites use ceiling-preserving microseconds (`tv-measure.py:445–470,1011–1013`). No measurement figure was generated or adjusted.
- job 2: checked all eleven interpretations against the rules and callers; no incorrect interpretation found. Interpretation 4 specifies generator and tie ordering; 5 supplies incomplete-run precedence; 8 has the practitioner’s explicit approval. The remaining interpretations match the specified inputs and measurement contracts.
- job 3: checked vector capture, ownership, serialization and failure cleanup; encounter owners clear in `finally` (`tv-measure.py:723–724`; `tv-stitched.py:417–418,722–723`). Calculations use the frozen traceback-clearing boundary, and every measurement-record write passes `vector_free_problems`. No vector-to-file, log, pickle or printed-message path found.
- job 4: checked stitched/kept refusals, exceptions, interrupts, thread/finaliser hooks and warnings; no sensitive-output path found. Kept preflight follows the predecessor’s applicable order before recording decryption. Round 8’s conflicting-self-test refusal now emits the required blocks (`tv-stitched.py:900–905`). Found one inaccurate historical description of that order below.
- job 5: checked current hashes, checked-byte execution and subsequent imports; all frozen imports match their pins, and loaders execute the bytes they hashed. Current source hashes match the supplied reports. The permitted placeholder refuses measurement. Historical owning-plan freeze entries are outside scope; provenance was checked against the allowed predecessor declarations.
- job 6: checked premise comparison, bar-C baseline, paired trace, captured replay inputs, timing and self-test assertions; comparisons detect differences, replay uses the shipped factory with suggestions off, and saved records support subsequent modes without another decode. D4 fixtures exercise the specified branches. The supplied reports record 25/25 and 8/8 passing; all three round-8 fixes are confirmed statically.
- job 7: checked repository state and scoped I/O; only the plan appears changed, and `git diff 91edfc1 -- desktop/ scripts/ validation/ extension/` is empty. Frozen files match their pins; fixtures are synthetic. No stdin reads or new application-data writes found. This review wrote nothing and accessed no user data.

The peer's Verification, verbatim: "42 scoped files read across the review; 7/7 jobs evidenced. Three prior fixes confirmed; one new record-only finding verified. No new code defect found. No scripts, suites or network commands were run." Result line: "PEER-ROUND-9 RESULT: 1 findings (CRIT 0 / HIGH 0 / MED 0 / LOW 1)."

#### PR-LOW-901: plan Review Findings Log, round 5's "Checked, no finding" bullet — the kept mode's refusal order is stated wrongly
- Peer, verbatim: "(LOW, record accuracy, `.cursor/plans/plan-third-voice.md:461`): Round 5 records the kept-mode refusal order incorrectly. Evidence: “channel, crash-report exclusion, both builds closed, the lock, the folder’s checks, then the chain”. Actual order is channel → chain → enrolment/folder checks → crash-report exclusion → lock: `tv-stitched.py:827` calls `"chain = chain_loader()"`, before `"wer_code, wer_line = env.check_wer()"` at line 847 and `"exclusion = env.acquire()"` at line 850. The frozen predecessor has the same applicable ordering (`sv-measure-kept.py:987–1029`). Following a command with both a chain failure and a crash-report failure therefore reaches the chain refusal first. Recommendation: Fix-now — add a dated correction to the review record; no runtime change is needed."
- Verified tuple (leg tvx11, against `tv-stitched.py` `kept_main` `:818-857` and `sv-measure-kept.py` `_main` `:987-1029`): Materiality record-only; Triage Fix-now; verified severity LOW. The code's order is the channel, the chain, the enrolment WAV, the folder (a folder, listable, holding entries), the crash-report exclusion, then the lock. That is the predecessor's own order once its take-a and config checks, which have no counterpart here, are left out. Every refusal still comes before `kept_run`, so before any decryption. Only round 5's words were wrong; no code defect follows.
- Why it matters: the review record is the evidence for Task 0.5's custody claim, and a wrong order in it would mislead a later reader checking the kept mode against `sv-measure-kept.py`.
- /fix decision: Applied
- /fix notes: a dated correction sub-bullet under round 5's "Checked, no finding" bullet, with round 5's words kept as written. No scratch file changed for this finding.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (leg tvx11)

Peer pass stage-0.p1: converged at round 9 (docs-only-low-close). Round 9's only finding is a verified LOW in plan text, applied as a record correction; no code defect remains open. So the pass closes after 2 peer rounds of cap 5, with no confirm round.

### Round 10 — 2026-11-29
Round status: Closed
Source: Claude Code security-review (portable checklist in this session; no native subagent delegated)
Materiality: 0 build-affecting / 1 record-only / 0 invalid

Task 0.5's `/security-review` (leg tvx11, headless; propose-only; no Python run). Scope: `.cursor/loops/tv_lib.py` (`eadefc74…`), `tv-measure.py` (`fe85c6e1…`) and `tv-stitched.py` (`379aefce…`), read in full over legs tvx5–tvx11, the custody paths read again in this leg. Also read: the frozen files they reuse (`sv-measure-kept.py`'s `_main`, `sv_trace.evaluate_side` and `compose_unresolved`), the product's role resolver (`validation.clinician_speaker`, `enrolled_clinician`, `evaluate_encounter`'s enrolled path) and the plan's Critical Constraints 1, 3 and 5 and D6. Trust boundaries examined: the command line, the kept recordings and the Past-sessions store (decryption), the practitioner's script recordings, the built synthetic sets, `tv-out`, the console, the scratch-file chain and the product's encrypted temporary stores. Baseline: the files as the composer last self-tested them.
- Checked and clean:
  - Secrets and sensitive data. No voice-model vector reaches a file, log, pickle or print: every `tv-out` write goes through `write_record`, which checks `vector_free_problems` before writing, and the scratch has no logging or pickling. Owners are cleared in a `finally` on every encounter, dialogue and kept-recording path. Exceptions are reported by type name and their frames cleared. The quiet hooks are installed before any package or scratch import in both scripts, and again after `tv-stitched.py`'s chain loads (no frozen file `tv-measure.py` imports late sets a hook). The kept mode prints only counts, reason codes, row words and fixed detail lines, never a session id, a Past-sessions or measurement-folder path, or text. Two lines it does print come from `sv-measure-kept.py`'s own sources: the crash-report line naming the interpreter, and the lock's state.
  - The kept mode's refusals all come before any decryption, in the order round 9 recorded. The stitched mode's refusals all come before any audio is read.
  - Injection and taint: no shell is used (git through an argument list, standard input closed), and nothing is deserialised beyond `json` of the script's own records.
  - Resource: per-encounter memory is released before the next encounter.
  - Disk: nothing is written under the app's data folders (`ClinikoScribe`, `ClinikoScribe-dev`) or the measurement folder. The only writes are `tv-out` (synthetic) and the product's own encrypted temporary stores in `%TEMP%`, which sits under `%LOCALAPPDATA%` on Windows, as `sv_stitch.py` and `sv-measure-kept.py` use them, removed after each pass. No standard input is read.
  - Not applicable: AuthN/AuthZ, SSRF, crypto and sessions, and dependencies (none new).
- Finding verification: 2 candidates; 1 dropped (tagging each `tv-out` record with the digests that wrote it: every mode prints its `[provenance]` lines, the freeze precedes every long run, and with SEC-001 applied an edited `tv_lib.py` is refused outright); 0 downgraded.

#### SEC-001: `.cursor/loops/tv-measure.py` (`FROZEN`) — `tv_lib.py` was loaded unpinned, so after the freeze an edited copy would still run the long synthetic runs
- Severity: LOW
- Triage: Fix-now
- Fix route: localized (one pin in the checked loader's table, one self-test expectation, the docstring)
- Why it matters: the Validation section requires every table to be reproduced from the frozen scripts' hashes. `tv-stitched.py` refuses an unpinned or changed `tv_lib.py` before it opens audio. `tv-measure.py` only printed its digest, so a `--sets` run spanning sessions could mix records written by different `tv_lib.py` bytes, and nothing would refuse.
- Current behaviour: `FROZEN` pins `sv_lib`, `ffl_lib` and `sv_trace`; `tv_lib` is checked-loaded but unpinned, and self-test check 24 asks only that its digest is known.
- Desired behaviour: `tv_lib.py` is refused before it runs unless its bytes are the frozen value, as in `tv-stitched.py`.
- Pattern to follow: `tv-stitched.py` `PINNED` and `load_modules`; `tv-measure.py`'s own `_CheckedLoader`.
- Pattern siblings: the search for every loader of `tv_lib.py` (the `import tv_lib` lines and the `PINNED` / `FROZEN` tables in the three files) found two: `tv-measure.py` (this finding) and `tv-stitched.py` (its placeholder, filled at the freeze by Task 0.5); none other.
- Verification: the composer's `tv-measure.py --self-test` shows `tv_lib.py` as `frozen: equal` and check 24 passes. A changed `tv_lib.py` would be refused with the `ScratchRefused` line and exit 2.
- Regression risk: a later fix to `tv_lib.py` needs this pin and `tv-stitched.py`'s updated together, which is the freeze's own rule.
- /fix decision: Applied
- /fix notes: `FROZEN["tv_lib"]` is `eadefc7486a3201a58966e225e362dde1a264186fbde1ab071426144a7e3d193`, copied from the composer's report of the self-test after peer round 8 and not computed here. Check 24 now asks `ran_sha256("tv_lib.py") == FROZEN["tv_lib"]`, and the module docstring names the pin. Still 25 checks. `tv_lib.py` and `tv-stitched.py` are unchanged; the stitched pin waits for Task 0.5's freeze step, after the composer's re-run.
- /fix date: 2026-11-29
- /fix applied by: Claude Code (leg tvx11)
- /fix follow-up (2026-11-29, leg tvx12; Task 0.5's freeze step): the composer's re-run was green (25 of 25 with all four pinned imports `frozen: equal`, `tv-measure.py` `81d7b021…`; 8 of 8 at `379aefce…`). The sibling is filled: `tv-stitched.py`'s `PINNED` `tv_lib.py` entry is now `eadefc7486a3201a58966e225e362dde1a264186fbde1ab071426144a7e3d193` (the composer's reported value, not computed here) in place of `PIN_PLACEHOLDER`. Nothing else in the scratch files changed. Both loaders of `tv_lib.py` now refuse any other bytes.

### Round 11 — 2026-11-29
Round status: Closed
Source: Claude Code — `/review-loop` (Task 0.10's documents, leg tvx15, headless; round 1 of cap 3)
Materiality: 0 build-affecting / 4 record-only / 0 invalid

Scope: the documents leg tvx15 changed and the plan's records of Tasks 0.6 to 0.10. These are the new "Third-voice measurement" section of `docs/testing/validation-harness.md`, the ten dated D-S1 lines (`plan-phase3a-note-pipeline.md` 1234 and 1241, `plan-phase2-recording-transcription.md` 70, `plan-practitioner-profile.md` 45, 253 and 267, `plan-clinic-smoke.md` 47 and 680, `plan-stronger-voice.md` 66, `AGENTS.md` 220), and this plan's Tasks 0.6–0.10 and C.1. Baseline: `91edfc1`.
- Checked and clean:
  - Every figure against the composer's three output files. In the section, both tables are equal row for row to `.cursor/loops/stage-0-tvm-sets.txt` and `stage-0-tvm-time.txt`, and so are Task 0.6's. So are these figures: the eight sets' encounters and seconds; A 24 of 32 and B 0 of 32; E 32 of 32 with no fixture row short of step 5; `tv-18` with 15799868 frames; the premise's 0 over 203, 0 in each set (`stage-0-tvm-premise.txt`); and the `[sets]` line.
  - The derived counts. 50 + 22 + 22 + 23 + 22 + 22 + 22 = 183, and 183 + 20 = 203. 121 + 62 = 183. The eight rows not meeting A are `S-T40-M10-L*`, `S-T30-M10-L*` and the four `S-T20` rows, which is what the section's false-split sentence says. `V-T20-M10-L1`'s 11 of 16 and 0.575 are the table's largest. `S-T50-M20-L2` is D5's first row ("first `S-T50-M20-L2`") and meets A and E.
  - The claims against the frozen text. "No row → no change" and the order are D5's. "Traced only for rows that met A, B, C and E" and "not evaluated" are D7 bar D's. "If no row qualifies the only option is no change" is Task 0.9's. The set's roles, its 80-word and five-line floors, its four slot patterns and `tv-17`…`tv-20`'s 1,200 words are D8's. The split's summary is D1's and D4's.
  - The practitioner's words. Every quote is exactly theirs: "Skip it (Recommended)", "No change (Recommended)" and "Start now (Recommended)".
  - The ten D-S1 lines. Each sits beside Task 0.1's line in its file, and each names Task 0.9, the decision in the practitioner's words, bar B's 0 of 32 and the harness section. Each keeps P.6's real three-voice measurement. None contradicts its neighbour or C.1's "measured, not built".
  - Line endings, counted with `\r$` against `$`. `AGENTS.md` (270 of 270), `plan-phase3a-note-pipeline.md` (1451), `plan-phase2-recording-transcription.md` (927), `plan-clinic-smoke.md` (687) and `validation-harness.md` (782) are all CRLF. This plan, `plan-practitioner-profile.md` and `plan-stronger-voice.md` hold no `\r`.
  - Privacy. No real-speech content, no kept-recording fact, no path from `AGENTS.local.md`: the only paths are the repository's own and `C:/sv-sets`, which the plan names already. Synthetic ids only.
- Finding verification: 6 candidates; 2 dropped, 0 downgraded.
  - Dropped: "the practitioner as `speaker_1`" in the dated lines. It is true only with a voice profile, but that is the split's own condition (D1), and a profile-less recording has two labels either way.
  - Dropped: the `plan-phase3a-note-pipeline.md` D-S1 checkbox left 🟥. It is already listed for C.1 on Task 0.10's record.
- Missed-issue pass: I re-read the section against D7's four bar texts one by one. Bars C and D were summarised short of their text (LOW-002, LOW-003). I re-read Task 0.7's option (a) brief, which the practitioner decided on, and left it as written. Result: two further findings, included below.

#### LOW-001: `docs/testing/validation-harness.md`, Third-voice measurement, "No row is selected" — "one of the lowest thresholds" mislabels family V's `T` 0.40
- Triage: Fix-now. Fix route: localized (one sentence).
- Why it matters: of the four `T` values 0.40 is the second highest, so the sentence misdescribes the rows it lists, though its row sets are right.
- /fix decision: Applied
- /fix notes: now "has `T` 0.30 or 0.20 in family S, or `T` 0.40 or lower in family V; none reaches 0.80". The row sets are re-checked against the table (S: 0.318, 0.318 and the four `T20` rows; V: every `T40`, `T30` and `T20` row, with `T50`'s largest share 0.222).
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx15)

#### LOW-002: `docs/testing/validation-harness.md`, Third-voice measurement, the bars — bar D was summarised as "no harm" alone
- Triage: Fix-now. Fix route: localized.
- Why it matters: D7 bar D also needs identical placements on all 121 two-voice encounters (i) and a note on both sides of every traced encounter (iii). A reader of the summary would think a harmless change on a two-voice encounter passes.
- /fix decision: Applied
- /fix notes: now "a paired trace of the note over the seven seen sets, before and after the row's labels, with no change on any of the 121 two-voice encounters, no harm on any encounter and a note on both sides of every one; traced only for rows that met A, B, C and E". Clause (iv) is left to the plan, as the section's "in short" framing allows.
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx15)
- `[2026-11-29 correction, leg tvx16; peer round 13 PR-LOW-1302]` The "in short" framing covers the split's bullet only, not the bars, so leaving clause (iv) out was wrong. Round 13 restores it, with the suggestions-off condition.

#### LOW-003: `docs/testing/validation-harness.md`, Third-voice measurement, the bars — bar C left out the computer-voice file
- Triage: Fix-now. Fix route: localized.
- Why it matters: D7 bar C's dialogues are laid out "from the practitioner's script recordings and the computer-voice file", and the four mixed dialogues hold the computer voice.
- /fix decision: Applied
- /fix notes: now "stitched from the practitioner's own script recordings and a computer-voice file, with no third label in any".
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx15)

#### LOW-004: `docs/testing/validation-harness.md`, Third-voice measurement, the decision — Critical Constraint 2 was cited for a rule it states only "After a build"
- Triage: Fix-now. Fix route: localized.
- Why it matters: Critical Constraint 2's second sentence, "a change of any split constant is a new dated decision with this plan's measurement repeated", is conditioned on a build, and there is none. Its first sentence, that the rule, rows and bars are never adjusted afterwards, is what does apply.
- /fix decision: Applied
- /fix notes: now "The rule, the rows and the bars were never adjusted after these numbers (the plan's Critical Constraint 2), so a later split rule is a new dated decision with its own measurement." Task 0.7's option (a), the brief the practitioner decided on, carries the older citation and is kept as written.
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx15)

### Round 12 — 2026-11-29
Round status: Closed
Source: Claude Code — `/review-loop` (Task 0.10's documents, leg tvx15, headless; round 2 of cap 3, the confirm round)
Materiality: 0 build-affecting / 0 record-only / 0 invalid

Scope: round 11's scope again, with its four fixes. Baseline: round 11's tree.
- Post-fix regression check. LOW-001's row sets match the table, and LOW-002's three clauses are D7 bar D's (i), (ii) and (iii). LOW-003's wording is bar C's evidence, and LOW-004's sentence is Critical Constraint 2's first sentence. No figure, decision or quoted word moved. `validation-harness.md` is still CRLF (782 of 782).
- Checked and clean: I re-read the whole section, Task 0.10's record and C.1's dated line against round 11's checklist (the figures, the frozen text, the practitioner's words, the ten D-S1 lines, the line endings and privacy). Nothing new was found.
- Finding verification: 1 candidate; 1 dropped, 0 downgraded. The candidate was the verb agreement in "Bar C, and the optional kept-consultations word with it, was skipped". It is correct: the subject is "Bar C", and the "and ... with it" phrase is parenthetical.
- Missed-issue pass: I re-read "What it cannot show" against Task 0.10's line ("real same-gender voices; a real patient's voice split in two") and against D8's installed voices. Result: no finding.
- Round classification: converged, with 0 findings after a round of 🆕 LOWs only. The `/review-loop` pass closes at 2 rounds of cap 3.

### Round 13 — 2026-11-29
Round status: Closed
Source: Codex — codex gpt-6-astra high — Phase 0 records peer review (stage-0.p2, peer round 1)
Materiality: 0 build-affecting / 3 record-only / 0 invalid

Composer-recorded round: the peer ran read-only (rc 0, escape clean, refs unchanged) over the eight documents leg tvx15 changed and the three composer outputs. It was transcribed from `.cursor/loops/stage-0-peer-r13-block.txt` by leg tvx16. Its Scope, verbatim:
- job 1: checked both documents’ 32-row A/B and E tables, counts 24/0/32, 203 encounters, 121/62/4, premise differences, longest encounter and timing medians; all match the permitted outputs. Zero traces follows from B failing everywhere. The run window agrees between documents; the three outputs contain no timestamps to independently verify it.
- job 2: checked decision quotations, skipped measurements and the two “for the record” rows; quotations are exact, neither row is selected, and no C result, kept-mode result or build is claimed.
- job 3: checked summaries against frozen D1/D3/D4/D5/D7/D8 and Tasks 0.7–0.9; two meaningful bar conditions are omitted, reported below.
- job 4: checked all ten dated D-S1 sites against Task 0.1, Tasks 0.10/C.1 and repository D-S1 matches; placement and outcome lines are correct, but the stale-reference inventory is incomplete.
- job 5: checked unmeasured evidence and residues; real same-gender voices, a real patient split into two labels and real three-voice consultations remain explicitly unmeasured.
- job 6: checked changed text for custody violations; found no real-speech content, kept-recording identifier or imported `tv-out/` content. The synthetic build path already exists in the frozen plan.
- job 7: checked status, scoped diffs and line endings; exactly eight tracked documents changed, with no changes under `desktop/`, `scripts/`, `validation/` or `extension/`. Working endings match the recorded baseline: five CRLF, three LF; Git’s indexed text is LF.

The peer's Verification, verbatim: "11 scoped files read: eight documents and three outputs; frozen-plan comparison and permitted repository search completed; 7 jobs evidenced. No writes, tests or network commands. One range read inadvertently included older closed findings; the reported findings are grounded in the permitted records and frozen text." Result line: "PEER-ROUND-13 RESULT: 3 findings (CRIT 0 / HIGH 0 / MED 0 / LOW 3)."

The frozen text was checked by leg tvx16 with `git diff 91edfc1 -U0 -- .cursor/plans/plan-third-voice.md`. Its hunks start at line 227 and none falls in Design Decisions (lines 164–193), so D7 as it stands is D7 as frozen in `91edfc1`.

#### PR-LOW-1301: `docs/testing/validation-harness.md`, Third-voice measurement, bar C — the summary omitted the all-four-mixed-dialogues condition and the `incomplete` word
- Peer, verbatim: "(LOW, frozen-text fidelity, `docs/testing/validation-harness.md:668`): Bar C’s summary omits the required direct-match condition in all four mixed dialogues, allowing an unevaluated split to appear sufficient. - Evidence: “with no third label in any”; frozen D7 requires “the split's condition … held in all four mixed dialogues” and otherwise reports `incomplete`. Recommendation: Fix-now - Add the all-four condition and make clear that incomplete evidence does not meet C."
- Verified tuple (leg tvx16, against frozen D7 C): Materiality record-only (bar C was not run, so no word is affected); Triage Fix-now; verified severity LOW.
- D7 C, frozen: "Per row the word is `met` when all ten dialogues were built, the split's condition (D1: a confirmed direct match) held in all four mixed dialogues, and no dialogue gains a third label; `not met` when any dialogue gains one; `incomplete` when a dialogue is missing ... or the condition did not hold in a mixed dialogue. Only `met` meets the bar".
- Why it matters: the summary made "no third label" sound sufficient. A later reader repeating the measurement could read a run whose condition never held as meeting C.
- /fix decision: Applied
- /fix notes: bar C now reads "It is met only when all ten dialogues were built, the split's condition (a confirmed direct match, D1) held in all four mixed dialogues, and no dialogue gains a third label. A missing dialogue, or a mixed dialogue where the condition did not hold, makes the row `incomplete`, which does not meet C." The plan's own records state bar C as "not run" and carry no summary of it, so they share no omission. No figure moved.
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx16)

#### PR-LOW-1302: `docs/testing/validation-harness.md`, Third-voice measurement, bar D — the summary omitted D7(iv)'s unresolved-role clause and the suggestions-off condition
- Peer, verbatim: "(LOW, frozen-text fidelity, `docs/testing/validation-harness.md:669`): Bar D’s summary omits the unresolved-role placement requirement. A changed placement on a three-voice unresolved-role encounter cannot pass merely because both notes exist and no scored harm appears. - Evidence: “no harm on any encounter and a note on both sides of every one”; frozen D7(iv) requires “placements are identical before and after — any difference there makes the row not meet D.” Round 11 explicitly left this clause out. Recommendation: Fix-now - Restore the unresolved-role condition and identify the trace as suggestions-off."
- Verified tuple (leg tvx16, against frozen D7 D): Materiality record-only (bar D traced no row); Triage Fix-now; verified severity LOW.
- D7(iv), frozen: "an encounter whose harness outcome is `role_unresolved` carries no fact metrics (`validation.py:3440-3449`), so its harm cannot be scored: for it the stored-clinician fallback note is composed on both sides as `sv_trace.evaluate_side` does, and the row meets D only if that encounter's placements are identical before and after — any difference there makes the row not meet D." D7 D also opens "A paired trace, with suggestions off".
- How this relates to round 8: PR-MED-801 concerned the CODE's reading of D7(iv), in `tv_lib.py`'s `bar_d_encounter`, which decides an unresolved encounter by its placements alone. This finding is the DOCUMENT's summary of the same clause. The code is frozen and correct, and only the words fell short.
- What the summary must carry: the trace is suggestions-off; an unresolved-role encounter has no harm metrics, so it passes only with identical placements; and that is a fourth condition beside (i)–(iii). Round 11 LOW-002 left it out on a wrong reading of the section's "in short"; a dated correction under that finding records this.
- Why it matters: without (iv) a reader would think an unresolved-role encounter whose lines moved could pass D, which the frozen bar forbids.
- /fix decision: Applied
- /fix notes: bar D now opens "a paired trace of the note with suggestions off, over the seven seen sets, before and after the row's labels". It lists four conditions as sub-bullets: (i) no placement changes on the 121 two-voice encounters; (ii) no harm; (iii) a note on both sides of every traced encounter; (iv) identical placements for an encounter whose clinician role is unresolved, which carries no fact metrics. It ends "It is traced only for rows that met A, B, C and E". The file is still CRLF on all 787 lines. No figure moved.
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx16)

#### PR-LOW-1303: plan, Task 0.10's record — the stale-reference inventory missed plans beyond Task 0.1's homes
- Peer, verbatim: "(LOW, documentation completeness, `.cursor/plans/plan-third-voice.md:830`): The five-place stale-reference inventory misses other documents still assigning D-S1 to future clinic-smoke measurements. - Evidence: “Five places now state something stale”; `.cursor/plans/plan-pilot.md:242` still says “P.6, where D-S1 is decided”, and its pending P.2 at line 1938 still requires “D-S1 decided”. Further matches remain in `plan-cliniko-draft-write.md:94`, `plan-cliniko-workflow-safeguards.md:85`, `plan-invented-text-guard.md:74` and `plan-validation-run6.md:95`, assigning D-S1 to the clinic smoke’s measured recordings. Recommendation: Fix-now - Expand Task 0.10’s inventory for C.1 reconciliation, distinguishing current follow-ups from preserved historical wording."
- Verified tuple (leg tvx16, a `D-S1` search across `.cursor/plans/` with the Grep tool; `git grep` is outside this leg's grants, and the tree matches the index for these files, none of which is modified): Materiality record-only; Triage Fix-now; verified severity LOW.
  - All six named lines are as quoted.
  - The search finds 17 files. The sweep in leg tvx15 covered `docs/`, `AGENTS.md` and Task 0.1's homes, but read the other plans' matches as historical without listing them.
- Why it matters: C.1's `/document` works from this inventory. An open task, `plan-pilot.md` P.2, that still requires "D-S1 decided" at the smoke would be left stating a false requirement.
- /fix decision: Applied
- /fix notes: Task 0.10's record gains a dated sub-list with two parts:
  - Current follow-ups, for C.1 to add a dated line beside: `plan-pilot.md` 242, and 1938–1939.
  - Historical wording, kept as written: the dated 2026-10-09 lines `plan-cliniko-draft-write.md` 94 and `plan-cliniko-workflow-safeguards.md` 85, each with a live revisit pointer; `plan-invented-text-guard.md` 74 and 171; `plan-validation-run6.md` 95; the superseded role-play lines in `plan-pilot.md` (40, 41, 79, 181, 182, 1911, 1915, 1940, 1942); `plan-installation.md` 2470; `plan-development-recordings.md` 41; `plan-note-learning-and-styles.md` 73 and 221; and the findings and explore records.
  - C.1's dated line now points at both lists.
  - No named plan was edited (C.1's `/document`). The plan is still LF.
- /fix date: 2026-11-29. /fix applied by: Claude Code (leg tvx16)

Round 13 summary: all three findings are verified LOW in documents (record-only), and all three are applied. No figure, decision or practitioner-approved wording moved: Task 0.7's option (a) brief and the practitioner's quoted words are untouched.

Peer pass stage-0.p2: converged at round 13 (docs-only-low-close). Round 13 was a pre-cap round, and its only findings were verified LOW wording in documents, all applied. So the pass closes after 1 peer round of cap 5, with no confirm round. The composer recorded the dispositions as fix-now and applied, and its re-run of `tests/test_validation_harness.py::TestHarnessDocument` gave 3 passed (2026-11-29, before leg tvx17). It also found `validation-harness.md` still CRLF and the plan still LF.

## Tasks
Labels: `[decision]` a recorded decision of the practitioner; `[operator]` an act the executor prepares and never takes; "practitioner" in a task line means the practitioner in person, from a normal terminal. Task 0.10 follows Task 0.9 on either outcome. After it, Phases 1–3 and P run only on a "build" decision; on "no change" the next task is C.1.

### Phase 0 — Measure
- [x] 🟩 **0.1 Record the evidence decision.** One dated line (2026-11-28, decisions 0.A–0.D in the practitioner's words) on each of D-S1's homes: `plan-phase3a-note-pipeline.md` (D-S1, Task 2.3), `plan-practitioner-profile.md` (D3, D13, the Deferred item), `plan-phase2-recording-transcription.md` (Deferred), `plan-clinic-smoke.md` (Deferred, P.6), `plan-stronger-voice.md` (Excluded); and on `AGENTS.md`'s Known Issues item (CRLF). Each line says D-S1 is now decided by this plan's Task 0.9 and that P.6 still measures a real three-voice recording if one exists. Done when `grep -n "plan-third-voice" ` finds a line in each of the six files.
  - Done 2026-11-28 (leg tvx2): one dated line under each named home — the Phase 3A plan's Task 2.3 and D-S1; the practitioner-profile plan's D3, D13 and its Deferred item; the Phase 2 plan's Deferred item; the clinic-smoke plan's Deferred item and P.6; the stronger-voice plan's Excluded item — and one appended to `AGENTS.md`'s Known Issues item. The search finds the name in all six files (2, 3, 1, 2, 1 and 1 lines, in that order). Line endings kept: `AGENTS.md` and the Phase 3A, Phase 2 and clinic-smoke plans are CRLF throughout and still are; the practitioner-profile and stronger-voice plans are LF and still are.
- [x] 🟩 **0.2 Author the measurement set and freeze.** Create `validation/third-voice/SPEC.md` (D8 verbatim, with D4, D5 and D7 copied as the frozen text) and `tv-01.json`…`tv-20.json` to D8; add `desktop/tests/test_third_voice_set.py` pinning: each file parses as `validation.EncounterScript`; ids and count; role sets; the word and line floors; the four slot patterns and the hiss scripts; no rule file and no `HELD_OUT_SETS` row names the folder. If the schema refuses a clinician on slot 1 or 2, use the first two slot patterns for eight scripts each and say so in `SPEC.md` before the freeze. Then the practitioner's "Confirm as written" on D4, D5, D7 and D8, and ONE commit holding the set, its test and this plan: the freeze (Critical Constraint 2). Verification: the new test and the full suite pass.
  - Authored 2026-11-28 (leg tvx2); the schema admits a clinician on slots 1 and 2, so all four patterns are used and the fallback is not (`SPEC.md` says so). Verified by the composer 2026-11-28 (verify=composer): `tests/test_third_voice_set.py` 102 passed; the full desktop suite 11445 passed, 9 skipped, exit 0 (`.cursor/loops/stage-0-suite-tvx2.txt`); ruff and mypy clean (leg tvx2). This is also the Phase 0 baseline the Validation section asks for (it includes the 102 new tests). Waiting on the practitioner's "Confirm as written" (the handoff note's freeze question). The freeze commit also holds Task 0.1's six edited files (amended 2026-11-28 at the composer's word), since nothing has been committed yet.
  - Decided 2026-11-28 by the practitioner: "Confirm as written (Recommended)" (D4, D5, D7, D8 and the set frozen as written, with the plan's 0.5.1 amendment), and for the README line "In the freeze commit (Recommended)". The `validation/README.md` line was written by leg tvx4. The freeze commit is the composer's; this task is marked 🟩 once it lands.
  - DONE 2026-11-28: the freeze commit is `91edfc1` ("Freeze the third-voice measurement set and rules (third-voice Task 0.2)"); marked 🟩 by leg tvx5.
- [x] 🟩 **0.3 Premise.** Check every script copy under `C:\sv-sets\<set>\` byte for byte against `validation/<set>/` (rebuild a differing set with `scripts\build-validation-set.py`); build `validation\third-voice` into `C:\sv-sets\third-voice` the same way; record the suite's baseline counts. Done when eight set folders are verified and the build reports 20 built, 0 errors.
  - Checked 2026-11-29 (leg tvx5): the 183 script copies of the seven seen sets under `C:\sv-sets\` are byte for byte equal to `validation/<set>/` (scripts 50, heldout 22, heldout-2 22, heldout-3 23, heldout-4 22, heldout-5 22, heldout-6 22); no set differs, so none is rebuilt. The baseline is the composer's full run at the freeze (11445 passed, 9 skipped; Task 0.2's line).
  - DONE 2026-11-29: the composer built `validation/third-voice` into `C:\sv-sets\third-voice` (exit 0, `built 20 encounter(s); 0 error(s)`, its three enrolment slots too; output `.cursor/loops/stage-0-build-third-voice.txt`, ids and timings only). Eight set folders verified; marked 🟩 by leg tvx6.
- [x] 🟩 **0.4 Build the scratch tooling.** `.cursor/loops/tv_lib.py` (D4 as one function over plain arrays; D5's 32 rows as a fixed table; the bar arithmetic of D7) and `.cursor/loops/tv-measure.py` with `--self-test`, `--premise`, `--sets --built <folder>`, `--trace` and `--time`; `.cursor/loops/tv-stitched.py` for bar C (it builds the dialogues through `sv_stitch.py`, evaluates all 32 rows, and prints one line per row id with `met`, `not met` or `incomplete` (D7 bar C), one line with the number of part dialogues in which the split's condition held, one line saying whether a third label, where one appeared, was mostly the practitioner's own speech, and nothing else; with `--kept <past_sessions folder>` it instead prints the one optional sanity word, under `sv-measure-kept.py`'s custody rules). Reuse per Key Findings; one decode per encounter, every row evaluated in memory; output under `.cursor/loops/tv-out/`, checked vector-free before each write. `--sets` does three things in the one decode of each encounter: it compares the labels it reassembles from the captured inputs with the labels of the product's own document for that encounter and saves the result (the premise evidence); it saves the product's document (synthetic text, scratch only); and it saves each row's labels — so that neither `--premise` nor `--trace` needs a second decode. On the one encounter bar E names, `--sets` also times every row's complete split call five times before the encounter's inputs are released and saves the timings only. `--time` runs bar E's generated fixture and reads those saved timings; it needs no held vector and no decode. `--premise` reads the completed records, refuses an incomplete set, and reports the differences over all 203 encounters. `--trace --rows <ids>` rebuilds the documents and, for the encounters whose labels a row changes, evaluates both sides to bar D exactly (the shipped provider factory, never `ffl_lib`'s default scratch provider; the unresolved-role fallback; errors and unavailable results as D7 says). Verification: `--self-test` covers, on built-in fixtures: each numbered step of D4 (a one-voice remainder, two separated voices, a too-small second group, a featureless segment, a short segment exactly between the two centres with featureless neighbours, the same input with the clustering's internal group numbers reversed, a short outlier that would change the statistics if they were refitted, a column constant over the eligible rows that varies only in a short row); bar B by hand-calculated cases (a mixed segment, no qualifying label, both labels qualifying, a tie, different label numbering across scripts, no labelled truths, zero third-role seconds, zero patient seconds); bar C's three words (complete, a skipped part dialogue, a mixed dialogue where the condition did not hold); bar D (the factory used is the shipped one; a harm; an unresolved role with identical placements and one with a changed placement; an unavailable result); bar E's fixture reaching step 5, the longest-encounter choice with a tie, and the real-input timings taken before the owner is cleared and read back by `--time` without a decode; and the selection (a row that meets A, B, D and E and fails C, and a row that meets A, B, C and E and has a harm, are each passed over for the next row in D5's order that meets all five).
  - Written 2026-11-29 (leg tvx5): `.cursor/loops/tv_lib.py`, `tv-measure.py` (24 self-test checks) and `tv-stitched.py` (8 self-test cases).
  - DONE 2026-11-29: both self-tests passed when the composer ran them (each exit 0, `< /dev/null`). `tv-measure.py --self-test --config validation/config` gave 24 of 24 `pass` (`.cursor/loops/stage-0-tvm-selftest.txt`), and `sv_lib.py`, `ffl_lib.py` and `sv_trace.py` were `frozen: equal`. `tv-stitched.py --self-test` gave 8 of 8 `pass` (`.cursor/loops/stage-0-tvs-selftest.txt`). The bytes that were self-tested, by SHA-256, are listed below. They are NOT yet frozen: Task 0.5 freezes the files after hardening, and any hardening fix changes these values.
    - `tv-measure.py` `d57d0dd1e53b0632c9a265acb0d932f97393b2b087ee8a897c759ca4235d6bc3`
    - `tv_lib.py` `250cc74703261c6a0de943553ce5e9ff1ecc199477a7ec64a04ea6e734695f5f`
    - `tv-stitched.py` `409f7f7e59b4ee004fd835d26bb937df00636b2bd1dbcff1ef694dde189fc584`
    - Marked 🟩 by leg tvx6.
- [x] 🟩 **0.5 Harden and freeze the tooling.** `/review-loop` to convergence over the three scratch files, a codex peer pass, `/security-review` (custody: no vector, no audio path, no text in any output; the kept mode's refusals); then record each file's SHA-256 in this plan. `tv-stitched.py` checks every scratch file's hash before it opens any audio. Done when the hashes are in the plan and `--self-test` passes from the frozen files.
  - Hardened 2026-11-29 (legs tvx7–tvx11): `/review-loop` rounds 5–7 (closed at its cap, accept-close), the codex peer pass stage-0.p1 rounds 8–9 (converged, docs-only-low-close) and `/security-review` round 10. Every finding is applied, and round 5 MED-001 was decided by the practitioner ("Keep as written (Recommended)").
  - Freeze step 2026-11-29 (leg tvx12): `tv_lib.py` is pinned at `eadefc7486a3201a58966e225e362dde1a264186fbde1ab071426144a7e3d193` in both loaders: `tv-measure.py`'s `FROZEN` (round 10 SEC-001) and `tv-stitched.py`'s `PINNED`, which replaces the placeholder. The value is the composer's reported one. Waiting on the composer: both self-tests from these bytes and the three files' SHA-256, which become this task's freeze record; the task is marked 🟩 then.
  - FROZEN 2026-11-29. Hardening: `/review-loop` rounds 5–7 (accept-closed at its cap), the codex peer pass rounds 8–9 (converged) and `/security-review` round 10. The composer's run from the frozen bytes: `tv-measure.py --self-test --config validation/config` 25 of 25 `pass` with all four pinned imports `frozen: equal` (`.cursor/loops/stage-0-tvm-selftest-freeze.txt`); `tv-stitched.py --self-test` 8 of 8 `pass` (`stage-0-tvs-selftest-freeze.txt`); `tv-stitched.py C:/no-such-folder` exit 2 with its one line, the chain passing. The freeze record, by `sha256sum` after those runs and equal to both self-tests' provenance lines:
    - `.cursor/loops/tv_lib.py` `eadefc7486a3201a58966e225e362dde1a264186fbde1ab071426144a7e3d193`
    - `.cursor/loops/tv-measure.py` `81d7b0210a01fab631b1b08b8df37a2d7246fd58e8fa597d0087979fbd5c689a`
    - `.cursor/loops/tv-stitched.py` `08e8f00116f65e7aaaff4ae6cde0d7cd14a75158e415f8fdbe137a24ef9d7d41`
  - From now on these three files are frozen like the other plans' scratch (Critical Constraint 5): any later change is a new dated decision with the files re-hashed. Every long run's `[provenance]` lines are read against these values. Marked 🟩 by leg tvx13.
- [x] 🟩 **0.6 The long run.** On the practitioner's "start now" (laptop plugged in, lid open; every call `< /dev/null`): `tv-measure.py --sets --built C:/sv-sets` over the eight sets, then `--premise` over the completed records, then `--time`. Done when the tables for bars A, B and E exist for all 32 rows under `tv-out/`, the premise shows 0 differences on all 203 encounters, and the System log shows no sleep across the run.
  - DONE 2026-11-29. Run by the composer from the agent shell on the practitioner's "Start now (Recommended)", the laptop on mains power with the lid open. `--sets --built C:/sv-sets` ran from 01:37:57 to 04:01:20 (+11:00), exit 0 (`.cursor/loops/stage-0-tvm-sets.txt`). `--premise` and `--time` each gave exit 0 (`stage-0-tvm-premise.txt`, `stage-0-tvm-time.txt`).
  - Provenance: in all three runs the `[provenance]` lines equal Task 0.5's freeze record (`tv-measure.py` `81d7b021…`; `tv_lib.py` `eadefc74…` and `sv_lib.py` `f53244af…` `frozen: equal`). The run was `[sets] HEAD 91edfc1bf2242821adfcca465a7c23178f5c0f89 desktop clean True whisper medium sets 8`.
  - The eight sets: all complete with premise differences 0 and errors 0 (scripts 50 encounters, 768 s; heldout 22, 455 s; heldout-2 22, 756 s; heldout-3 23, 720 s; heldout-4 22, 720 s; heldout-5 22, 695 s; heldout-6 22, 796 s; third-voice 20, 3676 s). `SETS PROBLEMS: 0`.
  - The premise: `PREMISE DIFFERENCES TOTAL: 0 over 203 encounters (sets complete 8/8; the plan's whole is 203)`, 0 in each set.
  - No sleep: the composer read the System log, with 0 Kernel-Power or Power-Troubleshooter events since 2026-11-29T01:30.
  - Bars A and B, copied from `stage-0-tvm-sets.txt`:

    | Row | A two-voice seen gaining | A long gaining | A short third voices gaining (reported) | A | B found | B third share | B patient share | B unsupported | B |
    |---|---|---|---|---|---|---|---|---|---|
    | S-T50-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T50-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T50-M10-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T50-M10-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T40-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T40-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T40-M10-L2 | 0 of 121 | 1 of 4 | 0 of 62 | not met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T40-M10-L1 | 0 of 121 | 1 of 4 | 0 of 62 | not met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | S-T30-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 5 of 16 | 0.318 | 0.028 | - | not met |
    | S-T30-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 4 of 16 | 0.274 | 0.004 | - | not met |
    | S-T30-M10-L2 | 0 of 121 | 1 of 4 | 0 of 62 | not met | 5 of 16 | 0.318 | 0.028 | - | not met |
    | S-T30-M10-L1 | 0 of 121 | 1 of 4 | 1 of 62 | not met | 5 of 16 | 0.289 | 0.010 | - | not met |
    | S-T20-M20-L2 | 0 of 121 | 2 of 4 | 0 of 62 | not met | 8 of 16 | 0.496 | 0.043 | - | not met |
    | S-T20-M20-L1 | 0 of 121 | 3 of 4 | 0 of 62 | not met | 7 of 16 | 0.443 | 0.015 | - | not met |
    | S-T20-M10-L2 | 0 of 121 | 4 of 4 | 0 of 62 | not met | 8 of 16 | 0.496 | 0.043 | - | not met |
    | S-T20-M10-L1 | 0 of 121 | 4 of 4 | 2 of 62 | not met | 9 of 16 | 0.478 | 0.031 | - | not met |
    | V-T50-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 3 of 16 | 0.194 | 0.000 | - | not met |
    | V-T50-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | V-T50-M10-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 4 of 16 | 0.222 | 0.000 | - | not met |
    | V-T50-M10-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 0 of 16 | 0.000 | 0.000 | - | not met |
    | V-T40-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 6 of 16 | 0.391 | 0.000 | - | not met |
    | V-T40-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 5 of 16 | 0.330 | 0.000 | - | not met |
    | V-T40-M10-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 7 of 16 | 0.419 | 0.000 | - | not met |
    | V-T40-M10-L1 | 0 of 121 | 0 of 4 | 1 of 62 | met | 8 of 16 | 0.395 | 0.000 | - | not met |
    | V-T30-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 8 of 16 | 0.510 | 0.000 | - | not met |
    | V-T30-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 7 of 16 | 0.452 | 0.000 | - | not met |
    | V-T30-M10-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 9 of 16 | 0.538 | 0.000 | - | not met |
    | V-T30-M10-L1 | 0 of 121 | 0 of 4 | 2 of 62 | met | 10 of 16 | 0.516 | 0.000 | - | not met |
    | V-T20-M20-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 8 of 16 | 0.510 | 0.000 | - | not met |
    | V-T20-M20-L1 | 0 of 121 | 0 of 4 | 0 of 62 | met | 8 of 16 | 0.510 | 0.000 | - | not met |
    | V-T20-M10-L2 | 0 of 121 | 0 of 4 | 0 of 62 | met | 9 of 16 | 0.538 | 0.000 | - | not met |
    | V-T20-M10-L1 | 0 of 121 | 0 of 4 | 2 of 62 | met | 11 of 16 | 0.575 | 0.000 | - | not met |

    Counts as the plan states them (121 two-voice seen, 62 three-voice seen, 4 long): yes. Rows meeting A: 24 of 32. Rows meeting B: 0 of 32.
  - Bar E, copied from `stage-0-tvm-time.txt`: Longest encounter: third-voice tv-18 (15799868 frames; condition held).

    | Row | Real inputs, median of 5 (s) | Fixture, median of 5 (s) | E |
    |---|---|---|---|
    | S-T50-M20-L2 | 0.0008 | 0.0437 | met |
    | S-T50-M20-L1 | 0.0019 | 0.0707 | met |
    | S-T50-M10-L2 | 0.0009 | 0.0718 | met |
    | S-T50-M10-L1 | 0.0018 | 0.0568 | met |
    | S-T40-M20-L2 | 0.0008 | 0.0770 | met |
    | S-T40-M20-L1 | 0.0018 | 0.0476 | met |
    | S-T40-M10-L2 | 0.0010 | 0.0768 | met |
    | S-T40-M10-L1 | 0.0017 | 0.0495 | met |
    | S-T30-M20-L2 | 0.0008 | 0.0671 | met |
    | S-T30-M20-L1 | 0.0017 | 0.0767 | met |
    | S-T30-M10-L2 | 0.0009 | 0.0486 | met |
    | S-T30-M10-L1 | 0.0018 | 0.0757 | met |
    | S-T20-M20-L2 | 0.0008 | 0.0768 | met |
    | S-T20-M20-L1 | 0.0022 | 0.0771 | met |
    | S-T20-M10-L2 | 0.0012 | 0.0569 | met |
    | S-T20-M10-L1 | 0.0022 | 0.0494 | met |
    | V-T50-M20-L2 | 0.0008 | 0.1889 | met |
    | V-T50-M20-L1 | 0.0034 | 0.2125 | met |
    | V-T50-M10-L2 | 0.0014 | 0.1884 | met |
    | V-T50-M10-L1 | 0.0030 | 0.1873 | met |
    | V-T40-M20-L2 | 0.0009 | 0.1892 | met |
    | V-T40-M20-L1 | 0.0031 | 0.1640 | met |
    | V-T40-M10-L2 | 0.0013 | 0.1704 | met |
    | V-T40-M10-L1 | 0.0029 | 0.1950 | met |
    | V-T30-M20-L2 | 0.0009 | 0.1635 | met |
    | V-T30-M20-L1 | 0.0030 | 0.1874 | met |
    | V-T30-M10-L2 | 0.0014 | 0.1832 | met |
    | V-T30-M10-L1 | 0.0030 | 0.1852 | met |
    | V-T20-M20-L2 | 0.0008 | 0.1885 | met |
    | V-T20-M20-L1 | 0.0031 | 0.1831 | met |
    | V-T20-M10-L2 | 0.0014 | 0.1876 | met |
    | V-T20-M10-L1 | 0.0030 | 0.1855 | met |

    Fixture rows not reaching step 5: none. Rows meeting E: 32 of 32.
  - Marked 🟩 by leg tvx14.
- [ ] 🟥 **0.7 Bar C (practitioner).** The composer gives the exact command with the real folder path in chat; the practitioner runs `tv-stitched.py` from a normal terminal with both builds closed and pastes the block; optionally the `--kept` word (0.C). If a script recording is missing, the practitioner records it again with the stronger-voice reading script first. Done when the pasted block is saved under `.cursor/loops/` and read against D5.
  - OPEN DECISION (2026-11-29, leg tvx14; for the practitioner): is this run still wanted now that no row can qualify?
    - What the plan decides: with 0 of 32 rows meeting bar B (Task 0.6), D5's "The first row in that order that meets bars A, B, C, D and E is the candidate; no row → no change" names no row, whatever bar C gives. Task 0.8 traces nothing (above), and Task 0.9 says "If no row qualifies the only option is no change."
    - What it does not decide: this task has no condition on the other bars, and Task 0.10 records "the count of rows meeting each of A, B, C and E out of 32" and "the stitched words". Read literally, the run is still owed. But nothing in the plan considers a run whose result cannot change the selection, so whether to ask the practitioner for it now is theirs.
    - Recommended, (a): skip it on the practitioner's word. Bar C is then recorded as "not run: no row can qualify (bar B 0 of 32)", the optional `--kept` word with it, and Task 0.10 says so. The precedent is the GPU-decoding plan's real-speech comparison (B.0–B.2), skipped on the practitioner's word "because no result of it could change the rule's reading". A later plan that changes a split constant must repeat this measurement anyway (Critical Constraint 2).
    - Alternative, (b): run it now for the record. The practitioner runs `tv-stitched.py` over their stronger-voice script recordings (about 10 decodes, and the optional `--kept` word). Bar C's 32 words, the part-dialogue line and the third-label line are then kept beside Task 0.10's record, as real-speech evidence for the retained set and tooling, though they cannot change this plan's outcome.
    - Either way Task 0.9 follows with its only option, no change, in the practitioner's words.
  - `[2026-11-29, Task 0.7 SKIPPED — the practitioner's word "Skip it (Recommended)"]` Option (a). Bar C was not run: no row could qualify, since bar B was met by 0 of 32 rows, so no result could change the selection. The optional `--kept` word was not run either. Bar C stands as "not run" on every row, and Task 0.10 records it so. Recorded by leg tvx15.
- [x] 🟩 **0.8 Bar D.** `tv-measure.py --trace --rows <ids>` for the rows that met A, B, C and E, in D5's order, one at a time, stopping at the first that meets D or when they are exhausted (D7). No decode; minutes. Done when the selected row, or "no row", follows from the five tables alone, with every untraced row marked "not evaluated".
  - DONE 2026-11-29 (leg tvx14), with no trace run. D7 says "Bar D is traced only for rows that met A, B, C and E, in D5's order", and Task 0.6 found 0 of 32 rows meeting B. So the list of rows to trace is empty whatever bar C gives, and `--trace` has no row to take. Bar D: all 32 rows "not evaluated". "No row" follows from the tables alone, from bar B.
- [x] 🟩 **0.9 Select and decide D-S1.** `[decision]`
  - Options: build the first qualifying S row / approve in-memory voice vectors and build the first qualifying V row (0.B) / no change.
  - Decide after: Tasks 0.6–0.8; the brief shows, for the row D5's order names, bars A–E, every changed note line of bar D, the reported-only figures, and — for a V row — what D6 holds in memory and for how long. If no row qualifies the only option is no change.
  - Blocks: Task 0.10 on either outcome; after it Phases 1–3 and P (build), or C.1 (no change).
  - DECIDED 2026-11-29 by the practitioner: "No change (Recommended)". D-S1 is measured and not built: today's labelling stays, and the set `validation/third-voice/` and the frozen scratch tooling are kept for a later decision.
    - The brief: no row qualified. Bar B was met by 0 of 32 rows (Task 0.6), so D5 names no row ("no row → no change"). Task 0.8 traced nothing, and bar C was not run (Task 0.7 skipped, "Skip it (Recommended)"). The task's own rule held: "If no row qualifies the only option is no change."
    - Marked 🟩 by leg tvx15. The next tasks are Task 0.10, then C.1; Phases 1–3 and P are skipped at C.1.
- [x] 🟩 **0.10 Record Phase 0.** DONE 2026-11-29. The documents were written by leg tvx15 and reviewed by `/review-loop` rounds 11–12 and the codex pass stage-0.p2, round 13. The composer ran `/document`, and on the practitioner's "Commit now (Recommended)" made the Phase 0 close commit. A new section "Third-voice measurement" in `docs/testing/validation-harness.md` (CRLF): the set, the row table, each bar's result for the selected row, the count of rows meeting each of A, B, C and E out of 32 and of D out of the rows traced, the stitched words, what is unmeasured (real same-gender voices; a real patient's voice split in two); the decision in the practitioner's words on this plan and as a dated line on D-S1's homes. Review: `/review-loop` and a codex pass over the documents. Commit on the practitioner's word.
  - Documents written 2026-11-29 (leg tvx15):
    - The section "Third-voice measurement (third-voice plan, 2026-11)" in `docs/testing/validation-harness.md`, before "Custody and privacy" (CRLF kept). It holds the set, the split, the bars, the run, the bars A and B table and the bar E table (copied from Task 0.6's record), and the counts: A 24 of 32, B 0 of 32, C not run, E 32 of 32, and D traced on 0 rows. It says that no row is selected, and it gives the first row in D5's order meeting A and E and the row that found the most scripts, as records only. It also states that the stitched words were not run (Task 0.7), what is unmeasured, and the decision in the practitioner's words (Task 0.9).
    - The decision in the practitioner's words on this plan is on Task 0.9's line. A dated line `[2026-11-29 — plan-third-voice.md Tasks 0.10 and C.1]` sits beside each of Task 0.1's ten lines in its six files: `plan-phase3a-note-pipeline.md` (2), `plan-phase2-recording-transcription.md`, `plan-practitioner-profile.md` (3), `plan-clinic-smoke.md` (2), `plan-stronger-voice.md`, and `AGENTS.md`'s Known Issues item (inline, `[2026-11-29 decision]`). Each file's line endings are kept.
    - One line carries both tasks' words: Task 0.10's decision line and C.1's "measured, not built". C.1's line says so too.
    - The sibling sweep (`D-S1` or `plan-third-voice` across `docs/`, `.cursor/plans/` and `AGENTS.md`). Five places now state something stale, and no Phase 0 task names their files, so they are recorded for C.1's `/document` and not edited here:
      - `docs/design-system.md` (D-S1 "UNRESOLVED", decided from the clinic 1 smoke's kept recordings);
      - `docs/security/data-flow-map.md` ("until D-S1 estimates the speaker count");
      - `docs/testing/speaker-measurement.md`, opening paragraph (its numbers as what D-S1 is decided on);
      - `docs/pilot/README.md` (deciding D-S1 at the end of the clinic smoke);
      - the open checkbox of `plan-phase3a-note-pipeline.md`'s D-S1 decision task, whose dated line now says the decision was made here.
      The rest read true as conjunctive or historical statements: the retention schedule, the threat model, the exit-gate brief, the shipping gate and the phase history.
    - `[2026-11-29, leg tvx16; peer round 13 PR-LOW-1303]` The sweep above missed the plans beyond Task 0.1's homes. A fresh search for `D-S1` across `.cursor/plans/` adds these, also for C.1's `/document` and not edited in this phase:
      - Current follow-ups. These open lines still assign D-S1 to work that will not decide it; C.1 adds a dated line beside each:
        - `plan-pilot.md` 242 (the Deferred item, "where D-S1 is decided" at the smoke's P.6);
        - `plan-pilot.md` 1938–1939 (the open P.2, whose "D-S1 decided" and "Done when: ... the D-S1 decision exist" are now met elsewhere).
      - Historical wording, which stays as written. These are dated reconciliation lines or excluded and deferred items in plans that are closed or superseded. C.1 may add a dated pointer beside a line with a live "Revisit by", never a rewrite:
        - `plan-cliniko-draft-write.md` 94 and `plan-cliniko-workflow-safeguards.md` 85 (dated 2026-10-09; each names P.6 as the revisit point);
        - `plan-invented-text-guard.md` 74 and 171;
        - `plan-validation-run6.md` 95;
        - `plan-pilot.md` 40, 41, 79, 181, 182, 1911, 1915, 1940 and 1942 (the role-play set and decision 3.6, superseded on 2026-10-09);
        - `plan-installation.md` 2470;
        - `plan-development-recordings.md` 41;
        - `plan-note-learning-and-styles.md` 73 and 221;
        - the `findings-*.md` and `explore-practitioner-profile.md` records.
    - Review: `/review-loop` rounds 11–12 (4 LOW applied in the harness section, then 0; converged). Then the codex pass stage-0.p2, round 13: 3 LOW applied by leg tvx16, converged under docs-only-low-close. The harness document test gave 3 passed. Still owed: the commit on the practitioner's word; the task is marked 🟩 then.
    - `[2026-11-29, leg tvx17, for C.1]` Confirmed: these records stand as reviewed. No figure, decision or practitioner word in them moved after round 13.

### Phase 1 — Build (a "build" decision only)
- [ ] 🟥 **1.1 The split.** Skipped 2026-11-29 (Task 0.9, the practitioner's "No change (Recommended)": nothing is built). `desktop/src/scribe_desktop/transcription.py`: constants for the chosen row's `L`, `T`, `M` and `N` beside `SPEAKER_3`; `split_remainder` to D4; its one call in `assemble_transcript`'s attribution branch after `recover_practitioner_labels` (D1), with durations from each segment's start and end. For an S row the features are the `embeddings` already passed in. Expected: a document whose remainder holds two separated voices carries `speaker_3`; every other document is identical to 0.4.3 up to `created_at`. Verification: Task 1.2.
- [ ] 🟥 **1.2 Tests.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": nothing is built to test). `desktop/tests/test_attribution.py`: a new class for `split_remainder` — each numbered step of D4 with Task 0.4's D4 fixtures (the tie, the reversed group numbers, the short outlier and the eligible-constant column among them, with the resulting labels pinned), D3's first-appearance rule, never a change to `speaker_1`; in `TestRecoveryInAssembly`'s manner, the split is never called in the shortcut, the no-match branch or without a profile (monkeypatch it to raise), and runs after recovery; the stored clinician, similarity and model id equal 0.4.3's on a three-voice fixture; a trimmed document holding `speaker_1` and `speaker_3` only reads back. The ONE named pin change: `TestAttributedPipeline.test_the_whole_remainder_is_speaker_2_whatever_its_voices` becomes two tests (one voice stays `speaker_2`; two separated voices give `speaker_3`). `test_live_transcription.py`: batch and live agree on a three-voice fixture. `test_ui_screens.py`: a third radio appears and the enrolled one stays pre-checked. Verification: the suite, `ruff`, `mypy`.
- [ ] 🟥 **1.3 The vector owner (a V row only).** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no row is built, so no vector is held). To D6 (stronger-voice C4, each bullet): in `transcription.py` the owner class, the collection helper at `transcribe_session` (`:1899-1906`) and `LiveTranscriber._transcribe_window` (`:2817-2821`), the batch `finally`, the worker's exit clean-up, `drain`'s handover (`:2562-2580`), `stop`, `buffers_cleared`, `LiveResult` and `LiveResult.assemble`; in `ui/models.py` the receiver `_live_transcript` (`:4976-5017`), clearing the owner in its `finally`. Tests, one per case: a normal batch pass; a batch failure before assembly; the header read failing after `drain`; assembly failing; a stop with the result published and never drained; a stop timeout followed by the worker's late return; a window returning after Stop; an exception chain holding no vector-bearing frame; a successful handover keeping the vectors until assembly; no vector in the document's bytes or in any log record (`caplog`). Skip, and mark N/A, for an S row.
- [ ] 🟥 **1.4 Stale text.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no build, and D2 updates a docstring that cites D-S1 only in a build). Leg tvx17 checked the three code mentions, `transcription.py` 53, 324 and 962. Each says a third label returns only when D-S1 estimates the count, which stays true with no build, so no code text changes. The docstrings of `attribute_speakers` and `assemble_transcript` and the `SPEAKER_3` comment (what now emits it). No behaviour change; `attribute_speakers`' body is not touched (D2).

### Phase 2 — Regression
- [ ] 🟥 **2.1 Product against scratch.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no product split to compare). A new mode in a copy of the tooling (the frozen files are not edited; the copy is hashed in this plan): on "start now", one decode pass over the eight sets comparing the product's labels with the selected row's scratch labels. Done at 0 differences on 203 encounters.
- [ ] 🟥 **2.2 Note effect on the product.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no label changes). For the encounters whose labels changed, the paired trace on the product's documents with suggestions off (must equal Task 0.8's) and in the gate configuration (`--suggestions confirm-all --prose`), each side evaluated as D7's bar D says (the unresolved-role rule included); every other encounter is asserted identical at the document level. A harm, as D7's bar D defines it, in the gate configuration is a must-pause for the practitioner. Results as synthetic ids and section keys only.
- [ ] 🟥 **2.3 Drift replay (practitioner).** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no new code to replay). `scripts\replay-kept-recordings.py` over the installed app's kept recordings on this code, totals only; a lower label agreement where a third label appears is expected and is named in `docs/testing/kept-recordings.md` at Task 3.2. Done at exit 0 with no check errors.

### Phase 3 — Merge, version, documents, hardening
- [ ] 🟥 **3.1 Merge `origin/main`, then version 0.5.1** (amended 2026-11-28 from "Version 0.4.4": `origin/main` holds the backup's 0.5.0, Key Findings). Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no version change, and nothing is merged by this plan; Critical Constraint 8: a push of C.1's commits, if the practitioner asks for one, needs that merge first).
  1. Merge first, before any version or document edit: on the practitioner's word the composer fetches and merges `origin/main` into this checkout (one merge commit; Critical Constraints 6 and 8). The conflicts are resolved to keep both sides: the backup's 0.5.0 text and this plan's split. Expected conflict sites: the six version fields (take 0.5.0 here, 0.5.1 comes in step 3), `AGENTS.md`'s Current Status, `CHANGELOG.md`'s Unreleased list and possibly the threat model. The CRLF files stay CRLF (`git ls-files --eol` after the merge, `docs/lessons.md`).
  2. Check that the merge changed nothing Phases 1–2 measured: `git diff <pre-merge HEAD> HEAD --` over `transcription.py` and `speaker_embedding.py` holds no line inside `attribute_speakers`, `enrolled_cluster`, `recover_practitioner_labels`, `split_remainder`, `assemble_transcript`, `transcribe_session` or `LiveTranscriber`. Then run `ruff check . && mypy && pytest` in `desktop/` and `npm run qa` in `extension/`. If the diff does reach one of them, Task 2.1 is repeated on the merged tree before step 3 and the practitioner hears why.
  3. Set 0.5.1 in every version field. The field list is the union of the fields `git show --stat 3ad0a11` (0.4.3's version commit) names and the fields the backup's own 0.5.0 version commit on `origin/main` names. The Phase 3 executor (or the composer, if the executor's grants do not reach `git show`) finds that commit (`git log origin/main --oneline -- <a version file>`) and runs `git show --stat` on both before editing, and records the list in this task line. Add a `CHANGELOG.md` entry (CRLF) after the backup's 0.5.0 entry, with the rollback note "none needed below 0.5.1; below 0.5.0, the backup's own note".
- [ ] 🟥 **3.2 Documents.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no third label to document; Task 0.10's records and C.1's `/document` stand in its place). `docs/security/threat-model.md`: a block "THE THIRD LABEL" beside practitioner-profile surface 8 (what the split never does, its constants, the unmeasured real-voice residue, for V the in-memory vectors), residues (r3) and answer-hop (9) reworded, and for V surface 6's sentence that "no model embedding outlives an iteration" (about `:1393`) restated as what is now true; `docs/security/data-flow-map.md` flows 7 and 14; `docs/security/retention-schedule.md` live-buffers row (V only); `docs/testing/speaker-measurement.md` and `docs/testing/kept-recordings.md` (one dated line each: the `enrolled` condition and the drift numbers are not comparable across 0.5.1); `docs/testing/shipping-gate.md` (a dated line on its three-speaker row); `docs/pilot/findings-register.md` (one `speaker-labels` row, controlled; `test_pilot_docs.py`'s vocabularies); the clinician review guide in `docs/practice/` (one line for the practitioner's approval: a third speaker label may appear and is checked like any label); `docs/design-system.md` (the third radio); `AGENTS.md` (Known Issues, a Subsystem pointer, Current Status); the dated outcome lines on D-S1's homes. Every sentence that says everyone else is one label is found by search and reworded.
- [ ] 🟥 **Step H: Hardening pass** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": nothing built to harden). Phase 0's tooling was hardened at Task 0.5 (rounds 5–10). Its documents were reviewed at Task 0.10: `/review-loop` rounds 11–12 and the codex pass stage-0.p2, round 13.
  - [ ] 🟥 H1: `/review-loop` to convergence over the build and the documents
  - [ ] 🟥 H2: `/simplify` — log findings; trivial → `/fix`, substantial → scoped `/review-plan`
  - [ ] 🟥 H3: `/security-review` — the vector custody (V), the logs, the split's inputs; same routing
  - [ ] 🟥 H4: codex peer pass, code and documents as separate slices, to convergence

### Phase P — Practitioner
- [ ] 🟥 **P.1 Live mock on the developer build (practitioner).** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no third label to smoke). The practitioner's voice and two computer voices by the usual TTS script: three labels; then a two-voice take: two labels; the clinician line confirmed from the voice profile on both. A take in which the labels cannot be read is repeated, not counted.
- [ ] 🟥 **P.2 Push and build of record.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": no build of record; 0.4.3 stays installed, shadow mode on). `[operator]` On the practitioner's word: first fetch `origin/main` again; if it has moved past what Task 3.1 merged, merge it again (on the practitioner's word), repeat Task 3.1's step 2 check and the suites, and put any new conflict before the practitioner; push only a `main` that holds `origin/main` (a fast-forward for GitHub, never a force push). Then push `main`, run the `Release` workflow and record the build (0.5.1) in `docs/release/pilot-builds.md`, after the backup's 0.5.0 row. (Merge-before-push added 2026-11-28.)
- [ ] 🟥 **P.3 When to install.** `[decision]` Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": nothing to install).
  - Options: install now and note it on the Task 9.1 record / install after C10 / install the backup's 0.5.0 on its own first and 0.5.1 after it. (The third option was "install with the backup's 0.5.0" until 2026-11-28; since 0.5.1 is built on 0.5.0 it now holds the backup either way, so the choice is whether 0.5.0 runs alone first.)
  - Decide after: P.2, with the count of Task 9.1 consultations done.
  - Blocks: P.4.
- [ ] 🟥 **P.4 Install.** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": nothing to install). `[operator]` The practitioner re-verifies the download from a normal terminal, installs with shadow mode on, reloads the extension and repeats P.1's two takes on the installed app.
- [ ] 🟥 **P.5 Close (build exit).** Skipped 2026-11-29 (Task 0.9, "No change (Recommended)": the no-change close is C.1; this task's deletion of `C:\sv-sets\third-voice` is carried into the Retained Follow-Up Items). `/document`; the plan's Retained Follow-Up Items; the practitioner deletes `C:\sv-sets\third-voice`; commit on the practitioner's word.

### Close with no change
- [x] 🟩 **C.1 Close (no-change exit).** DONE 2026-11-29.
  - The records stand (rounds 11–13).
  - The composer's `/document` added dated D-S1 lines, CRLF kept, to `docs/design-system.md`, `docs/security/data-flow-map.md`, `docs/testing/speaker-measurement.md`, `docs/pilot/README.md` and `plan-pilot.md`, at its Deferred item and its P.2's "Done when". The Phase 3A D-S1 checkbox was left as first written: its 2026-11-29 sub-line already points to Task 0.9.
  - `/document` also wrote `AGENTS.md` (a Current Status paragraph, Last Session and Documentation Status) and one `CHANGELOG.md` entry.
  - `tests/test_pilot_docs.py` and `TestHarnessDocument` gave 16 passed.
  - The practitioner said "Commit now (Recommended)", and the composer made the Phase 0 close commit.

  Task 0.10's records stand; a dated line "measured, not built" on D-S1's homes and on `AGENTS.md`'s Known Issues item; `/document`; Retained Follow-Up Items (the set and the frozen tooling are kept for a later decision); commit on the practitioner's word. Phases 1–3 and P are marked skipped.
  - `[2026-11-29, leg tvx15]` The "measured, not built" lines on D-S1's homes and on `AGENTS.md`'s Known Issues item are already written. Each is one line that carries Task 0.10's decision line too (Task 0.10's record), so C.1 does not add a second line. The stale places listed on Task 0.10 are for this task's `/document`: the five siblings, and the plan lines added by leg tvx16, with their current and historical split.
  - `[2026-11-29, leg tvx17]` The plan side of this close is done. `/document` and the commit are the composer's.
    - Task 0.10's records stand: they were reviewed by rounds 11–13 and nothing moved after.
    - The "measured, not built" lines were written by leg tvx15: one line at each of Task 0.1's ten sites in six files, carrying Task 0.10's decision line too, and peer-reviewed in round 13.
    - Phases 1, 2, 3 and P are marked skipped on their task lines, each with the date and the practitioner's words. That is 15 tasks: 1.1–1.4, 2.1–2.3, 3.1, 3.2, Step H and P.1–P.5. With Task 0.7, skipped earlier on "Skip it (Recommended)", 16 of the plan's 26 tasks are skipped.
    - The Retained Follow-Up Items and the Follow-Up Continuation Notes are written below, and the lifecycle state is Completed — Follow-ups Retained.
    - Still owed, all the composer's:
      - `/document`, with the exact list in the handoff note (leg tvx17's bullet);
      - the commit on the practitioner's word, after which Task 0.10 and this task are marked 🟩;
      - the run's close.

## Retained Follow-Up Items
Filled 2026-11-29 (leg tvx17) at the no-change exit, from the Planning Extraction Summary, Tasks 0.6–0.9 and Task 0.10's records.
- **The measurement set and the frozen tooling, kept for a later decision.** The set is `validation/third-voice/` (20 scripts and `SPEC.md`, committed in `91edfc1`). The scratch under `.cursor/loops/` is git-ignored and frozen by SHA-256 at Task 0.5:
  - `tv_lib.py` `eadefc7486a3201a58966e225e362dde1a264186fbde1ab071426144a7e3d193`
  - `tv-measure.py` `81d7b0210a01fab631b1b08b8df37a2d7246fd58e8fa597d0087979fbd5c689a`
  - `tv-stitched.py` `08e8f00116f65e7aaaff4ae6cde0d7cd14a75158e415f8fdbe137a24ef9d7d41`

  Its outputs of record are `stage-0-tvm-sets.txt`, `stage-0-tvm-premise.txt`, `stage-0-tvm-time.txt` and the vector-free `tv-out/` records. None of these is edited after the freeze. A later use re-checks the hashes first, and any change is a new dated decision with the files re-hashed (Critical Constraint 5).
  - Risk if deferred: minor. Nothing in the product depends on them.
  - Revisit by: a new dated decision on a split rule. The rule, the rows and the bars were never adjusted after these numbers (Critical Constraint 2), so a later rule brings its own bars and its own measurement, and may reuse this set and this tooling.
- **The stitched-recordings check (Task 0.7, bar C) and the optional kept-consultations word were not run.** The practitioner chose "Skip it (Recommended)" on 2026-11-29, because no row could qualify after bar B (0 of 32).
  - Risk if deferred: minor. A later rule that meets bar B on synthetic speech has no real-speech reading of the practitioner's own voice yet.
  - Revisit by: a later split rule that meets bars A, B and E. Bar C is then run with `tv-stitched.py`, or a re-frozen successor, from a normal terminal with both builds closed (Task 0.7's procedure). The practitioner's thirteen script recordings are needed again, or recorded again with the stronger-voice reading script.
- **The unmeasured residues**, from Task 0.10's section "What it cannot show":
  - every third voice was an installed Windows voice, so real same-gender voices are unmeasured, and so is a real patient's voice split in two;
  - no real three-voice consultation was measured.

  Today a third person's lines share the patient's label `speaker_2`, and the clinician fixes attribution at review (`AGENTS.md` Known Issues, "Three-or-more-speaker labelling").
  - Risk if deferred: ux-degradation. A third person's lines are merged with the patient's.
  - Revisit by: `plan-clinic-smoke.md` P.6, which still measures a real three-voice recording if one exists, with the consent of everyone heard. A result there is evidence for a later decision.
- **A mock recording with two consenting adults** (Excluded). Its own "When to revisit" was: "if this plan closes on bar B alone and the practitioner wants a real-voice reading". This plan did close on bar B alone, so that trigger condition now holds, and the choice is the practitioner's.
  - Risk if deferred: minor. The clinic smoke retired mock recordings on 2026-10-09, and a one- or two-take sample decides little.
  - Revisit by: the practitioner asking for a real-voice reading. It would be planned and consented on its own.
- **The Deferred items**, as the Planning Extraction Summary records them, each with its own trigger:
  - More than one extra label (a fourth voice). Revisit by: the first real consultation with four people speaking.
  - The no-profile path and the no-match branch. Revisit by: a second practitioner using the app without enrolling.
  - Letting the clinician relabel a line's speaker on the Review screen. Revisit by: the clinic 1 exit gate, or a second `speaker-labels` row in the pilot's findings register. With no split built, this is the remaining in-app way a third person's lines could be corrected.
  - Naming the other labels' roles, and withholding the "Pt reports" frame for a third label. It needed a built split. With none, a carer's first-person line under `speaker_2` can still be written as the patient's in a prose style (threat-model residue (r3)), and shadow mode and the clinician's review stay the controls. Revisit by: the decision to turn shadow mode off.
  - A real three-voice recording: see the unmeasured residues above (`plan-clinic-smoke.md` P.6).
- **Excluded items stay excluded** as the Planning Extraction Summary words them:
  - any change to matching the practitioner (owned by `plan-stronger-voice.md` C5 and C6);
  - a new model, Python dependency or gated model (never under this plan).

  Each has its own "When to revisit".
  - Risk if deferred: minor.
- **The built set `C:\sv-sets\third-voice`** (`[operator]`, the practitioner). Task P.5 named its deletion, and that step is carried here because P.5 is skipped. The content is synthetic only. If a later decision needs it, it can be rebuilt from `validation/third-voice/` with `scripts\build-validation-set.py`. `C:\sv-sets\` itself and its seven other sets belong to the stronger-voice plan and are not this plan's to delete. A `rm -rf` of a top-level `C:\` folder is refused from the agent shell, so the deletion is the practitioner's.
  - Done 2026-11-29: the practitioner deleted `C:\sv-sets\third-voice`.
  - Risk if deferred: minor (disk space).
  - Revisit by: the practitioner's choice. It is recorded as open until done.

## Follow-Up Continuation Notes
- Focus first: nothing in this plan. The next plan is the practitioner's choice (Plan Mode, with Fable). A later third-voice attempt starts from a new dated decision on its own rule and bars, never from a retune of this table.
- Out of scope later too: adjusting D4's constants, D5's rows or D7's bars on these numbers (Critical Constraint 2).
- Decisions that still apply: 0.A–0.D, D2's not-edited list, and D6's vector custody for any family-V attempt.
- Do not rediscover, from Task 0.6's tables:
  - No row met bar B: at most 11 of 16 found (`V-T20-M10-L1`), and at most 0.575 of the third voice's seconds under the third label, against 13 and 0.80.
  - Family S at `T` 0.20, or at `M` 10 below `T` 0.50, falsely splits at least one long two-voice script.
  - Family V split no two-voice encounter at any row, but never put more than 0.575 of the third voice under the third label.
  - Every row met bar E, at a median of at most 0.2125 s on the fixture.
  - The premise (the product's labels reassembled from the captured inputs) holds at 0 differences over 203 encounters, so the scratch reproduces the product's labelling.

---
*Plan saved to: .cursor/plans/plan-third-voice.md*
*To resume in a new session: open a fresh Agent (Ctrl+I), run /start-session, then run /load-plan*
