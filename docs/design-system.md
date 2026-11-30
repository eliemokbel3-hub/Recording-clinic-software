# Design system — desktop app

The desktop companion's UI conventions, as built in Phase 2, extended by the Phase-3A
note review UI and laid out anew by the ui-refresh plan (0.4.0: the theme, the Review
screen, the navigation rail, the header strip and the Settings strip), plus the
Chrome-side UI of the Cliniko workflow safeguards plan (the side panel, the page frame
and the block — "Chrome side" below), which follows the same interaction posture in a
different toolkit. Each cue points at the code that owns it; the code wins on any
disagreement.

Suggested sections as this grows: surfaces & layout · dialogs · menus · forms & inputs ·
view patterns · tokens · microcopy.

## Surfaces & layout
- One window with a navigation rail, a header strip and eight pages (since 0.4.0,
  ui-refresh plan D4/D5 — `desktop/src/scribe_desktop/ui/main_window.py`, the shell in
  `ui/shell.py`). The four everyday pages are **Record** (the recording screen,
  `ui/session_screen.py`), **Review** (below), **Past sessions** and **Recovery**; the
  four setup pages — **Microphone**, **Practitioner**, **Clinics** and **Status** — sit
  behind **Settings**. Every page is a direct page of the one tab container, whose own
  tab bar is hidden, so every navigation (the rail, the Settings strip, the window's
  own routing, Ctrl+Tab) changes the current page the same way and Past sessions still
  drops its opened entry on leave while Recovery re-lists on entry.
  - **The rail** runs down the left: Record, Review, Past sessions and Recovery, each an
    icon over its text (never an icon alone; the icons are drawn in code,
    `ui/icons.py`, and re-tinted with the theme), then the Settings gear at the bottom.
    "Past sessions" reads on two lines, "Past" over "sessions" (`shell.RAIL_CAPTIONS`),
    so it is never cut at the rail's width; its accessible name and tooltip stay "Past
    sessions" (the practitioner's choice after the 0.4.0 smoke, Task S.4).
    The current everyday page's entry is lit; a Settings page lights none (the gear is
    an action, not a lit entry). Under Record a cue reads "REC" while recording and
    "PAUSED" while paused, from the state the Record page shows
    (`models.rail_cue_text`), and is hidden otherwise; a status-bar message never hides
    it.
  - **The header strip** across the top shows "Clinic Scribe" and the Chrome line: the
    link line ("Chrome: connected." and its siblings) and, while a linked recording is
    live, finishing or waiting for review, the live line ("Recording for <name> -
    <clinic>.", "Finishing …", "Ready for review: …"), built from the Chrome view's own
    fields (`models.header_link_text`) — never a hotkey, recheck,
    block or refusal line, which stay on the Record page. It is the SECOND place the
    window shows the Chrome line (the Record page's own lines are the first). While Past
    sessions is the current page the live line is withheld, so "Hide names" keeps its
    meaning there. The app starts its side of the Chrome link at launch, so the link
    line is always shown — "Chrome: not connected - …" until the extension connects;
    only a window built without the link (the tests) shows no line.
  - **The Settings strip** appears under the header only while a setup page is
    current: the caption "Settings" and a tab bar of Microphone / Practitioner /
    Clinics / Status. The gear opens Microphone; choosing a rail entry hides the strip.
    So a line that says "the Clinics tab" or "the Status tab" is literally true: those
    are the strip's tabs (ui-refresh plan D8).
  - The window opens on Record (or, with no voice profile, on Settings → Practitioner —
    Interaction posture below), at 1200 × 800 bounded by the screen's work area (so the
    title bar and the bottom row stay on screen at 150 % scaling) and never smaller than
    960 × 640. The status bar is unchanged and styled only. The app declares its own
    taskbar identity at start-up (`identity.app_user_model_id` — the installed app's and
    the developer build's differ), which the installer's Start-menu shortcut shares, so
    Windows groups its taskbar button as the app's own rather than the launching
    program's (Task S.7, for the practitioner's live re-check of the app mark there; the
    executable's own file icon is a recorded follow-up).
- The Clinics tab (`ui/clinics.py`) is where each clinic's Cliniko API key is added,
  replaced or removed (since 2026-09-30 it holds no draft-write setting: the
  "Starting text" group went with cliniko-draft-write D14, retired by D15). The **Past
  sessions** page (`ui/past_sessions.py`, its Qt-free lines in `ui/past_sessions_view.py`;
  privacy-professional-controls plan Flow 5) is the look-back over completed sessions:
  the list (date + patient name, or "Patient hidden" under **Hide names**), the opened
  entry's generated note beside its saved note with the Cliniko write outcome, "Copy
  saved note" and "Show transcript", the two-click Delete now, the retention setting
  with its warning, Export audit record (CSV), since 0.5.0 the "Backup" group (Back
  up..., Open a backup... and, only while a session cannot be read, Set aside sessions
  that cannot be opened...; Microcopy, "Backup and restore"), since 0.5.1 the opened
  entry's "Try another style" group under Copy saved note (Microcopy, "Try another
  style") and a status line. LEAVING
  the page drops the opened entry's text and the names from every panel; opening it re-lists. Both the
  Status tab and the Past sessions page head with the intended-use line ("Documentation
  aid, not clinical decision support. You review and finalise every note in Cliniko." —
  `ui/models.py` `INTENDED_USE_LINE`) and show the start-up exclusion warnings
  (`exclusions.py`) when there are any. No secondary
  windows beyond short confirmations: the Practitioner tab's delete questions, the
  learned-style review dialogs, the Past sessions page's two confirmations — lowering
  the retention setting and "Start a new audit record" — and, since 0.3.3, the
  "Remove lines N-end from this recording..." question (on the Review screen since
  0.4.0), and, since 0.5.0, the Past sessions page's set-aside confirmation and its
  same-disk backup question, all of which
  name their buttons for what they do ("Delete older sessions" / "Start a new audit
  record" against "Keep things as they are"; "Remove lines" against "Keep the whole
  transcript"), the safe one the default — plus, since 0.5.0, the two backup dialogs
  of `ui/backup_dialog.py`, named here under this rule: the passphrase dialog
  (`PassphraseDialog`) and the summary dialog of Open a backup (`SummaryDialog`, Close
  the default) — plus the file dialogs (the Practitioner tab's sample-note picker,
  Export's save dialog, which opens in Documents, and, since 0.5.0, the backup's save and
  open dialogs, which open in the remembered folder while it still passes the location
  rule and otherwise at the system drive's root, not Documents) and the start-up boxes shown before the
  window exists ("already running" and "cannot start", `app.py`; and, in the installed app only,
  "Clinic Scribe is not running from its install folder — reinstall Clinic
  Scribe." for a packaged copy started from anywhere but
  `C:\Program Files\ClinikoScribe` — `install_layout.NOT_INSTALLED_LINE`,
  installation plan Task 2.7). No new UI framework (PySide6 only, extending the Phase-1 status panel rather
  than replacing it). The Practitioner tab (`ui/practitioner.py`) is the one place the
  practitioner's OWN data is set up: consent, voice enrolment, deletion, and the learned
  phrases with their delete. A page whose groups stack beyond one window height SCROLLS
  vertically inside a `QScrollArea` with every group at its natural height and the width
  following the window (no horizontal bar — long labels word-wrap); the Practitioner tab
  is the one that needs it today (nine groups; the Phase 4 live smoke found its lists
  collapsed to slivers at 1920×1200), the other pages hold a handful of widgets or an
  expanding text view and do not. No page hides a group behind a collapsible section,
  a sub-tab or a stacked page (ui-refresh plan C6) — with ONE exception, the Review
  screen's folded "Generate note" group below (the practitioner's choice after the 0.4.0
  smoke, Task S.2), which always shows its one-row form and its "Change" button. Every
  group box is a card (the "Tokens" section below).
- The **Review screen** (since 0.4.0 — one page in place of the Transcript and Note
  tabs; `ui/review.py`, ui-refresh plan D6/D14) shows the full uncertainty-marked
  transcript on the LEFT and the note on the RIGHT, SIDE BY SIDE through the whole
  review, until copy, write or Complete. Left, top to bottom: the warning, the live
  header, the display-only transcript, its legend and the attribution, link and shadow
  lines (`ui/transcript.py`). Right, top to bottom: the "Generate note" group (shown
  only while a note can be generated or regenerated; its first row is the next-patient
  line and "Remove lines N-end from this recording..."), the note with its warnings,
  style line, proposals and the note's own row ("Cancel review and regenerate" beside
  "Delete note and complete without one" — ui-refresh decision 0.2, built as option
  (a)), then "Edit the note" (`ui/note.py`). While a note is under review or saved, the
  "Generate note" group FOLDS to one card row — "Generate note - clinician: <speaker
  label>; template profile: <profile name>." (`models.generate_summary_text`; the
  speaker's label and the profile's name only, never the clinician radio's quoted
  sentence) with a **Change** button that shows the group as it is (so "Regenerate
  (replaces the saved note)" is one click away after Save); Cancel review and
  regenerate shows the group again, Complete, Discard and a new recording take the row
  away with the note, and a new note folds the group again. The right column SCROLLS
  rather than squeeze anything,
  and the note body keeps about twelve lines and takes the column's spare height, so a
  note with many review warnings shows each warning's whole text and its
  **Acknowledge** button at full size (the 0.4.0 smoke's F5; the practitioner's choice
  "shrink Generate + scroll", Task S.2). It asks the splitter for the width its content
  needs, so it scrolls DOWN only wherever the window can give both sides their minimum
  (a window near the 960-px minimum with a long clinician quote may not), and the
  transcript pane's legend and the
  Generate group's two fixed lines wrap when they must (still asking for one line, so
  the handle sits where it did) so the transcript side can give way (the 2026-10-21
  re-check's F8 at 150 %, Task S.9). Its height follows every warning's wrapped height
  at the column's real width, so a narrow column makes the column longer, never a
  warning shorter (F9, Task S.10). Since 0.3.4–0.3.7 arrived (ui-refresh plan Phase M,
  R11) the note's side also holds, with no layout of its own: 0.3.6's
  section-suggestion status line under the style line (hidden when empty); Check 4's
  row "A line you said is not in the note"; and in "Edit the note" the "Show flagged
  or suggested lines only" tick, the count line beside it and the Line chooser's front
  marks `[flagged]`, `[next patient?]` and `[suggested: <title>]` — text only, no
  colour (D13). The Line chooser is sized by a minimum contents length (about 40
  characters), not by its longest entry, so a long marked entry never widens the
  column; the closed chooser cuts an entry's end, never its number or marks (Phase M,
  M.3). Under both: ONE button row —
  Save note, Write draft to Cliniko, Copy note, then Complete and Discard on the right,
  keyboard order left to right — and one status strip of the session's message line,
  the note's message line, the write line and the note's shadow line. Every control
  keeps its own enablement and reason (a disabled control is shown with its reason,
  never hidden). This is presentational coverage of anything cue routing dropped: the
  clinician can always see a low-confidence phrase the note omitted; no automated
  check detects low-confidence or materiality omission (Check 4 `omission_warnings`
  separately flags omitted TOKENS, a different scoped heuristic — since 0.3.1 a side,
  number, dose, strength unit, negation or medication in any speaker's line once the
  clinician role is confirmed, and a name in the clinician's lines only; until then
  numbers, names and medications in the clinician's lines only; note-routing-omissions
  plan D2).
- GUI-free view logic lives in `ui/models.py` (state→controls maps, list rendering,
  transcript rendering, readiness reports). Widgets stay thin so the logic is testable
  offscreen — every screen has offscreen tests, no real audio or ML in CI.
- Long work never blocks the UI thread: `ui/tasks.py` `TaskThread` with indeterminate
  progress (transcription, benchmark runs) or, for the voice enrolment capture, numbers
  marshalled back over a Qt signal (a level and a speech-seconds counter —
  `ui/practitioner.py`).
- **A guided capture is one card, never a dialog or a sub-page** (stronger-voice plan
  D3, Phase 1). The voice enrolment's six parts run inside the Practitioner tab's
  "Record your voice" group: a heading ("Part 2 of 6: Speak quietly", "(again)" on
  the one redo), a cue, the passage as a plain label that cannot be
  selected (in the larger `reading` role, `size_reading`, so it can be read while
  moving round the treatment table — the practitioner's smoke, 2026-11-24), the
  fixed "keep reading" line and the part's own counter (its
  denominator from the part), with a 3-second get-ready line between parts; the card
  is hidden at rest and Stop stays live throughout. The script and every string are
  data in `ui/models.py` (`ENROLMENT_SCRIPT` and the `ENROLMENT_*` lines); the card is
  pinned at 150 % and 100 %, each passage within one view's height
  (`tests/test_ui_phase_s.py` `TestGuidedCardWidth`). Results read as
  plain words with at most one number (the strength line, the weak-part and left-out
  lines).

## Interaction posture
- **State drives enablement.** Controls are enabled/disabled from the session state
  machine, not from ad-hoc flags — `ui/models.py` state→controls map, applied in
  `ui/session_screen.py`. A control that would be invalid in the current state is
  disabled, not merely error-handling a bad click.
- **Refuse destructive actions during live work, with a reason.** Closing the window is
  refused while recording or paused, while a voice enrolment is in flight (the
  Practitioner tab is busy, every control but Stop disabled, from the moment its
  enrolment lease is taken until it is released), and while any
  worker runs — transcription, note generation, prose rendering, a benchmark, a clinic key
  check, a Cliniko note check or a draft write to Cliniko, which has its own line
  ("A draft is being written to Cliniko. Wait for it to finish.") ahead of the generic
  one (`ui/main_window.py` `closeEvent`). With Unreviewed
  recordings, the first close is refused and lists each one's expiry time; a second close
  within 10 seconds quits (`models.CLOSE_CONFIRM_SECONDS`). The benchmark is refused while a session is active or an enrolment runs,
  and an enrolment is refused while a session or benchmark runs (`ui/microphone.py`,
  `session.py` `begin_enrolment`). The failure being prevented is lost consultation audio
  or a destroyed worker, so refusal beats a confirmation dialog.
- **First-run surfaces ask, never block.** With no voice profile the app opens on
  Settings → Practitioner with a one-line banner saying what setting it up gains and that
  recording works without it; every other page behaves as before (`ui/main_window.py`,
  `ui/models.py` `FIRST_RUN_BANNER`; plan D10; unchanged by 0.4.0 — the ui-refresh plan's
  setup checklist is 0.4.1's). Consent is a visible checkbox directly
  above the action it gates, under the FULL ratified text shown verbatim
  (`ui/models.py` `CONSENT_TEXT_V3`, the current version; v1 and v2 are history); the action is disabled, not
  error-handled, until the box is ticked, and withdrawing consent is the visible Delete,
  not an un-tick (`ui/practitioner.py`). Only a READABLE profile's own consent record,
  carrying the CURRENT text version, pre-ticks the box — readable against the shipped
  speaker model's identity with the model file present (the tab's readiness probe); with
  the model absent or the profile made by another model the tab shows the fallback line
  and the record is neither shown nor changeable there (re-enrol or Delete) — a stored
  blob the app cannot read never does — presence is not consent — and a record for an
  OLDER text leaves the
  box unticked with a one-line notice asking for a fresh tick (`CONSENT_STALE_NOTICE`),
  with "Confirm consent" saving the new consent (and the learning opt-in) without a
  re-record.
- **Recording consent is per recording and never pre-ticked** (Cliniko workflow safeguards
  plan, Task 3.3; PLAN.md Flow 2 step 4). The Record page's box, directly above Start
  under the verbatim text (`ui/models.py` `RECORDING_CONSENT_LABEL`), starts unticked,
  Start is disabled until it is ticked, and every Start press clears it — the explicit
  exception to "a stored consent record pre-ticks the box" above, because this consent
  belongs to one patient's recording and nothing stored may stand in for it. Above the
  box a plain-text line says whether the recording is linked to a Cliniko note; a desktop
  Start is always "Not linked to a Cliniko note", with a line saying it cannot be written
  back. No id is ever shown there, and a patient's name only from a note Cliniko verified
  (the Chrome link line, `ui/bridge.py`). A recovered session names its link
  status only after it is opened (the listing says "Cliniko link checked when opened").
  The side panel's box follows the same rule (Chrome side below).
- **Discard of a live recording takes two clicks.** The Record page's Discard becomes
  "Confirm discard" for 10 seconds for the same session (`ui/session_screen.py`); the
  side panel's Discard previous becomes "Confirm discard" with the line
  "Discard this recording? This cannot be undone. Press Confirm discard to delete it." for
  15 seconds, and the second click travels to the app as `confirmed: true`
  (`extension/src/panel.ts`). The page block on Cliniko's page has NO Discard (round 57
  SEC-003, practitioner decision 2026-09-28): a script in Cliniko's page could collect
  clicks on a hidden block, so discarding stays on surfaces Cliniko cannot script — the
  side panel and the desktop. A disarmed button reverts silently; none of these
  deletes on one click. THREE desktop Discards act on ONE click, on a stopped session the
  practitioner has already selected or opened (round 60 PR-LOW-332): the Review
  screen's Discard (`ui/transcript.py`), and the Recovery page's Discard in both its lists —
  the recoverable list and the Unreviewed list (`ui/recovery.py`; the Unreviewed one reuses
  the Recovery list's discard by Task 5.4's decision). The Past sessions page's **Delete
  now** follows the two-click pattern: it becomes "Confirm delete" for 10 seconds for the
  same entry with "Delete this past session now? Use Delete now only for a recording made
  in error - the wrong patient, a test, or one recorded without consent - because a kept
  transcript must otherwise be kept for at least 7 years. Its notes and transcript are
  deleted from Past sessions. An earlier backup may still hold them - the downtime
  procedure says when older backups may be destroyed. Press Confirm delete to delete it."
  (`DELETE_CONFIRM_MESSAGE`; since 0.5.0, the past-sessions-backup plan's D10 — before
  it, "Its notes and transcript cannot be recovered.") (a selection change or the deadline
  disarms it, checked at the click), and the second click destroys the entry's key first
  (`ui/past_sessions.py`). Its **Delete recording** (a kept recording only, the audio
  alone) takes the same two clicks as "Confirm delete recording" (Microcopy, kept
  recordings). A plain line under the button says the same limit ("Use Delete
  now only for a recording made in error: the wrong patient, a test, or one recorded
  without consent.", `DELETE_HELP`). Choosing "7 years" over "Until I delete them" is the
  other destructive choice there (the only two choices since the 7-year minimum,
  practitioner decision 2026-10-02): it asks first, names what goes ("Keep past sessions
  for only 7 years? Kept sessions older than that are deleted now from Past sessions; one
  whose completion date cannot be read, or whose deletion fails, is kept and counted. An
  earlier backup may still hold them." — `retention_confirm_text`, since 0.5.0), and a
  declined choice puts the setting back and writes nothing. A completed Delete now reads
  "Session deleted from Past sessions." (`DELETE_DONE`, since 0.5.0: a backup may still
  hold it).
- **Edits over whole lines, with typing only OVER a line.** The Review screen's "Edit the
  note" group, under the note, offers Add line / Remove line / Move / Edit / Undo (each
  "Lines in the note" row shows its line's whole text across the row with its controls
  on their own line under it, and the rows sit in the group with no scroll box of their
  own — the column scrolls; Task S.11): Add/Move/Remove work over whole
  transcript utterances under the router's ownership rule as before; Edit opens a one-line
  inline editor in the row (Enter applies, Escape cancels) and replaces that line or
  proposal with the clinician's own wording as a `clinician`-provenance line labelled
  `typed (clinician-authored)`, Undo restoring the original; there is still no free-text
  area — a typed line always stands in for a specific line, records what it replaced, and
  carries the clinician's own decision; the transcript panel stays a non-interactive text
  box; edits freeze at Save.
- **Flagged lines are findable, not reordered (since 0.3.1).** A transcript line whose
  side, negation, number, dose, name or medication is not in the note (Check 4's
  `high_risk_omission`), or — since 0.3.4 — a whole line the confirmed clinician said
  that no part of the note quotes, holding a content word not marked possibly not speech,
  before any possible next patient (Check 4's second code, `clinician_line_omitted`,
  validation-run6 plan D1), is marked `[flagged]` at the FRONT of its label — in the Line
  chooser after its transcript number (`<n>. [flagged] <speaker>: …`), on a line-editor
  row before its section (`[flagged] <section> - …`) — because the closed chooser cuts a
  label's end and its open list elides the middle (the 2026-10-11 live smoke). The chooser
  keeps transcript order; a "Show flagged lines only" tick (since 0.3.6 "Show flagged or
  suggested lines only", below), never pre-ticked and cleared
  with the note, lists the flagged lines alone; one count line under it says "N flagged
  lines are not in the note (a line you said, or a side, negation, number, dose, name or
  medication someone said)." ("1 flagged line is …" for one; this wording since 0.3.4,
  covering both codes) and names by
  transcript number each flagged line the chooser cannot offer (typed over, or only partly
  in the note — "Line 7 is replaced or partly in the note - see its row below."), and with
  the tick on and nothing offered flagged it says "No line in the list is flagged -
  untick 'Show flagged lines only' to see every line." (since 0.3.6 "No line in the list
  is flagged or suggested - untick 'Show flagged or suggested lines only' to see every
  line.") (`ui/models.py`
  `FLAGGED_LINE_MARK` / `OMISSION_CODES` / `flagged_count_line` /
  `FLAGGED_FILTER_EMPTY_LINE`; note-routing-omissions plan D4). Since 0.3.5 a line the
  recogniser split into pieces, each but the last ending mid-sentence, draws ONE "A line you said is not
  in the note", so that review row counts left-out LINES; every piece is still marked
  `[flagged]` and the count line's text is unchanged (validation-run7 plan D1). Since
  0.3.7 (answers-follow-question plan D4, D5) the mark also reaches the ANSWER to a
  left-out question: after a flagged line of the clinician's that holds a question, the
  next speaker's whole turn (when that speaker is not the clinician; lines already in the
  note excepted), and the same after a question the clinician added with Add line to
  section — a pointer only, with no review row of its own, so it never holds back Save.
  The count line then says "N flagged lines are not in the note (a line you said, an
  answer to a question you asked, or a side, negation, number, dose, name or medication
  someone said)." (`flagged_segments` / `replies_after`). That wording, and the hint
  clause below, were approved as drafted by the practitioner on 2026-11-17
  (the answers-follow-question plan's Task D.4).
- **Lines after a possible next patient are marked, not hidden (since 0.3.3).** When
  the note stops at a possible next patient (Check 6, `possible_next_patient`), every
  Line chooser entry from that line on carries `[next patient?]` at the
  FRONT, after any `[flagged]` and before the speaker
  (`<n>. [flagged] [next patient?] <speaker>: …`), flagged or not, for
  the reason flagged lines are marked there — so a line that belongs to this patient
  can be added back knowingly (`ui/models.py` `NEXT_PATIENT_LINE_MARK`; validation-pass
  plan D6, the practitioner's front-mark choice of 2026-10-13). Until 0.3.4 the mark was
  `[after possible next patient]`, which the open list's middle elision could cut short
  on a long line (the 0.3.3 install smoke); since 0.3.4 both front marks are short fixed
  tokens and the 60-character cut applies to the line's words only, after the marks
  (validation-run6 plan D3).
- **A suggestion is a verbatim transcript line plus a section key — a mark, never text
  (since 0.3.6).** For the lines the note leaves out before any possible next patient, the
  local language model may suggest a section (note-content-design plan D6–D9). A
  suggestion the line's own ownership rule allows shows as a third front mark on the
  existing Line chooser, after any `[flagged]` and `[next patient?]` and before the
  speaker (`<n>. [flagged] [suggested: History of presenting complaint] <speaker>: …`; the
  section's title; the 60-character cut still applies to the words only). Choosing a
  marked line in the chooser pre-selects its suggested section — only when the chosen
  line CHANGED, so a re-finalise that keeps the same line keeps the section the clinician
  had picked — and **Add line to section** adds it exactly as any hand-add does (the line's
  own words; Undo removes it and the mark returns). Nothing is added without that click,
  there is no Confirm button or suggestions box, and no model wording is ever shown. The
  filter tick is "Show flagged or suggested lines only" (one tick, one condition: flagged
  or suggested), and the count line adds "K lines have a suggested section (M not
  assessed)." ("1 line has …"; the bracket only when some lines were not assessed). One
  status line under the style line says what the job is doing — "Suggesting sections for
  N left-out lines..." while it runs (or waits behind a rendering), "Nothing to suggest."
  when no line was left out, "No suggestions." (or "No suggestions (M not assessed).") when
  none could be marked, the model-absent or load-failed reason ("Suggested sections …"),
  "Suggested sections: the suggestion job failed (<type>)." and "Suggested sections:
  stopped because the window was asked to close." — and is hidden once a line carries a
  mark or was left not assessed (the count line says it). A pending suggestion never
  disables Save, and a running one never holds Complete or Discard at all. Once it is
  stopped (by Save, Delete note and complete or any other exit) it still finishes the
  one step it is in, and until then a window close or opening another recording's review
  waits: one window in flight — or, when it was stopped while the language model was
  still loading for the first time, the rest of that load (codex round 20 PR-LOW-331).
  Since 2026-11-09 (D8's amendment, review round 19 Q1 (b)) a
  running suggestion stops when the note is saved — the chooser and Add are closed then —
  ("Suggested sections: stopped because the note was saved.") and when **Delete note and
  complete** is pressed, before anything is deleted ("Suggested sections: stopped because
  the note is being deleted.", seen only if the deletion fails and the review stays)
  (`ui/models.py` `SUGGESTED_LINE_MARK` / `FLAGGED_FILTER_LABEL`
  / `suggestion_count_clause` / `SUGGESTION_*_LINE`; `ui/note.py` `suggestion_label`).
  The shared tick also changed two review-row hints (below).
- **The next patient's lines are removed only by the clinician, from the Review
  screen (since 0.3.3; the Transcript tab until 0.4.0).** When a live recording's
  transcript shows a possible next
  patient, the "Generate note" group shows the plain-text line "A possible next patient
  starts at line N [mm:ss-mm:ss]." (line N's span exactly as the transcript view prints
  it, because the view numbers no line) and a button "Remove lines N-end from this recording..." (the
  "..." because it asks first). It is never automatic. It is disabled, with its reason
  as the tooltip, while a note is being generated or reviewed ("Lines cannot be
  removed while a note is being generated or reviewed - use Cancel review and
  regenerate on the Review screen first."), after Save ("Lines cannot be removed once a note
  is saved - Discard the recording to start again, or complete it as it is."), during
  a recovery ("A recovery is in progress - wait for it to finish before removing
  lines.") and during a draft write. The question says what goes and what follows:
  "Remove lines N-M from this recording? Use this only when they belong to another
  patient. They are taken out of the transcript for good: no note, Past-sessions copy
  or replay will hold them, and this recording's audio will not be kept for
  development. This cannot be undone." — "Remove lines" / "Keep the whole transcript",
  the safe one the default. After it the status line says "Lines N-M were removed from
  this recording. Generate the note from what is left.", adding "None of the lines left
  were matched to your voice, so choose the clinician speaker before you generate."
  when the removed lines held every line the voice profile matched; a refusal or
  failure says "Lines were not removed: <reason>. The transcript is unchanged."
  (`ui/models.py` `REMOVE_TAIL_*` and `remove_tail_*`; validation-pass plan D9). That
  voice line is said at the trim only: the same transcript reopened later shows the
  general "Voice attribution did not run …" line instead (a named residue, threat model
  practitioner-profile surface 6).
- **Pre-filled lines are marked, counted and ratified by one Save.** A line the
  practitioner's own config pre-filled renders with `[pre-filled by your config - …]` in
  the note body and in the line editor — under a prose style, where the line has become
  part of a paragraph, the section's prose block ends with `[includes N lines pre-filled
  by your config]` instead (`note.section_marks_line` since 0.3.2; the editor rows still name the
  lines) — has no confirm/decline row, offers Remove and Edit,
  and the Save button reads `Save - confirms the N pre-filled lines shown` while any stand
  (plain `Save note` otherwise); Remove is recorded as the clinician's decline at Save and
  demotes a learned rule to proposing (`ui/note.py`, `ui/models.py`; note-learning plan D5).
- **Check marks follow the pre-filled mark's convention, and never travel (since 0.3.2).**
  A quoted line holding a number carries `check: number`, one holding a word the
  transcription marked suspect `check: possibly not speech` (both when both; invented-text
  guard plan D5) — after the line in `clean` (`  [check: number]`), inside the verbatim
  bracket before the provenance label, and counted on a prose section's tail
  (`[includes 1 line check: number; 2 lines check: possibly not speech]`, after any
  pre-filled count). On a line-editor row the mark is at the FRONT, after any `[flagged] `
  (`[flagged] [check: number] <section> - …`), for the reason flagged lines are; a
  removed or replaced row carries none. Since 0.3.3 a third mark, `check: unsure`,
  follows the same convention (after `number` and `possibly not speech`): a quoted line
  spoken by someone other than the confirmed clinician that holds a listed hedge ("I
  think", "probably", "maybe" …; Check 1's `hedged_source`, validation-pass plan D7) —
  or, since 0.3.4, is joined mid-sentence to a same-speaker neighbour that holds one (the
  earlier line ends in a comma, semicolon, colon or en or em dash; `note.quoted_line_marks`, the one
  rule Check 1 and the line editor both call, validation-run6 plan D5) —
  its review row reads "A quoted line says the speaker was unsure", and unlike the other
  two it IS cleared by "Acknowledge all". The pre-filled mark and a check mark never meet
  on one line. ONE map renders them all (`note.line_marks_by_assertion`). Copy — the
  button, a selection's keyboard or menu Copy, Past sessions' "Copy saved note" — renders
  WITHOUT the check marks (`check_marks=False`; the selection is cut from that rendering,
  `models.unmarked_selection`, and a selection holding only a mark and whitespace copies
  nothing and says so), keeping the pre-filled mark; the Cliniko draft carries no mark at all.
- **A segment the guard suspects is prefixed, never hidden (since 0.3.2).** Wherever a
  transcript segment is quoted — the live and final transcript views, Past sessions'
  transcript, the Line chooser (inside the words part, after `<n>. [flagged] <speaker>: `)
  and the role quotation — a suspect one starts `[possibly not speech] `, and the two
  legends say "a line marked [possibly not speech] may be music or noise, not speech"
  (`ui/models.py` `SUSPECT_SEGMENT_MARK` / `suspect_prefix`).
- **Say what was learned, and what was not, on the spot — and name the control that
  writes it.** After an add or a move the edit group's status line says either "Will
  learn '<phrase>' for <section> when you press Save note on the Review screen.", "Not learned:
  contains a name/number/date/medication (<class>)", "Not learned: this line is not
  labelled as yours …" (since 0.4.2; the learners test the speaker label, not who spoke —
  0.4.0 said "not attributed to you"), or the one-line reason learning is off (naming the Practitioner
  tab) — a status line, never a modal, never a prompt (plan D9 as amended: auto-learn,
  review later). A typed shorthand the rules file would refuse is told so at the edit in
  the clinician's words per class — "Not learned: the typed wording reads as more than
  one claim (a dash, ';' or ':' between words, or several sentences) - keep one plain
  statement per line to learn it", "… is longer than a shorthand rule may hold (2,000
  characters at most)" (`note_config.plain_rule_problem`) — never the rules file's
  authoring message (a rule id, an entry position, the JSON override, "Value error"),
  which stays in the writer's record and the logs; the same check covers a correction
  to an already-learned shorthand (Phase H live smoke, 2026-09-26). While phrases are queued the learning line above it reads "Phrase
  learning is on: N phrases queued - press Save note on the Review screen to learn them
  (Cancel, Delete and Complete learn nothing).": the live smoke of 2026-09-17 showed a queued phrase read as the outcome and
  the review left by another exit. On Save the same status line reports what was written,
  why the write failed, or — when lines were added but nothing queued — why nothing was
  learned. And when a review IS left by another exit with phrases still queued (Cancel,
  Delete-and-complete, Discard), the session's message line in the Review
  screen's status strip — where the practitioner lands — gains "N queued phrases were not learned - only Save note on the
  Review screen learns them." after the exit's own message (plan Task 5.6; window close is
  exempt by practitioner decision: it already drops the whole unsaved draft). The "Not
  learned … (name)" note does not fire for a line opening with one of the practitioner's
  listed clinical openers ("Keep …", "Try …", "Ice …" — `LEARNING_OPENER_EXEMPTIONS`,
  Task 5.7) or with a listed contracted starter ("We're …", "I'll …", "Don't …" —
  `LEARNING_CONTRACTED_STARTERS`, Task 5.8); any other capitalised opener still does,
  and the transcript panel's own `[We're?]` mark is a different surface and stays.
- **What the app learned is listed where it can be deleted.** The Practitioner tab
  shows "Recently learned" (the last 20 phrases with section and date, newest first)
  and every learned phrase by section, each with a one-click Delete; the empty state
  says "No learned phrases yet." rather than hiding the lists (`ui/practitioner.py`).
- **A choice the app cannot honour yet is shown disabled with its reason, never
  hidden — and it enables itself the moment the reason goes away.** The Practitioner
  tab's "Writing style" radios list all four styles
  (Verbatim, Clean clinical, Own voice, Narrative); Own voice and Narrative are disabled
  with a one-line reason under the group — the local language model is not installed,
  and Own voice also needs a learned style — rather than omitted, and a saved style that
  is currently unavailable stays selected-but-disabled with the line saying notes are
  shown as Clean clinical until then; the choice is saved the moment a radio is picked
  and the status line says so (`ui/practitioner.py`, `ui/models.py` `style_options` /
  `read_note_style`; note-learning plan Flow 3, C8). The reason NAMES THE REMEDY for
  this build (from a source checkout: run `scripts/setup-models.py --only
  language-model` from a normal terminal and install the prose runtime; in the
  installed app: reinstall Clinic Scribe — see the remedy bullet below), and since the practitioner does that outside the app, the tab's
  5 s availability poll re-checks `models.language_model_available()` — an import probe
  plus a stat of the model file, never a load and never a decrypt — and re-computes the
  options when that presence CHANGES, so the two prose radios enable without a restart
  (note-learning plan Task 4.4).
- **Learning from your own notes shows what will be kept before anything is saved,
  and asks about the originals separately.** The Practitioner tab's "Learn from my
  notes" group takes up to five `.txt`/`.docx`/`.pdf` files (a Cliniko PDF export is
  read as text; a scanned PDF is refused with "paste the text instead") or one pasted
  note, reads them (never copies them), and opens a review dialog listing the section
  headings found,
  the recognised shorthand, the unrecognised abbreviations as tick-to-keep rows
  (unticked by default) and the example sentences that passed the check unchanged
  with per-sentence remove; only that dialog's Save writes the learned style, under
  the consent box ticked above it — no voice profile needed. A SECOND dialog then
  lists the file paths with "Delete these files now" unticked by default; leaving it
  unticked keeps the files (`ui/style_review.py`, `ui/practitioner.py`; note-learning
  plan Flow 4, D9, D10).
- **What the app learned from your notes is listed where it can be removed, one item
  or all of it.** The "Learned style" group shows a one-line summary (learned date,
  source count, sentence count — never the text in the summary), the kept example
  sentences by section and the kept shorthand, each with Remove, and a confirmed
  "Delete learned style" that removes the whole store and leaves the voice profile
  alone; the summary and lists refresh after a learn, a remove, a delete or a consent
  renewal ("Confirm consent" re-seals the learned style with the current consent
  record, content untouched), never on a timer (`ui/practitioner.py`).
- **A confirmation line replaces a choice the app made for you, with a one-click way
  back.** When the clinician role is auto-confirmed from the voice profile, the manual
  radios are replaced by ONE plain-text line stating what was decided and the evidence
  (`Clinician: confirmed from your voice profile (similarity 0.xx) - change`) with a
  link-styled `change` that restores the manual controls (`ui/transcript.py`; plan D4).
  The line is always shown when the decision was made — never hidden behind a setting —
  and the value that justifies it sits on the line. When the decision could NOT be made
  (no model, a stale profile), a status line outside the controls says why and names the
  remedy, on every view that could show the transcript (`ui/models.py`, the D2 reason
  constants).
- **A secret is entered once and never shown again.** The Clinics tab's API-key field
  is password-masked, read once when Validate or Replace key is pressed and cleared at
  once (`setText("")`, which also clears its undo history); no list row or status line
  carries the key, and a line beside the field says that a PASTED key stays in Windows
  clipboard history until the practitioner clears it there (`ui/clinics.py`,
  `ui/models.py` `CLINIC_KEY_CLIPBOARD_ADVICE`). Nothing on the tab talks to Cliniko
  until one of those two buttons is pressed. Remove asks for a second click on the same
  button, relabelled "Confirm remove" (changing the selection disarms it), and is
  refused — with the reason, "Finish or discard the recording for <clinic> first." —
  while the live recording is linked to that clinic; every refusal names what to do
  (`ui/models.py` `clinic_refusal_line`; plan D10). An empty key field is its own
  line — "Paste the clinic's Cliniko API key, then press Validate or Replace key." —
  never the bad-key line.
- **A write to a chart is one click, checked afresh, adds and never replaces, and
  never completes on its own** (cliniko-draft-write D2–D6, D15). The Review screen's
  button row carries "Write draft to Cliniko" between Save note and Copy. The write keeps every
  answer already in the Cliniko note — typed text and the template's starting
  prompts alike — and puts the app's text below it after one empty line; an empty
  question simply takes the app's text. It is enabled only for a saved, ratified note of a LINKED
  recording (not a desktop Start, not the test provider) with no write or prose
  rendering in flight; when it is disabled, the reason is a persistent plain-text
  line under the buttons (and the tooltip), and a click that still arrives repeats
  it. A click shows "Checking the note with Cliniko …" then "Writing the draft to
  Cliniko …"; closing the window, the row's Complete and Discard, the Recovery page and a
  Chrome Start / Discard / Open for review are refused while it runs, and the Record
  page's Start and its consent tick are disabled (a tick already given stays ticked),
  with "A draft is being written to Cliniko. Wait for it to finish." as Start's tooltip
  (`ui/session_screen.py` `refresh`, re-run at both ends of the write). Success does
  NOT end the recording: the line becomes "Draft written to Cliniko. Reload the note
  page in Chrome; press Complete once you can see it there. If Cliniko says the note
  was updated elsewhere, choose Discard my changes." (an editor already open on the
  note holds the pre-write copy; Cliniko's own button keeps the written draft), Write
  stays disabled,
  Copy stays, and only the Review screen's Complete finishes the recording (the
  Record page then reads "Draft written to Cliniko and this recording is
  complete. Past sessions shows what was kept. Review and finalise the note in
  Cliniko."). Every refusal is ONE line
  that names what happened and gives the next step — wait, try again, save, or fix
  the cause — and offers Copy where copying the note is the way forward (a refusal
  that only asks to wait, such as "A draft is being written to Cliniko. Wait for it
  to finish.", does not). Once the click has read the session's write record and it
  shows an earlier attempt whose outcome is unknown, the refusal lines that follow
  are prefixed "An earlier write may have reached Cliniko. Check the note there
  before copying anything." so a failed retry never invites a bare Copy; a refusal
  met before that read (a write already in flight, a stale click, an unlinked
  recording) and the lines that already say the outcome is open are not prefixed
  (`ui/note.py`, `ui/main_window.py`
  `_on_write_requested`; the lines are `ui/models.py` `WRITE_LINES`, Microcopy below).
  Once any write was attempted, the note is frozen: Regenerate (including
  "Regenerate (replaces the saved note)"), a second Save and "Delete note and complete
  without one" refuse with the `write_pending` line ("Cancel review and regenerate" is
  already disabled once the note is saved).
- **Never auto-resume recording.** Recovery offers resume-processing or discard only —
  `ui/recovery.py`. Restarting a microphone without the clinician's say-so is out of
  bounds.
- **Say what to do, not just what failed.** A dead input stream surfaces the actual
  remedy ("check Windows Settings > Privacy & security > Microphone"), and a silent-but-
  open stream surfaces a distinct "No signal" hint — `ui/microphone.py`. Latch such
  messages; do not hammer a retry loop.
- **Self-refreshing status.** Readiness panels poll rather than rendering once at
  construction (model report every 5 s, level meter at 100 ms, failure watcher at 500 ms).
  A panel that reports state must not be able to show a stale truth indefinitely — this
  cost a live debugging session when it did.
- **Confirmation shows exactly what will be inserted.** Each note proposal renders the
  exact insertable text, one bullet per assertion (never assembled prose), and the digest
  of what will be written is read from the RENDERED widget's text — never copied from the
  proposal — so a rendering bug is refusable at write time rather than silently saved
  (`ui/note.py`; the `_rendered_excerpt` / `shown_text_digest` path).
- **Group and summarise warnings; keep blocking distinct from advisory.** Review warnings
  are grouped by code and summarised, and blocking errors are presented distinctly from
  review warnings with each blocking state naming the action it blocks and how to clear it
  — warning fatigue is a real failure mode (`ui/models.py` `summarise_warnings` /
  `WARNING_COPY` / `complete_block_reason`). Two buttons acknowledge review warnings,
  and one of them never clears the omission warning (since 0.3.1): "Acknowledge all
  review warnings" clears every other unacknowledged review group and is hidden when
  the omission warning is the only one left; the omission warning's own row Acknowledge
  is the one control that clears it, so the clinician looks at its flagged lines first,
  and Save, Complete and Copy stay closed until it is clicked (`ui/models.py`
  `SEPARATELY_ACKNOWLEDGED_CODES` / `acknowledge_all_codes`; note-routing-omissions plan
  D4). Since 0.3.2 the same set holds the two per-line check codes, `number_source` ("A
  quoted line contains a number") and `suspect_source` ("A quoted line may be music or
  noise, not speech"): "Acknowledge all" leaves them, is hidden when only codes of the set
  are open, and each group's own Acknowledge is the one control that clears it
  (invented-text guard plan D5). Since 0.3.3 the set also holds Check 6,
  `possible_next_patient` ("The note stops where a new patient may have arrived"; its
  hint: "Later lines were left out - add back any that belong with Add line to section,
  then acknowledge. If they are another patient's, use Cancel review and regenerate,
  then remove them from the recording on the Review screen."), because it withholds
  content (validation-pass plan D5). Since 0.3.4 it also holds Check 4's second code,
  `clinician_line_omitted` ("A line you said is not in the note"; its hint: "Check the
  transcript beside the note, tick 'Show flagged lines only' to find it, add it with Add
  line to section if it belongs, then acknowledge." — since 0.3.6 naming the tick 'Show
  flagged or suggested lines only', and since 0.3.7 adding "(if it was a question, its
  answer is flagged too)" after "to find it", approved by the practitioner on
  2026-11-17), an omission like the first
  (validation-run6 plan D1). The button's tooltip names every code of the set
  from the same mapping, so the two cannot drift apart: "Acknowledges every review
  warning except those that each need their own Acknowledge: something said that is not
  in the note (check its flagged lines), a line you said that is not in the note (check
  its flagged lines), a quoted line with a number (check each line marked [check:
  number]), a quoted line that may not be speech (check each line marked [check:
  possibly not speech]) and a note that stops where a new patient may have arrived
  (check the lines marked [next patient?])." (`ui/models.py`
  `SEPARATELY_ACKNOWLEDGED_NAMES` / `ACKNOWLEDGE_ALL_TOOLTIP`).
- **Guard live custody with a controller lease, not a button flag.** A destructive or
  view-swapping action during a live generation/review is refused through the controller-
  owned `GenerationLease` (`session.py`), which spans the whole compose→review→write — a
  button-enabled flag cannot prevent a worker/GUI interleaving. Always offer a
  non-destructive escape (Cancel review and regenerate — keeps the queued transcript and
  key) alongside any destructive one (Delete note and complete without one).
- **Prose is rendered after the note is finalised, and Save waits for it.** With a
  prose style chosen, generating a note starts ONE rendering job and the style line
  under the note body says so — "Writing style 'Narrative': rendering the prose now -
  Save note is available once the prose is shown." — with Save disabled meanwhile and a
  click on it saying the same thing, because a note must never be saved with wording the
  practitioner has not read. When the job lands, the prose is DISPLAYED first and the
  line becomes "… prose shown for N sections, M sections shown as Clean clinical (the
  fidelity check refused the prose) …". A section whose prose failed the check stays as
  Clean clinical — its confirmed lines, unchanged — the line says so, and the review
  warning "A section is shown as Clean clinical because its prose did not pass the
  fidelity check" must be acknowledged like every other review warning. Editing a line
  re-renders only the section it changed. The language model failing to load, or Own
  voice with no learned style, is said on the SAME line and the note is shown as Clean
  clinical (`ui/note.py` `style_label`;
  `ui/models.py` `RENDERING_IN_FLIGHT_LINE` / `RENDERING_DONE_LINE` /
  `LANGUAGE_MODEL_LOAD_FAILED_LINE` / `STYLE_PROFILE_MISSING_LINE` /
  `SAVE_WHILE_RENDERING_MESSAGE`; note-learning plan Task 4.4, C8). Since 0.3.6 a prose
  section may write in the clinical register — the shipped, practitioner-ratified
  shorthand for a phrase that was said ("LBP" for "lower back pain", "3/52" for "three
  weeks") and, where a line in the section is not the confirmed clinician's, an opening
  "Pt reports" or "The patient reports" — with no new mark, count or switch on screen: the
  fidelity check folds the shorthand and the frame and refuses anything else as before
  (note-content-design plan D1–D4). Clean clinical, the default, stays prose-free.
- **Live transcript is an append-only display under a header.** While recording, the
  Review screen's transcript (the left pane) shows the header `Live — updates while recording` and appends each
  transcribed window's lines (timestamps and `[word?]` marks, no speaker — attribution
  runs only when the recording ends) into the SAME non-interactive box; Discard clears it
  and the final transcript replaces it wholesale (`ui/transcript.py`, `ui/models.py`
  `format_live_segments`; note-learning plan Task 1.4).
- **Start waits — briefly — while Clinic Scribe is getting ready.** Just after it opens,
  while the transcription software loads, every Start (the Record page's and the side
  panel's) and a voice enrolment's Record are refused with one line, "Clinic Scribe is still getting ready - start again
  in a moment." (`START_GETTING_READY_MESSAGE`, Chrome code `getting_ready`); nothing is
  made, and the Record page keeps its consent tick for the next press. The wait is
  bounded to 60 seconds after the loading starts (`ml_warmup.START_HOLD_SECONDS`,
  measured from the warm-up's start, which is moments after launch): after that a Start
  records even if loading has not finished, without live transcription, and the empty
  Transcript box says so without the header and without promising anything about the
  recording (`LIVE_TRANSCRIPT_NOT_READY_PLACEHOLDER`, worded like the other live
  fallback lines; installation plan rounds 35–38 MED-001, the practitioner's option
  (b)).
- **A Discard that must wait says so.** With live transcription running, a confirmed
  Discard first waits for it to stop (up to 10 seconds) so nothing is deleted while it
  still holds audio. The window stays responsive, and the Record page shows
  "Discarding - stopping live transcription first..." above its progress bar
  (`DISCARD_STOPPING_LIVE_LINE`). Every Record page control, every Chrome command (refused
  `busy`, "The app is busy with a recording - wait for it to finish."; a Start
  `session_active`), "Open for review" (`REVIEW_OPEN_DISCARDING_LINE`) and closing the
  window wait until it ends. If live transcription outlasts the wait, nothing is
  deleted. The recording has stopped and is still there, and the line says what to do
  ("kept" is reserved for a recording kept for development):
  "Recording stopped, but live transcription did not stop in time, so nothing was
  deleted - the recording is still here. Press Discard again in a moment to delete it."
  (`DISCARD_KEPT_LIVE_STOPPING_MESSAGE`).
  It is never called a device failure. The next Discard takes the usual two clicks and
  is never retried automatically: a destructive step waits for a fresh confirmation
  (`ui/session_screen.py`; installation plan round 40 LOW-002).

## Chrome side (Cliniko workflow safeguards plan D1, D13; Phase 6)
The extension REPORTS and the app DECIDES: every button becomes a command the app may
refuse, and a refusal comes back as a line in the panel, never an error dialog. The
panel's look is unchanged by 0.4.0 (matching it to the desktop tokens is the ui-refresh
plan's optional 0.4.1 Task 6.5). Its four lines that send the practitioner to "Clinic
Scribe's Clinics tab" (the not-set-up message and three note-check reasons,
`extension/src/panel-view.ts`) stay as they are, because Clinics is a tab of the
desktop's Settings strip; its one line that named a renamed screen now reads "Pause
hotkey unavailable — see Clinic Scribe's Record page." (`HOTKEY_UNAVAILABLE`, 0.4.0).
- **The side panel carries consent and every control; Cliniko's page carries only the
  cue.** Chrome's global side panel (opened from the pinned icon) shows one of five
  layouts (`extension/src/panel-view.ts` `panelModel`, drawn by `panel.ts`):
  **Message** ("Clinic Scribe is not running — open it to record", with the hint that
  another Chrome profile may be connected; "Connecting to Clinic Scribe…"; "This clinic
  is not set up — add its key in Clinic Scribe's Clinics tab"; "Open a patient's
  treatment note to record"; "Save or cancel <patient>'s note review to start";
  "Restoring the safeguards on this tab…"; "Cliniko did not verify this note: <reason>.");
  **Checking** ("Checking with Cliniko…"); **Ready** — the patient, the appointment in
  local time with its zone ("No linked appointment" when none), the clinic, the
  verification line ("Note verified with Cliniko. It is checked again before anything is
  written back." or the could-not-be-reached wording — also the answer for a note checked in
  the minute after Cliniko says "too many requests", when that clinic's checks make no
  call; like any offline answer it stays until the note is checked again (open another
  note and come back), never clearing by itself; round 57 SEC-009), the consent box and
  Start;
  **Live** — "Recording" / "Paused" with a timer, the patient, "Consent confirmed
  <time>", Pause or Resume, Finish consultation and the hands-free lines, or
  "Finishing <patient>…" with NO timer; **Blocked** — mirrors the page block, plus the two-click Discard previous only the panel offers, and names
  both patients, the one "On screen" only while that note's tab is the one in front
  ("No Cliniko note in front" otherwise — round 60 PR-LOW-331). The **banner** "Unreviewed note for <patient> — Open for review" (or
  "Unreviewed recording for this note", or a count) shows only over Message or Ready
  and only while a Cliniko tab is in front. Ready shows only for the note in FRONT of the
  practitioner. A queued session shows "The last recording is waiting for review in
  Clinic Scribe." and never a timer.
- **The panel keeps its controls under the practitioner's hand.** While recording, the
  timer's text changes in place each second; the buttons are not redrawn, so keyboard
  focus on Pause or Finish consultation stays and a click in progress lands. Any other
  change redraws the panel, and focus returns to the same button only for the same
  session (`panel.ts`; round 60 PR-MED-330).
- **Recording consent in the panel is never pre-ticked** — the same explicit exception
  as the Record page's box (Interaction posture above): the box sits directly above
  Start under PLAN.md's verbatim text, Start is disabled until it is ticked, and the tick
  is cleared by every Start press, whenever the note it was given for changes, and when
  the Ready layout goes away (`panel.ts`). Nothing stored ever ticks it.
- **The frame is a cue: red while recording, amber while paused or blocked.** A 3 px
  border round the Cliniko page, drawn by the page script in a closed shadow root
  (`extension/src/page.ts`). It is not a control — Cliniko's page can hide or cover it —
  and nothing depends on it being seen.
- **A patient change blocks the whole page until the practitioner chooses.** The block
  dims the page and shows a card: "Recording paused", the reason in plain words ("The
  recording's tab opened a different treatment note.", "The computer went to sleep.", "The computer
  was locked.", …), the two
  patients side by side (the recording's and this tab's — for a recording in another
  clinic only "Recording belongs to a patient in <clinic>"), and **Resume previous** and
  **Finish previous** — never Discard, which stays in the side panel's Blocked layout and on
  the desktop (round 57 SEC-003). Its buttons act only on a real click.
- **The machine's own pauses say so on the desktop, and waking or unlocking resumes
  nothing** (D5 as amended 2026-09-28). Sleep and the Windows session locking pause any
  recording, with the same desktop cue as every pause — the status line, the Record
  page's message, the rail's "PAUSED" and a taskbar flash: "Paused - the computer went to sleep." / "Paused -
  the computer was locked.", followed by "Press Resume to carry on recording." (or, for a
  linked recording, the resume-on-its-own-note line). Resume stays a deliberate press.
  A pause cue leaves the status line when the recording leaves PAUSED — any Resume
  (the Record page's, the side panel's, the hotkey's, which then shows its own
  "Recording resumed by the hotkey."), Finish or Discard — and a line shown after the
  cue stays (since the 0.4.0 smoke fixes, Task S.6; `MainWindow._clear_pause_cue`).
  Between a lock and signing back in, every Resume — the Record page's, the hotkey's and
  the side panel's — and every Start (the Record page's and the side panel's) are refused by name: "The computer is
  locked - sign in, then press it again." (or, if the app cannot confirm the unlock, "…lock
  it and sign in again (Windows key + L), then press it again."); the panel shows the app's own refusal line
  (`CHROME_REFUSALS["locked"]` / `["lock_unknown"]`). A voice enrolment on the Practitioner
  tab stops on sleep or a lock as if Stop were pressed — "Enrolment stopped - nothing was
  saved." — and Record is refused while locked with "Cannot record now - voice enrolment
  refused: The computer is locked - sign in, then press it again." (round 57 SEC-019). If Windows refuses either notification, the Record page says so in plain words and
  names what to do instead ("Pause the recording before you leave the computer.")
  (`ui/models.py` `PAUSE_CUES`, `SYSTEM_PAUSE_FAILED_LINES`).
- **The toolbar badge reflects the APP, not only the link**: green **OK** while it runs
  idle, grey **OFF** while it is closed, red **REC** while recording, amber **PAUSED**
  while paused or blocked, red **!** when the link drops under a live recording, **ERR**
  when the link failed, "…" while connecting (`extension/src/connection.ts` `badgeFor`).
- **Every string from the app is text.** The panel and the page script set every display
  string with `textContent`; a note-refusal or block-reason code the panel does not know
  shows a fallback line and an unknown warning code shows nothing — never the code itself
  (`panel-view.ts` `lookUp`); a refused command shows the app's own one-line message.

## Clinical-content rules (non-negotiable)
The two clinical surfaces are deliberately ASYMMETRIC, and the rationale drives every
rule below. The **transcript is raw evidence** — the model's best-effort record of what
was said, uncertainty marks and all — so it is DISPLAY-ONLY and never leaves the app: it
is not the artefact the clinician signs. The **note is ratified content** — every
non-transcript line confirmed by the clinician against the exact shown wording and passed
through the checking stage (`note_check.py`) — so it, and only it, may become copyable to
Cliniko or be written into a linked Cliniko draft, and only once the clinician has
ratified it. The write's text comes from the same per-section renderer as Copy's
(`note.render_section_lines`) with the review apparatus switched off — no bullets,
provenance tags, pre-filled marks or "[includes …]" lines reach the chart.
- Transcript text is display-only (`NoTextInteraction`) and cleared on close —
  `ui/transcript.py`. It is never logged, never written outside the encrypted stores
  (the session, then — at Complete — its Past-sessions entry, under that entry's own
  key). Moving it onto the Review screen (0.4.0) changed no interaction flag: the
  left pane is the same display-only box, and the note engine's own copy of the
  transcript stays built, display-only and hidden there until 0.4.1 removes it. The
  Past sessions page shows a kept transcript only behind "Show transcript",
  also `NoTextInteraction`, and never copies it: its one Copy is "Copy saved note",
  through the same clipboard placement as the Review screen's Copy note (`ui/note.py`
  `_place_note_text`), refused with its reason when no saved note was kept, the note
  has an unresolved error, or the copy flag is off. Since 0.5.1 the page's "Try another
  style" result panel (a re-rendered or re-run note) is one more `NoTextInteraction`
  display panel and is never copied: "Copy saved note" copies only the saved note
  (rerender plan decision 0.B).
- The generated NOTE is the copyable surface — but ONLY while the recorded copy flag is on
  AND the note is fully ratified (no pending proposal, no blocking error, saved, no
  unacknowledged review warning). Until both hold, the note panel is `NoTextInteraction`
  and Copy is disabled; the guard lives in one predicate applied to both the button and
  the text-selection flags and re-checked at click time — `ui/note.py` `_copy_allowed()`
  (`_copy_ready()` and not a shadow recording; Write reads `_copy_ready()` alone)
  (`COPY_TO_CLINIKO_ENABLED` in `ui/models.py` is the recorded flag, `True` since the
  practitioner's 2026-09-27 decision; the Task-9.1 run is now a quality measurement, not an
  enablement gate — `docs/testing/shipping-gate.md`). The transcript panel is
  never copyable. Never widen copy to only-the-flag; disabling the button alone is
  insufficient because selectable text keeps native copy shortcuts. Every copy of note
  text — the Copy button, Ctrl+C / Ctrl+Insert or the panel's own right-click Copy
  over the ratified note's selection (`ui/note.py` `_NotePanel`, whose menu replaces
  Qt's), the Past sessions page's "Copy saved note", and the inline line editor's Copy
  and Cut of its selection (needing the copy flag but not ratification — the line is
  mid-edit; pilot review rounds 22–23) — also carries the registered Windows formats that keep it out of Windows
  clipboard history and cloud clipboard sync (`ui/models.py` `clipboard_mime_formats`,
  Task 8.2); they do not stop another program of the same user reading the clipboard,
  and the note stays there until something replaces it.
- No list or combo box copies its rows: every list in the app is `ui/lists.py`
  `NoCopyListWidget` and every combo box `NoCopyComboBox`, whose Copy shortcut does nothing
  (Qt's own would copy a row — a patient's name in Past sessions, Recover or Unreviewed, or a
  transcript line's first words in the Review screen's "Line:" popup — with a plain clipboard
  write). A new list or combo box uses them. The rail's entries are tool buttons and
  the Settings strip is a tab bar — neither is a list or an item view.
- Provenance is visibly distinguished in the note — transcript-derived vs
  clinician-authored vs autofill/prefill — so the clinician can see the source of every
  line at a glance (`ui/note.py` / `ui/models.py` rendering).
- Uncertainty is visible, not hidden: low-confidence words, numbers, and names render as
  `[word?]` — `ui/models.py`. The clinician must be able to see what the model was unsure
  about at a glance.
- Speaker labels render per segment alongside timestamps. Today TWO speakers only — the
  diarizer clusters VAD segments into exactly two voices, so a third person in the room
  (parent, carer, interpreter, student) is silently merged into one of the two labels and
  the clinician fixes attribution at review. Decision D-S1 (estimate the speaker count
  instead of assuming two) was decided on 2026-11-29 as measured and not built
  (`.cursor/plans/plan-third-voice.md` Task 0.9; `docs/testing/validation-harness.md`,
  "Third-voice measurement") — so this stays two-speaker today; see the retained follow-up in `AGENTS.md`.

## Tokens
Ui-refresh plan D1–D3, since 0.4.0's Phase 1. **Values live in
`desktop/src/scribe_desktop/ui/theme.py` (`LIGHT` and `DARK`); this page names roles,
never values.** Anywhere else in the package, a `#rrggbb` colour, a font weight, an
import of Qt's colour, font, palette or style classes, or a stylesheet, palette, font,
style or background setter fails `desktop/tests/test_ui_theme.py`.
- **The base.** Qt's Fusion style, a `QPalette` built from the tokens (so what Qt paints
  itself — menus, message boxes, scroll bars, disabled text — matches, the disabled
  group included) and ONE generated stylesheet (`theme.render_qss`). It is applied in
  `app.main()` on the line after the application exists — before the single-instance
  guard, so the "already running" and "cannot start" boxes are themed too — and by the
  test suite's autouse fixture; never from a screen.
- **Light and dark follow Windows.** The scheme is Windows' app mode as Qt reports it
  (dark only when Qt says dark), followed live: a change re-applies the palette and the
  stylesheet and Qt restyles every widget in place — no widget is re-created, and no
  text, enabled state or interaction flag changes. Tests choose the scheme only through
  `theme.force_scheme`, never the platform's own setting.
- **Colour roles:** `canvas` (the window), `surface` (cards, inputs, lists, menus),
  `surface_alt` (disabled fields, the progress trough), `border`, `text`, `text_muted`,
  `text_disabled`, `accent` / `accent_hover` / `on_accent` (primary buttons, selection,
  the selected tab), `focus` (the focus border), `link`, `danger`, `success`, `hover` /
  `pressed` (control states), `rec` (the rail's cue — "REC" and "PAUSED" alike),
  `indicator` (the border of every tick box and radio circle, empty or ticked — at
  3:1 or more against the window (`canvas`), the card surface (`surface`) and the
  indicator's own fill (`surface_alt`, the palette's Base) in each scheme; since the
  0.4.0 smoke fixes, Task S.1);
  `warning` and `paused` are defined in both schemes and not yet drawn. The rail's
  icons take `text_muted`, and `accent` for the lit entry, through `theme.colour` —
  the one place a token becomes Qt's colour, accepting only a value a token set holds.
- **Type:** one family list (Segoe UI Variable Text, then Segoe UI, then Arial — the
  application font) and five sizes: `size_body` (the application font), `size_caption`
  (the rail cue and the rail entries' text), `size_title` (a title label, the app
  title), `size_heading` (defined, not yet drawn), `size_reading` (a passage read
  aloud from a distance: the guided enrolment's part text, since 0.4.2). **Spacing** `space_1`–`space_5`, **radii** `radius_control` and
  `radius_card`, and the `rail_width`.
- **Emphasis is a role, never rich text.** Every message label stays `PlainText`
  (user-written text is never read as markup); its colour and weight come from
  `theme.set_role(label, role)`: `danger` (red and bold — a warning that must be read),
  `error` (red — a failed or refused line), `strong` (bold), `muted`, `title`,
  `success`, `reading` (the larger reading size, no colour or weight).
- **Button variants** (`theme.set_variant`): `primary` (Start on the Record page, Save
  note, the Clinics tab's Validate), `danger` (outlined in red: the Record page's and the
  Review screen's Discard, Delete now, Delete recording, Delete voice profile, Delete
  learned style — the Recovery page's two Discards, "Delete note and complete without
  one" and the Practitioner tab's "Delete selected" buttons keep the plain look) and `link` (flat
  and underlined, with the hand cursor — the role confirmation line's "change" on the
  Review screen). A variant changes the look only, never a button's text.
- **Cards:** every group box is a card; a plain frame becomes one through
  `theme.mark_card` (the note's proposal rows).
- **The shell's object ids** (`#rail`, `#railButton`, `#railCue`, `#header`,
  `#appTitle`, `#settingsStrip`, `#settingsTabs`) are the rail, its entries and cue,
  the header strip and its title, and the Settings strip and its tab bar
  (`ui/shell.py`; Surfaces & layout above).
- **Disabled reads as disabled.** Every control class the stylesheet colours has a
  disabled rule (buttons and their variants, inputs, lists, group-box titles, menu
  items, tabs, the progress bar, the rail buttons), and check and radio indicators get
  a size only, so Fusion still draws the tick from the palette, while the theme's style
  (`theme.IndicatorStyle`, Fusion inside it, drawn in code — no image file) strokes each
  indicator's border in `indicator`, in `text_disabled` when the control is disabled
  and in `focus` while it has keyboard focus (Fusion's own outline is a shade of the
  window colour and vanished on the dark window, so an empty consent tick could not be
  seen — the 0.4.0 smoke's F2); a disabled control's
  selected text or selected list row loses its enabled selection colours too. Every
  control that takes keyboard focus (buttons and all three variants, inputs, lists, the
  rail buttons) shows it as a border whose colour differs from its unfocused border: the
  `focus` colour, or `text` on the primary button (whose border is already the accent). Lists keep a minimum height, so a
  short window shows a usable list, never a sliver.

## Microcopy
- Plain clinical English, no jargon, no exclamation marks. Name the artefact the user
  cares about ("recording did not finish cleanly; the tail may be missing") rather than
  the internal cause (a missing store footer).
- Destructive actions are named for what they do — Complete and Discard, not OK/Cancel;
  Delete now / Confirm delete, and the confirmations' "Delete older sessions" / "Start a
  new audit record" against "Keep things as they are" (`ui/past_sessions_view.py`), and
  "Remove lines" against "Keep the whole transcript" (`ui/models.py`
  `REMOVE_TAIL_ACTION` / `REMOVE_TAIL_CANCEL`).
- Complete names where the session went, without claiming what one Complete kept (the
  screen does not know: a test-provider session keeps nothing, and a delete-note path
  never keeps the saved note): the tooltip "Verify the encrypted transcript, keep the
  transcript and notes in Past sessions (not the audio, unless it was kept for
  development under written consent; a test-provider session keeps nothing), then delete
  the session and its key - the session's audio becomes unrecoverable.", the lines
  "Session completed: transcript verified and the session key destroyed - the audio
  cannot be recovered, unless it was kept for development under written consent. Past
  sessions shows what was kept." and "Session completed without a note: transcript
  verified and the session key destroyed. Past sessions shows what was kept - never the
  saved note." (`ui/models.py` `COMPLETE_TOOLTIP` / `COMPLETE_DONE_LINE` /
  `COMPLETE_WITHOUT_NOTE_LINE`), and, when the copy's marker could not be removed after
  the key, "Completed. The Past-sessions copy will appear after the next check."
  (`COMPLETE_DEFERRED_LINE`). A Complete that ACTUALLY kept the recording (the
  controller's outcome, never the consent tick) adds "The recording was kept for
  development." (`COMPLETE_KEPT_LINE`), on the Review screen and on the Record page
  the window lands on.
- A Past-sessions line carries a date, the patient's name as the entry's label holds it
  (never under Hide names) and authored words — never an id (but for an exported
  recording's file name, below), a path or exception text (a backup's line names only
  its own file, whose name is a date, below); a
  failure names its authored reason, and an error the app did not author reads the one
  fixed reason (`past_sessions_view.failure_reason`). The retention warning is pinned
  text: "A kept transcript becomes part of your health record - under the VIC Health
  Records Act 2001, the NSW HRIP Act 2002 and the ACT Health Records (Privacy and Access)
  Act 1997, and elsewhere APP 11.2. It can be reached by an APP 12 access request or a
  subpoena. Clinic Scribe keeps it, encrypted, in this Windows login's data folder, and
  in any passphrase-protected backup you make onto a drive attached to this computer - a
  backup is never sent anywhere, and never holds a kept development recording or a
  session that still holds one. Backup or sync software, or a folder location it has
  warned about, can still copy the encrypted files. Cliniko stays the system of record. A
  kept transcript is kept for at least 7 years. If the patient was a child, it must be
  kept until they turn 25 - Clinic Scribe does not know a patient's age, so choose
  "Until I delete them" when that applies." (`RETENTION_WARNING`; its backup sentence since
  0.5.0, which before it read "keeps it, encrypted, only in this Windows login's data
  folder and makes no backup of its own"; it states the PROGRAM's
  behaviour — an encrypted copy made by other software is not prevented, only warned
  about where it can be seen; change it together with `docs/practice/`). The combo offers
  exactly "Until I delete them" and "7 years" (practitioner decision 2026-10-02). A
  settings file still holding a removed shorter setting adds the status line "Your
  earlier Past-sessions setting was shorter than 7 years, the minimum for a kept
  transcript, so past sessions are now kept for 7 years. Choose a setting below to save
  this." until a save (`RETENTION_RAISED_LINE`); a sweep refused for a window under 7
  years says "The retention setting is shorter than 7 years, so nothing was deleted by
  age." (`SWEEP_TOO_SHORT_LINE`).
- **Backup and restore (since 0.5.0; past-sessions-backup plan D10, Flows 1–3; the
  strings in `ui/past_sessions_view.py` unless named otherwise).** Counts, dates, a
  version, a channel and the backup's own file name (a date) only — never an id, a name,
  a path or exception text — and NO
  verdict: no line calls a backup complete or safe, or says whether this or any other
  backup may be kept or destroyed (decision 0.14; that rule is stated once, in the
  downtime procedure).
  - The page's "Backup" group (`BACKUP_GROUP_TITLE`) holds, one above the other, **Back
    up...** (`BACKUP_LABEL`) and **Open a backup...** (`OPEN_BACKUP_LABEL`), then the help
    line "An encrypted backup of Past sessions and the audit record, protected by a
    passphrase you choose, onto a drive attached to this computer." (`BACKUP_HELP`), then
    **Set aside sessions that cannot be opened...** (`SET_ASIDE_LABEL`), shown only while
    the list holds a session whose label cannot be read ("Cannot be read on this Windows
    account"), as "Start a new audit record" is shown only while the audit key cannot be
    read. Back up... and Open a backup... are enabled whenever the page has its store and
    audit record and no backup run of its own is open; they sit one above the other
    because side by side they overflowed the left column at the narrowest supported
    size (`test_restore_ui.py` `TestTheRowFits`).
  - The save and open dialogs ("Back up past sessions", "Open a backup";
    `BACKUP_DIALOG_TITLE`, `OPEN_BACKUP_DIALOG_TITLE`; filter "Clinic Scribe backups
    (*.csbk)") start in the last folder that still passes the location rule, else at the
    system drive's root, not Documents (a remembered Documents folder that passes the
    rule is used like any other). Back up proposes
    `ClinikoScribe-backup-<date>.csbk`, but only the chosen FOLDER is used: the app names
    the file itself, taking `-2`, `-3`... when that name, or its `.csbk.part`, exists.
  - A refused destination reads "The backup was not made: <reason> Choose a folder on a
    drive attached to this computer." (`backup_refused_line`, the reasons from
    `exclusions.py`; refused, never "back up anyway"); a folder on the data folder's own
    disk asks "A backup on this computer's own disk does not survive that disk - use it
    only until you can copy to another drive. Back up to this folder anyway?" with "Back
    up here" against "Keep things as they are" (`backup_same_disk_question`). A refused
    source reads "The backup was not opened: Copy the backup to a drive attached to this
    computer first." (`open_refused_line`), and nothing of that file is read.
  - The passphrase dialog (`ui/backup_dialog.py` `PassphraseDialog`): for Back up, "Choose
    a passphrase of at least 20 characters and enter it twice. The passphrase is never
    stored. Without it the backup cannot be opened by anyone, including you."
    (`BACKUP_PASSPHRASE_INTRO`), fields "Passphrase" and "Passphrase again", Continue
    (the default) against Cancel; for Open, "Enter the passphrase this backup was made
    with.", Open against Cancel. Its refusals clear both fields: "Enter the passphrase.",
    "The passphrase must be at least 20 characters - enter it again.", "The two
    passphrases are not the same - enter them again." (`passphrase_decision`). The fields
    echo as dots, offer no menu, drag, Copy or Cut, and are emptied on every exit.
  - While a run holds the gate the whole window but the summary dialog is disabled and the
    page says "Backing up - this can take a minute. The rest of Clinic Scribe waits until
    it is done." (`BACKUP_RUNNING`; "Opening the backup - …" `OPEN_RUNNING`, "Restoring -
    …" `RESTORE_RUNNING`). A run is refused while other work is in progress, in this
    order: a draft write in flight (the write's own line); "Finish or discard the current
    recording first."; "Review or discard the recordings on the Recovery page first.";
    "Voice enrolment is running - wait for it to finish, or Stop it, first."; "Wait for
    the current work to finish." (`ARCHIVE_*_LINE`). Closing the window during a run, or while its last worker is still ending, reads
    "A backup or restore is running - wait for it to finish before closing."
    (`ARCHIVE_CLOSE_LINE`), and Chrome's Start, Discard and Open for review read "A backup
    or restore is running - wait for it to finish." (`ui/models.py`
    `START_BACKUP_RUNNING_MESSAGE`).
  - The success line (`backup_success_line`): "Backup written: <file name> - N sessions, M
    audit rows." then "Nothing eligible was left out." ONLY when no eligible session or
    audit row was left out and nothing is unrestorable — otherwise "Left out: X
    sessions, Y audit rows." and "Cannot be restored by this version: V." (a zero part
    omitted) — then, when any, "H sessions are not in a backup because a kept recording
    or its key is still present.", and always "Keep the passphrase somewhere other than
    the drive." A failed date save adds "The backup date could not be saved - the
    reminder will not know about this backup." With nothing to back up: "Nothing to back
    up yet." Each other refusal or failure has one fixed line (`backup_failed_line`), and
    a part file that could not be confirmed removed adds "A partial backup file may
    remain on the drive."
  - The reminder (`backup_status_line`), a status line on the page, shown only once 7
    days have passed with at least one dated session kept since: "Last backup <date> - N
    sessions kept since." / "No backup date recorded - N sessions kept." (the app cannot
    tell a missing date from no backup, so it never says there is none). It never acts.
  - The summary dialog (`ui/backup_dialog.py` `SummaryDialog`, titled "Open a backup",
    parented to the window; Close the default against Restore), its lines from
    `restore_summary_lines`: "This backup opens: N sessions from <date> to <date> and M
    audit rows, made on <date> by Clinic Scribe <version> (the installed app / the
    developer build)." ("no sessions" when it holds none); "Left out when it was made: X
    sessions, Y audit rows." (omitted when both are 0); "Not in it because a kept
    recording or its key was present: H." (omitted when 0); then one line of what Restore
    would do here — "To add: A sessions, R audit rows." and, each only when not zero,
    "Already here", "Here but cannot be read", "Could not be inspected", "Deleted since:
    D (not restored).", "Older than the retention period: E (not restored).", "In progress
    or left over here", "Cannot be restored by this version", "Audit provenance to
    recover", "Audit rows already here or past their 7 years", "Audit rows different or
    unreadable"; when a session is here but cannot be read, "Restore never replaces a
    session that is here. If this Windows login can no longer open those sessions, press
    Close, then Set aside sessions that cannot be opened, and open this backup again."
    (`RESTORE_NEVER_REPLACES`); and, with Restore disabled, each reason on its own line:
    "Start a new audit record first." (`RESTORE_NEEDS_AUDIT`, only while the page offers that button; a key that cannot be opened just now has "The audit record cannot be read just now - press Close and open this backup again later.", `RESTORE_AUDIT_UNAVAILABLE`), "Choose how long past
    sessions are kept first." (`RESTORE_NEEDS_RETENTION`, which also leaves out the counts
    that depend on age). Close reads "The backup was closed. Nothing was written."
    (`OPEN_CLOSED`). A wrong passphrase and a damaged manifest share one line (any other damage reads "The backup could not be opened: the file is damaged or is not a Clinic Scribe backup."), "The backup
    could not be opened: the passphrase is not right, or the file is damaged."
  - The final report (`restore_report_line`): "Restored N sessions and R audit rows."
    then, each when not zero, "Left as they are: F." and "Not restored: X."; "The backup
    file changed while it was being restored, so the rest was not restored - open it
    again." when it did; "S sessions could not be marked in the audit record - open this
    backup and Restore again to finish."; "The backup date could not be saved."; and,
    once anything was restored, "Add the clinic keys on the Clinics tab if this is a new
    computer." — so a second Restore of a finished backup reads exactly "Restored 0
    sessions and 0 audit rows."
  - The set-aside asks one confirmation in the page's existing pattern, "Set aside the
    sessions this Windows login can no longer open? They are moved, unread, to a folder
    beside Past sessions, and nothing is deleted. Open a backup then shows how many
    sessions it can add back; a session that is in no backup stays set aside and cannot
    be read. A session that still has a recording file is not moved. Press Set aside to
    go on." (`SET_ASIDE_CONFIRM`), "Set aside" against "Keep things as they are"; then
    "Set aside N sessions that this Windows login can no longer open. Nothing was
    deleted. Open a backup to see how many sessions it can add back." (or "No session was
    set aside."), with, each when not zero, "H were not moved: a recording file is still
    present, or could not be ruled out.", "L others were left as they are: they could not
    be safely assessed." and "F could not be moved." (`set_aside_line`; each verb agrees
    with its number); its refusals "Windows could not verify a test value just now -
    nothing was moved. Try again later." and "The set-aside folder could not be made -
    nothing was moved.", and the page's list-unreadable line when the archive cannot be listed (`set_aside_failed_line`). After a Restore or a set-aside whose re-list could not read the archive, that line follows the report.
- **Try another style (since 0.5.1; rerender plan D4, D5; the strings in
  `ui/past_sessions_view.py`, `COMPARISON_*` and the `comparison_*_line` functions).** On
  screen only — nothing it shows is saved, copied, logged or written to Cliniko — and
  every line is chosen from closed values (a style's label, a stage, a cause, counts),
  never from exception text.
  - The group "Try another style" (`COMPARISON_GROUP_TITLE`) shows for an opened entry,
    under Copy saved note: a style selector (a `NoCopyComboBox` of the four styles; one
    that cannot be chosen now is disabled, its reason as its tooltip and on a line under
    the selector), then **Re-render** (`RERENDER_LABEL`; enabled when the entry has a
    saved note), **Re-run recording** (`RERUN_LABEL`; shown only for an entry holding a
    kept recording) and **Cancel** (enabled while a comparison runs), then a status
    line, then one read-only result panel shown only while it holds a result. The
    selector and both actions are disabled while a comparison runs.
  - The status line while it runs (no percentages): "Re-rendering in '<style>'…" for a
    Re-render; for a Re-run "Copying the recording…", "Finding speech…", "Transcribing:
    N parts done", "Composing the note…", then "Writing style '<style>'…".
  - The result panel's first line names the result it holds, from the result's own
    style: "Re-render in '<style>'. Not saved and cannot be copied. The saved note above
    is unchanged." or "Re-run in '<style>'. Not saved and cannot be copied. Today's
    transcription and note, with every proposed line accepted as first shown and no
    section suggestions, so your own review may differ." Then the note; for a prose style
    whose sections did not all pass, after one blank line, "Shown as Clean clinical:
    <section> (did not pass the check); <section> (could not be written)"; for a shadow
    recording's entry, the page's "(shadow recording)" last.
  - Done: "Done in S s." — for a prose style with some sections shown as their clean
    lines, "Done in S s. C of N sections are shown as Clean clinical (F did not pass the
    check, W could not be written, T too long)." (a zero count left out); when the prose
    style rendered nothing, "'<style>' could not be written: <reason> The note is shown as
    Clean clinical.", the reason one of "the language model is not installed.", "the
    language model could not be loaded (the Review screen gives the details).", "your
    learned style cannot be read; see the Practitioner tab.", "no learned style yet; add
    sample notes on the Practitioner tab." or "your learned style needs your agreement
    again on the Practitioner tab." (`COMPARISON_UNAVAILABLE`).
  - Stopped or refused: a Re-run whose speaker attribution cannot run reads, by cause,
    "Your voice is not enrolled, so no note was composed. Record your voice on the
    Practitioner tab, then re-run.", "Your voice was enrolled with an older speaker model,
    so no note was composed. Record your voice again on the Practitioner tab.", "Your
    enrolled voice cannot be read, so no note was composed. See the Practitioner tab.",
    "The speaker model is not installed, so no note was composed." or "The speaker model
    could not be loaded, so no note was composed." (`COMPARISON_NO_ATTRIBUTION`); one
    where no speech could be matched to a voice (decided 2026-11-30, "Keep app's rule
    (Recommended)"), "No speech in this recording could be matched to a voice, so no note
    was composed." (`COMPARISON_NO_CLINICIAN`); Own voice that cannot run, the style's own
    reason; any other stop, "The comparison stopped (<stage>). Nothing was kept.";
    Cancel and every other abort, "Stopped. Nothing was kept." (`COMPARISON_STOPPED`). A
    comparison is refused with "Finish or discard the current recording first." while a
    recording is live or held for review, and with the backup's own running line while a
    backup or restore runs.
  - While one runs, Delete now, Delete recording, Export recording, Back up..., Open a
    backup..., Set aside and a change of the retention setting (the shown choice kept)
    each read "Stop the comparison first" (`COMPARISON_STOP_FIRST`) and do nothing.
    Starting a recording (here or from Chrome) and leaving the entry or
    the page stop a running comparison ("Stopped. Nothing was kept.") and clear a
    finished result and its status line; choosing another style, or starting a new
    comparison, clears the previous result and its status line. Closing the window stops
    it, reads "Stopping the comparison, then closing…" (`COMPARISON_CLOSING_LINE`) and
    closes once it has stopped.
- A custody action that fails on an error the app did not author (a disk, permission or
  store error) shows one fixed reason, "an unexpected problem on this computer stopped
  it", never the error's text or type: that text can name the session's directory. The
  app's own refusals and a microphone (capture) error keep their text — a capture error
  names only a device number and the audio driver's message (`ui/models.py`
  `custody_refusal_text`, shared by Start, Pause, Resume, Finish, Save, Complete and
  Discard; draft-write round 49).
- A typed line's learning status names the trigger and the wording: "Will learn shorthand:
  '<trigger>' -> '<wording>' for <Section> when you press Save note on the Review
  screen."; a
  not-learned reason names the class ("the trigger contains a name/number/date/medication
  (<class>)", "the typed wording contains a number/date/medication (<class>)").
- A learning outcome names what was kept and what happened to the sources: "Learned
  style saved from 2 notes: 5 example sentence(s), 4 shorthand token(s). The original
  notes were kept." / "… Deleted 2 original file(s)."
- A disabled writing style names what it needs AND how to get it: "Own voice needs the
  local language model, which is not installed - run scripts/setup-models.py --only
  language-model from a normal terminal and install the prose runtime (AGENTS.md Local
  Run Steps); needs a learned style - teach the scribe your note style below first." —
  the reason, then the remedy.
- A missing or damaged model, runtime or Chrome link names the remedy for THIS build
  (installation plan Task 1.7, `install_layout.model_remedy` /
  `registration_remedy`): from a source checkout the developer script ("run
  scripts/setup-models.py[ --only <entry>] from a normal terminal" — the `--only`
  part when one model is named — "run
  scripts/register-native-host.py again from a normal terminal"); in the installed
  app "reinstall Clinic Scribe" — it never names a script the installed app does not
  have (so the installed Own-voice line above ends "… which is not installed -
  reinstall Clinic Scribe").
- The Status tab's link and protection lines (installation plan D9/D10/D6; no path is
  ever shown): "Registration: registered ✓ (per-user Chrome link)" or "(this
  computer's Chrome link)", with "; N other link(s) found, not used" when Chrome
  would pass over others; "Registration: NOT registered — <remedy>"; "Registration:
  not checked"; and in the installed app, when a per-user entry wins, a second line
  "Warning: a per-user Chrome link overrides the installed one." (`status.
  registration_lines`) — and when that per-user entry is also broken, the first line's
  remedy is "the per-user Chrome link that Chrome uses is broken, and reinstalling does
  not remove it", never "reinstall" (round 23: the installer writes HKLM only). The start-up warnings beside them include "Crash reports are
  not excluded for Clinic Scribe — <remedy>, then restart Clinic Scribe." and, in the
  installed app only, "Clinic Scribe's live recordings and logs are not marked to be
  left out of Windows backups and snapshots (a best-effort setting) — reinstall
  Clinic Scribe." / "… could not check whether …" — worded "marked to be left out",
  never "excluded from backups" (C5; `exclusions.py`).
- A developer build's Status tab (never the installed app's) adds the checkbox "Allow
  Cliniko writes from this developer build", off by default; a save that fails says
  "The developer build's write setting could not be saved; the box shows the setting
  in use." and re-reads the box from the file (`ui/main_window.py`
  `DEV_WRITES_CHECKBOX_TEXT` / `DEV_WRITES_SAVE_FAILED`). The developer build's
  extension is named "Clinic Scribe Companion (dev)" and is loaded in a separate
  Chrome profile.
- Shadow mode (pilot plan D1–D3, D13; both channels). The Status tab shows "Clinic
  Scribe version X.Y.Z" under its intended-use line and warnings, and has the
  checkbox "Shadow mode (pilot)", off by default; an unreadable setting reads as ON and says "The shadow-mode setting could
  not be read, so shadow mode is on. Untick the box to turn it off."; a failed save
  says "The shadow-mode setting could not be saved; the box shows the setting in use."
  and re-reads the box — or, when the file then cannot be read, shows the unreadable
  line instead (`ui/main_window.py` `SHADOW_MODE_*`). A recording takes the
  setting at Start and keeps it. The Record page says, above Start while the setting
  is on, "Shadow mode is on: new recordings are shadow recordings - their notes cannot
  be copied or written to Cliniko.", and for a live or queued shadow recording (one
  reopened from Unreviewed included) "This is a shadow recording: its note cannot be copied or written to
  Cliniko." — the second line stays after the setting is turned off (`ui/models.py`
  `SHADOW_SETTING_LINE` / `SHADOW_RECORDING_LINE`); the Review screen's transcript pane
  shows that same second line, under the link line, for a recovered or reopened shadow
  recording (an unreadable record counts as one). The Review screen's status strip shows
  "This is a
  shadow recording for the pilot: its note cannot be copied or written to Cliniko, and
  saving it teaches the app nothing." under the button row; Copy is disabled with the
  tooltip "This is a shadow recording for the pilot, so its note cannot be copied.",
  the note cannot be selected (so a keyboard or menu Copy has nothing to copy and
  places nothing), the line editor offers no Copy or Cut and no drag, Write says "This is a
  shadow recording for the pilot, so its note is not written to Cliniko. Write your
  own note in Cliniko as usual." (`shadow_session`, never `write_uncertain`-prefixed),
  and the learning line is "Not learned: shadow recording. Saving a shadow recording's
  note teaches the app nothing." — it names the recording's mode as the control,
  never a promise about Save. The Past sessions list marks the entry "(shadow
  recording)" and its Copy says "This was a shadow recording for the pilot, so its
  note cannot be copied. Read it as shown."
- Kept recordings (development-recordings plan, 0.3.0; D1-D10). The Status tab's
  setting "Keep recordings for development (written consent only)" carries the help
  line "Each kept recording needs the patient's written consent and the tick above
  Start; the recording stays on this computer and can be deleted on the Past sessions
  page." and, when its file cannot be read, "The keep-recordings setting could not be
  read, so no recording is kept. Tick the box again to turn it on." (and, when a change
  cannot be saved, "The keep-recordings setting could not be saved; the box shows the
  setting in use.") — the opposite polarity to shadow mode: anything unresolved keeps
  NOTHING (`ui/main_window.py` `DEVELOPMENT_*`). With the setting on, the Record page shows a second box above Start,
  "I confirm the patient has consented in writing to this recording being kept for
  developing the program" (`ui/models.py` `DEVELOPMENT_CONSENT_LABEL` and the lines
  below), never pre-ticked, hidden while
  the setting is off, read at the click and cleared by every Start (only the "still
  getting ready" refusal keeps it); the line under the ticks reads "Next recording will
  be kept for development" while it is armed and "This recording is being kept for
  development" while a kept recording runs. A tick cleared by anything but a Start that
  ran or the setting being turned off (the tick is then hidden, unannounced) — Chrome
  showing another note than the one it was armed on, or none, the link dropping (both
  only for a tick armed while Chrome showed a note: one armed with no note open is tied
  to no patient — other pages never clear it, a reported note does), a refused Start, the computer locking or
  sleeping (while that pause is available) — is NAMED, never silent: "The keep-for-development
  tick was cleared - the Cliniko note changed, the computer locked or a Start was
  refused. Tick it again before Start if the patient consented in writing."
  (`DEVELOPMENT_TICK_CLEARED_LINE`). On the Past sessions page an entry holding a kept
  recording ends "(recording kept)" (also on the unreadable row, so it can still be
  deleted); its opened entry shows the group "Recording kept for development" with
  "Recording kept for development - review due October 2027." (the month in local time,
  completion + 365 days) and, once due, "Review due." (an entry whose label cannot be
  read shows "Recording kept for development." and is never due); the status line counts
  them: "1 kept recording is due for review - delete it or note in the pilot log why it
  is kept." / "N kept recordings are due for review - delete each or note in the pilot
  log why it is kept." Either button pressed with no kept recording selected reads
  "Select a past session whose recording is kept first." **Delete recording** carries
  "Delete recording deletes the kept recording only - the transcript and notes stay. Use
  it when the patient withdraws consent for the recording, or at its review." and
  follows Delete now's two-click pattern: it becomes "Confirm delete recording" for 10
  seconds for the same entry with "Delete this recording? The transcript and notes stay.
  Use it when the patient withdraws consent for the recording, or at its review. The
  recording cannot be recovered. Press Confirm delete recording to delete it." (a
  selection change, Delete now's or Export's click, a refresh, leaving the page or the
  deadline disarms it), then "Recording deleted."; a failure reads "The recording could
  not be deleted: <reason>. The transcript and notes are unchanged - try again."
  **Export recording (WAV)** carries "Export makes one unencrypted copy of the
  recording, for labelling who is speaking. It must stay on this computer's own drive -
  delete it when you have finished."; the save dialog proposes `<session id>.wav` in
  Documents, never asks to replace a file, and only the chosen folder is used. A
  destination the app positively identifies as off this computer or outside its custody
  is REFUSED, never asked ("The recording was not exported: that folder is inside
  OneDrive, which can copy the file off this computer. Choose a folder on this
  computer's own drive." — no example folder: Documents is itself inside OneDrive on
  many computers — and likewise a network drive, the roaming profile, a removable or
  unidentified drive, Clinic Scribe's own data folder, or a folder it could not check;
  `exclusions.check_export_location` — run again on the resolved folder just before
  the file is created, so a folder that changes while the shadow question waits is
  refused with the same line); a window with no Windows layer refuses every
  export with "The recording was not exported: Clinic Scribe cannot check where a file
  would go in this window." The ONE question Export asks is for a shadow recording:
  "This was a shadow recording; the file will hold the whole consultation unencrypted.
  Export it?" — or, when the entry's label cannot be read, "Clinic Scribe cannot tell
  whether this was a shadow recording; the file will hold the whole consultation
  unencrypted. Export it?" — with "Export the recording" against "Keep things as they
  are". Success reads "Exported as <session id>.wav. The file is not encrypted - delete
  it when you have finished labelling it."; a refusal by the store reads "The recording
  was not exported: <reason>." — naming the file it is about: "<session id>.wav is
  already in the folder you chose, and it is never replaced.", "a partial export file
  <session id>.wav.part is already in the folder you chose - delete it by hand first.",
  "a partial file from an earlier export could not be removed from the folder it was
  exported to - delete <session id>.wav.part by hand first." (the earlier export's id),
  or, when the record of exports cannot be opened, "the record of earlier exports could
  not be opened - try again in a moment"; a recording that fails part-way through
  reads "the kept recording could not be read to the end, so it may be damaged - the
  transcript and notes are unaffected, and Delete recording removes it"; a partial file that could not be removed reads "The recording could not be
  exported. A partial unencrypted file <session id>.wav.part may remain in the folder
  you chose - delete it by hand now.", one an interrupted export left that the next
  start could not remove is named on the status line by its session id ("A partial
  export file <session id>.wav.part could not be removed from the folder you chose -
  delete it by hand."), a record of exports that could not be read is started again
  with "Clinic Scribe's record of recording exports could not be read and was started
  again, so a partial export file (its name ends .wav.part) may remain in a folder you
  exported to - delete it by hand.", and one that could not be opened at start-up is
  left as it is with "Clinic Scribe could not open its record of recording exports, so
  it could not check for a partial export file (its name ends .wav.part) left by an
  interrupted export - it will check again next time." (`ui/past_sessions_view.py`).
  These export lines are the one place a Past-sessions line names an id — the file can
  be found by no other name.
- The Microphone tab's hardware check reports whisper, then the prose stage
  (installation plan D11): "Prose stage (Narrative style): R of S sections, load L s
  (or model already loaded); sections W s wall, C s CPU; … per section OK|WARNING|
  FAIL", a NOTE above 5 s per section and a WARNING at 10 s or more ("They stay
  local; the Clean clinical style does not use the language model."), "Prose stage:
  not timed - <reason>" when it could not run (never an "OK"), and one verdict line
  "Hardware check: whisper medium RTF x.xx OK; prose stage y.y s per section OK". A
  slow prose stage adds "The prose writing styles are slow on this machine. They stay
  local; the Clean clinical style does not wait for them." to the warning label. Only
  timings — never text the model wrote (`benchmark.py`, `ui/microphone.py`). Run it
  with no prose rendering in flight on the Review screen: the two share the one loaded
  model, so a section's time would include the wait for the other's call and could
  read slower than the machine is (accepted, round 22).
- The installer's words (`packaging/scribe.iss`; the app never runs elevated, so
  these are the installer's own pages): a running app or Chrome refuses with "Close
  Clinic Scribe and Chrome completely, then run Setup again." plus the background-
  Chrome hint, and a check that cannot run refuses the same way; a missing or
  damaged model pack refuses with "… Nothing was changed."; the Finish page says
  "Clinic Scribe is installed." (or "updated.") with the Chrome step and "Open Clinic
  Scribe from the Start menu." — never a Launch option — or "Clinic Scribe is NOT
  completely installed." when a model copy failed (Setup then also exits 9, or 10
  when the clinic-only setting it set earlier could not be removed — never its
  success code); the clinic-only checkbox says it makes Chrome show "managed by your
  organization" and to leave it unticked on a computer you also develop on;
  uninstall ends "Your sessions, Past sessions and audit record were left in your
  Windows profile, unchanged." — no retention period is claimed there.
- A rendering in flight says what is waiting on it, not just that it is busy: "Writing
  style 'Narrative': rendering the prose now - Save note is available once the prose is
  shown."; a click on the disabled Save repeats it ("The prose is still being rendered -
  Save note is available once it is shown.").
- A fidelity fallback names what the practitioner is looking at and what to do, never
  the refused wording: "A section is shown as Clean clinical because its prose did not
  pass the fidelity check" / "Read that section as shown (its confirmed lines,
  unchanged), then acknowledge."
- The omission warning names what was said and where to look, never the words: "A side,
  negation, number, dose, name or medication someone said is not in the note" / "Check
  the transcript beside the note (a line you removed can raise this too), tick 'Show
  flagged lines only' to find them, then acknowledge." (`WARNING_COPY["high_risk_omission"]`,
  0.3.1). Its sibling for a whole line the clinician said names the line, never its
  words: "A line you said is not in the note" / "Check the transcript beside the note,
  tick 'Show flagged lines only' to find it, add it with Add line to section if it
  belongs, then acknowledge." (`WARNING_COPY["clinician_line_omitted"]`, 0.3.4). Since
  0.3.6 both hints name the widened tick, 'Show flagged or suggested lines only', and say
  nothing else new. Since 0.3.7 the sibling's hint reads "Check the transcript beside
  the note, tick 'Show flagged or suggested lines only' to find it (if it was a question,
  its answer is flagged too), add it with Add line to section if it belongs, then
  acknowledge." — approved as drafted by the practitioner on 2026-11-17 (the
  answers-follow-question plan's Task D.4); its short form in the Acknowledge-all tooltip,
  "a line you said that is not in the note (check its flagged lines)", is unchanged.
- The draft write's lines (`ui/models.py` `WRITE_LINES`, the ONE source; no id,
  patient or practitioner name, answer text or key is ever formatted into one). Each
  refusal gives its next step, and offers Copy where copying the note is the way
  forward; the wait-only and save-first lines do not. The `write_uncertain` prefix is
  added only to the lines `ui/models.py` `WRITE_UNCERTAIN_PREFIXED` names, and only
  once the record read shows an open attempt:
  - button and progress: "Write draft to Cliniko"; "Checking the note with Cliniko …";
    "Writing the draft to Cliniko …";
  - outcome: "Draft written to Cliniko. Reload the note page in Chrome; press Complete
    once you can see it there. If Cliniko says the note was updated elsewhere, choose
    Discard my changes." (`written_seen`); after that Complete, on the Record
    page, "Draft written to Cliniko and this recording is complete. Past sessions
    shows what was kept. Review and finalise the note in Cliniko." (`written_done`);
    "The write did not confirm.
    Nothing is lost - press Write again to check the note before anything is sent."
    (`unknown`);
  - before the write: "Save the note first."; "This recording is not linked to a
    Cliniko note. Copy the note instead."; "This note came from the test provider and
    cannot be written to a chart."; in a developer build only (a source checkout;
    installation plan D4), "Writing to Cliniko is off in this developer build. To
    allow it, tick "Allow Cliniko writes from this developer build" on the Status
    tab, or copy the note instead." (`dev_build_writes_off`; Write disabled; it
    follows the record's own lines, and it carries the `write_uncertain` prefix
    while an earlier attempt is open, like every Copy-inviting line); "A draft is being written to Cliniko. Wait for it
    to finish."; "A recovered recording is still being processed. Wait for it to
    finish, then write."; "A key check for this clinic is running on the Clinics tab.
    Wait for it to finish, then write."; "Cliniko is rate-limiting this clinic. Try
    again in N s."; "The write stopped on this computer before anything was sent to
    Cliniko. Copy the note, or try again." (`not_sent`);
  - the note check: "The note could not be checked with Cliniko just now (<reason>).
    Copy the note, or try again." for a cause that can pass, and "Cliniko shows that
    this note cannot take the draft (<reason>). Copy the note instead." for one that
    cannot — final, archived, another patient or practitioner (the practitioner
    confirms this wording at Task P.2);
  - the note's content: "A question in the Cliniko note holds something the app cannot
    read, so nothing was written. Copy the note instead." (`note_unreadable`); "This
    note has no content that maps to the Cliniko template, so there is nothing to
    write. Copy the note instead."; "Cliniko did not take the draft (<cause>). Copy the
    note instead.";
  - Cliniko's answer: "The note was finalised in Cliniko before the write reached it,
    so the draft was not written. Copy the note instead."; "Cliniko refused the write
    although the note is still a draft - this clinic's key may not be allowed to edit
    notes. Copy the note instead.";
  - uncertainty: "An earlier write may have reached Cliniko. Check the note there
    before copying anything." (the prefix once the record read shows an open
    attempt; also its own refusal when the note re-reads as neither written nor as
    that attempt read it); "The record of
    this recording's earlier write cannot be read, so its outcome cannot be checked.
    Look at the note in Cliniko before copying anything."; "A write to Cliniko was
    attempted for this note, so it can no longer be changed or regenerated here. Copy
    it, complete the recording or discard it." (`write_pending`).
