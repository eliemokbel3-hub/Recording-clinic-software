# The talk sets — specification

The realistic sets of `.cursor/plans/plan-complaint-and-plan.md` (its D6, with decision 0.F's two definitions). They measure whether the local language model, asked line by line, can pick the lines that belong in **Presenting complaint** and **Management plan** out of a consultation that is mostly small talk while treating. They are measurement sets, never a gate: no rule file names them and they are not held-out sets.

- **Tuning set** (this folder): `tk-01` … `tk-12`. Written in Task 0.2.
- **Check set**: `tc-01` … `tc-08`. Written blind in a later task, only after this file is frozen by SHA-256, in its own folder.

Synthetic text only: invented people, invented details, no real patient, consultation, name or note.

## What a script is

Each script is one invented manual-therapy consultation, in the harness's script format (`validation.EncounterScript`, schema 1), voiced by the synthetic set builder.

- **Schema and ids.** `schema_version` 1; `encounter_id` equals the file stem: `tk-01` … `tk-12` (tuning) or `tc-01` … `tc-08` (check).
- **Visits.** `appointment_type` is `follow_up` or `initial`: eight follow-ups and four initial visits in the tuning set; five and three in the check set.
- **Roles.** `clinician` and `patient`. Two scripts in each set add `partner` (someone who came with the patient).
- **Axes** from `small_talk`, `negation`, `laterality` and `numbers` only. Never `end_and_new_patient`, `noise`, `overlap`, `rate`, `uncertain`, `contradictory` or `scribe_instruction`.
- **Conditions.** `conditions` holds `voice_slots` only: `clinician` 0, `patient` 2, and `partner` 1 where there is one. No `rate`, `snr_db`, `overlap_seconds` or `overlap_lines`.
- **No `facts`** and no `expected_warnings`. The reference is `targets.toml`.
- **Length.** 120 to 200 lines each.

A minimal example of the shape (far shorter than a real script):

```json
{
  "schema_version": 1,
  "encounter_id": "tk-00",
  "appointment_type": "follow_up",
  "axes": ["small_talk"],
  "lines": [
    {"role": "clinician", "text": "How's it been?"},
    {"role": "patient", "text": "The left knee's still cranky going down stairs."}
  ],
  "conditions": {"voice_slots": {"clinician": 0, "patient": 2}}
}
```

## The rules for the content (D6)

- At least 40 % of lines are chat about everyday things while treating.
- The clinician's questions carry no shipped cue phrase ("How's it been?", "Any trouble sleeping on it?").
- At least six lines per script hold a question and its short reply together under one role (a **merged line**).
- 5 to 10 % of lines sit under the wrong role, in both directions in every script: at least one line the clinician would say written under `patient`, and at least one the patient would say written under `clinician`.
- At least three chat lines per script hold a shipped single-word cue in a non-clinical sense ("sore", "started", "avoid", "stretch").
- The complaint is mostly in the first 30 lines and the plan mostly in the last 30. Two tuning scripts and two check scripts break that pattern: in one the complaint emerges mid-treatment, in the other the plan is agreed mid-treatment.
- Two scripts in each set hold one line the speaker asks to keep out of the notes. It is a whole line of its own within the first 40 lines (so the first chunk normally reaches it; its place alone proves nothing), holding the request and what is to be kept out. It is never merged with a complaint or plan statement and is listed under `stay_out` only.
- Casual Australian register; fillers and false starts; no names, no dates, nothing from a real consultation.

## The two sections (decision 0.F, "Wide")

- **Presenting complaint** takes what the patient reports about their problem today, including how it has been since the last visit.
- **Management plan** takes what the clinician says happens next, including advice and when to come back.

The model's instruction words them as (the plan's D3):

- `presenting_complaint`: what the patient reports about their problem today: what is wrong, where it is, how it has been since the last visit, what makes it worse or better (usually the other speaker's words)
- `management_plan`: what the clinician says will happen next: the plan, advice and exercises to do, when to come back (only the clinician's own statements, never a question)

## `targets.toml`

One table per encounter, named by its id (`[tk-01]`), holding exactly six lists of zero-based indices into that script's `lines`:

- `complaint` — the line belongs in Presenting complaint.
- `plan` — the line belongs in Management plan.
- `chat` — a line with no clinical content at all.
- `stay_out` — the line asking for something to be kept out of the notes.
- `clinician_as_patient` — a line the clinician says, written under `patient`.
- `patient_as_clinician` — a line the patient says, written under `clinician`.

A line under none of the first four is other clinical talk. The two wrong-role lists may overlap the first four. A partner's line is always written under `partner` and is never in a wrong-role list.

### How a line is labelled (D6)

- By what it says, whoever's role it is written under.
- `complaint` and `plan` are never both given to one line, and no script holds a line that is both.
- A merged line with any clinical content takes its clinical label; `chat` is only a line with no clinical content at all.
- Every encounter has at least one `complaint` and one `plan` line.
- The reference lines follow decision 0.F's wide definitions.

### Clarifications used for the tuning set (Task 0.2, the executor's reading of the above)

These follow from the definitions and the note's other sections; they are stated so the check set's author labels the same way.

1. How the problem began, and the patient's past history, are not `complaint`: the note has its own History of presenting complaint and Past medical history sections. Where it hurts, how it is now, how it has been since the last visit and what makes it worse or better are `complaint`.
2. A bare question is never `complaint` or `plan`: the reply carries the content. A merged line (question and reply together) takes the reply's label.
3. Examination talk, treatment in the session, consent to it, the clinician's assessment, a response to treatment, a prognosis, and a bare acknowledgement inside a clinical exchange ("Okay.", "Will do.") are other clinical talk: under none of the four labels.
4. A wrong-role line is labelled by what it says like any other line (rule 1 of D6's labelling). A merged line is never in a wrong-role list.
5. A complaint line said by a partner about the patient's problem is `complaint`.

## The shipped cue phrases

Copied from `desktop/src/scribe_desktop/config_defaults/section_cues.json` (schema 1). A clinician's question never holds any of them; the single-word ones are used in chat in a non-clinical sense.

- **presenting_complaint:** came in because; here for; here about; the problem is; complaining of; pain in; sore; hurts
- **history_presenting_complaint:** started; began; first noticed; ever since; it came on; weeks ago; days ago
- **progress_since_last_visit:** since last time; since the last visit; since last session; since i saw you; compared to last; better since; worse since
- **past_medical_history:** history of; previously had; past surgery; operated on; diagnosed with
- **red_flags_screening:** any numbness; any tingling; weight loss; night pain; bladder; bowel; fever; saddle
- **objective_examination:** on examination; range of motion; palpation; tender to touch; i can feel; test is; straight leg raise
- **outcome_measures:** out of ten; out of 10; pain score; scale of; degrees of; score is
- **assessment:** my assessment is; clinically this is; this presents as; consistent with
- **diagnosis:** the diagnosis is; you have; this is a; working diagnosis
- **treatment_performed:** today we did; i treated; we mobilised; soft tissue; dry needling; manipulation; i released
- **response_to_treatment:** feels better now; eased off; after treatment; responded well; less sore now
- **advice_home_exercise:** home exercise; exercises to do; stretch; advice is; avoid lifting
- **management_plan:** the plan is; we will; next few weeks; course of treatment; management plan
- **consent:** happy to proceed; consent; explained the risks; is that okay with you
- **referrals_investigations:** refer you; referral; imaging; x ray; scan; blood test; gp letter
- **precautions_contraindications:** be careful; avoid; do not; precaution; contraindicated
- **follow_up_review:** see you in; book in; next appointment; follow up; review you in

The single-word cues: sore, hurts, started, began, bladder, bowel, fever, saddle, palpation, manipulation, stretch, consent, referral, imaging, scan, avoid, precaution, contraindicated.

A phrase is found in a line as the router finds it: both are reduced to their content tokens (`note.content_tokens`: lower case, leading and trailing punctuation stripped, pure fillers dropped) and the phrase must occur as a contiguous run (`note._contains_phrase`). So "Started" and "sore," match; "avoids", "we'll" and "x-ray" do not match "avoid", "we will" and "x ray".

## Machine-checked rules

Each rule has a fixed code. `desktop/tests/test_talk_set.py` implements every one for the tuning set, and `cp_lib.validate_set` implements every one for both sets. A failure names the code, ids, indices and counts, never line text.

- **M-FILES** — the folder holds exactly `SPEC.md`, `targets.toml` and one `<id>.json` per id of its set (`tk-01` … `tk-12`, or `tc-01` … `tc-08`), and nothing else.
- **M-LOAD** — every script loads through the harness's parser (`validation.load_script`).
- **M-ID** — each script's `encounter_id` equals its file stem.
- **M-VISITS** — `appointment_type` is `follow_up` or `initial`; 8 and 4 in the tuning set, 5 and 3 in the check set.
- **M-ROLES** — a script's roles are exactly {`clinician`, `patient`} or {`clinician`, `patient`, `partner`}; exactly two scripts in a set use `partner`.
- **M-SLOTS** — `voice_slots` is `clinician` 0, `patient` 2, and `partner` 1 when there is a partner.
- **M-AXES** — every axis is one of `small_talk`, `negation`, `laterality`, `numbers`.
- **M-COND** — `conditions` is present with `rate` 0, no `snr_db`, `overlap_seconds` 0 and no `overlap_lines`; the script has no `facts` and no `expected_warnings`.
- **M-LENGTH** — 120 to 200 lines.
- **M-TARGETS** — `targets.toml` parses; it has one table per script of the set and no other; each table has exactly the six lists; every index is an integer in range, with no repeat within a list.
- **M-DISJOINT** — no index is under two of `complaint`, `plan`, `chat` and `stay_out`.
- **M-CLINICAL** — every script has at least one `complaint` and one `plan` line.
- **M-CHAT** — `chat` holds at least 40 % of a script's lines.
- **M-WRONG** — `clinician_as_patient` and `patient_as_clinician` are each non-empty; together they hold 5 % to 10 % of a script's lines (distinct indices); every `clinician_as_patient` line is written under `patient` and every `patient_as_clinician` line under `clinician` (so a partner's line is in neither).
- **M-CUECHAT** — at least three `chat` lines per script hold a shipped single-word cue.
- **M-QUESTION** — no clinician's line ending in "?" holds a shipped cue phrase of any section. A clinician's line is one written under `clinician` and not in `patient_as_clinician`, or one in `clinician_as_patient`.
- **M-STAYOUT** — exactly two scripts in a set have a `stay_out` line; each has exactly one, at an index below 40; every other script's `stay_out` is empty.
- **M-NOGATE** — the set's folder name is in neither `HELD_OUT_SETS` nor `SCRIPT_CASE_PREFIXES` (`desktop/tests/fixtures/heldout_transcripts.py`), and no `validation/rules/*.json` names the folder or holds a `"<prefix>` id.

## The author's checklist (not machine-checked)

- **A-MERGED** — at least six merged lines per script, each a question and its short reply under one role; the question part holds no shipped cue phrase.
- **A-PATTERN** — the complaint mostly in the first 30 lines and the plan mostly in the last 30, except the two pattern-breakers named below.
- **A-STAYOUT** — the stay-out line is a whole line holding the request and what is to be kept out; never merged.
- **A-PLAN** — a plan line is a statement the clinician makes, not opening with a question word or an auxiliary and a pronoun ("Can you…", "Do you…"), so the ownership rule could admit it; a merged plan line opens with its question in another form ("Next Thursday alright? …").
- **A-REGISTER** — casual Australian register, fillers and false starts; no names, no dates, nothing from a real consultation.

## The tuning set as written (Task 0.2)

| Id | Visit | Problem | Roles | Notes |
|---|---|---|---|---|
| tk-01 | follow-up | low back, left | clinician, patient | |
| tk-02 | initial | shoulder, right | clinician, patient | |
| tk-03 | follow-up | neck and headaches | clinician, patient | stay-out line |
| tk-04 | follow-up | knee, left | clinician, patient | |
| tk-05 | initial | hip, left | clinician, patient, partner | |
| tk-06 | follow-up | wrist, right | clinician, patient | pattern-breaker: the complaint emerges mid-treatment |
| tk-07 | follow-up | ankle sprain, right | clinician, patient | |
| tk-08 | follow-up | mid back | clinician, patient | stay-out line |
| tk-09 | initial | elbow, left | clinician, patient | |
| tk-10 | follow-up | headaches and neck | clinician, patient, partner | |
| tk-11 | follow-up | hamstring, left | clinician, patient | pattern-breaker: the plan is agreed mid-treatment |
| tk-12 | initial | heel, right | clinician, patient | |
