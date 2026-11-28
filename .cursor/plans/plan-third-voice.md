# Feature Implementation Plan
**Feature:** third-voice (a second non-practitioner voice gets its own speaker label — measured first, built only on the numbers; version 0.5.1 only on a "build" exit — amended from 0.4.4 on 2026-11-28, after the Past-sessions backup reached `origin/main` as 0.5.0)
**Overall Progress:** `4%` (1 of 26 tasks)

## Lifecycle State
- Active

## Completion Status
- Completion timestamp:
- Main implementation complete: No
- Ready for archive: No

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
- Last completed step: the version amendment to 0.5.1 with the merge-before-push step (2026-11-28, leg tvx3), after Task 0.1 (2026-11-28, leg tvx2). Before it: planning complete (hardened by `/review-plan` and a codex plan peer pass of four rounds — 6, 7, 2, 0 findings, every one verified and applied — converged 2026-11-28).
- Current in-progress step: Task 0.2 — authored, verified (102 passed; full suite 11445 passed, 9 skipped; ruff and mypy clean) and confirmed by the practitioner; the freeze commit is next.
- Immediate next action: the composer makes the freeze commit with the 30 files listed below (leg tvx4's bullet), marks Task 0.2 🟩, then Task 0.3. The plan file is untracked: its first commit is that freeze commit.
- Executor handoff (leg tvx2, 2026-11-28T19:53+11:00):
  - Task 0.1 DONE (see its task line): dated lines on the five plans' D-S1 homes and on `AGENTS.md`'s Known Issues item, each naming `plan-third-voice.md`, its Task 0.9, decisions 0.A–0.D in the practitioner's words and that `plan-clinic-smoke.md` P.6 still measures a real three-voice recording if one exists. Line endings checked before and after (CRLF files still CRLF on every line, LF files still LF).
  - Task 0.2, authored (not done): `validation/third-voice/SPEC.md` (D8, D4, D5 and D7 copied word for word under "frozen text" headings, then "Authoring notes": the slot table, the hiss value `snr_db` 15, the long scripts' clinician slots, how the floors are counted); `validation/third-voice/tv-01.json` … `tv-20.json` (invented; no facts, no expected warnings, rate 0, no overlap; axis `laterality`, plus `noise` on the hiss scripts `tv-01`, `tv-06`, `tv-11`, `tv-16`); `desktop/tests/test_third_voice_set.py`.
  - The schema check (no decision needed): `SyntheticConditions` asks only for distinct non-negative slots, and `validation_set.build_enrolments` writes one enrolment per clinician slot the set uses (`syn-10` already voices its clinician on slot 2). So all four of D8's patterns are used as written, the task's fallback is not used, and `SPEC.md` says so.
  - The layout: pattern 1 (0, 2, 1) `tv-01`…`tv-04`, pattern 2 (0, 1, 2) `tv-05`…`tv-08`, pattern 3 (2, 1, 0) `tv-09`…`tv-12`, pattern 4 (1, 0, 2) `tv-13`…`tv-16`, the third roles partner, parent, carer, interpreter in that order within each pattern. Long scripts (clinician, patient): `tv-17` (0, 2), `tv-18` (1, 2), `tv-19` (0, 1), `tv-20` (2, 1). Each three-role script: 18 or 19 lines, the third role on 5 or 6 lines, none in a row, at least one in each half. By the executor's hand count (to be confirmed by the test) every floor has a margin of about 10 % or more: the third roles say about 110–155 words, the patients about 130–155, each long-script role about 1,320–1,390.
  - The test reads the scripts only through `validation.load_script`, so it needs no `.gitattributes` entry. It pins: the folder holds exactly the twenty scripts and `SPEC.md`; each parses as `EncounterScript` with its id, synthetic conditions, no facts or expected warnings, rate 0 and no overlap; the slot table has one of each third role per pattern; each script's roles and exact `voice_slots`; the long scripts' patients on slots 2, 2, 1, 1; the hiss exactly on the four (`snr_db` 15 and the `noise` axis) and one per pattern and third role; the third role's 5 lines and 80 words and the patient's 120 words; the spread; each long role's 1,200 words; no `HELD_OUT_SETS` row named `third-voice` or prefix `tv-`; no rule file containing `third-voice` or `"tv-`.
  - ruff (`cd desktop && ../.venv/Scripts/ruff.exe check .`): All checks passed. mypy (`cd desktop && ../.venv/Scripts/mypy.exe`): no issues in 72 source files (the package only; tests are not in mypy's `packages`).
  - The composer ran the two commands (2026-11-28): `tests/test_third_voice_set.py` 102 passed, as expected; the full suite 11445 passed, 9 skipped, exit 0. No floor failed. Recorded on Task 0.2's task line.
  - [2026-11-28] Task 0.2's freeze question (written by leg tvx3) was answered by the practitioner: "Confirm as written (Recommended)", which freezes D4, D5, D7, D8 and the set as written, together with the 0.5.1 amendment; and for the README line, "In the freeze commit (Recommended)". The line was written by leg tvx4, and the 30-file list is in leg tvx4's bullet below.
  - Not done here, as scoped: the freeze commit, Task 0.3 onwards, any scratch file, any build. `validation/README.md` was not edited (not among Task 0.2's files): a one-line entry for `third-voice/` there is an open point for the composer's or the practitioner's call (Task 0.10's documents, or the freeze commit if they want it).
- Executor handoff (leg tvx3, 2026-11-28T20:08+11:00; plan edits only, no other file touched):
  - The version amendment, from the composer's verified fact (`origin/main` is `aef738e`, the backup at 0.5.0; this checkout stays `0f8d987`). Every "0.4.4" naming this plan's build is now "0.5.1": the Feature line, the Goal, Agreed Scope's build bullet (which now also lists the merge), the first Accepted Assumption's trigger, Key Findings' "Nothing rejects `speaker_3`" bullet, Config / Deployment's version bullet (rollback below 0.5.0 left to the backup's own note), Task 3.1 and Task 3.2's not-comparable line. The four "0.4.4" left are the dated "amended from 0.4.4" notes and the "0.4.4 would sort below 0.5.0" reason. Each sentence naming 0.4.3 was checked and kept: they name the installed build, 0.4.3's version commit `3ad0a11`, the 0.4.3 close's suite, and the pre-split label baseline (Flow 2, Tasks 1.1–1.2), which the Key Findings note says holds on 0.5.0 if the backup left the labelling code alone. Task 3.1's step 2 checks that rather than assuming it.
  - The merge-before-push step. Task 3.1 is now "Merge `origin/main`, then version 0.5.1", in three steps: merge first, on the practitioner's word, keeping both sides (expected conflicts named, CRLF re-checked); check that the merge diff reaches none of the labelling functions, then the suites, repeating Task 2.1 if it does; then the version. Its field list is the union of `git show --stat 3ad0a11` and the backup's own 0.5.0 version commit, a check the Phase 3 executor makes (or the composer, if the leg's grants do not reach `git show`) and records on the task line. Task P.2 fetches again, merges again if `origin/main` moved, and pushes only a fast-forward. Siblings swept and amended to match: Key Findings' backup bullet (a dated line), Config / Deployment's backup bullet, Critical Constraint 8 (the one allowed merge, and that a push of the no-change close needs it too), the Phase 3 heading, and P.3's third option (the backup is now inside 0.5.1 either way; the new wording is in the freeze question for the practitioner's confirmation). D4, D5, D7 and D8 and all their figures are untouched. `SPEC.md` names no version, so it needs no edit.
  - Task 0.2's task line now records the verification and that the freeze commit also holds Task 0.1's six files. The freeze question replaces tvx2's run-now bullet above.
  - For the composer, not decided here: the `Loop config:` line's `merge=off` is the run-close setting, as this executor reads it, not a ban on Task 3.1's merge of `origin/main`. If the loop reads it otherwise, that is the composer's call at Phase 3.
  - The plan is still LF; nothing is running; nothing was committed and no ref moved.
- Executor handoff (leg tvx4, 2026-11-28T23:48+11:00; `validation/README.md` and the plan only):
  - `validation/README.md`: one new entry, `third-voice/`, after `heldout-6/` and before `rules/`, in the file's folder-entry style. It says the set is a measurement set and never a gate, lists the 20 scripts (16 three-person, 4 long two-person, no fact scored), says no rule file names it and it is not a held-out set, and points to `SPEC.md` and the test. The file is CRLF on all 14 lines, as its 13 were before.
  - The plan: Task 0.2's task line records the practitioner's answer in their words; the task stays 🟨 for the composer to mark 🟩 after the commit. The freeze-question bullet is replaced by one dated line. "Current in-progress step", "Immediate next action" and this note's open blockers are updated. The plan is still LF.
  - **The freeze commit's 30 files, confirmed:**
    - `.cursor/plans/plan-third-voice.md` (new, untracked)
    - Task 0.1's six edited files: `AGENTS.md`, `.cursor/plans/plan-phase3a-note-pipeline.md`, `.cursor/plans/plan-practitioner-profile.md`, `.cursor/plans/plan-phase2-recording-transcription.md`, `.cursor/plans/plan-clinic-smoke.md`, `.cursor/plans/plan-stronger-voice.md`
    - Task 0.2's 22 new files: `validation/third-voice/SPEC.md`, `validation/third-voice/tv-01.json` through `validation/third-voice/tv-20.json` (20 files), and `desktop/tests/test_third_voice_set.py`
    - `validation/README.md` (edited)

    That is 1 + 6 + 22 + 1 = 30. `git status --short` at this leg's end shows exactly these, as seven modified, the plan and the test untracked, and the folder `validation/third-voice/` untracked (its 21 files).
  - Nothing is running; nothing was committed and no ref moved.
- Open blockers / open questions: None for Task 0.2 (answered 2026-11-28). Several other plans are Active (`plan-pilot.md`, `plan-clinic-smoke.md`, `plan-stronger-voice.md`, `plan-ui-refresh.md`, `plan-past-sessions-backup.md`), so the loop wizard's plan choice is made by name.
- Last plan sync: 2026-11-28
- Loop config: executor=claude-p model="claude-opus-5-5" effort=high profile=default; peer=codex model="gpt-6-astra" effort=high; architect=off; cadence=every-phase; caps=review:3,peer:5; gates=executor; cap-raise=executor; high-auto=on; peer-max=12; notify=action-only; scope=all; autocommit=on; isolation=none; merge=off; perms=scoped; liveness=10; monitor-delivery=auto; verify=composer
- COMPOSER RUN-STATE: `/execute-loop` run `third-voice-20261128-192347-444e` (isolation none, builds on `main`; read root `C:\sv-sets` read-only; logs `.cursor/loops/stage-<N>-*`; spawn helper `.cursor/loops/tv-spawn.sh`, peer runner `.cursor/loops/tv-peer-run.sh`). Preflight done 2026-11-28; Phase 0 = `stage-0`. STOPPED by the practitioner 2026-11-28 19:31 ("Stop"): executor leg tvx1 (Tasks 0.1–0.2) was stopped about 26 s after it started, before any edit (escape-check clean, refs unchanged). Nothing is running and nothing is committed. Resumed on the practitioner's "Resume" (2026-11-28): fresh leg `tvx2` from `.cursor/loops/stage-0-tvx2-prompt.txt` (tvx1's brief, leg name only changed).

## Review History
- 2026-11-28 round 1: 0 CRIT / 0 HIGH / 5 MED / 1 LOW; plan peer-review (codex `gpt-6-astra`, high); all six verified and applied as plan amendments; action=round 2
- 2026-11-28 round 2: 0 CRIT / 0 HIGH / 7 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); all seven verified and applied as plan amendments; action=round 3
- 2026-11-28 round 3: 0 CRIT / 0 HIGH / 2 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); both verified and applied as plan amendments; action=round 4
- 2026-11-28 round 4: 0 CRIT / 0 HIGH / 0 MED / 0 LOW; plan peer-review (codex `gpt-6-astra`, high); no finding; the plan peer pass CONVERGED (4 rounds, cap 5)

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

## Tasks
Labels: `[decision]` a recorded decision of the practitioner; `[operator]` an act the executor prepares and never takes; "practitioner" in a task line means the practitioner in person, from a normal terminal. Task 0.10 follows Task 0.9 on either outcome. After it, Phases 1–3 and P run only on a "build" decision; on "no change" the next task is C.1.

### Phase 0 — Measure
- [x] 🟩 **0.1 Record the evidence decision.** One dated line (2026-11-28, decisions 0.A–0.D in the practitioner's words) on each of D-S1's homes: `plan-phase3a-note-pipeline.md` (D-S1, Task 2.3), `plan-practitioner-profile.md` (D3, D13, the Deferred item), `plan-phase2-recording-transcription.md` (Deferred), `plan-clinic-smoke.md` (Deferred, P.6), `plan-stronger-voice.md` (Excluded); and on `AGENTS.md`'s Known Issues item (CRLF). Each line says D-S1 is now decided by this plan's Task 0.9 and that P.6 still measures a real three-voice recording if one exists. Done when `grep -n "plan-third-voice" ` finds a line in each of the six files.
  - Done 2026-11-28 (leg tvx2): one dated line under each named home — the Phase 3A plan's Task 2.3 and D-S1; the practitioner-profile plan's D3, D13 and its Deferred item; the Phase 2 plan's Deferred item; the clinic-smoke plan's Deferred item and P.6; the stronger-voice plan's Excluded item — and one appended to `AGENTS.md`'s Known Issues item. The search finds the name in all six files (2, 3, 1, 2, 1 and 1 lines, in that order). Line endings kept: `AGENTS.md` and the Phase 3A, Phase 2 and clinic-smoke plans are CRLF throughout and still are; the practitioner-profile and stronger-voice plans are LF and still are.
- [ ] 🟨 **0.2 Author the measurement set and freeze.** Create `validation/third-voice/SPEC.md` (D8 verbatim, with D4, D5 and D7 copied as the frozen text) and `tv-01.json`…`tv-20.json` to D8; add `desktop/tests/test_third_voice_set.py` pinning: each file parses as `validation.EncounterScript`; ids and count; role sets; the word and line floors; the four slot patterns and the hiss scripts; no rule file and no `HELD_OUT_SETS` row names the folder. If the schema refuses a clinician on slot 1 or 2, use the first two slot patterns for eight scripts each and say so in `SPEC.md` before the freeze. Then the practitioner's "Confirm as written" on D4, D5, D7 and D8, and ONE commit holding the set, its test and this plan: the freeze (Critical Constraint 2). Verification: the new test and the full suite pass.
  - Authored 2026-11-28 (leg tvx2); the schema admits a clinician on slots 1 and 2, so all four patterns are used and the fallback is not (`SPEC.md` says so). Verified by the composer 2026-11-28 (verify=composer): `tests/test_third_voice_set.py` 102 passed; the full desktop suite 11445 passed, 9 skipped, exit 0 (`.cursor/loops/stage-0-suite-tvx2.txt`); ruff and mypy clean (leg tvx2). This is also the Phase 0 baseline the Validation section asks for (it includes the 102 new tests). Waiting on the practitioner's "Confirm as written" (the handoff note's freeze question). The freeze commit also holds Task 0.1's six edited files (amended 2026-11-28 at the composer's word), since nothing has been committed yet.
  - Decided 2026-11-28 by the practitioner: "Confirm as written (Recommended)" (D4, D5, D7, D8 and the set frozen as written, with the plan's 0.5.1 amendment), and for the README line "In the freeze commit (Recommended)". The `validation/README.md` line was written by leg tvx4. The freeze commit is the composer's; this task is marked 🟩 once it lands.
- [ ] 🟥 **0.3 Premise.** Check every script copy under `C:\sv-sets\<set>\` byte for byte against `validation/<set>/` (rebuild a differing set with `scripts\build-validation-set.py`); build `validation\third-voice` into `C:\sv-sets\third-voice` the same way; record the suite's baseline counts. Done when eight set folders are verified and the build reports 20 built, 0 errors.
- [ ] 🟥 **0.4 Build the scratch tooling.** `.cursor/loops/tv_lib.py` (D4 as one function over plain arrays; D5's 32 rows as a fixed table; the bar arithmetic of D7) and `.cursor/loops/tv-measure.py` with `--self-test`, `--premise`, `--sets --built <folder>`, `--trace` and `--time`; `.cursor/loops/tv-stitched.py` for bar C (it builds the dialogues through `sv_stitch.py`, evaluates all 32 rows, and prints one line per row id with `met`, `not met` or `incomplete` (D7 bar C), one line with the number of part dialogues in which the split's condition held, one line saying whether a third label, where one appeared, was mostly the practitioner's own speech, and nothing else; with `--kept <past_sessions folder>` it instead prints the one optional sanity word, under `sv-measure-kept.py`'s custody rules). Reuse per Key Findings; one decode per encounter, every row evaluated in memory; output under `.cursor/loops/tv-out/`, checked vector-free before each write. `--sets` does three things in the one decode of each encounter: it compares the labels it reassembles from the captured inputs with the labels of the product's own document for that encounter and saves the result (the premise evidence); it saves the product's document (synthetic text, scratch only); and it saves each row's labels — so that neither `--premise` nor `--trace` needs a second decode. On the one encounter bar E names, `--sets` also times every row's complete split call five times before the encounter's inputs are released and saves the timings only. `--time` runs bar E's generated fixture and reads those saved timings; it needs no held vector and no decode. `--premise` reads the completed records, refuses an incomplete set, and reports the differences over all 203 encounters. `--trace --rows <ids>` rebuilds the documents and, for the encounters whose labels a row changes, evaluates both sides to bar D exactly (the shipped provider factory, never `ffl_lib`'s default scratch provider; the unresolved-role fallback; errors and unavailable results as D7 says). Verification: `--self-test` covers, on built-in fixtures: each numbered step of D4 (a one-voice remainder, two separated voices, a too-small second group, a featureless segment, a short segment exactly between the two centres with featureless neighbours, the same input with the clustering's internal group numbers reversed, a short outlier that would change the statistics if they were refitted, a column constant over the eligible rows that varies only in a short row); bar B by hand-calculated cases (a mixed segment, no qualifying label, both labels qualifying, a tie, different label numbering across scripts, no labelled truths, zero third-role seconds, zero patient seconds); bar C's three words (complete, a skipped part dialogue, a mixed dialogue where the condition did not hold); bar D (the factory used is the shipped one; a harm; an unresolved role with identical placements and one with a changed placement; an unavailable result); bar E's fixture reaching step 5, the longest-encounter choice with a tie, and the real-input timings taken before the owner is cleared and read back by `--time` without a decode; and the selection (a row that meets A, B, D and E and fails C, and a row that meets A, B, C and E and has a harm, are each passed over for the next row in D5's order that meets all five).
- [ ] 🟥 **0.5 Harden and freeze the tooling.** `/review-loop` to convergence over the three scratch files, a codex peer pass, `/security-review` (custody: no vector, no audio path, no text in any output; the kept mode's refusals); then record each file's SHA-256 in this plan. `tv-stitched.py` checks every scratch file's hash before it opens any audio. Done when the hashes are in the plan and `--self-test` passes from the frozen files.
- [ ] 🟥 **0.6 The long run.** On the practitioner's "start now" (laptop plugged in, lid open; every call `< /dev/null`): `tv-measure.py --sets --built C:/sv-sets` over the eight sets, then `--premise` over the completed records, then `--time`. Done when the tables for bars A, B and E exist for all 32 rows under `tv-out/`, the premise shows 0 differences on all 203 encounters, and the System log shows no sleep across the run.
- [ ] 🟥 **0.7 Bar C (practitioner).** The composer gives the exact command with the real folder path in chat; the practitioner runs `tv-stitched.py` from a normal terminal with both builds closed and pastes the block; optionally the `--kept` word (0.C). If a script recording is missing, the practitioner records it again with the stronger-voice reading script first. Done when the pasted block is saved under `.cursor/loops/` and read against D5.
- [ ] 🟥 **0.8 Bar D.** `tv-measure.py --trace --rows <ids>` for the rows that met A, B, C and E, in D5's order, one at a time, stopping at the first that meets D or when they are exhausted (D7). No decode; minutes. Done when the selected row, or "no row", follows from the five tables alone, with every untraced row marked "not evaluated".
- [ ] 🟥 **0.9 Select and decide D-S1.** `[decision]`
  - Options: build the first qualifying S row / approve in-memory voice vectors and build the first qualifying V row (0.B) / no change.
  - Decide after: Tasks 0.6–0.8; the brief shows, for the row D5's order names, bars A–E, every changed note line of bar D, the reported-only figures, and — for a V row — what D6 holds in memory and for how long. If no row qualifies the only option is no change.
  - Blocks: Task 0.10 on either outcome; after it Phases 1–3 and P (build), or C.1 (no change).
- [ ] 🟥 **0.10 Record Phase 0.** A new section "Third-voice measurement" in `docs/testing/validation-harness.md` (CRLF): the set, the row table, each bar's result for the selected row, the count of rows meeting each of A, B, C and E out of 32 and of D out of the rows traced, the stitched words, what is unmeasured (real same-gender voices; a real patient's voice split in two); the decision in the practitioner's words on this plan and as a dated line on D-S1's homes. Review: `/review-loop` and a codex pass over the documents. Commit on the practitioner's word.

### Phase 1 — Build (a "build" decision only)
- [ ] 🟥 **1.1 The split.** `desktop/src/scribe_desktop/transcription.py`: constants for the chosen row's `L`, `T`, `M` and `N` beside `SPEAKER_3`; `split_remainder` to D4; its one call in `assemble_transcript`'s attribution branch after `recover_practitioner_labels` (D1), with durations from each segment's start and end. For an S row the features are the `embeddings` already passed in. Expected: a document whose remainder holds two separated voices carries `speaker_3`; every other document is identical to 0.4.3 up to `created_at`. Verification: Task 1.2.
- [ ] 🟥 **1.2 Tests.** `desktop/tests/test_attribution.py`: a new class for `split_remainder` — each numbered step of D4 with Task 0.4's D4 fixtures (the tie, the reversed group numbers, the short outlier and the eligible-constant column among them, with the resulting labels pinned), D3's first-appearance rule, never a change to `speaker_1`; in `TestRecoveryInAssembly`'s manner, the split is never called in the shortcut, the no-match branch or without a profile (monkeypatch it to raise), and runs after recovery; the stored clinician, similarity and model id equal 0.4.3's on a three-voice fixture; a trimmed document holding `speaker_1` and `speaker_3` only reads back. The ONE named pin change: `TestAttributedPipeline.test_the_whole_remainder_is_speaker_2_whatever_its_voices` becomes two tests (one voice stays `speaker_2`; two separated voices give `speaker_3`). `test_live_transcription.py`: batch and live agree on a three-voice fixture. `test_ui_screens.py`: a third radio appears and the enrolled one stays pre-checked. Verification: the suite, `ruff`, `mypy`.
- [ ] 🟥 **1.3 The vector owner (a V row only).** To D6 (stronger-voice C4, each bullet): in `transcription.py` the owner class, the collection helper at `transcribe_session` (`:1899-1906`) and `LiveTranscriber._transcribe_window` (`:2817-2821`), the batch `finally`, the worker's exit clean-up, `drain`'s handover (`:2562-2580`), `stop`, `buffers_cleared`, `LiveResult` and `LiveResult.assemble`; in `ui/models.py` the receiver `_live_transcript` (`:4976-5017`), clearing the owner in its `finally`. Tests, one per case: a normal batch pass; a batch failure before assembly; the header read failing after `drain`; assembly failing; a stop with the result published and never drained; a stop timeout followed by the worker's late return; a window returning after Stop; an exception chain holding no vector-bearing frame; a successful handover keeping the vectors until assembly; no vector in the document's bytes or in any log record (`caplog`). Skip, and mark N/A, for an S row.
- [ ] 🟥 **1.4 Stale text.** The docstrings of `attribute_speakers` and `assemble_transcript` and the `SPEAKER_3` comment (what now emits it). No behaviour change; `attribute_speakers`' body is not touched (D2).

### Phase 2 — Regression
- [ ] 🟥 **2.1 Product against scratch.** A new mode in a copy of the tooling (the frozen files are not edited; the copy is hashed in this plan): on "start now", one decode pass over the eight sets comparing the product's labels with the selected row's scratch labels. Done at 0 differences on 203 encounters.
- [ ] 🟥 **2.2 Note effect on the product.** For the encounters whose labels changed, the paired trace on the product's documents with suggestions off (must equal Task 0.8's) and in the gate configuration (`--suggestions confirm-all --prose`), each side evaluated as D7's bar D says (the unresolved-role rule included); every other encounter is asserted identical at the document level. A harm, as D7's bar D defines it, in the gate configuration is a must-pause for the practitioner. Results as synthetic ids and section keys only.
- [ ] 🟥 **2.3 Drift replay (practitioner).** `scripts\replay-kept-recordings.py` over the installed app's kept recordings on this code, totals only; a lower label agreement where a third label appears is expected and is named in `docs/testing/kept-recordings.md` at Task 3.2. Done at exit 0 with no check errors.

### Phase 3 — Merge, version, documents, hardening
- [ ] 🟥 **3.1 Merge `origin/main`, then version 0.5.1** (amended 2026-11-28 from "Version 0.4.4": `origin/main` holds the backup's 0.5.0, Key Findings).
  1. Merge first, before any version or document edit: on the practitioner's word the composer fetches and merges `origin/main` into this checkout (one merge commit; Critical Constraints 6 and 8). The conflicts are resolved to keep both sides: the backup's 0.5.0 text and this plan's split. Expected conflict sites: the six version fields (take 0.5.0 here, 0.5.1 comes in step 3), `AGENTS.md`'s Current Status, `CHANGELOG.md`'s Unreleased list and possibly the threat model. The CRLF files stay CRLF (`git ls-files --eol` after the merge, `docs/lessons.md`).
  2. Check that the merge changed nothing Phases 1–2 measured: `git diff <pre-merge HEAD> HEAD --` over `transcription.py` and `speaker_embedding.py` holds no line inside `attribute_speakers`, `enrolled_cluster`, `recover_practitioner_labels`, `split_remainder`, `assemble_transcript`, `transcribe_session` or `LiveTranscriber`. Then run `ruff check . && mypy && pytest` in `desktop/` and `npm run qa` in `extension/`. If the diff does reach one of them, Task 2.1 is repeated on the merged tree before step 3 and the practitioner hears why.
  3. Set 0.5.1 in every version field. The field list is the union of the fields `git show --stat 3ad0a11` (0.4.3's version commit) names and the fields the backup's own 0.5.0 version commit on `origin/main` names. The Phase 3 executor (or the composer, if the executor's grants do not reach `git show`) finds that commit (`git log origin/main --oneline -- <a version file>`) and runs `git show --stat` on both before editing, and records the list in this task line. Add a `CHANGELOG.md` entry (CRLF) after the backup's 0.5.0 entry, with the rollback note "none needed below 0.5.1; below 0.5.0, the backup's own note".
- [ ] 🟥 **3.2 Documents.** `docs/security/threat-model.md`: a block "THE THIRD LABEL" beside practitioner-profile surface 8 (what the split never does, its constants, the unmeasured real-voice residue, for V the in-memory vectors), residues (r3) and answer-hop (9) reworded, and for V surface 6's sentence that "no model embedding outlives an iteration" (about `:1393`) restated as what is now true; `docs/security/data-flow-map.md` flows 7 and 14; `docs/security/retention-schedule.md` live-buffers row (V only); `docs/testing/speaker-measurement.md` and `docs/testing/kept-recordings.md` (one dated line each: the `enrolled` condition and the drift numbers are not comparable across 0.5.1); `docs/testing/shipping-gate.md` (a dated line on its three-speaker row); `docs/pilot/findings-register.md` (one `speaker-labels` row, controlled; `test_pilot_docs.py`'s vocabularies); the clinician review guide in `docs/practice/` (one line for the practitioner's approval: a third speaker label may appear and is checked like any label); `docs/design-system.md` (the third radio); `AGENTS.md` (Known Issues, a Subsystem pointer, Current Status); the dated outcome lines on D-S1's homes. Every sentence that says everyone else is one label is found by search and reworded.
- [ ] 🟥 **Step H: Hardening pass**
  - [ ] 🟥 H1: `/review-loop` to convergence over the build and the documents
  - [ ] 🟥 H2: `/simplify` — log findings; trivial → `/fix`, substantial → scoped `/review-plan`
  - [ ] 🟥 H3: `/security-review` — the vector custody (V), the logs, the split's inputs; same routing
  - [ ] 🟥 H4: codex peer pass, code and documents as separate slices, to convergence

### Phase P — Practitioner
- [ ] 🟥 **P.1 Live mock on the developer build (practitioner).** The practitioner's voice and two computer voices by the usual TTS script: three labels; then a two-voice take: two labels; the clinician line confirmed from the voice profile on both. A take in which the labels cannot be read is repeated, not counted.
- [ ] 🟥 **P.2 Push and build of record.** `[operator]` On the practitioner's word: first fetch `origin/main` again; if it has moved past what Task 3.1 merged, merge it again (on the practitioner's word), repeat Task 3.1's step 2 check and the suites, and put any new conflict before the practitioner; push only a `main` that holds `origin/main` (a fast-forward for GitHub, never a force push). Then push `main`, run the `Release` workflow and record the build (0.5.1) in `docs/release/pilot-builds.md`, after the backup's 0.5.0 row. (Merge-before-push added 2026-11-28.)
- [ ] 🟥 **P.3 When to install.** `[decision]`
  - Options: install now and note it on the Task 9.1 record / install after C10 / install the backup's 0.5.0 on its own first and 0.5.1 after it. (The third option was "install with the backup's 0.5.0" until 2026-11-28; since 0.5.1 is built on 0.5.0 it now holds the backup either way, so the choice is whether 0.5.0 runs alone first.)
  - Decide after: P.2, with the count of Task 9.1 consultations done.
  - Blocks: P.4.
- [ ] 🟥 **P.4 Install.** `[operator]` The practitioner re-verifies the download from a normal terminal, installs with shadow mode on, reloads the extension and repeats P.1's two takes on the installed app.
- [ ] 🟥 **P.5 Close (build exit).** `/document`; the plan's Retained Follow-Up Items; the practitioner deletes `C:\sv-sets\third-voice`; commit on the practitioner's word.

### Close with no change
- [ ] 🟥 **C.1 Close (no-change exit).** Task 0.10's records stand; a dated line "measured, not built" on D-S1's homes and on `AGENTS.md`'s Known Issues item; `/document`; Retained Follow-Up Items (the set and the frozen tooling are kept for a later decision); commit on the practitioner's word. Phases 1–3 and P are marked skipped.

## Retained Follow-Up Items
(Filled at the close.)

## Follow-Up Continuation Notes
(Filled at the close.)

---
*Plan saved to: .cursor/plans/plan-third-voice.md*
*To resume in a new session: open a fresh Agent (Ctrl+I), run /start-session, then run /load-plan*
