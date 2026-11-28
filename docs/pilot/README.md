# The pilot

PLAN.md Phase 7 asks for a pilot before Clinic Scribe goes into routine use at a
clinic: a validation run over at least 50 synthetic or mock encounters (here,
the 50 synthetic scripts — the mock role-play set was retired on 2026-10-09), 10
consented shadow consultations, 20 reviewed consultations per clinic, and routine
use only once every high-risk finding is resolved or explicitly controlled. The
plan that builds it is `.cursor/plans/plan-pilot.md`; the clinic 1 smoke that
replaced the role-plays is `.cursor/plans/plan-clinic-smoke.md`. This folder
holds the documents the pilot is run and judged with.

| Document | What it is | Filled where |
|---|---|---|
| [Pilot log template](pilot-log-template.md) | One row per pilot consultation: date, clinic, mode, app version, rubric scores, minutes, findings count | A copy OFF the repository (below) |
| [Findings register](findings-register.md) | Every finding of the pilot, with its severity, status and control | In the repository, here |
| [Exit gate](exit-gate.md) | The per-clinic checklist and signature line that opens routine use | In the repository, here |

For reading only, `docs/testing/exit-gate-options.md` (2026-11) sets out the options after the failed validation runs; it decides nothing and changes no gate line.

## The run order

Every step is the practitioner's, from a normal terminal or Explorer (never an
agent shell — `docs/lessons.md`). Each step is a Phase P task of the plan, and its
result is recorded there as a dated RUN line.

1. **Install the pilot build (P.1).** The build of record 0.2.0 or later
   (`docs/release/pilot-builds.md`), verified before install. Check the Status
   tab shows the version and the "Shadow mode (pilot)" box (unticked), that an
   existing Past-sessions entry still opens and copies, and that the audit
   export has the two new columns with earlier rows as `normal`; then one
   shadow recording from the desktop and one from a disposable Cliniko draft
   (the plan's Task P.1 lists every check).
2. **The clinic 1 smoke (P.2).** The mock role-play set is retired
   (2026-10-09): no role-play is recorded. Its measurements come instead from
   real consultations of steps 4 and 5 whose recordings are kept with the
   patient's written consent (Part C of
   `docs/practice/development-recording-consent.md`). The target is about ten
   measured consultations — more than that document's "only occasionally"
   banner suggests, which your own review of 2026-10-09 settled for your own
   clinics (keeping recordings for development never ships to other
   practitioners).
   - **Before the first:** initial the shipping-gate addendum
     (`docs/testing/shipping-gate.md`); make a measurement folder on this
     computer's internal drive, outside your user profile and outside File
     History, Windows Backup and any synced folder, with two subfolders,
     `enrolment` and `audacity-temp` — a folder at the top of the drive may be
     open to every account, so if anyone else has a Windows account on this
     computer, check its Security tab and restrict it first, adding your own
     account before removing anyone else's, as `docs/testing/kept-recordings.md`
     sets out;
     set Audacity's temporary folder
     (Preferences, Directories) to `audacity-temp`, restart Audacity and check
     the setting; record yourself reading alone into `enrolment` (the
     reference for `--enrolment`); re-run the register script once
     (`AGENTS.md` run step 5).
   - **Who may be kept:** a recording is kept only if every person heard on it
     signed Part C. Someone who declines, or who joined after Start and was
     never asked, means Delete recording the same day, never Export. No
     recording of a child, or of someone who cannot consent for themselves, is
     kept while the consent document's reviewer note on them is open; if no
     consented recording with a third adult in the room comes along, the
     three-voice measurement is recorded as not measured, not as failed.
   - **One recording at a time** (the consent allows one unencrypted copy at a
     time): on the Past sessions page export ONE kept recording to the
     measurement folder; after the success line rename it `k-01.wav` (then
     `k-02` …); label its speakers in Audacity and export the labels as
     `k-01.txt`; close Audacity WITHOUT saving a project, check that
     `audacity-temp` is empty, and never accept Audacity's crash recovery for
     a real recording, send its crash report or save it to its cloud; from the
     developer checkout with the installed app
     closed, run `scripts\measure-speakers.py` on the folder with
     `--enrolment` naming the WAV in `enrolment`
     (`docs/testing/speaker-measurement.md`); note the aggregate in your
     pilot log; delete the WAV and its labels, empty the Recycle Bin and clear
     Audacity's and Explorer's recent files; then write one line in your
     pilot log linking `k-01` to its log row and saying the export was
     deleted. A second export of the same consultation reuses its number and
     replaces its earlier result.
   - **Accents:** note in your pilot log, as ONE count over the measured
     recordings, how many had a speaker whose accent differs from yours —
     never per recording, and never in the repository.
   - **At the end:** confirm and freeze the measured set, give the composer
     the totals (the speaker numbers are written once, in the plans; D-S1
     itself was decided on 2026-11-29 by `.cursor/plans/plan-third-voice.md`:
     measured, not built), then delete the enrolment WAV and empty the Recycle Bin.
3. **The validation run (P.3).** Under rule v1 (decision 3.5, recorded in
   `docs/testing/validation-harness.md` and never adjusted after a run; its
   accent call amended on 2026-10-09, and — from run 5, before it was run —
   its uncertainty reading on 2026-10-13, "rule v1 as amended 2026-10-13 (2)":
   a correct fact the speaker hedged, quoted under the note's
   `[check: unsure]` mark, also counts as surfaced uncertainty —
   validation-pass plan decision 0.1 (a)), on the developer build from a clean,
   committed checkout with the installed app closed: the synthetic set only —
   the 50 scripts, `syn-41`…`syn-50` (added first, with a third installed
   voice as their patient) included — with `--rule
   validation\rules\option-a-proposed.json`. First (rule v1, call 1): write
   your own cue file into `validation\config` — fresh, never copied from the
   app's config folder; cue phrases only, as the repository is public —
   commit it, and have the scripts' routing checks re-run; the run is made
   from that commit or a later one. Before building, list the installed
   voices and go on only if every voice the scripts use matches the recorded
   baseline (`docs/testing/validation-harness.md`, step 1). Build the set
   into an empty folder outside the repository: it holds synthetic files
   only, never a kept recording or a copy of one (pilot plan Constraint 8);
   delete it after the run (it is rebuilt from the repository).
   Record the totals and pass or fail; enter every
   failure in the findings register. A fail stops the pilot here until its
   findings are resolved or controlled and the run is repeated. Validation
   run 6 (0.3.4) read the gate under rule v2
   (`validation\rules\rule-v2.json`, each set named with `--set`) on the 50
   scripts and the blind `heldout-3`, with `heldout` and `heldout-2` run and
   reported in full (validation-run6 plan D15). From validation run 7
   (0.3.5) it is read under rule v3 (`validation\rules\rule-v3.json`, each of
   five sets named with `--set`) on the 50 scripts and the blind `heldout-4`,
   with `heldout`, `heldout-2` and `heldout-3` run and reported in full; its
   report prints rule v3's verdict beside the verdict without its R1
   exemption and rule v1's (validation-run7 plan D4, D5;
   `docs/testing/validation-harness.md`). Validation run 8 (the
   validation-run8 plan; no new version) reads it under rule v5
   (`validation\rules\rule-v5.json`, each of six sets named with `--set`) on
   the 50 scripts and the blind `heldout-5`, with `heldout`, `heldout-2`,
   `heldout-3` and `heldout-4` run and reported in full. Rule v5 keeps rule
   v4's predicates, ceilings and gate sets (rule v4: rule v3 with `heldout-4`
   reported and `heldout-5` the gate, the larger-model plan's D5); on
   `heldout-5` it counts only the silent R1 facts under R1's ceiling and
   reports each misheard material fact under a review mark beside it, with no
   ceiling. Its report prints four verdicts: rule v5's, rule v5's with those
   marked facts counted, rule v5's without its R1 exemption, and rule v1's
   (validation-run8 plan D1, D3). Validation run 9 (the note-content-design
   plan; version 0.3.6) read it under rule v6
   (`validation\rules\rule-v6.json`, written before the run at that plan's
   Task F.1) on the 50 scripts and a fresh blind `heldout-6`, with `heldout`
   to `heldout-5` run and reported in full: rule v6 keeps rule v5's
   predicates and ceilings exactly, with `heldout-5` reported and `heldout-6`
   the blind gate set carrying rule v5's marked-R1 reading, and run 9 runs
   with the prose stage and every suggested section accepted (`--prose
   --suggestions confirm-all`; that plan's D11). Run 9 (2026-11-10) did NOT
   meet the gate (`heldout-6` failed), so shadow mode stays on; its record is
   that plan's Task P.2 and run 9's entry in the validation harness document.
   Version 0.3.7 (the answers-follow-question plan: a patient's answer placed
   with the question it answers, and the answer to a left-out question
   flagged) has no validation run: its measurement over the seven seen sets
   (that plan's Phase M) is an improvement that does not meet the gate, so
   shadow mode stays on, there is no run 10 and `exit-gate.md` is unchanged.
   It adds the reply credit to `warned` (the metric amendment of 2026-11-17,
   `docs/testing/validation-harness.md`), which a later run reads.
   *Amended 2026-10-09, after run 1 failed:* the shadow consultations of
   step 4 may start while run 1's findings are controlled by shadow mode (a
   shadow note never reaches Cliniko); step 5 and the exit gate still wait for
   a repeated run that passes under the same rule and cue file.
4. **Ten shadow consultations at clinic 1 (P.4).** After P.3 passes (the
   consent sheet `patient-info-v2`,
   `docs/practice/patient-information-and-consent.md`, was approved on
   2026-10-07; its successor `patient-info-v3`, for 0.3.0's kept recordings,
   approved on 2026-10-09, replaces it). Tick "Shadow mode
   (pilot)" on the Status tab; for each consultation obtain consent with the
   current sheet and record its version in Cliniko, let the app draft its note, score it
   on the rubric at the scoring point, write your own note in Cliniko as usual,
   and add one log row. Untick the box afterwards. Check the writing style is
   `clean` before each Start: these ten scores are the Task 9.1 measurement
   (`docs/testing/shipping-gate.md`, its 2026-10-09 addendum — which also asks
   for the config hashes before the first and after the tenth); an attempt
   scored under another style, and P.1's two mock rows, are not among the ten.
   *Amended 2026-10-12 (finding F-086):* paused until version 0.3.2 is installed
   — during shadow use of 0.3.0 the speech software invented a quoted line over
   background sound. From then on turn background music off, or as low as
   practical, before each Start too; on 0.3.2 a quoted line holding a number or
   a word marked "possibly not speech" carries a `[check: …]` mark with its own
   Acknowledge (`docs/testing/shipping-gate.md`'s 2026-10-12 clarification says
   how it is scored).
5. **Twenty reviewed consultations at clinic 1 (P.5).** Shadow mode off; the
   consultation runs as everyday use does. One log row each.
6. **The clinic 1 exit gate (P.6).** Read and sign [exit-gate.md](exit-gate.md).
7. **Clinic 2 (P.7).** Once clinic 2's Cliniko API-key permission exists:
   install, its owed safeguards and draft-write smokes, twenty reviewed
   consultations and its own gate. Clinic 1 does not wait for it.

## Who does what

- **The practitioner** runs every step above, scores every note, keeps the
  filled pilot log, enters and closes findings, decided 3.5 and 3.6
  (2026-10-07; on 2026-10-09 the clinic 1 smoke superseded 3.6 and amended
  3.5's accent call) and signs each gate.
- **The developer (and the build agents)** build and fix the app, keep these
  templates and the register's format, and record each build of record. A
  finding's fix is a change to the app, a setting or a procedure — never a
  change to a past log row or a relaxed pass rule.
- **An independent reviewer** reviews `docs/practice/` before the first gate
  (P.6).

## What is kept where

- **The filled pilot log stays off the repository.** Copy the template into a
  file of your own — outside this repository and outside any synced or shared
  folder — and fill it there. It holds no name, no Cliniko or session id and
  nothing that was said, but it is your record of the pilot, not the
  repository's.
- **The findings register lives here, in the repository**, which is public. It
  holds no clinical content: no name, nothing said or written in a note, no
  Cliniko id and no session id. Describe what the app did in terms of the app
  (its category and the part of the app), never the patient.
- **Synthetic encounter ids** (`syn-01` …, and the held-out sets' `hld-01` …
  (`heldout`), `h2-01` … (`heldout-2`), `h3-01` … (`heldout-3`), `h4-01` …
  (`heldout-4`), `h5-01` … (`heldout-5`) and, since validation run 9,
  `h6-01` … (`heldout-6`)) may
  appear in the register; they identify invented content only. A real consultation's encounter is `—`, and
  a smoke measurement's `k-01` … name stays in your pilot log.
- **Real consultations are never fed to the validation harness** (pilot plan
  Constraint 8). Since 0.3.0 a real consultation's recording may be kept with
  the patient's written consent (`docs/practice/development-recording-consent.md`)
  and exported to a WAV for speaker labelling — on this computer's own
  drive, in the smoke's measurement folder (never a validation set folder),
  one copy at a time, deleted in its cycle (step 2); Constraint 8 records that
  reconciliation (2026-10-08). Each kept recording's 12-month review goes in the
  pilot log's "Kept recordings — review" table. The audit record's CSV export, which shows
  each recording's mode and app version, stays outside the repository too (it
  carries Cliniko ids).
