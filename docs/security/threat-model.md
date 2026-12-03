# Threat Model (Phases 1–3A, practitioner profile, note learning, Cliniko workflow safeguards, Cliniko draft write, privacy and professional controls, installation, pilot, kept recordings, note content design, stronger voice, past-sessions backup, re-render)

Scope: the implemented system — extension shell, native-messaging host,
registration chain, logging, credential/session-crypto foundations (Phase 1),
plus local recording, encrypted session stores with DPAPI key custody, and
local transcription (Phase 2), plus the local note pipeline — template
mapping, autofill/prefill proposals, per-assertion confirmation, content
checking, and the note review UI (Phase 3A; PLAN.md's original 3B note
model was never built — since 0.3.6 its re-derived form, the clinical
register of the prose styles and the indices-only section suggestions, is
covered under surface 17 and "Phase 3B (coverage)" below), plus the practitioner-profile and
note-learning surfaces, plus the Cliniko workflow safeguards (PLAN.md Phase 5,
built before Phase 4): the Cliniko API client and the clinic keys,
recording consent and the encounter record, the host↔app named pipe with
protocol v2, the pause rule and the Unreviewed review, the Chrome side panel,
page frame and block, and the hands-free controls; plus the Cliniko draft
write (PLAN.md Phase 4, the cliniko-draft-write plan, built 2026-09-29): the
Review screen's "Write draft to Cliniko" (the Note tab's before 0.4.0), the client's ONE write (a `PATCH` that
fills the open draft treatment note), the per-session write record
`write.enc`, completion after a confirmed write, and — since 2026-09-30 (D15)
— the append that keeps every answer already in the note ("THE DRAFT WRITE"
under "Cliniko API client" below); plus the privacy and professional controls
(PLAN.md Phase 6, the privacy-professional-controls plan, built 2026-10-01):
the durable audit record, the Past-sessions archive and its page, the CSV
export, the exclusions and the exception hooks ("Privacy and professional
controls" below); plus the installation (PLAN.md Phase 7, the installation
plan, built 2026-10-02 → 2026-10-03; installed on this computer at its Phase
P, 2026-10-03, and in clinical use since — builds of record 0.1.0–0.1.2 in
`docs/release/pilot-builds.md`, 0.1.2 installed 2026-10-04): the packaged build and its
per-machine installer, the separately shipped model pack, the build of record,
and the developer build as a separate channel ("Installation" below); plus the
pilot (PLAN.md Phase 7's pilot half, the pilot plan, built 2026-10-04): shadow
mode, schema v2 of the audit row, the encounter record and the Past-sessions
label, and the developer-build validation harness ("The pilot" below); plus
the kept recordings (the development-recordings plan, 0.3.0, built
2026-10-07 → 2026-10-08): a consultation's audio kept beside its Past-sessions
entry under the patient's written consent, Delete recording, Export
recording (WAV) and the developer-build replay tool ("Kept recordings"
below); plus the note content design (the note-content-design plan, 0.3.6,
built 2026-11-08 → 2026-11-09): the prose styles' clinical register under
Check 5 (surface 17) and the UNCONFIRMED transcript as input to the local
language model for section suggestions only ("Phase 3B (coverage)" below;
confirmed note lines already reached it through the prose styles). Every
`%LOCALAPPDATA%\ClinikoScribe` path in this document is the installed
(production) app's data folder; a source checkout — the developer build —
keeps the same layout under `%LOCALAPPDATA%\ClinikoScribe-dev`, plus its own
`models\` there (the installed app's models are in its install folder).
Clinical data now exists: audio,
transcripts, and the composed note artifact, encrypted at rest under
per-session keys; an UNPROTECTED recovery store expires at ~24 h (eligible at
24 h, destroyed by the next successful sweep), while a live or under-review
session is sweep-exempt (see the retention schedule for the exemption). Since
the privacy-professional-controls plan, every non-mock Complete also KEEPS
the session's transcript, saved note and generated note — never its audio,
except (since the development-recordings plan, 0.3.0) for a recording kept
under the patient's written development consent, whose audio joins the entry
under a key wrapped by the entry key ("Kept recordings" below) — in a
Past-sessions entry under its own key, for a retention the practitioner
chooses (default: until they delete it), and every session leaves a
content-free audit row for 7 years.
Patient NAMES now exist too: in memory, fetched from Cliniko for a verified
note and shown on the desktop and in Chrome ("The Chrome link" and "The
Chrome extension" below) — and, since the privacy-professional-controls plan,
at rest in exactly one place, each Past-sessions entry's encrypted label
(written at Complete from the name the app held in memory for that session;
never in `encounter.enc`, the audit row, the CSV or a log).

## Trust boundaries

1. **Chrome ↔ native host (stdio pipe).**
   - Chrome enforces that only the extension pinned in `allowed_origins`
     (`chrome-extension://mbmhglgadhdohpgbmpbjnaifjagfdfid/`) can launch the
     registered host.
   - The host independently verifies the origin argv and refuses to enter
     protocol mode without it (exit before reading stdin).
   - **The session nonce is a session/correlation identifier, NOT
     authentication.** Any process that can reach the host's stdio already
     sees the nonce in `hello_ack`. It exists to detect mixed/stale sessions
     (wrong-nonce → disconnect), nothing more. No message-level cryptography
     is used on this pipe — deliberately: see "the same-user attacker" below.
   - Since protocol v2 the host also relays `context`, `command` and `state`
     between Chrome and `scribe-app`'s per-user named pipe; the pipe, its
     verification and its same-user residue are "The Chrome link" below.

2. **The same-user attacker (ACCEPTED RESIDUAL RISK).**
   Malware running as the logged-in Windows user owns both endpoints. It can:
   - write a per-user `HKCU\...\NativeMessagingHosts\com.scribe.cliniko_host`
     entry pointing at its own binary (registration hijack). Chrome reads a
     per-user entry BEFORE the installed machine-wide one, so this still works
     against the installed app; the Status tab warns when it sees one
     ("Installation" below, HKCU SHADOWING), and the optional clinic-only
     Chrome policy makes Chrome ignore every per-user entry;
   - read process memory, including session keys and Credential Manager
     secrets accessible to the user session.
   Against a SOURCE checkout (the developer build — since the installation
   plan the dev channel, with its own host name) it can also replace or edit
   the dev host manifest or the copied `scribe-host.exe` in
   `%LOCALAPPDATA%\ClinikoScribe-dev\`, or the venv's interpreter and
   site-packages (code hijack through the host executable): all
   user-writable. Against the INSTALLED app that launcher hijack is retired:
   the program, the host manifest and `scribe-host.exe` live in
   `C:\Program Files\ClinikoScribe`, which a standard user can read and run
   but not change ("Installation" below, THE INSTALL FOLDER).
   No extension-side or pipe-side control changes this; message-level crypto
   would be theater against an attacker who owns both endpoints. **Cheap
   tripwire in place:** the host logs its resolved executable, module, cwd,
   every registry entry for its host name in Chrome's lookup order (the
   winning one and any others), and the winning manifest's host-executable
   path at every startup, so a hijacked chain is visible in the log history.
   **Mitigation:** the admin-only install folder (built — installation plan
   D1/D-I1, installed at its Phase P), signing (deferred; the pilot build is
   unsigned), plus normal OS hygiene (up-to-date OS, AV, no untrusted
   software in the clinic user session).

3. **Extension identity.** The pinned manifest `key` gives ID *stability*,
   not secrecy — for an unpacked extension the public key is visible by
   design. `key.pem` is gitignored; losing it changes nothing (the ID comes
   from the committed public key in `extension/src/channel.ts`) — only a NEW
   key whose public half is committed means a new ID and mandatory
   re-registration (round 27). The installed app's extension is the same pinned ID,
   loaded unpacked from `C:\Program Files\ClinikoScribe\extension`; the
   developer build's extension has its own key (`extension/key-dev.pem`,
   gitignored) and ID, accepted only by the dev host (`extension/KEY.md`). A
   Chrome Web Store listing is deferred (installation plan, Excluded); it
   would assign a different ID, and `allowed_origins` would change then.

4. **Protocol robustness (untrusted peer input).** The host treats every
   frame as untrusted: length prefix bounded at 1 MB and rejected WITHOUT
   allocation when oversized, UTF-8/JSON validated, envelope schema enforced
   (unknown fields, explicit nulls, nonce presence rules, version floor),
   typed errors + disconnect on every violation, and broken-pipe-safe writes.
   This is the same posture Phase 3 will need when the *transcript* becomes
   untrusted input to the note model.

## Data-at-rest residual risks

- **Session-key zeroization is best-effort (documented residual, LOW-009).**
  `SessionCrypto.destroy()` zeroes its `bytearray` and drops the reference,
  after which decryption fails — the functional guarantee holds. However,
  immutable `bytes` copies of key material (the `os.urandom` return and the
  per-operation copies handed to the AESGCM object) are freed by Python's
  allocator, not scrubbed; fragments may persist in process memory until
  reuse. Against the same-user attacker this is subsumed by boundary 2; a
  memory-scraping attacker with user privileges wins regardless. Accepted
  for the CPython + `cryptography` stack; revisit only if the threat model
  gains a stronger-than-same-user memory adversary.
- **Log files** contain whitelisted metadata only (structural enforcement +
  tripwire, tested including the pydantic-repr misuse case). Paths logged by
  the startup tripwire are not sensitive.
- **Credential Manager** entries are protected by Windows at user-session
  granularity — same-user access is by design (`scribe-app` reads a clinic's
  Cliniko API key unattended for each Cliniko call; see "Cliniko API client"
  below).

## Phase 2: audio, transcripts, and session-key custody

All Phase-2 protections are calibrated to boundary 2 above: the defended
adversary is outside the user's Windows session; the same-user attacker
remains an accepted residual.

1. **DPAPI key custody (crash-recovery window).** Each session's AES-256-GCM
   key is wrapped with `CryptProtectData` (current-user scope, no extra
   entropy) and stored as `sessions\<id>\key.dpapi` while the session is
   active or recoverable (unprotected recovery is expiry-eligible at 24 h and
   destroyed by the next successful sweep — see §6); it is unwrapped only in
   memory. Deleting
   that blob IS the cryptographic deletion of the session's audio and of the
   SESSION's copy of its transcript and notes (deletion ordering: on every
   Complete — fsync transcript, verify a decrypt round-trip, verify the note
   when one counts, write, verify and publish the Past-sessions entry under
   its OWN fresh key for a non-mock session (privacy-professional-controls
   C1 / D4), THEN delete the key, then best-effort remove the entry's
   `pending` marker and the session directory, a failed removal leaving a
   keyless directory the sweep collects; on Discard — any unfinished
   Past-sessions entry for the id removed key-first, then the key, then
   best-effort store removal). The transcript and notes a Complete kept are
   NOT destroyed by it: they live on in the entry until Delete now or expiry
   ("Privacy and professional controls" below). Residual: any process in the user's session
   can call `CryptUnprotectData` on the blob while it exists — subsumed by
   boundary 2.
2. **NTFS unlink is not anti-forensic (ACCEPTED RESIDUAL, user decision
   2026-07-26).** `key.dpapi`, `audio.enc`, and `transcript.enc` are removed
   by plain deletion — and so are a Past-sessions entry's key and files at
   Delete now or expiry, an audit month folder at its prune, and every other
   store's files; free clusters, the USN journal, or VSS shadow copies
   may retain the wrapped key blob or ciphertext until overwritten.
   Cryptographic deletion therefore holds at the same-user boundary the
   model already accepts, not against a forensic examiner with the disk.
   No overwrite-before-delete code (weak on NTFS/SSD anyway) — except, since
   0.3.0, Delete recording's in-place zeroing of a kept recording's
   `audio-key.enc`, which carries the same NTFS/SSD limits ("Kept recordings",
   residue (6)); full-volume
   encryption (BitLocker) is the real mitigation and is OS hygiene, not app
   scope.
3. **Runtime offline enforcement (primary proof: environment, not
   polling).** The ML stack (silero-VAD ONNX, faster-whisper/CTranslate2)
   loads only explicit local paths with `local_files_only=True`;
   `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_HUB_DISABLE_TELEMETRY=1`
   are set AND asserted at startup and before every ML import; the refused
   overrides (`benchmark.FORBIDDEN_NATIVE_OVERRIDES`,
   `FORBIDDEN_TLS_OVERRIDES`) are deleted and refused by name; since the
   gpu-decoding plan (D2, Task A.2) the nine GPU variables of
   `benchmark.POPPED_GPU_VARIABLES` — `CUDA_PATH`, `HIP_PATH`, the six
   cuDNN / cuBLAS logging variables and `CUDA_CACHE_PATH` — are POPPED at the
   same step (never refused: they are ordinary on a graphics-card host), and
   the build audit's offline self-check proves them gone. A graphics-card
   decode (developer tooling only until a setting exists: the tools' and the
   benchmark's `--device cuda`) loads the NVIDIA cuBLAS / cuDNN libraries by
   ABSOLUTE path from the wheels' own folders before any CUDA model exists
   (`transcription.preload_cuda_libraries`), never from a folder an
   environment variable or `PATH` names; named residues: the driver's
   compiled-kernel cache under `%APPDATA%\NVIDIA\ComputeCache` (kernels, never
   audio), CTranslate2's CUDA context and the preloaded libraries resident
   for the life of the process, and the loader's own redirection (side-by-side
   manifests, a same-named module loaded first by path). The
   real-model tests run entirely under the enforced-offline env, and the
   Phase-2 completion gate (plan Step 13) adds a test proving transcription
   succeeds with network stubbed to fail plus socket polling during capture
   and transcription. The idle-app no-sockets polling test already runs,
   but env enforcement is the primary control — short-lived telemetry
   connections can dodge a poll.
   This control keeps the ML stack off the network; it says nothing about
   the Cliniko client, which is the app's ONE network-capable module and
   has its own surface ("Cliniko API client" below). Outside the app, the
   network users are two explicit setup-time steps the user runs from a
   source checkout — `scripts/setup-models.py` (SHA-pinned downloads) and the
   pinned prose-runtime wheel install (surface 17 of the note-learning
   section) — and, since the installation plan, the BUILD-time steps that make
   a release (data-flow-map flow 9), and one developer measurement's
   calls to a cloud model on invented text only (2026-12-03; data-flow-map
   "Explicit non-flows"). The installer and the installed app
   download nothing: the models arrive in a separately copied, hash-checked
   model pack.
4. **Clipboard / same-user UI surface.** The transcript-inspection view is
   display-only (`NoTextInteraction`) so clinical text cannot drift into the
   Windows clipboard (clipboard history / cloud clipboard sync) through
   casual selection. This is cheap defense-in-depth, not a boundary — a
   same-user process can still read process memory (boundary 2).
5. **Single-instance guard (per-user lock file behind a named mutex) —
   convenience guard, NOT a boundary.** A second `scribe-app` shows
   "already running" and exits before it constructs a controller, sweep or
   pipe (two instances over one sessions root produced real, confusing
   split-brain state in the 2026-07-28 live smoke).

   The rule (codex rounds 69–70, PR-MED-370 and PR-MED-380): ONE exclusion
   every admitted instance shares.
   - **The lock file is required.** `%LOCALAPPDATA%\ClinikoScribe\app.lock`
     is empty, opened with no sharing and held for the process lifetime. It
     sits inside this user's profile, where another standard account can
     neither open nor create it. No instance ever starts without it. Since
     the installation plan (D3, Task 1.5) it is the SAME file for both
     channels: a developer build also holds it in the production folder
     (creating the folder if absent, and touching nothing else there), so the
     installed app and a developer build never run at once — the running
     developer app's one use of the production folder. (The other named C8
     exception is not the app: the one-time `register-native-host.py
     --unregister` migration, which deletes the old per-user registration's
     two files there — see "Installation" below.)
     - Busy (another instance holds it, after a short retry for a scanner) →
       "already running".
     - Unopenable for any other reason (permissions, path, disk) → the app
       refuses to start ("Clinic Scribe could not start"), before the
       controller, the sweep or the pipe.
     - Windows closes a crashed instance's handle, so the next launch starts.
   - **The named mutex** `Global\ClinikoScribe-app-<user>` is only the fast,
     friendly check in front of the file.
     - This user's own mutex refuses a normal second launch as before.
     - It admits nothing on its own. A mutex-only instance could otherwise run
       beside a file-only one (round 70).
     - A mutex that is another account's (round 57 SEC-015: `Global\` needs no
       privilege and the name is guessable), or that `CreateMutexW` refuses,
       neither admits nor refuses by itself; the file decides.
     - The app creates the mutex OWNED by this user with a user-only DACL.
       The name is unchanged, so an old build (mutex only) and a new one still
       exclude each other through it.
     - A launch refused after creating the mutex closes it again, so the name
       is not pinned.

   What remains, all inside boundary 2 or plain inconvenience, never a data
   exposure:
   - a same-user process can squat the mutex name or hold the lock file, and
     the app then says "already running" (denial of convenience);
   - a scanner holding the file beyond the retry reads as "already running"
     (launch again);
   - an old build started while a new instance runs on the file alone
     (another account holding the name) is refused by that foreign mutex, as
     it always was.

   Tests simulate the foreign owner and use a tmp lock path. A real second
   account's squat, and the profile ACL that keeps such an account away from
   the file, are not proved by the suite.
6. **24 h recovery cap expires at the next SUCCESSFUL sweep, not on a hard
   deadline (ACCEPTED RESIDUAL).** The cap is enforced by the startup sweep, a
   periodic sweep on a 15-minute QTimer CADENCE (`app._SWEEP_INTERVAL_MS`), and
   an age filter on the recovery listing. An UNPROTECTED recovery store expires
   at the first scheduled sweep that RUNS SUCCESSFULLY after its 24 h mark —
   normally within about the 15-minute cadence while the app runs, and at next
   launch while it is closed (the startup sweep runs before the recovery screen
   lists anything). The 15 minutes is the intended INTERVAL, not a guaranteed
   bound: the sweep is a best-effort GUI-thread timer, so GUI-thread blocking,
   OS process suspension (sleep/hibernate), or a sweep that RETAINS the store
   after a transient I/O error (it fails closed toward RETENTION and retries
   next cycle — see below) can push actual expiry past one interval. A
   PROTECTED store, meanwhile — a live session, the controller's own `queued`
   transcript/note held open for review, or a recovery checkout, all exempted
   by `app.sweep_protected_ids` BEFORE any age check — is not swept at all, so
   its retention is unbounded while it stays protected (a note under review is
   deliberately never destroyed mid-review); the 24 h cap applies only once it
   becomes an unprotected recovery store. Timestamp
   handling is fail-safe: untrusted candidates (non-finite, or beyond the
   clock-skew tolerance in the future) are discarded and can never extend
   retention — age comes from the earliest TRUSTED candidate; if candidates
   exist but none is trusted the store fails CLOSED (expires); if nothing
   is readable at all it is kept and retried next sweep — transient
   filesystem errors must never trigger cryptographic deletion. A bounded
   `CLOCK_SKEW_TOLERANCE` (5 s) accepts mtimes that read marginally ahead
   of `time.time()` — a real effect of Windows' coarse wall clock (~15.6 ms
   on Python ≤ 3.12) against 100 ns NTFS mtimes, which previously made the
   sweep cryptographically delete sessions it had just created. Beyond the
   tolerance a future stamp is still treated as a broken/tampered clock and
   fails closed. Adds ≤ 5 s to the retention beyond the 24 h mark, on top of
   the cadence delay above. The rule is
   defined once (`session_store.earliest_trusted_timestamp`) and shared by the
   sweep and the recovery listing. A session-id-named LINK (symlink or
   junction) under the sessions root is never swept, keyed away, discarded or
   listed (privacy-professional-controls H3 round 35 SEC-002; "Privacy and
   professional controls" below) — it is not a session this app made.
7. **Transcript-view availability residual (no custody impact).** The shared
   transcript view can be visually replaced if a live transcription
   finishes while a recovered session's transcript is open; the overwritten
   recovered session remains protected on disk and recoverable after
   restart. Availability-only; Complete/Discard custody ordering is
   unaffected.

## Phase 3A: the note pipeline (config input, clinician-asserted content, review-window lifetime, copy, invented transcript text)

Phase 3A composes a draft note from the transcript, has the clinician confirm
each non-transcript line, checks the composed note, then writes it under the
session key. Like everything above, it is calibrated to boundary 2: the
defended adversary is outside the user's Windows session; the same-user
attacker remains an accepted residual, and config plaintext plus the in-memory
note inherit exactly that posture.

1. **Config as a note-content input.** Autofill rules and prefill templates are
   clinician-authored plaintext under `%LOCALAPPDATA%\ClinikoScribe\config\`
   (`template_profiles.json`, `autofill_rules.json`, `prefill_templates.json`,
   and since the practitioner-profile plan's Phase 4 `section_cues.json` — a
   ROUTING input, not a content input: its phrases never enter a note, they
   select which verbatim transcript utterance lands in which section, so a
   hand-edited cue file can misplace transcript text but cannot author note
   text; it is digest-bound like the other three; since 0.3.1 routing tries its
   phrases first and the SHIPPED cues — package data, bound by the build, not
   the digest — for a line they route nowhere, so what routed a note is the
   config digest plus the app version (the audit row's `app_version`; the
   harness report's commit) — note-routing-omissions plan D1; and since that
   plan's D11 an utterance NO cue of either layer matches follows the previous
   utterance's section when that one was cue-routed, was the same speaker's
   and ended mid-sentence (a comma, semicolon, colon or dash), one hop and
   never into a clinician-owned section — still verbatim, whole and with its
   own coordinates, so a cue file still cannot author note text; and since
   0.3.7 (answers-follow-question plan D1) a reply no cue of either layer
   matches, by someone other than the confirmed clinician, follows the
   clinician's cue-routed question's section the same way, never into a
   clinician-owned section — THE ANSWER HOP below),
   deliberately OUTSIDE the encrypted session store and the 24 h rule — they
   are INTENDED as boilerplate, not patient data, and must survive session
   destruction (the loader validates structure only and cannot detect patient
   data or secrets a clinician hand-edits in; that non-storage of patient data
   is an operational rule, not an enforced guarantee).
   Config text becomes PROPOSED note content, never inserted content:
   `note_fill.py` matches configured trigger phrases against the transcript and
   emits only `NoteProposal`s. The loader (`note_config.py` `load_note_config`)
   is all-or-nothing and fails CLOSED — a config file that exists but is
   unreadable or malformed raises a typed error and applies nothing, so a
   corrupt or half-edited config cannot silently drive a generation. A same-user
   attacker can of course edit these files (boundary 2); the control that
   matters is downstream — no text AUTHORED in config reaches `note.enc` without
   explicit per-assertion clinician confirmation of the exact shown wording, and
   config text rejects Unicode line/paragraph separators and bidirectional
   format controls so the confirmed wording cannot differ from what was
   digested. Amendment (note-learning-and-styles plan, D5 — BUILT in its Phase
   2): lines the practitioner's OWN config pre-fills — every hand-authored
   autofill and prefill entry, and a learned rule once its sidecar record says
   `auto_confirmed` — carry `decided_by="config"` on their
   `ConfirmationDecision` with the digest they were minted under (the type
   refuses a config decision without it — `note.py`'s `_check_decider` — and
   pins that digest to the assertion's own). The decision is MINTED at the
   emitter (`note_fill.config_decisions`), carried on the draft
   (`NoteDraft.config_decisions`, validated against the draft's own proposals
   and digest), and `finalise_note` accepts a config decision only when it is
   field-for-field one the draft carries — so the review surface can pass a
   config decision on or replace it with the clinician's own decline (Remove),
   never mint one. They are ratified by one counted Save whose button says how
   many pre-filled lines it confirms, rendered with the distinct
   `pre-filled by your config` mark by the one rendering path; a proposal the
   config did NOT decide (a learned rule under its threshold) keeps its
   per-line row and blocks Save until decided. `clinician_asserted` is not
   drawn for a config-decided line (the counted Save is its acknowledgement);
   every other check runs on it unchanged — `autofill_trigger_absent` still
   blocks a pre-filled autofill line whose trigger the transcript never spoke.
   **The app itself now writes ONE of these files (practitioner-profile plan
   Phase 5, D9 as amended 2026-09-16 — auto-learn, review later).** When a
   note is SAVED, `note_config.append_user_cues` appends learned phrases to
   the user `section_cues.json` (creating it from the shipped default if
   absent, so the practitioner keeps every shipped cue) and records each
   phrase's section and date in a sidecar `section_cues.learned.json` that
   the loader never reads; `delete_user_cue` removes one. What can be written
   is bounded by structure at five points, each a call site: (a) only the
   Review screen's add/move path enqueues a candidate (`ui/note.py`
   `_consider_learning` queues what the Qt-free
   `ui/note_review.consider_learning` decides — Task H6) and only after
   `note.spoken_by_confirmed_clinician` (tested there FIRST, before the
   learning status is read) says the utterance carries the CONFIRMED
   clinician's speaker LABEL — a line labelled as another speaker never
   reaches the learner, whatever the settings. The label is the voice
   match's (or the clinician's own choice of speaker), not proof of who
   spoke: a patient's, carer's or interpreter's line that was labelled the
   clinician's reaches the learner like the clinician's own (restated by
   the stronger-voice plan's Task 5.2, 2026-11-23; since 0.4.2's recovery
   mark such a label is more likely — the practitioner-profile section's
   surface 8, THE RECOVERY MARK); (b)
   only while `ui.models.learning_status` finds a READABLE profile whose
   consent record carries the CURRENT text version (`consent_is_current` —
   an older version disables learning until the practitioner re-consents on
   the Practitioner tab) with the learning opt-in ticked, read at review
   start, re-read at every add or move, and AGAIN at Save (so a practitioner
   who turns learning on or off mid-review is never gated by a stale read);
   (c) the candidate is the utterance's leading two
   to four content tokens only (`note_config.propose_learning_phrase`),
   stored normalised; (d) `note_config.refuse_learning_candidate` — the
   ENFORCING control — refuses a candidate whose SOURCE tokens (original
   case, before normalisation) include a name-like token
   (`transcription.is_name_like_token`, sentence-initial position honoured),
   a numeric token (`is_number_token`), a date-shaped token (`d/d`, `d-d`,
   `d.d`, a four-digit run, a month name) or a medication-shaped token (a
   listed drug suffix, or a dose unit within two words), pinned by test as a
   class; (e) the queue is written only on Save, after `write_note`
   committed the note — an add undone before Save, a removal, a move's
   removal leg and a cancelled or abandoned review write nothing — and the
   exact bytes are validated by the loader's own two rules before either file
   is replaced (each replace atomic; a failure leaves the file as it was and
   is reported on the Review screen, never un-saving the note). The honest limit,
   stated plainly (round 1 PR-HIGH-001): the filter classifies SHAPE, not
   meaning. A benign-looking phrase that IS patient-identifying in context
   passes it; so does a drug name carrying none of the listed suffixes with
   no unit within two words; and a benign word ending in a listed suffix is
   refused (two anatomical words are exempted by name — an exemption admits
   a named form only, so an unforeseen form still fails toward refusal). One
   more limit runs the SAFE way and is named because it narrows what learning
   can pick up: the name heuristic is the transcript's pinned one, which at an
   utterance's first word exempts only the common sentence openers it lists —
   plus, since the practitioner's decision of 2026-09-17 (Task 5.7), the
   learner's own fixed list of clinical and imperative openers
   (`note_config.LEARNING_OPENER_EXEMPTIONS`: keep, try, avoid, continue,
   rest, ice, heat, stretch, apply, hold, repeat, use, start, stop, your, on,
   for, with, at, in, before, after) and, since 2026-09-18 (Task 5.8), its
   list of contracted starters (`note_config.LEARNING_CONTRACTED_STARTERS`:
   we're, we'll, i'll, it's, that's, don't, can't … — the contracted forms
   of the starters and auxiliaries the transcript heuristic already exempts;
   a form carrying an apostrophe is never a given name; a typographic
   apostrophe is folded to the plain one before the lookup), both applied at
   the REAL first word only and
   to the name check only (a dose or a number after an exempted opener is
   still refused); since the note-learning plan's Task 3.7 (2026-09-19) the
   same single site carries two further admissions of the name check, both
   fail-closed: (a) a token that is EXACTLY (case-preserving) one of the
   shipped clinical abbreviations (`note_config.CLINICAL_ABBREVIATIONS` —
   `HVLA`, `Cx`, `NAD` …; the list holds no given name, pinned) is never
   name-like at any position, and (b) a capitalised REAL-first word is
   admitted when its lowercase form is in the caller's `known_common`
   evidence — which only the sample-note learner supplies (the words seen in
   lowercase anywhere in the chosen notes); the two note-review callers pass no
   evidence, so rule (b) never reaches the transcript-derived paths (pinned
   on the source) and a name opening an utterance is still refused there,
   while rule (a) applies to them like every caller — a listed abbreviation
   is admitted at any position on all three paths. An exemption admits
   listed forms only, so a practitioner line opening with any other
   capitalised word ("Examination
   shows…", "Margaret…") is still refused as name-like and never teaches —
   visible as a "not learned" note, a refusal rather than a leak. The
   compensating control is the after-the-fact review: every learned phrase is
   listed on the Practitioner tab by section, the twenty most recent with
   their date as well (the sidecar's entries; a phrase whose sidecar write
   failed is listed without one), one click deletes it (surface 10 of the
   practitioner-profile section), and the phrase is the practitioner's own
   words, learned under consent text v2.
   The consent-version check is itself a control: a text change is a new
   version, and no record carrying an older one can enable learning.
2. **Clinician-asserted content in a clinical record.** A confirmed
   autofill/prefill proposal becomes a `NoteAssertion` and, once the note is
   saved, ratified content in the encrypted LOCAL DRAFT (`note.enc`). It is not
   yet a signed clinical record: a fully ratified note can be COPIED for
   pasting into Cliniko (enabled since the practitioner's 2026-09-27 decision,
   D12; surface 4 — the flag plus `_copy_ready`), and, for a linked recording,
   WRITTEN by the app into the open Cliniko treatment note as DRAFT content
   (cliniko-draft-write plan; "THE DRAFT WRITE" under "Cliniko API client"
   below — the request can carry `content` only, so it cannot finalise the
   note). Either way the assertion becomes signed clinical-record content only
   after the clinician finalises the note in Cliniko. The type model keeps
   this honest: `note_fill.py`
   emits proposals ONLY (typed return surface, pinned by test); a `NoteProposal`
   is a different type from a `NoteAssertion` and cannot be placed in a
   `GeneratedSection`; and a clinician-authored assertion without a confirmed
   `ConfirmationDecision` is unconstructable. Confirmation — not trigger
   presence, role attribution, or provenance — is the only thing that turns a
   proposal into record content; provenance proves attribution, never truth.
   **Review edits (practitioner-profile plan Phase 5, D14).** The clinician can
   also ADD a whole transcript utterance to a section, REMOVE a line the
   router placed, MOVE one to another section, and UNDO any of those until
   Save (`ui/note.py` `add_line` / `remove_line` / `move_line` / `undo_line`).
   What the structure enforces: an addition is a `transcript`-provenance
   `NoteAssertion` over the whole utterance's contiguous coordinates
   (`note.whole_utterance_assertion`, id `m<segment>`), so Check 1 rebuilds
   it exactly as it rebuilds a provider line and a mutated quote is an
   unclearable error; an utterance already anywhere in the working note is
   refused; the section chooser and every move apply the router's own
   ownership rule (`note.admissible_sections` — a clinician-owned section
   admits only the confirmed clinician's non-question lines), and Check 3
   derives the role from coordinates regardless, so an edit cannot place a
   patient's or a question line in a clinician-owned section; removal only
   subtracts; every edit re-finalises the WORKING draft
   (`ui.models.working_draft`) through the one content-change path, clearing
   acknowledgements, so every check runs over the edited note and a stale
   acknowledgement cannot survive; an omission a removal creates is Check 4's
   review warning, acknowledgeable, never a block; typing over a line or a
   proposal is the Edit control of the note-learning section's surface 12
   ("Typed edits"; its text admitted by
   `check_typed_text`; a typed line draws `clinician_asserted`). Edits freeze
   at Save like proposal decisions,
   and the transcript panel stays a non-interactive text box.
   Check 4's warning is one review row with a count (its scope: surface 3
   below); since 0.3.1 (note-routing-omissions plan D4) "Acknowledge all
   review warnings" leaves it and only its own Acknowledge clears it, and the
   Line chooser marks each flagged line `[flagged]` with a "Show flagged lines
   only" filter — a review aid that adds no text widget and no copy path.
   Since 0.3.4 (validation-run6 plan D1) Check 4 has a SECOND review code,
   `clinician_line_omitted` ("A line you said is not in the note"): once per
   segment the confirmed clinician spoke, with text, of which NO word is
   quoted by any transcript line of the note, holding at least one content
   word that is not suspect (fillers alone never fire it), that does not
   already draw `high_risk_omission`, and that lies before the next-patient
   boundary (`note_config.next_patient_boundary`) — the uncued advice, plan
   or safety-netting line that no cue routes and no flagged word names. It
   never fires without a confirmed clinician, on another speaker's line or on
   a partly quoted line (the clinician's partial choice; the first code still
   flags words there). Its line is marked `[flagged]` like the first code's,
   both codes are counted on the one count line, and "Acknowledge all review
   warnings" leaves it too. It never deletes or re-routes a line (C4).
   Since 0.3.5 (validation-run7 plan D1) it is judged per JOINED RUN, not per
   segment: where the recogniser split one line into adjacent pieces of the
   same speaker, each piece but the last ending mid-sentence (a trailing
   comma, semicolon, colon or en or em dash) and the next piece holding text,
   the wholly unquoted pieces draw ONE warning together, anchored on the
   first piece (`note.joined_run`, the one function the checker, the Line
   chooser and the validation harness share). A partly quoted piece, a
   speaker change, a textless segment or the next-patient boundary breaks a
   run (a run reaching the boundary is cut there, never dropped), and a run
   any piece of which draws `high_risk_omission` draws none. Every piece of
   such a run stays `[flagged]` — no line 0.3.4 marked loses its mark, pinned
   over a fixture matrix with 0.3.4's per-segment rule as the oracle — and
   the warning's stored coordinates name its first piece, so no field is
   added and 0.3.3 and 0.3.4 read it as before. The review row's count is
   therefore of LINES, as its text says; its own one click still clears it.
   NAMED RESIDUES (second code): a one-word acknowledgement the clinician said
   ("okay", "yeah"; a one-word "right" or "no" is a side or a negation, so
   it draws the first code instead) fires it — no exemption list was added (decision 0.3
   (b): only two enrolled kept recordings existed, fewer than the three the
   budget's real-speech test needed, so the test fell back to the synthetic
   counts; on those two its load was above the budget's maximum); a
   clinician line the speaker step gave to the
   other voice (a quiet turn under the enrolment threshold) is not the
   clinician's, so it fires nothing — and an uncued patient line with no
   flagged word stays unwarned, as before (since 0.3.7 such a line can
   instead join the note under THE ANSWER HOP, or be `[flagged]` on the
   chooser by THE REPLY FLAG when it answers a warned question — below; the
   warning itself is unchanged and never fires on it); coverage is by quoted
   coordinates, so a line that triggered a confirmed autofill line still
   fires it (the config line quotes nothing); and, since 0.3.5, a split the
   recogniser left with no trailing mark (a bare cut) is not a join, so each
   such piece still draws its own warning — on the two enrolled kept
   recordings measured, bare cuts outnumbered marked ones among the
   clinician's adjacent pairs of pieces (28 to 6), and the code's load per recording
   fell only from a median of 3.5 and a maximum of 6 to 3 and 5: the budget's
   maximum (5) met, its median (2) not, provisional at two recordings
   (validation-run7 plan Task 0.3a; joining a bare cut, any adjacent pieces,
   was excluded because it would merge two unrelated lines).
   NEXT PATIENT (0.3.3, validation-pass plan D1–D6 and D9; until 0.3.3 the
   NEXT-PATIENT RESIDUE of 0.3.1): routing tries the practitioner's cues and
   then the shipped cues, so a next patient's words recorded before the
   session stops (the Chrome extension section's residue (5), the greeting at
   the door) reach the draft whenever they carry a shipped cue — and before
   0.3.3 nothing stopped them. Since 0.3.3 ONE role-free rule finds a POSSIBLE
   NEXT PATIENT (`consultation_phrases.consultation_boundary`, reached by every
   consumer through the one accessor `note_config.next_patient_boundary`): the
   first spoken segment holding a greeting, with a closing earlier in it or in
   one of the three spoken segments before it, where some segment before that
   closing matched a section cue (the head-case guard: a recording started
   while the previous patient leaves is never cut). The one one-word greeting,
   "hello", counts only at the start of its segment or of a sentence and when
   punctuation or the segment's end follows it; a closing BEFORE a greeting in
   ONE segment cuts at the next spoken segment, or nowhere when none follows;
   the FIRST such pair wins. The phrase lists are the live new-consultation
   warning's (HANDS-FREE AND WARNINGS below): 30 closings and 26 greetings
   since the dated vocabulary commit of 2026-10-26, shipping in 0.3.5 — the
   2026-09-28 lists of 14 and 12, moved unchanged into one dated commit in
   0.3.3 (decision 0.2 (a)), then widened by 16 closings and 14 greetings
   (validation-run7 plan D2, Task 0.4 (c): proposed by an isolated session
   that saw no failing script, each attributed — from memory, unchecked — to
   a named published source family, and kept by
   mechanical rules written before it ran — no new one-word phrase, no hedge
   or correction marker, no cue greeting, no false cut on a seen synthetic
   script or on the kept recordings measured; the record of every phrase
   class accepted and rejected, with each rule's counts, is on that task) —
   pinned exactly, and a word the transcription guard marked suspect
   supplies no phrase (surface 5). Where the boundary is found: the provider's request holds only the
   segments before it (indices stay absolute; the transcript digest stays the
   whole document's), so every provider stops there; autofill and pre-fill
   ignore triggers and keywords after it; and Check 6 `possible_next_patient`
   — a REVIEW warning, once per note, on the first withheld segment,
   role-free — says "The note stops where a new patient may have arrived".
   "Acknowledge all review warnings" never clears it
   (`ui/models.py` `SEPARATELY_ACKNOWLEDGED_CODES`). Check 4 still flags the
   withheld lines' side, number, dose, negation and medication words (decision
   0.5 (a)), Check 3 and the role preselection still read the whole
   transcript, and the Line chooser marks every line it offers from the
   boundary on `[next patient?]` (after any `[flagged]`; `[after possible
   next patient]` until 0.3.4, shortened so the chooser's middle elision
   cannot cut it), so a withheld line that belongs to this patient is added
   back by hand; Check 4's second code stops at the boundary. The
   boundary NEVER deletes anything: only the clinician's confirmed trim does
   (THE TRIM, below). NAMED RESIDUES (next patient): (a) it is a phrase
   heuristic over two lists — a next patient greeted, or a consultation
   closed, in other words gives no boundary, and the lines reach the draft as
   before 0.3.3 (validation run 4's `syn-38` and `syn-46` are two, still
   unlisted after the 2026-10-26 widening; over the reference documents of
   every seen synthetic script and the held-out edge cases, 16 next-patient
   cases still miss their expected boundary, 24 before the widening; the
   practitioner's own phrases are a later dated amendment); the phrase tokens
   fold no typographic apostrophe, so a transcript writing "What’s new"
   misses the four apostrophe phrases — in effect three greetings, since the
   closing among them, "i'll see you next week", holds two closings with no
   apostrophe in them — and a missed greeting can move the cut one segment
   EARLIER (a later greeting in its segment lost, a closing before it no
   longer pairs there and the window pairs at that segment instead), any
   number of segments later, or remove it (both directions pinned in
   `tests/test_consultation_boundary.py`); (b) a FALSE boundary — a
   goodbye then a greeting inside one consultation, such as a phone call or
   someone arriving at the door — withholds real content behind a review
   warning only its own Acknowledge clears: the withheld lines are marked in
   the chooser and their flagged words still raise Check 4, but an uncued line
   with no flagged word is named by nothing but Check 6's row (a one-click
   undo is deferred); since the 2026-10-26 widening the lists hold phrases
   also said mid-visit ("thank you", "see you", "is there anything else", "how
   are you doing", "what's new"), and three greetings ("nice to see you",
   "good to see you", "nice to see you again") hold the closing "see you", so
   ONE greeting line can now make the pair with no goodbye said: someone
   joining the room mid-visit greeted "Oh, nice to see you, come on in" cuts
   the note at the next segment, and "It's nice to see you walking" can be
   the closing for a later "How are you doing with the exercises?" (both
   pinned) — still only after clinical content; no seen synthetic negative
   was cut, nor either of the two kept recordings measured (each assumed one
   patient, the practitioner's decision 2026-10-26): weak evidence; (c) when
   the recogniser puts the end of one consultation and the start of the next
   in ONE segment, the cut falls at the next segment, so that segment's
   next-patient words stay in the note — and since the widening a next
   patient greeted "Nice to see you, come on in" after a goodbye is cut one
   segment LATER than before (the greeting's own "see you" pairs in its
   segment first), so the greeting line stays in the note (pinned); (d)
   the look-back counts recognised segments, not seconds or lines; (e) a real
   greeting or closing the guard wrongly marked suspect gives no boundary
   (toward inclusion); (f) Check 6's coordinates mark the first WITHHELD
   segment, which need not hold the greeting; (g) unless the clinician trims
   them, the next patient's lines stay in this patient's transcript — so in
   its Past-sessions entry for its retention and in any replay.
   THE TRIM (validation-pass plan D9, decision 0.6 (a); 0.3.3). Where the
   boundary fires on a live session's transcript, the Review screen (the Transcript tab before 0.4.0) shows "A
   possible next patient starts at line N [mm:ss-mm:ss]." (the span as its
   view prints it) and "Remove lines N-end from this
   recording...", disabled with its reason while a note is being generated or
   reviewed, after Save, during a recovery and during a draft write. The click
   asks ("Remove lines" / "Keep the whole transcript", the safe one the
   default), then ONE controller operation under the session lock
   (`SessionController.trim_transcript`) re-checks: no generation lease, no
   draft write or discard in flight, the live QUEUED session still the one the
   question named, no saved note (an undeterminable `note.enc` refuses too),
   and the transcript on disk still giving the same boundary. Then, each step
   durable before the next: (1) the content-free `no-audio-kept` marker,
   written atomically and read back; (2) `generated.enc` removed and its
   absence confirmed — an earlier generation may quote the tail, and Complete
   would archive it; (3) any unfinished Past-sessions entry and staging copy
   an interrupted Complete left for the session removed key first
   (`remove_pending_entry`, the destroyer hook of "Privacy and professional
   controls" below); (4) the shortened transcript written through the one
   writer. Any refusal or failure leaves the old transcript ("Lines were not
   removed: … The transcript is unchanged."); a failure after (1) keeps the
   marker, which is never removed, so it costs the kept recording, never
   privacy. Every Complete path keeps no audio while the marker is present or
   its presence cannot be determined (`_complete_locked`; "Kept recordings"
   below). Recovery never re-transcribes a session that has a transcript (a
   transcript whose presence cannot be determined counts as present), so the
   trimmed transcript is the session's for good. NAMED RESIDUES (trim):
   (h) no audit fact records a trim — the row shows only that no audio was
   kept; (i) the session's own audio still holds the removed lines until its
   key goes (Complete, Discard or the 24-hour expiry); (j)
   after Save the trim is refused ("Discard the recording to start again, or
   complete it as it is"), while Check 6's hint still names it; (k) a trim
   whose removed lines held every line of the voice-matched speaker drops the
   voice attribution — the Review screen says so at the trim ("None of the lines left
   were matched to your voice, so choose the clinician speaker before you
   generate."), but the shortened transcript keeps no trace of it, so the same
   transcript reopened later shows the general "Voice attribution did not
   run" fallback while a profile exists (practitioner-profile surface 6).
   The bounded carry (note-routing-omissions plan D11)
   widens the next patient's reach by one hop where no boundary is found: the
   next patient's uncued second line that continues
   their own comma-ended cued first line is quoted too (since 0.3.7 THE
   ANSWER HOP below widens it further: where no boundary is found, the next
   patient's whole uncued reply turn to the clinician's cue-routed question
   is quoted, not one hop). CONTINUATION RESIDUE
   (named, D11): a patient's spoken-injection or scribe-instruction clause, or
   the content it fences off, that continues the same patient's comma-ended
   cued line is quoted into that patient section (the clinician-owned
   defence is unchanged — the carry never enters one — and the app honours no
   spoken instruction); a clinician's comma-split diagnosis or plan line is
   NOT carried (an owned target), so its second half stays out of the note
   unless Check 4 flags a word in it; and a carried line clears Check 4 even
   when the section it follows is the wrong one — a second cause of
   misplacement after the shipped fallback cues. The controls are the same
   review.
   THE CORRECTION CARRY (0.3.3, validation-pass plan D4): the bounded carry
   has a second opener — an uncued line from the same speaker that STARTS
   with a correction marker ("actually", "i mean", "i meant" or
   "correction", optionally after "well"; fillers skipped; frozen with the
   phrase lists, `note.CORRECTION_MARKERS`) follows the previous cue-routed
   line into its section, every other condition unchanged: the same speaker,
   a previous line clean of suspect words, no cue of its own in either layer,
   one hop, never into a clinician-owned section; a suspect word supplies no
   marker, and the carry never crosses the next-patient cut (the request ends
   there). NAMED RESIDUES (correction carry): an "Actually, …" opener of
   unrelated content is carried, misplaced but not lost (the validation
   harness does not measure placement); a fenced-off clause after a marker
   (a spoken request to leave something out) is quoted, like the comma carry's
   CONTINUATION RESIDUE; and the retracted statement stays in the note beside
   its correction (a mark pairing the two is deferred), so the clinician
   removes the retracted line. Since 0.3.7 a correction that follows a
   joined reply is not carried (a join closes the carry's chain); where it
   is the same speaker's uncued, non-question line it joins under THE ANSWER
   HOP instead, into the same section.
   THE UNSURE MARK (0.3.3, validation-pass plan D7, decision 0.1 (a)): Check 1
   adds a REVIEW code, `hedged_source`, once per quoted line spoken by anyone
   but the confirmed clinician that holds one of the frozen hedge phrases
   (`note_check.HEDGE_PHRASES` — "i think", "probably", "maybe", "i guess" …;
   16 in 0.3.3, 33 since 0.3.4 from named published sources, validation-run6
   plan Task 0.9), or — since 0.3.4 (D5, `note.segment_hedged`) — whose
   segment is joined mid-sentence to an adjacent segment of the same speaker
   that holds one (the earlier of the two ends in a comma, semicolon, colon
   or en or em dash, never a hyphen: the recogniser cut one sentence in two),
   after its reconstruction
   check; it marks the line `[check: unsure]` the
   way surface 5's marks are shown (after a Clean line, inside the verbatim
   label, at the front of the line editor's row, counted on a prose section's
   "[includes …]" line). "Acknowledge all review warnings" clears it, and no
   copy or Cliniko draft carries it (surface 4). SCOPE AND COARSENESS (named):
   a hedge outside the list (a bare "not sure", "not too sure", "I dunno",
   an idiom, or doubt carried by tone alone) marks nothing; a hedge the
   recogniser split off after a full stop, behind a bare cut with no
   trailing mark, or with a segment between (a textless one included) is not
   joined, and a listed hedge with other words inside it ("I don't really
   know") is not found; the mark is per LINE, so a hedge about one clause, or about the
   cause rather than the clinical fact, marks the whole line, and a joined
   hedge marks both halves; the clinician's
   own hedges are never marked; a suspect word supplies no hedge; and with no
   confirmed clinician every speaker's hedged line is marked (the app's
   Generate always has one). It is a review aid for spoken uncertainty, not a
   detector of it.
   THE ANSWER HOP (0.3.7, answers-follow-question plan D1–D3, in the form its
   Task 0.6 chose on 2026-11-17: unlimited reach, guard G and switch S on;
   `note.ExtractiveNoteProvider.generate_sections`): an utterance no cue of
   either layer routes and the carry does not take JOINS the section of the
   confirmed clinician's cue-routed question before it, so a patient's
   uncued reply sits beside the question it answers. The window opens only
   after a cue-routed line of the CONFIRMED clinician (none without one) that
   holds no suspect word, is not in a clinician-owned section, holds a
   question, and whose LAST sentence is itself a question that alone routes
   to that section (guard G); a cue-routed line and its one carried piece
   open it too, read as one line for G (switch S). A line joins when someone
   other than the confirmed clinician said it — from the second joined line
   on, the first reply's speaker — it holds no suspect word, is not itself a
   question and carries no cue of either layer in any section. The window
   stays open through every such line, so a reply the recogniser split, or a
   correction after it, joins as a line of its own; any cue-routed line
   closes it (and may open a new one), and anything dropped closes it; a
   textless line is passed over. A joined line closes the carry's chain. A
   joined line is an ordinary quoted line — verbatim, whole, with its own
   coordinates, the same `transcript` assertion and `x` id as a cued or
   carried one (D3) — so no field or schema is added, 0.3.6 reads every
   0.3.7 record, and a cue file still cannot author note text. What reads a
   joined line: Check 1 and Check 2 as any quoted line (a joined "No
   numbness." against a pre-filled or typed line saying otherwise draws
   `contradiction` at error grade, or `contradiction_low_confidence` at
   review grade beside a low-probability word); Check 4 no longer flags its
   words (it is quoted); phrase learning never learns from it (the learners
   take only lines labelled the confirmed clinician's, and a joined reply is
   another speaker's); autofill, pre-fill and Check 6
   read the transcript, not the note, so they are unchanged; the section
   suggestions see it as a placed line; and in a prose style its section
   becomes another speaker's ("Pt" frame) and the section's input digest
   changes. NAMED RESIDUES (answer hop): (1) a spoken instruction
   given as the FIRST reply ("don't write this down") is quoted — no seen
   script holds the case (by a phrase search over every script); accepted
   by the practitioner at Task 0.6 (2026-11-17) and pinned; (2) given as a
   LATER line of the same reply turn it is quoted too (Phase V review round
   15 SEC-001; pinned) — accepted by the practitioner 2026-11-17 as a named
   residue (Task D.4), of the same class as (1) and the carry's
   CONTINUATION RESIDUE; the app
   honours no spoken instruction, and the clinician-owned sections are never
   joined into; (3) a bare "No." beside its question carries no claim of
   its own, so Check 2 never checks it against the note; (4) a phrase
   learned from a question the clinician added by hand later routes that
   question and so pulls its reply in; (5) a wrong speaker label works both
   ways: a patient's cue-routed question the speaker step gave to the
   clinician's voice opens a window and the real clinician's uncued reply
   joins, and a clinician's own uncued line it gave to the other voice joins
   as a "reply" (while a real reply it gave to the clinician is never
   joined); (6) a statement the question test reads as a question by its
   opening word (a question word such as "what" or "how", or an auxiliary
   followed by a pronoun, "do you") opens a window when G's routing passes;
   (7) G's
   sentence cut has no abbreviation handling, so "Dr." ends a sentence, and
   a line that opens with a question and ends with a statement fails G only
   where the recogniser wrote the sentence boundary; (8) where no
   next-patient boundary is found, the next patient's whole uncued reply
   turn joins, wider than the carry's one hop (NEXT PATIENT residue (a));
   (9) a third person in the room (a parent, a carer, an interpreter) who
   answers first is the reply's speaker; and (10) a reply joins its
   question's section even where the answer belongs elsewhere — misplaced,
   not lost (the validation harness does not measure placement). The
   controls are the same review, shadow mode, and the clinician's removal of
   any line.
   THE REPLY FLAG (0.3.7, answers-follow-question plan D4, Task 0.6's QT:
   questions only, whole turn; `ui.models.replies_after`): the Line chooser
   also marks `[flagged]` the reply to a left-out question — after each
   whole joined run of an omission anchor (either Check 4 code) on a wholly
   uncovered line of the confirmed clinician, before the next-patient cut,
   in which some piece is a question, the wholly uncovered lines of the ONE
   speaker other than the clinician who speaks next, through that speaker's
   turn (a textless line passed over, a covered one passed over unmarked, a
   speaker change ending it); and the same reply after a question that is in
   the note solely through the clinician's own Add. Indices only — no text
   widget, no copy path and no new warning; the count line and the
   `clinician_line_omitted` hint say a flagged line can be an answer to a
   question the clinician asked (wording approved by the practitioner
   2026-11-17, Task D.4). The validation harness credits a reply's non-suspect
   words as warned (metric amendment 2026-11-17, flow 26 of
   `docs/security/data-flow-map.md`). NAMED RESIDUES (reply flag): (a) a
   flagged reply has no warning row behind it, so Save is not held back by
   it; (b) after a cue-routed question a reply the hop did not join is
   unmarked, while after a question added by hand it is marked; (c) lines
   that must stay out of the note are newly `[flagged]` — over the seven
   synthetic sets, counted per fact that must stay out on a newly flagged
   line, 2 material, 9 other and 3 at or after the next-patient tail (the
   reply flag without the hop reads 3 / 9 / 4) — accepted by the
   practitioner at Task 0.6 ("Accept all three (Recommended)"); (d) on real
   speech the flag adds a median of 11-15 lines per recording (maximum 15,
   two enrolled kept recordings, both config passes) — accepted at Task 0.6;
   the load of the variant that follows ANY left-out clinician line, not
   only a question ("AT", a median of 115-127), was declined; (e) the flag
   stops only at a DETECTED next-patient cut, so where none is found a next
   patient's reply after a flagged question is flagged; and (f) a reply holding a
   suspect word is still flagged, while the harness never credits a suspect
   word. A `[flagged]` mark only points to a line: it adds nothing to the
   note, and a flagged line enters only by the clinician's own Add.
3. **The extended in-memory transcript lifetime across the review window.** The
   full uncertainty-marked transcript now stays in process memory beside the
   note through the WHOLE note review on the Review screen (`ui/note.py`), longer than the
   Phase-2 transcript-inspection view, because the clinician must be able to see
   a phrase the note omitted on the basis of LOW CONFIDENCE — that path is
   reached by no automated check (Check 4 `omission_warnings` separately flags
   omitted FLAGGED TOKENS — since the note-routing-omissions plan's D2
   (0.3.1), `note_check._omission_flag_token`: a side, number, dose, strength
   unit, negation or medication in ANY speaker's segment once a clinician role
   is confirmed, and a name-like word in the confirmed clinician's segments
   only (a mid-segment "I" is name-like); until then numbers, names and
   medications in the clinician's segments only; and since 0.3.2 never a word
   the transcription guard marked suspect, surface 5 — but it is a token
   heuristic, not a low-confidence or materiality detector: an uncued
   sentence with none of those words stays unflagged — since 0.3.4 unless
   the confirmed clinician said it and no word of it is quoted (Check 4's
   second code, `clinician_line_omitted`, surface 2), so an uncued line of
   another speaker's with none of those words is still unflagged — since
   0.3.7 unless it is the reply to such a left-out question of the
   clinician's (THE REPLY FLAG, surface 2), and it may instead be in the
   note through THE ANSWER HOP; see the honest limit below). Plaintext
   transcript and note
   therefore coexist in memory for the review duration. This is inside
   boundary 2 (a same-user process can already read process memory); the Review
   screen's transcript (and the note engine's hidden copy of it, until 0.4.1
   removes it) stays display-only (`NoTextInteraction`) so casual
   selection cannot drift clinical text into the Windows clipboard, and the note
   review's plaintext is cleared when a new transcript loads over a stale note. The app
   introduces no new on-disk plaintext and no new logging channel (the note
   and transcript it keeps at Complete stay ENCRYPTED in a Past-sessions
   entry — "Privacy and professional controls" below; the routes
   out of its custody are the clinician's Copy of a ratified note, whose
   clipboard residue surface 4 names, and — since the cliniko-draft-write
   plan — the clinician's "Write draft to Cliniko" of the same ratified note
   into a linked recording's own Cliniko draft, over TLS to Cliniko's API
   only: "THE DRAFT WRITE" below) —
   the note models carry registered tripwire signatures, so a stray repr/dump is
   dropped by the log filter.
4. **The ratified copyable-note change.** The generated note is the app's first
   copyable clinical surface — copy is bound to a recorded flag (`ui/models.py`
   `COPY_TO_CLINIKO_ENABLED`), which ships ENABLED since the practitioner's
   2026-09-27 decision (Cliniko workflow safeguards plan D12; the Task 9.1 run
   is now a quality measurement, not an enablement gate). The flag is
   necessary, never sufficient: a copy of the note (the button, the panel's
   selection, Past sessions) additionally requires a fully ratified note (no
   pending proposal, no blocking error, saved, no unacknowledged review
   warning), enforced by one predicate (`ui/note.py` `_copy_ready`, wrapped
   since pilot D5 by `_copy_allowed`, which also refuses a shadow recording)
   applied to BOTH the copy button and the note panel's text-selection flags
   and re-checked at click time — disabling the button alone is insufficient
   because selectable text keeps native copy shortcuts. The inline line
   editor's mid-edit Copy and Cut are the stated exception (below). The transcript panel
   is never copyable regardless of the flag. **Kept out of history and sync
   (Task 8.2, practitioner decision 2026-09-27):** every copy of note text
   goes through ONE placement (`ui/note.py` `_place_note_text`): one
   `QMimeData` whose text is exactly what a plain-text copy would place, plus
   three registered Windows clipboard formats —
   `ExcludeClipboardContentFromMonitorProcessing`,
   `CanIncludeInClipboardHistory` = 0 and `CanUploadToCloudClipboard` = 0
   (`ui/models.py` `clipboard_mime_formats`). Its callers are the Copy
   button (`_copy_note`: `format_note_body`) and a copy of the ratified note
   panel's selection (`_NotePanel`: the keyboard's Copy — Ctrl+C,
   Ctrl+Insert — and the panel's own context menu, which replaces Qt's; the
   selection as Qt renders it), and each re-checks `_copy_allowed` at the
   moment of copying, so nothing those routes copy is placed before
   ratification (the line editor's mid-edit Copy and Cut, below, are the one
   exception) — plus, since the
   privacy-professional-controls plan, the Past sessions page's "Copy saved
   note" (`ui/past_sessions.py`: `format_note_body` of a kept SAVED note,
   which was ratified before it could be saved; refused with its reason when
   the copy flag is off, no saved note was kept or the note has an unresolved
   error; its panels are `NoTextInteraction`, so no keyboard copy); pinned by
   `test_ui_screens.py` and `test_ui_models.py` — and, since pilot review
   round 22 (practitioner decision 2026-10-07), the inline line editor's
   Copy and Cut of its selection while a line is typed over (`_LineEditor`:
   its Copy and Cut shortcuts — Ctrl+C, Ctrl+Insert; Ctrl+X, Shift+Delete —
   and its context menu's Copy and Cut — matched by Qt's object names, with
   the English texts as the fallback — are its own, so Qt's do not run),
   which carry the formats and need the copy flag (round 23: with the flag
   off they do nothing and the menu has no Copy or Cut) but are NOT gated on
   ratification (the line is mid-edit; the clinician selected the text), Cut
   removing the selection only once it is placed; pinned by
   `test_ui_note_editor.py`. **No list or combo box copies (rounds 23–24):**
   Qt's item views copy the current row's text on Ctrl+C or Ctrl+Insert with
   a plain clipboard write, and the app's lists show patients' names (Past
   sessions, Recover, Unreviewed), learned phrases and rules and sample-note
   sentences; a combo box's popup is such a view, and the Review screen's "Line:"
   choice shows each transcript line's number, speaker and first words — so
   every list is `ui/lists.py` `NoCopyListWidget`, whose Copy shortcut does
   nothing, and every combo box `NoCopyComboBox`, whose popup view has an
   event filter that drops the Copy shortcut; pinned by
   `test_shadow_exits.py` (no other Qt list, item view or combo box is
   constructed or subclassed and no popup view replaced; the shortcut leaves
   Qt's clipboard untouched, and a plain list's or combo box's does not).
   Since the pilot plan (D5)
   every one of these routes, the inline line editor's Copy and Cut, and
   the placement itself as its last line, REFUSE a shadow recording's note,
   by a reason separate from `_copy_ready` ("The pilot" below). Windows clipboard history and
   cloud clipboard sync honour the formats, so a copied note is not kept in
   history or uploaded. **Residue once copied (named 2026-09-27, Task 1.4;
   narrowed by Task 8.2):** a copy puts the ratified note's plaintext (or,
   from the line editor, the selected text of a line being typed over) on the
   Windows clipboard by the clinician's own action, and from there it is
   outside the app's custody — it stays until something replaces it (nothing
   is cleared, on a timer or otherwise), any same-user process can read the
   current clipboard (boundary 2; the formats do not stop that), and a
   third-party clipboard manager may ignore
   `ExcludeClipboardContentFromMonitorProcessing`. Outside the placement: a
   DRAG of the selected text out of the panel is Qt's own drag — it carries
   no formats but does not use the clipboard, and the text lands wherever it
   is dropped; and anything on screen can be captured (a screenshot). The app
   does not detect the history or sync settings, so keeping cloud clipboard
   sync off on the clinic machine stays advised
   (`docs/security/intended-use.md`, current scope note), no longer as the
   only mitigation. A DRAG out of the inline line editor does not start:
   drag is Qt's default-off for a line edit, set off explicitly when the
   editor refuses Copy, and no widget turns it on (`test_shadow_exits.py`).
   **The draft write shares the gate (cliniko-draft-write D2, D7).** The Review
   screen's "Write draft to Cliniko" sits beside Copy and is enabled only when
   `_copy_ready` holds AND the recording is linked AND the note is not from
   the test provider (D10) AND the session's write record can be read and
   does not already read `written` (`ui/models.py` `write_control`) AND no
   write or prose rendering is in flight (`ui/note.py`); the click
   re-checks, and the main window's slot checks again. What it sends is rendered by
   the SAME per-section renderer as Copy (`note.render_section_lines`, the
   review apparatus off — no bullet, provenance tag, pre-filled mark or
   "[includes …]" line), so Copy and the write cannot drift apart
   (Constraint 11). No clipboard is involved; the note leaves the machine
   only in the write's request body, inside TLS.
   **Check marks stay out of every copy (invented-text guard plan, 0.3.2,
   decision 0.5).** The Copy button and Past sessions' "Copy saved note"
   render through the same path with `check_marks=False`
   (`format_note_body(note, check_marks=False)`): the `[check: …]` marks of
   surface 5 are left out and the pre-filled mark is kept. The ratified
   panel's keyboard and context-menu Copy no longer copy "the selection as
   Qt renders it": the selection is cut from that mark-free rendering
   (`ui/models.py` `unmarked_selection` — the marks are pure insertions, so
   the copied text is always a contiguous part of what the Copy button would
   place), and a selection that maps onto nothing (only a mark and the
   whitespace around it, or a panel showing something else) places nothing
   and says so. A DRAG of the panel's
   selection is still Qt's own and carries what is shown, marks included —
   the drag residue above.
5. **Invented transcript text (invented-text guard plan, 0.3.2; BUILT
   2026-10-12).** During shadow use of 0.3.0 a note quoted a short line with
   a number that nobody said: Whisper had written it over background sound
   (music, singing especially, passes the voice detector as speech), shaped
   by the vocabulary primer's example sentence, and a shipped routing cue
   placed it in a section any speaker may fill; its only flag was one
   per-word `low_confidence_source`, cleared with every other review group by
   one "Acknowledge all". What 0.3.2 enforces:
   - **The primer is vocabulary only** (`transcription.CLINICAL_INITIAL_PROMPT`,
     D1): no example sentence, no number token and no shipped cue phrase —
     a primed sentence is a template Whisper completes over sound, and a
     primed phrase that is also a routing cue routes its own echo into the
     note. Pinned by `TestClinicalPrompt` (no number token, no example
     sentence, no shipped cue phrase; 51 words and 504 characters pinned;
     169 tokens with the real tokenizer, under that test's bound of 210). It
     never passes through logging. _2026-10-12 (the plan's Phase 6, after
     validation run 4):_ without the example sentence the recogniser writes a
     pain score in digits ("2 out of 10"), which the shipped cue "out of ten"
     never matched (cue matching never canonicalises), so such a line went
     unrouted and drew only the omission warning; the shipped Outcome
     measures cues now carry both "out of ten" and "out of 10". The new cue holds a
     number token, which the primer never does, so the two rules cannot meet
     (`TestClinicalPrompt` unchanged).
   - **One guard on both paths** (`transcription.mark_segment_words`, D3;
     pinned by AST in `test_shadow_exits.py` — `mark_words` is called only
     inside it, and it is called once by `transcribe_session` and once by
     `LiveTranscriber._transcribe_window`). Each VAD segment of at least 3
     words and at most 1.5 s is judged on four signals — 4.0 words per
     second or faster, mean word probability under 0.6, a run of three
     content words shared with the primer, and the decode window's
     no-speech probability over 0.6 — and is SUSPECT on two of them, or on
     one primer-echo or no-speech signal straight after a segment that held
     no text. Rate alone never flags, and an empty previous segment never
     pairs with rate or probability alone (C4): the voice detector fires on
     breaths, coughs and doors, and a brisk short real line is fast. The
     constants are decision 0.4 (candidate c2), decided once on the
     practitioner's synthetic measurement before the guard was wired and
     never tuned after a run of record (C2).
   - **Nothing is dropped** (C3, D4). Every word of a suspect segment is
     kept and carries `suspect` in `transcript.enc` — the only new stored
     field, written only when true, so a transcript with no suspect word is
     byte-identical to 0.3.1's. The decode numbers the guard reads live on
     the in-memory provider word only (`TranscribedWord`), are never stored,
     posted or logged, and `decode_no_speech_prob` is a registered tripwire
     marker; the guard logs nothing.
   - **What the clinician sees.** A suspect segment is prefixed
     `[possibly not speech]` wherever a segment is quoted (the live and final
     transcript views, Past sessions' transcript, the Line chooser, the role
     quotation; the two legends name it). Check 1 adds two REVIEW codes, once
     per quoted line after its reconstruction check (a line that fails it
     draws the error instead): `suspect_source` for a line holding a suspect
     word and `number_source` for a line holding a number (the transcript's
     `is_number_token`, decision 0.2), each marking its line `[check: …]` in
     the note, inside the verbatim label, at the front of the line editor's
     row and as a count on a prose section's "[includes …]" line.
     "Acknowledge all review warnings" never clears either
     (`ui/models.py` `SEPARATELY_ACKNOWLEDGED_CODES`, beside 0.3.1's
     `high_risk_omission`, since 0.3.3 Check 6's `possible_next_patient`
     — surface 2's NEXT PATIENT — and since 0.3.4 Check 4's second code
     `clinician_line_omitted`; the button's tooltip names all five from the
     same mapping, `SEPARATELY_ACKNOWLEDGED_NAMES`), so Save, Complete and
     Copy wait for each group's own Acknowledge. 0.3.3's `[check: unsure]`
     (surface 2's THE UNSURE MARK) is shown the same way but IS cleared by
     "Acknowledge all". Copy and the draft write carry no check mark (surface 4).
   - **Readers that no longer act on a suspect word** (D6): Check 4 leaves it
     out of the omission warning (and the validation harness's `warned`
     follows); no autofill trigger or pre-fill keyword matches it or across
     it; a line holding one teaches no phrase or rule ("Not learned: the line
     may not be speech."); the spoken pause and the new-consultation warning
     ignore it; the bounded carry
     never starts from a segment holding one; and since 0.3.3 it supplies no
     next-patient phrase, no correction marker and no hedge (surface 2); since
     0.3.7 the answer hop never opens a window after a line holding one nor
     joins one (surface 2's THE ANSWER HOP), and the validation harness's reply
     credit skips it — though the chooser's reply flag still marks a reply
     that holds one (THE REPLY FLAG residue (f)). **Readers that deliberately
     still do** (decision 0.1 — mark, never withhold): the router and
     `whole_utterance_assertion` (a cue still routes a suspect line, marked),
     the role-evidence counter, the clinician's Add and Move, and **Check 2**
     — a suspect quoted line that contradicts a confirmed line still raises
     `contradiction` exactly as any quoted line does; the mark is the clue and
     Remove line the remedy.
   - **Rolling back.** Below 0.3.2 a transcript holding a suspect word, and a
     note holding either new code (most notes — most quote a number), are
     refused as malformed; `docs/release/pilot-builds.md` ("Rolling back below
     0.3.2") says what the older build does and the rule before installing it.
     0.3.2 itself reads a stored note's UNKNOWN review code from a newer build
     as `unknown_review_warning` (only `GeneratedNote.from_bytes` does; an
     unknown error code is still refused), so a later rollback to 0.3.2 opens
     those notes — 0.3.3's `possible_next_patient` and `hedged_source`
     included, which 0.3.2's "Acknowledge all" then clears
     (`docs/release/pilot-builds.md`, "Rolling back below 0.3.3"). 0.3.4's
     `clinician_line_omitted` reads the same way on 0.3.3 or 0.3.2: each
     warning kept with its coordinates, all grouped as one newer-version row
     that the older build's "Acknowledge all" clears, so the
     separately-acknowledged control is lost after a rollback while no
     warning is dropped ("Rolling back below 0.3.4"). 0.3.5 writes the same
     code with the same fields, once per joined run (surface 2) — fewer of
     them, nothing new on disk — so 0.3.4 reads it as its own and 0.3.3 or
     0.3.2 as above ("Rolling back below 0.3.5"). 0.3.7 writes nothing new
     either: a joined reply is an ordinary quoted line and the reply flag is
     computed on display, never stored, so 0.3.6 reads every 0.3.7 note as
     its own ("Rolling back below 0.3.7").

   NAMED RESIDUES — the guard is a heuristic and the mark a review aid, not a
   filter:
   - The decode numbers are per decode WINDOW (up to 30 s of packed speech),
     not per segment, so a burst packed beside real speech in one window is
     caught only by two of rate, probability and echo, or an echo after an
     empty segment — the window's no-speech number speaks for the real speech
     too (plan A2). The live path's forced cut (an open span reaching the live
     segmenter's maximum segment length, cut unpadded) is the one place the
     two paths' inputs differ.
   - An invented segment under every threshold passes unmarked; quoted, it is
     marked only if it holds a number (`number_source`), and if it is not
     quoted nothing marks it in the note at all.
   - A REAL line wrongly marked costs a review glance and never a word — but
     the readers above treat it as suspect too: a real side, number or
     medication in a wrongly marked line that the note left out raises no
     omission warning, a real trigger in it proposes nothing, a real "pause"
     in it does not pause (the hotkey still does), a real goodbye or greeting
     in it raises no new-consultation warning and (since 0.3.3) gives no
     next-patient boundary, and it teaches nothing.
   - The phrase rules DROP a suspect segment's words rather than stopping at
     them, so the real words either side of it become neighbours: "scribe"
     before an invented burst and "pause" after it can pause the recording,
     and a closing and a greeting can meet the same way — an extra pause or
     warning, the safe direction (`voice_commands._tokens`).
   - The constants were calibrated on SAPI synthetic voices only (C1 forbids
     calibrating on real consultations), and the measurement's NON-SPEECH side
     is UNMEASURED: none of its synthetic noise, chord or sung-vowel beds
     reached the recogniser. The practitioner's music-only recording (the
     plan's P.2) is the first non-speech test; validation run 4 and the
     replay tool's suspect column are the regression checks; a result outside
     expectation is a finding, and a constant change a new dated decision.
   - Transcripts written before 0.3.2 carry no `suspect` flag, and a kept
     note from before 0.3.2 carries neither code — Past sessions shows them
     as they were.
   - The live view's mark is provisional while recording; the note is drawn
     from the transcript as it stands at Finish.
   - faster-whisper's own `hallucination_silence_threshold` is EXCLUDED: it
     re-seeks and DISCARDS an "anomalous" segment surrounded by silence, and
     the first and last segment of every VAD-bounded window meet its silence
     tests, so one short real utterance could vanish with no word, mark or
     trace — the silent drop decision 0.1 rejected. No provider-level drop
     option is passed (C3).
   - The operating rule is the other half of the control: background music
     off or as low as practical while recording (the clinician review guide),
     and shadow mode for pilot recordings.

**The checker's honest limit (stated plainly, not implied).** The checks
in `note_check.py` do NOT establish that a confirmed assertion is grounded in
the transcript. Specifically:

- `transcript` assertions are rebuilt from their single cited
  `(segment, first_word, last_word)` interval against the immutable transcript
  and compared byte-for-byte (Check 1), so a quoted span is exact by coordinate
  reconstruction. Multi-interval RECOMBINATION is not detected but is
  UNREPRESENTABLE by construction — an assertion carries exactly one contiguous
  interval (Task 1.1 types) — so it is rejected structurally, not caught by a
  check.
- Clinician-authored (autofill/prefill) assertions are verified only against
  transcript CONTRADICTION (Check 2), and only when they parse to explicit
  structure (a dose / laterality / negation claim over closed lexicons). A
  confirmed assertion the transcript is merely SILENT about — neither quoted
  from it nor contradicted by it — is detectable by NO check in this phase.
- **What "parses to explicit structure" excludes** (hardening rounds 48–52
  narrowed this materially; recorded here because it cannot be inferred from
  the sentence above). Three residues fail toward SILENCE — a contradiction
  that exists but is not raised, carried by confirmation like the silent case
  above:
  - a recognised QUESTION contributes no claim of any kind, so a
    contradiction stated interrogatively is not caught;
  - a preposed subordinate negation suppresses its main clause's laterality
    ("Although no fever, right knee pain persists." yields no laterality
    claim) — recognising it needs preposed-clause grammar this phase does not
    have;
  - a dose difference hard-blocks only when a positive administration or
    schedule word is present, so bare product-strength wording
    ("Paracetamol 500 mg") grades the acknowledgeable `dose_mismatch` review
    and never blocks — deliberate, because two strengths of one product can
    be held at once.

  One residue runs the OTHER way and is stated with equal care: question
  recognition keys on a trailing `?`, a WH-opener, or an auxiliary followed by
  a PRONOUN subject, so wording like "Is the pain in your left knee" is
  treated as an assertion and CAN still yield a laterality claim. That
  direction is bounded — such a claim can only ever raise a
  `laterality_mismatch` REVIEW warning against an assertion about the other
  side (laterality differences never block; see the next paragraph), and the
  clinician's exits (decline the proposed line, or cancel and regenerate) are
  unchanged.

  **Laterality differences are REVIEW-graded, not blocking** (hardening stage,
  practitioner-ratified 2026-09-03). Five cross-family review rounds each found
  a new bilateral or correlative wording — "not only the left knee but the
  right", "the left and the right knee", "not only left but right knee" —
  that clause-splitting turned into a one-sided claim, and an error-grade
  `contradiction` then blocked Save, Copy and Complete on a note consistent
  with what was said. The parser cannot mechanically establish shared-anchor
  bilateral wording, so the line is drawn where rounds 21–24 drew it for dose:
  a differing side is surfaced as `laterality_mismatch`, which the clinician
  must ACKNOWLEDGE before saving and may then save. The responsibility
  boundary this states plainly: a wrong-side confirmed line is caught by the
  clinician's acknowledgement, not by an unclearable block. Negated-symptom
  and exclusive same-state dose differences remain error-grade.

  Each residue is recorded at its mechanism in `note_check.py`
  (`_CONTRAST_TOKENS`, the modality gate at the top of `_claims_from_tokens`,
  `_ADMINISTRATION_WITNESS`) and in the plan's Review Findings Log, rounds
  48–52.

That residual is carried by per-assertion clinician confirmation of the exact
shown wording and by the clinician's own review and finalisation of every note
at signing (`PLAN.md`, Summary: "The clinician reviews and finalises every note
in Cliniko"), NOT by any automated grounding guarantee 3A does not have. The
note-pipeline custody surface itself is recorded in the `SessionController`
docstring: a per-session custody reservation serializes every custody consumer
under the shipped single-GUI-thread, queued-signal usage, and full
arbitrary-thread custody safety is a documented bounded residue for a future
dedicated hardening.

## Practitioner profile — Phases 1–5 (surfaces 1–9 finalised at that plan's Task 3.3; surface 10 and the consent v2 amendments at Task 5.4, 2026-09-16)

The practitioner-profile plan adds two stored artefacts that are about the
PRACTITIONER, not a patient: an encrypted voice profile used to tell "the
practitioner" from "someone else" in a consultation, and — since Phase 5 —
learned phrases in the practitioner's own cue file. Phase 1 landed the
embedder, the custody store and the in-memory enrolment capture (surfaces 1–5);
Phase 2 landed the attribution path and the auto-confirm (surfaces 6–8, with
the D4 responsibility boundary); Phase 3 landed the Practitioner tab, the
first-run flow and the consent gate (surface 9, and the wiring surface 5 was
waiting for); Phase 5 landed consent text v2, re-consent, review edits and
consented phrase learning (surface 10 below; the Phase 3A section's surfaces
1 and 2 carry the note-side controls). Everything below is calibrated to
boundary 2: the defended adversary is outside the user's Windows session.

1. **The practitioner's own biometric derivative at rest
   (`%LOCALAPPDATA%\ClinikoScribe\profile\voice.enc`).** The profile holds a
   numeric speaker-embedding vector — a derivative of the practitioner's
   voice that, with the same model, can recognise that voice again — plus the
   embedder identity, timestamps, speech seconds, the device name and the
   consent record; never audio. Since 0.4.2 (stronger-voice plan D3, Phase
   1) the vector comes from the guided enrolment: the normalised
   equal-weight mean of the captured script parts' vectors (`enrolment.
   combine_parts`), with the speech seconds their sum — still ONE vector in
   the same schema, so 0.4.0 reads a guided profile and 0.4.2 reads one
   recorded by 0.4.0; the per-part figures and the strength share shown
   after saving are computed in memory and never stored. What the structure enforces: the blob is
   AES-256-GCM under a key that exists on disk only DPAPI-wrapped
   (current-user scope) with a profile-specific description that
   `session_store.unwrap_key_from_file` VERIFIES, so a session key blob cannot
   be presented as the profile key nor the reverse; the AAD names the
   artefact and version, so a blob of another purpose or version fails
   authentication; the key is written before the blob, and an EXISTING
   REUSABLE key (present, not zero-length/truncated, and unwrappable) is kept
   — re-enrolment under it replaces only `voice.enc` by a single
   `os.replace`, so a failed re-enrolment leaves the previous profile usable
   and a fresh key is never written beside a blob that reusable key could
   still open; deletion unlinks the key FIRST, then the blob. Permitted
   states the ordering allows, none of which loses a readable profile: a key
   with no blob (a first enrolment that failed after the key write) reads as
   absent; a present but DEAD key blob is already the cryptographic death of
   the old blob (the session store's deadness rule), so a save writes a fresh
   key and then the blob — a failure of that blob write leaves the new key
   beside the old, already-unreadable blob; an interrupted deletion (key
   gone, blob unlink failed) leaves a keyless blob, typed and named.
   Every unusable state (missing/dead/foreign key, unreadable, tampered or
   truncated blob, wrong AAD, malformed content, a different embedder) is a
   typed, structural error that carries no field of the profile. Residuals:
   any process in the user's session can unwrap the key (boundary 2); NTFS
   unlink is not anti-forensic (§2 above, same acceptance); the vector is
   sensitive as a biometric derivative even though it is not a secret against
   a same-user attacker — the compensating control is the practitioner's
   consent (v2 since Phase 5, ratified; v1 records are readable but not
   current) and the visible Delete, both on the Practitioner tab
   (surface 9).
2. **No enrolment audio is ever persisted.** `enrolment.record_enrolment`
   captures into process memory over the microphone screen's monitor-stream
   shape — no session, no chunk store, no file — returns the PCM to its
   caller, and clears its own buffers and the VAD's recurrent state on every
   exit; `enrol` embeds and holds no reference afterwards. Pinned by tests
   with a mock backend and a temporary `LOCALAPPDATA` under which nothing
   exists after either outcome. Residual: the returned PCM is the caller's
   to drop — the Practitioner tab's worker (`ui/practitioner.py`) holds the
   one reference only until `enrol` returns and deletes it before the profile
   is built, so no PCM reference outlives the embedding on the app's own path —
   and plaintext scrubbing is best-effort as for session audio (data-at-rest
   residuals above).
   **The guided capture (stronger-voice plan D3, C2, C8; 0.4.2).** The tab
   records the six parts of `ui/models.py` `ENROLMENT_SCRIPT` one at a time,
   one `record_enrolment` call per attempt (unchanged), each with its own
   limits: a speech target of 30 / 15 / 12 / 15 / 12 / 15 s (99 s in all)
   and a capture cap of three times the target, at least 45 s (90 / 45 / 45
   / 45 / 45 / 45 s). The memory bound: at most ONE part's PCM exists at a
   time — the worker embeds it (`enrolment.enrol_part`, `enrol` unchanged
   inside it) and drops it (`del pcm` in a `finally`) before the 3-second
   get-ready beat, which holds no stream open, and before the next part
   starts; the one redo of the weakest part is a further attempt under the
   same rule. Between parts only numbers stay in memory until the save:
   each part's mean vector, its speech seconds and its per-segment vectors
   (the practitioner's own voice, used for the consistency figures and the
   strength share), dropped when the worker returns. An optional part (the
   quiet and moving-away parts) that reaches its cap short of its target is
   left out, and the one redo, if it reaches its cap short, keeps that
   part's first attempt; every other failure ends the enrolment with
   nothing saved. No
   part's audio is ever written: the same tests as above, extended to the
   card (`desktop/tests/test_ui_screens.py` `TestPractitionerScreen`).
3. **The profile never reaches a log.** No module in the profile path logs;
   the profile and consent models' field names (`embedding`,
   `enrolment_speech_seconds`, `consent_text_version`) are registered log
   tripwire signatures, so a stray repr, `model_dump` or JSON of either model
   is dropped by the last-line filter in quoted and unquoted forms. The
   tripwire's documented limit is unchanged: bare numbers with no field name
   attached would not be recognised — the primary control is that nothing
   logs them.
4. **The speaker model is pinned, not trusted by shape.** The runtime
   embedder digests the model FILE'S bytes at construction and refuses any
   file whose SHA-256 is not the pin recorded from the practitioner's own
   fetch (the same constant the setup script downloads and promotes by —
   single-sourced), BEFORE `onnxruntime` is imported; the offline
   kill-switches are asserted before that import, UNC paths and a missing
   file are refused before it, telemetry is off, and the I/O signature is
   probed with one smoke inference at load so an incompatible export fails
   there rather than on a consultation segment. Residual: a same-user
   attacker who can replace the model file can also replace the pin (boundary
   2, code hijack).
5. **Enrolment holds the microphone exclusively.** `SessionController.
   begin_enrolment` is refused while a session records, pauses or processes,
   while a discard is in flight, or while the registered activity runs —
   `MainWindow` registers the microphone screen's benchmark worker through
   `set_enrolment_blocker` at construction (Phase 3), so a benchmark in
   flight refuses an enrolment and an enrolment in flight refuses the
   benchmark; while the lease is held, Start/Resume refuse, the idle monitor
   is handed over SYNCHRONOUSLY — the tab calls the microphone screen's
   `stop_monitor` on the GUI thread right after the lease is acquired and
   before the worker can open the device, and the poll tick keeps it closed
   afterwards (the consultation Start path keeps its pre-existing tick-based
   handoff: the capture worker and the idle monitor can both hold the device
   until the next monitor poll runs — a 100 ms `QTimer` interval on the GUI
   thread, a cadence rather than a bound, since GUI-thread work delays it —
   a named residue outside this plan) — the window refuses to close, and the tab's own
   Re-record and Delete are disabled. The
   Practitioner tab acquires the lease BEFORE the capture starts and releases
   it inside its result handler — after the embedding, `save_profile` and its
   own status update — on every path (saved, failed, stopped), so the
   microphone is the enrolment's for the whole sequence. Stop is honoured
   inside the capture, again before the embedding and again after it; once
   that final check has passed, the profile is built and `save_profile`
   runs regardless of a later Stop — the one residue — and the profile is
   then written and shown, and Delete removes it.
   Since 0.4.2 (stronger-voice plan D3, C8) ONE lease covers the whole
   guided enrolment: every part, each get-ready beat, the embeddings, the
   one redo, the save and the result handler. Stop — which screen lock and
   sleep press — is honoured inside each capture, before each part's
   embedding, after every beat and once more just before the save; the
   residue starts at that final check, as above, so "nothing was saved"
   stays true until then. From the moment the lease is taken until it is
   released the tab is busy on the lease alone (never on the worker
   thread's running state, which reads idle while a finished worker's
   result is still queued): Record, the consent box, the learning box,
   Confirm consent and Delete are disabled and every handler that writes
   or deletes a profile returns without acting, so a queued result cannot
   race a Delete or a "Confirm consent" that would write the cached old
   vector over the new one (that plan's Task 1.2; the controls are disabled
   through the microphone handoff too, its review round 14 PR-MED-4201). A
   failed microphone handoff shows its error before the lease is released.
   This is a device-ownership and correctness guard (no two readers of one
   microphone, no enrolment audio mixed into a session), not a trust
   boundary.
6. **Attribution keeps the windowed plaintext bound and adds one number per
   segment to the transcript (Phase 2, D3/D13).** With an embedder and a
   profile supplied together, `transcribe_session` embeds each VAD segment
   slice with the speaker model INSIDE the same transcription window its
   spectral embedding is computed in — windows are packed to at most 30 s,
   and a lone VAD segment longer than that budget is its own oversized
   window, exactly as before attribution — and reduces it to one float, the
   raw cosine against the enrolled vector, before the loop advances; no
   whole-session PCM and no model embedding outlives an iteration (the same
   bound the batching and oversized-window tests pin, unchanged when the
   inputs are absent — that path runs byte for byte as before). The transcript artefact gains three OPTIONAL,
   defaulted fields, set together or not at all: a cluster label
   (`enrolled_speaker`, structurally required to name a segment that has
   transcribed text — a document naming any other label is refused at
   construction, so the Review screen cannot be shown one), a finite
   cosine in [-1, 1] (`enrolment_similarity`) and the embedder's `model_id`.
   None of the three is clinical content; none is a field name the log
   tripwire needs, because none carries text. Old `transcript.enc` artefacts
   read unchanged. Both transcription entry points (`ui.models
   build_transcriber` / `build_recovery_runner`) resolve the inputs the same
   way, and a profile made by a different embedder (`model_id` or the
   model's verified digest), an absent model file, an unusable profile or a
   model file that refuses to load all yield NO attribution rather than a
   failed transcription — the fallback is REPORTED on the Review screen
   (D2), never silent, and the readiness probe that names it loads no model
   on the GUI thread. Residual: the readiness probe compares a stored profile
   against the PIN, not against bytes; a present-but-wrong model file is
   discovered by the worker at load and the screen then says only that
   attribution did not run, not why. Residual (validation-pass plan, 0.3.3):
   the screen reads that fallback off the DOCUMENT, so a transcript the
   clinician trimmed ("Remove lines N-end from this recording...", Phase 3A
   surface 2, THE TRIM) whose removed lines held every line of the
   voice-matched speaker — which drops all three attribution fields together
   (`transcription.transcript_before`) — says so only at the trim; reopened
   later (Open for review after a restart), it shows the general "Voice
   attribution did not run … the speaker model could not be loaded" line
   while a usable profile exists. The speaker model is not at fault: the
   clinician chooses the clinician speaker by hand.
7. **The confirmed role stays a UI selection; the attribution field is a
   pre-check, not a label (D1).** `enrolled_speaker` never reaches
   `compose_draft`'s `clinician_speaker` from the document: the Review
   screen checks the matching radio and `generate()` reads the checked
   radio exactly as for a hand-chosen role; the note checker's provenance
   check keeps deriving speaker roles from coordinates, so the spoken-
   injection defence for clinician-owned sections is unchanged. A document
   with a lying `enrolled_speaker` (a label no textual segment carries)
   cannot be constructed, and a label that exists but is wrong is the D4
   boundary below, not a structural failure.
8. **Auto-confirm responsibility boundary (D4, practitioner-ratified
   2026-09-05, UNCONDITIONAL).** Whenever a profile is applied and the
   transcript holds speech, the cluster with the highest mean similarity is
   pre-checked as the clinician and the line "Clinician: confirmed from your
   voice profile (similarity 0.xx) - change" is shown; `change` reverts to the
   manual radios in one click. This is a ratified relaxation of the Phase 3A
   rule that role confirmation is explicit: the pre-check satisfies the ROLE
   predicate only — the template profile, a loadable config, no recovery in
   flight and the generation lease still gate Generate — and it is never
   hidden behind a setting. The risk it accepts: with a weak best match (the
   practitioner absent from the room, a very different microphone, a profile
   enrolled by another person on the same Windows login) a patient's
   utterances can populate clinician-owned sections until the practitioner
   clicks `change`. The compensating controls are the VISIBLE similarity
   value on the line, the note checker (which still blocks unresolved
   errors), per-assertion review and the practitioner's review at signing,
   and re-enrolment; a margin-gated auto-confirm (manual fallback when the
   best match is weak or two clusters both match) was offered and declined
   and stays the documented hardening if Phase 6's measurement finds a
   problem. This is a responsibility boundary — the practitioner's choice,
   recorded — not a control claim.
   **THE RECOVERY MARK (stronger-voice plan D4, row B1-35; Task 0.7, the
   practitioner's "Confirm B1-35", 2026-11-21; C5; 0.4.2).** What it does:
   in `assemble_transcript`'s attribution branch only — the one speaker
   pass both drivers share, so the batch path and the live tail drain
   agree — `transcription.recover_practitioner_labels` takes the labels
   `attribute_speakers` gave and relabels as `speaker_1` every segment
   scoring at or above `speaker_embedding.RECOVERY_MARK` (0.35) and under
   the pass mark `ATTRIBUTION_THRESHOLD` (0.50, unchanged — the
   practitioner-profile plan's D-P1), but only when at least one segment
   scored at or above the pass mark and `enrolled_cluster` over those labels
   confirms `speaker_1`. What it never does: take a `speaker_1` label away;
   relabel a segment with no score (a slice under 25 ms) or with a
   directionless vector (-1); run in the no-match branch, after the
   single-speaker shortcut or without a profile; keep a vector (it reads
   the one number per segment surface 6 already keeps, so surface 6's bound
   is unchanged); or change how the clinician is confirmed. Its acceptance
   check (`enrolled_cluster` over the new labels must still confirm
   `speaker_1`, else the change is discarded whole) cannot fail for this
   row, and a test over generated score lists pins that
   (`desktop/tests/test_attribution.py` `TestRecoveryMark`,
   `TestRecoveryInAssembly`; `test_live_transcription.py`
   `TestRecoveryMarkOnBothDrivers`). THE NUMBER: the stored clinician and
   `enrolment_similarity` are the ones `enrolled_cluster` returned over the
   labels before the mark ran — the mean over the DIRECT matches (at or
   above 0.50), not over every line labelled the practitioner's — so on a
   relabelled transcript the confirmation line's "similarity 0.xx" says how
   well the direct matches matched, and the recovered lines each scored
   less. THE TRIM: `transcript_before` is unchanged and keeps the clinician
   and number whenever a remaining segment with that label holds text, so
   after a trim that removes every direct match the remaining practitioner
   lines may all be recovered ones while the number still comes from the
   trimmed-away direct matches (pinned in `TestRecoveryInAssembly`). THE
   LARGER EXPOSURE — an accepted residue (the stronger-voice plan's
   Accepted Assumptions; the practitioner chose "No labelling", so false
   matches against real patients are NOT measured): in a consultation where
   the practitioner's voice matched, a patient's, carer's or interpreter's
   segment scoring from 0.35 to under 0.50 is now labelled the
   practitioner's. Measured only on synthetic voices: other speakers' speech
   labelled the clinician rose from 0.61 % to 1.02 % over the seven seen
   synthetic sets (within the plan's bar of 0.5 point), and no computer-voice speech was labelled the
   practitioner's on their own stitched script recordings. Three
   consequences follow, as for any line wrongly labelled the clinician's but
   now more often: (1) the line is admitted to the four clinician-owned
   sections and their chooser with no warning (and a left-out one draws
   `clinician_line_omitted`); (2) in NORMAL mode with learning on (a current
   consent with the opt-in), adding or moving it and then Save can learn a
   phrase from it, kept as plain text in the cue file until deleted,
   although the consent text says only the practitioner's own lines are
   used; (3) in normal mode a typed Edit over it queues its original words
   as a shorthand trigger, and Save can write that trigger and the typed
   text as an autofill rule that later pre-fills notes. A shadow recording
   teaches nothing and learning off writes nothing, so the pilot's shadow
   consultations cannot show (2) or (3); the facts are pinned as they are
   (`test_ui_screens.py` `TestNoteScreenTypedEdits`, the relabelled-patient-
   line tests). The refusal filter is NOT a control on this residue: its
   opener rule refuses a line opening with a capitalised word that is
   neither a common starter nor an admitted opener (a patient's "My …", for
   one) as name-like — the name heuristic, applied to every speaker's line
   alike — and the shorthand trigger is a line's last content words
   (`note_config.propose_rule_trigger`), which the opener rule reaches only
   when that tail begins at the line's first word, as on a short line.
   Controls: shadow mode (on), the practitioner's review of the speaker
   labels before moving a line into their own sections (the clinician
   review guide), the review-later lists and Delete on the Practitioner
   tab. The recorded hardening is the stronger-voice plan's deferred
   two-tier label (a recovered line flagged and never auto-placed in a
   clinician-owned section), decided before shadow mode is turned off;
   rubric R4 on the ten pilot consultations is read first. Findings
   register: F-174, controlled. A change of the mark is a new dated
   decision with that plan's measurement repeated (C5).
9. **Consent, first run and deletion are UI state at the same-user
   boundary, not identity (Phase 3, D10; consent v2 and re-consent at Phase
   5, Task 5.0).** What the structure enforces: the Practitioner tab shows
   the CURRENT consent text verbatim (`ui/models.py` `CONSENT_TEXT_V3`,
   version `CONSENT_TEXT_VERSION = "consent-v3"` since the note-learning
   plan's Phase 0; the v1 and v2 texts stay in the file as history, and a
   record carrying either is readable but not current)
   and the Record button is enabled only while the consent
   box is ticked (and a microphone is selected and the selected embedder and
   the VAD model are present — an absent model disables the action and names
   `setup-models.py`, D16); the profile's consent record stores the ratified
   text's version, the acceptance time and the learning opt-in as ticked when
   it was saved, so a later text is a new version; while a READABLE profile
   whose record carries the CURRENT version exists — readable AGAINST THE
   SHIPPED EMBEDDER'S IDENTITY with the model file present, which is what the
   tab's readiness probe (`attribution_readiness`) establishes, not merely
   decryptable — that record is what
   pre-ticks the box, shown ticked and disabled (`consent_is_current`) —
   withdrawing consent IS Delete, which asks for confirmation and runs
   `delete_profile` (key first); a readable record carrying an OLDER version
   is not consent to the current text: the box stays unticked and editable, a
   notice asks for a fresh tick, Record needs it, and phrase learning is off
   until re-consent; "Confirm consent" (`on_confirm_consent`) re-saves the
   SAME vector under the existing key with a current record — no
   re-recording — and is also how the learning opt-in is changed (a
   re-record saves both too); a blob that cannot be read (a keyless remainder
   of an interrupted Delete, a tampered file) is reported and deletable but
   is NOT evidence of consent — its box stays unticked and enabled, so
   recording over it needs a fresh tick (peer round 27 PR-HIGH-006). First
   run selects the tab and shows a
   banner but gates nothing: recording, transcription and note generation
   work without a profile exactly as before. Residuals: consent is a checkbox
   ticked by whoever sits at the logged-in Windows session — the app cannot
   verify that the person enrolling is the practitioner (boundary 2, the same
   same-login residual accepted for the vector in surface 1); the record is
   the version string and time, not a copy of the text; a re-consent needs
   the profile to be READABLE against the shipped embedder's identity (the
   tab's readiness probe), so a profile made by another model or with the
   model file absent is re-enrolled rather than re-consented — and while
   that is so the tab shows the D2 fallback line in place of the record,
   neither the stored consent tick nor the learning opt-in, so the opt-in
   cannot be changed there, while the LAST SAVED opt-in stays in force for
   the Review screen (`ui.models.learning_status` reads the record without the
   identity check: learning needs consent, not the speaker model) until the
   profile is re-enrolled or deleted — Delete withdraws it (round 51
   LOW-002; decoupling the tab's consent display from attribution usability
   is the recorded hardening); a Delete that
   races a transcription's profile read has two
   outcomes and neither is a wrong attribution — a read that reaches the key
   after it is gone fails typed (`load_profile`: blob, then key, then
   decrypt) and that transcript gets the visible D2 fallback, while a read
   that has already unwrapped the key completes and that one transcription
   keeps its in-memory copy of the practitioner's own just-deleted profile
   (deleting persisted custody never revokes plaintext a worker already
   holds; the copy dies with the transcription).
   **Residue — the consent text's "stored on this computer only, and nothing
   leaves it" (codex round 30 PR-MED-030; Part B DECIDED (a) by the
   practitioner on 2026-10-02 — keep consent-v3 with this residue named).**
   `CONSENT_TEXT_V3` says "Everything it learns is stored on
   this computer only, and nothing leaves it." That is true of the PROGRAM:
   it writes what it learns only under this Windows login's
   `%LOCALAPPDATA%\ClinikoScribe` and sends none of it anywhere (the offline
   contract; the Cliniko API carries no learned data). It is NOT a guarantee
   against copies made by other software: Windows Backup, Volume Shadow Copy,
   a third-party backup or sync tool, or a data folder redirected into
   OneDrive, a network drive or the roaming profile can copy those files —
   the app only WARNS about the redirected locations it can see
   ("Privacy and professional controls", EXCLUSIONS and residues (g), (k)) and
   cannot see backup tools at all. The voice profile and the learned style are
   encrypted (a copy stays bound to this login's DPAPI key); the learned
   phrases and learned shorthand rules are PLAIN TEXT in `config\`, so a copy
   of them is readable wherever it lands. The text is unchanged because a
   changed consent text is a new version (consent-v4): both consent records go
   stale, the practitioner must re-consent, and the own-voice prose stage
   refuses until they do. The practitioner DECIDED option (a) on 2026-10-02
   (the plan's handoff note, "COMPOSER stage-7 PRACTITIONER DECISIONS"): keep
   consent-v3 unchanged with this residue named here and in the retention
   schedule (rows 42 and 46); the corrected wording is folded into the next
   consent version whenever one is next needed. The historical v1 and v2 texts ("nothing leaves this
   computer") are kept verbatim as history and are not current.
10. **Learned phrases at rest — plain text, the practitioner's own words, by
    consent (Phase 5, D9 as amended).** Where: the user
    `%LOCALAPPDATA%\ClinikoScribe\config\section_cues.json` (the fourth
    clinician config file, surface 1 of the Phase 3A section) and the sidecar
    `section_cues.learned.json` beside it (`{phrase: {section, learned_at}}`,
    read only by the Practitioner tab's "Recently learned" list, never by the
    loader — it cannot affect routing or the config digest). What a phrase
    is: at most four normalised content tokens from the START of a line the
    practitioner added or moved during review — a bounded prefix, which for
    a line of two to four content words is that line's whole content — and
    only from a line LABELLED as the confirmed clinician's (the ownership
    test in `ui/note_review.py` `consider_learning` over
    `note.spoken_by_confirmed_clinician`, pinned — since Task H6 the widget's
    `ui/note.py` `_consider_learning` only applies its verdict). The test
    reads the speaker label, not who spoke: a line labelled as another
    speaker never teaches, but a patient's, carer's or interpreter's line
    that the voice match labelled the clinician's teaches like the
    clinician's own — more likely since 0.4.2's recovery mark (surface 8,
    THE RECOVERY MARK, its consequence (2); restated by the stronger-voice
    plan's Task 5.2, 2026-11-23). "The practitioner's own words" in this
    surface's title means the words of lines labelled theirs.
    The controls that bound what gets written are the five call sites listed
    at the Phase 3A section's surface 1; the two on this tab are the consent
    gate (a readable profile, the CURRENT consent version, the opt-in —
    `ui.models.learning_status`) and the after-the-fact review:
    `note_config.load_learned_phrases` lists the last 20 learned phrases with
    section and date (sidecar entries whose phrase is no longer in the cue
    file are dropped on read) and every phrase in the user file the shipped
    default does not carry, by section; Delete on either runs
    `note_config.delete_user_cue`, which removes the phrase from the cue file
    and the sidecar. Retention: until deleted (retention schedule), outside
    the 24 h rule like the rest of config. Residuals, named: the refusal
    filter is shape-only (surface 1's honest limit) — the practitioner's
    review is the control for meaning; the opener exemptions (Task 5.7's
    clinical openers and Task 5.8's contracted starters, both
    practitioner-decided) admit listed forms only at the real first word,
    so an exempted opener that IS a name in some clinic ("Rest", "Hold") is
    learnable — the review-later list is the control (the contracted forms
    carry an apostrophe and add no such homograph); the note-learning plan's
    Task 3.7 admissions (surface 1 of the Phase 3A section) reach this
    surface through rule (a) only — a shipped abbreviation is never
    name-like at any position, and the shipped list holds no given name —
    because rule (b) needs evidence the Review screen never supplies, so what
    this surface learns from a transcript widened by exactly the shipped
    abbreviations and by nothing else; on the sample-note path (surface 15 of
    the note-learning section) rule (b) admits a name the practitioner ALSO
    wrote in lowercase somewhere in their chosen notes — the review of each
    exemplar before Save and its one-click delete are the control; the cue
    file and the
    sidecar are two
    atomic writes, not one — on learning, a sidecar write that fails after
    the cue file was replaced is REPORTED on the Review screen (the phrase is
    learned, listed under "Learned phrases" without a date), never raised as
    "not learned"; on deletion, a sidecar write that fails after the cue was
    removed leaves the entry in the sidecar, the tab keeps the row for a
    retry, and the retry — or any later delete, which prunes every sidecar
    entry whose phrase is no longer in the cue file — removes it; a
    phrase the practitioner hand-edits into the cue file is indistinguishable
    from a learned one on that list (both are theirs to delete); the write
    happens on the GUI thread at Save (two small atomic replaces); and the
    same-user boundary applies to the plaintext exactly as to the other
    config files.

## Note learning and styles (surfaces 11–17; Phases 0–4 BUILT, the Task 0.5 stubs finalised at that plan's Phase H)

The note-learning-and-styles plan adds live transcription during recording,
practitioner-typed edits that can become learned rules, a learned writing style
derived from the practitioner's own past notes, and a local language model that
renders prose; boundary 2 is unchanged — the defended adversary is still outside
the user's Windows session and every new artefact inherits exactly that posture.
Phases 0–4 of that plan are BUILT (2026-09-19 → 2026-09-24: the contracts —
consent v3, note schema v2, the style store and its model, the settings file,
the two shipped vocabularies and the typed-wording filter; live transcription;
typed edits and learned rules; the writing styles and sample-note learning; the
local language model and Check 5). Each surface below states what the structure
ENFORCES with its symbol and names its residue; the Phase 0 stubs that marked
later-phase controls "planned; enforced from Phase N" were finalised at that
plan's Phase H (task H3, 2026-09-25, after the whole-surface review rounds
24–26).

11. **Live transcription worker (D1–D3; C2, C7, C8, C9).** BUILT (that plan's
    Phase 1, 2026-09-19; the custody bounds hardened through codex rounds 9–11
    and Phase H). THE TEE: `session._tee_sink` wraps the capture sink — the
    store's encrypting `append_chunk` FIRST (the system of record; its
    exception propagates and fails the session exactly as before the tee
    existed), then the SAME plaintext chunk to `LiveTranscriber.feed` inside a
    boundary that never raises into the capture thread (a worker error fails
    the worker toward the batch path); the store method is resolved per call.
    THE WORKER (`transcription.LiveTranscriber`) never holds `SessionCrypto`,
    never reads the encrypted store and never writes a file (C7): it keeps
    the open VAD span, the packed ~30 s windows and the queued chunks as
    plaintext PCM in process memory, drops the PCM per window as it is
    transcribed, and keeps per-segment embeddings and enrolment cosines for
    the session; its Whisper and silero models are built on its own thread at
    Start (D3) and released before any batch fallback, so two models are
    never resident. BOUNDS (D2 as built): the queue is capped at
    `LIVE_QUEUE_CAP_BYTES` (three windows' worth, checked in `feed` under
    the account lock — exceeding it fails the worker as `fell_behind`); an
    open span is force-closed at `LIVE_MAX_SEGMENT_SECONDS`; the drain yields
    at every ready window, so retained plaintext is at most the window in
    progress plus the open span plus one chunk; a sealed tail is finite and
    drains in full. CUSTODY (C7): `stop()` joins the thread with a bound and
    returns whether the buffers are CONFIRMED cleared — `buffers_cleared`, an
    inspected predicate over the PCM, the windows, the queue and every
    per-segment product, which every exit clears through `_drop_pcm` /
    `_clear_buffers`; `False` on a join timeout — and every path that
    destroys or drops custody consults that verdict: `discard()` (the
    unlocked 10 s stop under the custody reservation; an uncleared worker
    REFUSES `discard_session` with `LiveStopPendingError` (a
    `SessionActivityError`), routes the recording to FAILED with key + chunks
    intact, and the next Discard retries), the three Complete paths and
    `_retire_locked` on a new Start (`_stop_live_locked`, the 1 s in-lock
    bound); the one caller allowed to ignore the verdict is `_fail_locked`,
    which destroys nothing. Since installation plan round 40 LOW-002 the Record
    page runs a Discard with a worker attached on a `TaskThread`, so the
    window is not frozen through its wait. The screen shows "Discarding -
    stopping live transcription first...". Until the wait ends, every control
    is held, and so is every Chrome command (through `is_busy`). So are the
    main window's "Open for review", whose adoption could otherwise change
    which session the discard acts on, and closing the window. The thread
    always sends a result, so the hold always ends: any `BaseException` sends
    the fixed reason. An outlasted Discard says plainly that nothing was deleted and that
    Discard can be pressed again. It is never retried automatically: a later
    destructive step waits for the practitioner's fresh confirmation. Finish seals
    only (`finish()` enqueues the sentinel); the TAIL DRAIN runs on the
    processing `TaskThread` inside the transcriber callable
    (`ui/models._live_transcript`, handed the worker by
    `claim_live_transcriber` — legal only inside `transcribe()`, where
    Discard is already refused), which writes `transcript.enc` once through
    `assemble_transcript` and consults `stop()`'s verdict before the batch
    path may build a second model. FALLBACKS (C8): a model-load failure,
    `fell_behind`, a worker error or a drain error each name their reason on
    the Record page's status line and the consultation continues through
    the batch stage (flow 7). THE LIVE VIEW (C2): the worker posts each
    window through a queued Qt signal to the same display-only
    `NoTextInteraction` transcript widget (`ui/transcript.py`); a post after
    the view closed is dropped, and so is a post carrying an earlier Start's
    token — each Start's worker posts under its own, so a window the
    RETIRED worker emitted before it was stopped, still queued when the next
    Start opens its view, is neither drawn in the next patient's view nor
    fed to the spoken-pause and new-consultation rules (round 57 SEC-022);
    the view is cleared on the Record page's
    Discard, the final document replaces it wholesale, and live segments
    carry `LIVE_SPEAKER_PENDING`, never a cluster label. LOGGING (C9): the
    worker holds no logger; the ONE new log record is
    `live_transcriber_stop_timeout` with the session id and state only, and
    the words of a posted window are `word_text` tripwire markers.
    [2026-10-12, invented-text guard plan, 0.3.2] The posted words now carry
    the guard's `suspect` flag, set by `transcription.mark_segment_words`
    before a window is posted (Phase 3A surface 5); the flag holds no text,
    and the decode numbers the guard reads are never posted, stored or
    logged — `decode_no_speech_prob` is a tripwire marker of their carrier. THE
    WARM-UP (installation plan round 35 MED-001): the first recording after
    the 0.1.0 install failed at Start while the worker was making the
    process's FIRST import of the stack beside the microphone stream; the
    most likely path (the log could not name it) is an extension module's
    initialisation holding the interpreter lock the capture callback needs,
    until the device dropped frames — which fail capture by design. So
    `ml_warmup.ImportWarmup` imports numpy, onnxruntime and faster-whisper
    once at app start on its own thread (modules only — no model, audio,
    session or connection; the offline switches asserted first). While it
    runs, EVERY Start — the Record page's and Chrome's — is REFUSED with
    "Clinic Scribe is still getting ready - start again in a moment" (round
    36 MED-001, the practitioner's option (b), 2026-10-03:
    `SessionScreen.start_held`, asked by `on_start` / `start_linked` and by
    `ChromeBridge._start` as the code `getting_ready`) BEFORE
    anything is made — no audit `begin`, no session folder, no key, and the
    desktop consent tick is kept — but only for `START_HOLD_SECONDS` (60 s)
    from the warm-up's start, so a hung warm-up never blocks recording
    longer; a failed warm-up holds nothing. A Start admitted after the bound
    while it still runs gets NO worker (the window's factory returns None
    until it finishes: `live_transcriber state=not_attached`) and goes to the
    batch path. A capture failure now logs its type name and a fixed detail
    word (`capture_failure`), never its message. The never-drop rule is
    unchanged: dropped frames at any moment, the first second included,
    still fail the session. The warm-up's own residue: the per-session model
    construction (the ONNX sessions and the Whisper model) still runs on the
    worker's thread while capture runs — a same-process retry that rebuilt
    every model recorded normally, but nothing bounds how long a third-party
    constructor may hold the interpreter lock; a voice enrolment is held the
    same way (`MainWindow._enrolment_blocker`, round 37 LOW-002); a recording
    or enrolment admitted after the 60 s bound while the warm-up still runs,
    and the Microphone tab's level meter, still overlap its imports
    (a recording that fails there keeps its audio for recovery and logs its
    type; the warm-up's length is logged as `ml_warmup duration_ms`); and
    the Chrome side panel clears its own consent tick when it sends Start, so
    a refused Chrome Start needs the panel's tick again (the extension's
    behaviour for every refusal). Residue,
    stated: ≤ 0.25 s of tail speech after a forced 30 s cut is absent from
    the LIVE document (the batch fallback keeps it); the join bounds are
    time-based, so a provider call that blocks past them leaves the worker
    ATTACHED and the key in place until the worker clears itself — the retry
    case above, logged as metadata, never a destroyed key; and the plaintext
    the worker holds is bounded in audio (the cap) and not in window count
    (short utterances 5 s apart make many small windows).

    THE RECORDING BUFFER (capture-overflow plan, version 0.4.3). In 2026-11
    a recording on installed 0.4.2 ended with dropped frames well into the
    recording, with the app long open and its imports done: not the
    start-up case the warm-up closes, and the log could not name the cause.
    Measured on this computer (`scripts/measure-capture-stall.py`, the
    plan's Tasks 0.2 and 2.1): the microphone stream is on MME, not WASAPI
    as these documents had said, and with the default buffer a callback
    held up for 0.3 s was flagged as dropped frames in 5 of 5 trials. So
    the RECORDING's stream is now opened with an explicit input buffer,
    `audio_capture.INPUT_LATENCY_SECONDS` (2.5 s, passed as `latency=` in
    `SoundDeviceBackend.open_stream`), and only when the device's host API
    is MME. The value was chosen by a rule frozen before the measurement
    (the plan's D5) and changes only by a new dated decision with the
    measurement repeated. With it, through the app's own open, callbacks
    held up for 0.3, 1 and 2 s lost nothing and raised no flag; one held up
    for 3 s, longer than the buffer, was flagged in 5 of 5. The never-drop
    rule is unchanged: a flag still delivers its block and then fails the
    recording with the same message and log word, the audio kept for
    recovery. What the change adds:
    - The Microphone tab's level meter and a voice enrolment use a second
      backend built with no explicit buffer (`app.main`) and open exactly
      as before, so the always-open meter does not hold 2.5 s of room audio
      in the device's buffers while the app is idle (the practitioner's
      decision, 2026-11-26). An overflow there fails safe and visibly:
      the meter stops with a message and stays stopped until Refresh or
      a new choice of microphone, and a voice enrolment ends with
      nothing saved.
    - If PortAudio refuses the explicit buffer (at the stream's
      construction or its start), that attempt is closed and ONE open with
      the default follows, so a refused buffer never refuses a Start; a
      second refusal is the same `open_failed` device error as before.
    - `list_input_devices` keeps only the MME entries when any input is on
      MME (the practitioner's decision, 2026-11-26): each microphone
      appears once in the app's two device lists, and every listed entry is
      one whose dropped frames are reported. As PortAudio's source reads
      (not measured here), a DirectSound or WASAPI input never raises that
      flag, so a held-up callback there would lose audio silently. Device
      numbers are PortAudio's own and do not change.
    - New log lines, written only by the recording's backend and never from
      the callback, each numbers and fixed words only (`log_event`'s
      whitelist; a device is its PortAudio number, never its name, and no
      status or error text is logged): `capture_stream state=opened` with
      the host word (`mme`, `directsound`, `wasapi`, `wdmks` or `other`)
      and the buffer asked for, in ms; `state=default_latency` when the
      stream opened with the default (the host is not MME, or the retry
      above); `state=closed`, once per stream, with the number of blocks
      and the longest time between two callbacks; `state=backlog_dropped`
      just before it when the last callback was more than 250 ms old at the
      stop; and `capture_failure` gains `duration_ms`, the largest of the
      last three times between callbacks, when a dropped-frames flag
      carries one. How to read them: a time far above 100 ms means the
      callback ran late (the interpreter lock, or Windows not scheduling
      the thread; a timestamp cannot tell them apart); 30 s or more most
      likely means the computer was asleep or locked, which the log cannot
      show, so it is read beside Windows' own power and lock events before
      a cause is named; an opened line with no closed line is a process
      exit.

    Residue, named (the plan's D3): the buffer covers a stall, it does not
    remove it, and the cause is not found. Audio still waiting behind a
    held-up callback when Finish is pressed is dropped WITHOUT a flag (the
    stop aborts the stream), and at Pause it arrives while paused and is
    discarded: up to the stall's length and at most the buffer either way.
    Before 0.4.3 that stall ended the recording instead. The other
    direction, accepted by the practitioner by name on 2026-11-27 ("Accept,
    name it (Recommended)"): if a stall straddles Resume, up to about 2.5 s
    of sound captured WHILE PAUSED can arrive after Resume and be written
    into the recording and its transcript, and nothing is logged for it
    (before 0.4.3 at most about 0.2 s, because a longer stall failed the
    recording). A pause may be one the patient asked for, or the pause
    rule's patient-change pause; the clinician reviews the transcript's
    lines around a Resume as any other. The fix, dropping audio by the
    time it was captured, is deferred with the Pause and Finish item.
    `state=backlog_dropped` marks a stop more than 250 ms after the last
    callback, which is a stop inside a stall; it has two stated limits.
    It misses a stop that lands just after a stall ends, while the
    queued blocks are still arriving back to back (the last callback is
    then recent, yet the abort drops the rest), and a Pause, which does
    not close the stream. It also appears when a device is lost, because
    the failed recording's stop comes long after the last callback, with
    nothing dropped. Read it beside the closed line's longest gap. During a recording the
    device's buffers can hold up to the buffer's length of room audio in
    memory, freed when the stream closes. The buffer was measured on this
    computer's microphone only: another device, or clinic 2's computer, is
    read from its first `state=opened` line. The measurement script keeps
    no audio, writes no file of its own (holding the app's single-instance
    lock opens the app's empty `app.lock`) and calls no logger; a
    microphone block is in its memory only long enough to be counted, and
    an error during the measurement prints only its type's name (Ctrl+C
    prints `interrupted`); an error before the measurement starts, in
    the imports or the start-up checks, is an ordinary Python error. It is the THIRD developer
    tool that refuses to start unless `python.exe` is excluded from Windows
    crash reporting (`exclusions.check_tool_wer`), and it holds the app's
    single-instance lock for its run.
12. **Typed edits — the `clinician` provenance (D4; C3, C9).** The TYPE is
    built. In `note.py` a `clinician` assertion's typed text IS its span text
    (no second field, so the digested wording and the carried wording cannot
    name different words), its `proposal_id` is `None`, its decision names the
    line itself, and an optional `replaces` records the assertion it supersedes;
    `DRAFT_BASE_PROVENANCES = {transcript, clinician}` admits typed lines into a
    draft's base while `finalise_note` still refuses rule-authored base lines
    and requires a clinician decision on every typed one; the provider boundary
    moved to `compose_draft`'s `_confine_provider_output`, which admits
    transcript provenance only and raises `ProviderOutputError`, so a provider
    cannot fabricate a typed line with complete-looking evidence; and
    `write_note` verifies a typed line's `shown_text_digest` and `config_digest`
    exactly as it does every other authored line (C3). Typed wording is note-model
    text and carries the existing note tripwire markers, so it is not logged (C9).
    The Edit control is BUILT (Phase 2, `ui/note.py` `edit_line`): it types only
    OVER a line or proposal — the typed line inherits that target's section,
    records it in `replaces`, and subtracts it (a provider line to the removed
    set, a manual line set aside, a proposal declined at finalisation) — and its
    text is admitted by `ui.models.check_typed_text` (non-blank, bounded, the
    ONE config-text control-character validator, because the same words may
    become a learned rule's wording); the refusal filters are NOT applied to
    the note line itself — they decide what is LEARNED, never what the
    clinician may write in their own note. A typed line still draws
    `clinician_asserted`. Undo restores the replaced line; edits freeze at Save.
13. **Learned rules — trigger and wording admission (D5, D11; C5, C6).** BUILT
    (Phase 2). Admission, three refusals and no edit (C5): the trigger is an
    utterance LABELLED as the confirmed clinician's (`spoken_by_confirmed_clinician`
    on the segment the typed line replaced — a line labelled as another
    speaker, or a hand-authored config line with no utterance behind it,
    teaches nothing; a patient's line the voice match labelled the
    clinician's does teach — the practitioner-profile section's surface 8,
    THE RECOVERY MARK, its consequence (3); restated 2026-11-23) reduced by
    `note_config.propose_rule_trigger` to its last ≤ 6 content tokens (a
    heuristic on WHAT is learned, not a control) and passed through THE refusal
    filter `refuse_learning_candidate` with its real position context; the
    wording is the typed text through `refuse_typed_wording` — the narrower
    filter for PRACTITIONER-TYPED text, sharing the number, date and medication
    classifiers and running NO name heuristic (D11, practitioner decision
    2026-09-18; consent v3 says so). Writing (C6): `append_learned_rules` runs
    ONLY from the Review screen's Save (Cancel, Discard, Delete-and-complete and Undo
    write nothing and the exit notice names the dropped rules), validates each
    candidate as an `AutofillRule` under a fresh `learned-<ulid>` id and checks
    its trigger against every trigger the file already holds BEFORE any write
    (an invalid or duplicate candidate is skipped and reported, never written),
    validates the exact bytes by the loader's own rules, then replaces
    `autofill_rules.json` atomically and writes the metadata sidecar
    `autofill_rules.learned.json` (never read by the loader, so it can never
    move the digest); `replace_learned_rule_wording` corrects a learned rule's
    wording IN PLACE (same id, same trigger, count reset, previous wording in
    the sidecar's history — the sidecar's reset written FIRST, so a failed rules
    write leaves the old wording needing its confirmations again, never a new
    wording that pre-fills unconfirmed); `record_rule_outcomes` writes the
    sidecar only (auto-confirm at exactly `LEARNED_RULE_AUTO_CONFIRM_AFTER = 3`
    unchanged confirmations; Remove or decline resets to 0 and never deletes);
    the Practitioner tab's "Learned shorthand" lists every learned rule with
    its count and pre-filled state and deletes through `delete_learned_rule`
    (rules file first, then the sidecar; a hand-authored rule is never deleted
    there). Residue, identical to the transcript filter's: a drug name with no
    listed suffix and no dose unit passes a SHAPE filter — the review-later list
    is the control; a rule whose sidecar record was lost never auto-confirms
    (the safe direction). `typed_wording` and `previous_expansion` are tripwire
    markers (C9).
14. **Save-as-ratification and config decisions (D5; C3).** BUILT (Phase 2).
    The decision type: `ConfirmationDecision.decided_by` is `clinician`
    (default, so v1 notes read) or `config`, a `config` decision WITHOUT a
    `config_digest` is unrepresentable — `note.py`'s `_check_decider` validator
    refuses it — and the digest it carries must equal the assertion's own, so a
    config-decided line cannot name a config it was not minted under. The
    minting and the gate are as boundary 2's amendment above states:
    `note_fill.config_decisions` mints, `NoteDraft.config_decisions` carries,
    `finalise_note` accepts only a carried decision; the Review screen shows
    pre-filled lines marked with no confirm/decline row, offers Remove (the
    clinician's decline, recorded at Save) and Edit, labels the Save button with
    the count it confirms, and stays refused while any proposal the config did
    NOT decide is pending or any review warning is unacknowledged;
    `note_check.provenance_warnings` draws no `clinician_asserted` for a
    `decided_by="config"` assertion and every other warning unchanged. Residue,
    stated: the shown-text digest of a pre-filled line is the proposal's own —
    the line is rendered from the assertion's `span_text`, which IS the
    proposal's excerpt, by the one rendering path, so the two cannot name
    different words except through that path itself (the proposal-row read-back
    defence belongs to lines that have a row). Second residue (Phase H round
    24 MED-003): trigger matching is SPEAKER-AGNOSTIC (`note_fill.py`, Phase
    3A — presence gates candidacy, not truth), which was harmless while every
    autofill line had a confirm row; since D5 a matched hand-authored rule, a
    prefill seed or an auto-confirmed learned rule arrives PRE-FILLED whoever
    spoke the trigger — a PATIENT saying a learned trigger's tail (≤ 6 content
    tokens of the practitioner's own earlier utterance) pre-fills the
    practitioner's typed wording into a clinician-owned section under the D5
    mark and the counted Save alone. The alternative NOT taken — gating
    pre-fill on the CONFIRMED clinician's segment — needs voice attribution,
    which exists only after enrolment, and would demote every pre-fill to a
    proposal for an un-enrolled practitioner, reversing D5; the mark, the
    Save count and Remove (the clinician's recorded decline) are the controls.
15. **The style profile and its exemplars (D9, D10; C5, C6, C9).** Built: the
    store and the model. The learned style has its OWN root
    `%LOCALAPPDATA%\ClinikoScribe\style\` (`practitioner_profile.
    default_style_root`, a sibling of `profile\`), its own `key.dpapi` wrapped
    with the DISTINCT `STYLE_KEY_DESCRIPTION` that
    `session_store.unwrap_key_from_file` verifies before any decryption, and
    `style.enc` under `STYLE_AAD`, which refuses a blob of another purpose even
    under the right key — so the session, voice and style keys cannot open each
    other's store (pinned by
    `desktop/tests/test_style_profile.py::TestThreeKeyIsolation`);
    `save_style_profile` / `load_style_profile` / `style_profile_present` /
    `delete_style_profile` (key-first, idempotent, INDEPENDENT of
    `delete_profile`) share ONE custody implementation with the voice store
    (`_SealedStore`, `_seal`, `_open`, `_unlink_store`). The model
    `note_config.StyleProfile` carries its OWN `ConsentRecord`, at most
    `MAX_STYLE_EXEMPLARS = 30` `StyleExemplar`s from at most
    `MAX_SAMPLE_NOTES = 5` sources, hides its input in validation errors
    (`hide_input_in_errors`), and `exemplar_text` is a registered log tripwire
    signature (C9). BUILT (Phase 3), the write paths: the store is written by
    the Practitioner tab's "Learn from my notes" Save after the review —
    `ui/style_review.StyleReviewDialog` returns the ticked tokens and the
    exemplars left in place, `sample_notes.build_style_profile` assembles them
    and `practitioner_profile.save_style_profile` seals them under the style
    key (an existing key reused) — and by the "Learned style" group's per-item
    Remove, which re-saves the same profile minus one exemplar or one shorthand
    token under that same key — and, since codex round 31 PR-LOW-048, by the
    tab's "Confirm consent", which re-saves the SAME profile with only its
    consent record replaced by a current one (learned content untouched);
    nothing else writes it, and a cancelled review writes nothing (C6). The review may only REMOVE: `build_style_profile`
    raises `SampleNoteError` on a token the draft did not list as unrecognised
    or on an exemplar that is not one of the draft's own, so the review screen
    has no path that adds or edits text
    (`tests/test_sample_notes.py::TestBuildStyleProfile`). Auto-extracted
    shorthand is admitted by EXACT case-preserving membership of the shipped
    controlled vocabulary `config_defaults/clinical_abbreviations.json`
    (`note_config.CLINICAL_ABBREVIATIONS`, built and load-guarded); an
    abbreviation-SHAPED token that is NOT in it is listed as unrecognised and
    saved only when the practitioner ticks it — those rows are UNTICKED by
    default (`tests/test_ui_style_review.py`), so the default answer to the
    review is the smaller profile (D10). Deletion: the per-exemplar and
    per-token Removes above, plus the group's "Delete learned style" behind a
    confirmation dialog, which runs `delete_style_profile` key-first and is
    INDEPENDENT of the voice profile (neither Delete removes the other, and it
    works with no voice profile at all). Reading is bounded to ONE decrypt on
    the tab: `refresh_style_profile_state` is the tab's only caller of
    `load_style_profile` — at construction and after a learn, a remove, a
    delete or a consent renewal — and the summary line (`ui/models.style_profile_line`: a date and
    two counts, never a field's text) and both "Learned style" lists render
    from that one in-memory copy; the ONE other reader is the Own-voice prose
    stage (that plan's Phase 4, `ui/models.build_prose_stage`): one decrypt
    per rendering job on the note engine's worker thread, the profile handed to
    the prompt builder as conditioning for every section call of that job and
    dropped when the job returns — and refused as conditioning when its own
    consent record is not the current text version (the same rule that turns
    phrase learning off; Phase H round 24). What that record's fields do,
    stated exactly (Phase H round 28): its `consent_text_version` gates USE
    of the learned style and the tab's summary line; its `learning_opt_in` is
    the evidence of the tick at that Save and is consulted by nothing — phrase
    and rule learning read the VOICE record's opt-in (`learning_status`), and
    withdrawing a learned artefact is its deletion, as the v3 text says. No
    5 s poll ever opens the STYLE store, and
    in steady state neither poll opens any store (the tab's
    `refresh_availability` and the microphone screen's `refresh_model_status`
    render stats — round 51 MED-001; the microphone poll re-reads the VOICE
    profile once when the speaker model's presence flips, round 55
    PR-REG-006), pinned by
    `tests/test_ui_learn_style.py::TestPollNeverDecrypts`, which holds that
    model presence steady and counts the `_open` primitive across both
    polls. The `ConsentRecord` sealed into the
    blob is the practitioner's own tick on the tab under consent text v3, taken
    at the Save that wrote it and re-checked at click time; sample learning
    needs NO voice profile and reads none (D9). Residue: an exemplar
    that passes the SHAPE filter unchanged (C5) may still be patient-identifying
    in context — the practitioner's review and one-click delete are the control
    (an Accepted Assumption of that plan); and the filter's Task 3.7 admissions
    (surface 1 of the Phase 3A section) mean a name the practitioner also wrote
    in lowercase in their chosen notes can pass as an exemplar — the review
    screen and the one-click delete are the control.
16. **Sample-note ingest (D9; C6).** Built (Phase 3):
    `sample_notes.read_sample_note` takes a chosen file or pasted text and
    reads it into memory only — a `Path` must carry a `.txt`, `.docx` or
    `.pdf` suffix (`SAMPLE_NOTE_SUFFIXES`; anything else is refused by name,
    "paste the text instead") and is bounded by `MAX_SAMPLE_NOTE_BYTES` (2 MiB
    — a stat first, then every reader's ONE rule, the capped
    `read(MAX_SAMPLE_NOTE_BYTES + 1)`, so a file that grows after the stat is
    still refused; Phase H round 24) and `MAX_SAMPLE_NOTE_CHARS` (200 000); a
    `.txt` is ONE capped read decoded utf-8-sig then cp1252, a `.docx` is
    opened through
    `python-docx` 1.2.0 (a pinned base dependency in `pyproject.toml`), and a
    `.pdf` (Phase 4 live smoke, practitioner decision 2026-09-20 — Cliniko
    exports notes as PDF) is TEXT-EXTRACTED through `pypdf` 6.19.0 (pinned,
    base, pure Python, no OCR): the bytes read through a capped request, the
    document parsed from memory, an encrypted PDF refused by name, at most
    `MAX_PDF_PAGES` (60) pages, a page yielding more than `MAX_PDF_PAGE_CHARS`
    (20 000) characters REFUSING the file by name (a refusal, never a
    truncation) and the total bounded while collected, a document whose
    pages yield no text refused by name with the paste hint, and every pypdf
    raise translated to `SampleNoteError` naming the exception TYPE only (C9).
    Residue, stated exactly: pypdf inflates each content stream in full itself
    and exposes no capped-read hook, so unlike the `.docx` path the allocation
    bound is the ≤ 2 MiB compressed input times DEFLATE's maximum ratio, not a
    cap this module sets — a hostile stream is a same-user chosen file that
    fails with nothing written (the PR-MED-020 → LOW precedent).
    The module never writes, copies, moves or renames — pinned by a before/after
    snapshot of the whole temporary tree
    (`tests/test_sample_notes.py::TestReadSampleNote::
    test_a_txt_file_is_read_into_memory_and_the_tree_is_untouched`) — and
    `SampleNote.sample_text` is `repr=False` and a registered log tripwire
    marker beside `recognised_shorthand` and `unrecognised_shorthand` (C9).
    `learn_style_profile` is pure over the texts it is handed: it reads
    nothing and writes nothing, and its draft reaches disk only through the
    review's Save (C6, surface 15). Deleting the originals is a SEPARATE
    explicit confirmation AFTER that save — `ui/style_review.
    DeleteOriginalsDialog` names the paths with "Delete these files now"
    UNTICKED by default, and only an accepted-and-ticked dialog calls
    `delete_sample_files`, which unlinks EXACTLY the listed paths, refuses a
    directory (never walks one) and reports every other failure per path
    (`tests/test_sample_notes.py::TestDeleteSampleFiles::
    test_exactly_the_listed_paths_go`) — so no ingest path removes the
    practitioner's own files as a side effect. Residue: the reader trusts the
    file's suffix and its size, not its content — a mis-chosen `.txt` that is
    not a note is learned from like any other and reviewed like any other; the
    plaintext has THREE lifetimes (peer round 18 PR-LOW-029): the review
    dialog's draft and rows are released on every exit of its runner
    (`ui/style_review._dispose`); the tab's handler drops the read texts after
    the learner and the draft after the profile is built but holds the pasted
    source string until it returns (through the save and the delete-originals
    dialog); and the paste box keeps its text on Cancel or a failed Save so the
    practitioner can retry — cleared only by a successful Save (pinned in
    `tests/test_ui_learn_style.py`) — with the same best-effort in-memory
    residual as every other plaintext in this app. The `.docx` reader's memory
    bound is its OWN (PR-LOW-027, PR-LOW-031): every member is inflated by
    this module through a capped read request (never unbounded; the stdlib
    hands the decompressor `max(MAX_DOCX_MEMBER_BYTES + 1, 4096)` as
    `max_length`, so the allowance per call is the cap plus its sentinel
    byte, 8 MiB + 1 in production; the RETURNED bytes are bounded by the
    declared size and CRC, the total by the accumulated-payload check ≤
    `MAX_DOCX_DECLARED_BYTES`; STORED / DEFLATED only, encrypted parts refused
    by their flag bit, corrupt DEFLATE data refused by name) and python-docx
    parses a bounded in-memory re-zip, never the chosen file — the declared
    sizes are a first refusal, not the ceiling; residue: the decompressor's
    window and the re-zip buffer during the parse, and python-docx's XML parse
    of a member bounded only by that member's cap.
17. **The local language model and Check 5 (D6, D7, D8; C1, C4, C8).** Built
    (that plan's Phase 4, 2026-09-20).
    THE RUNTIME. `llama-cpp-python` 0.3.35 is installed ONLY from the prebuilt
    CPU wheel pinned by URL and SHA-256 in
    `desktop/requirements-ml-prose.txt` (`--require-hashes --no-deps`, a
    GitHub release asset) — a SECOND setup-time network step beside
    `setup-models.py` (the app's own network use is the Cliniko client
    alone), run once by the practitioner from a normal terminal —
    and it is deliberately NOT in the `[ml]` extra, because PyPI carries only
    an sdist and a plain `[dev,ml]` install would BUILD it from source, which
    D8 forbids (`desktop/pyproject.toml`, the comment under
    `[project.optional-dependencies]`). What is verified, stated exactly
    (codex round 22 PR-LOW-039): the hashed install verifies the downloaded
    ARCHIVE against the pin; `tests/test_language_model_runtime.py::
    TestInstalledRuntimeGate` then reads the PEP 610 `direct_url.json` and
    requires the pinned wheel URL and hash — a check of the install RECORD
    that catches an install which took another route (an index resolve, an
    sdist build), not a measurement of the installed bytes: a same-user actor
    who forges that record over locally built bytes is inside boundary 2 and
    is not defended (it SKIPS BY NAME when the runtime is absent, so the gate
    cannot pass silently on a machine that simply has no runtime — which is
    every CI runner: the `CI` workflow installs `[dev]` / `[dev,ml]` and
    never the requirements file, so this gate is evidence from the
    practitioner's machine ONLY and a source-built copy on CI would merely
    skip; Phase H round 24 — the one exception since the installation plan is
    the `Release` workflow's build, which installs the requirements file with
    `--require-hashes` into its build environment and runs no tests). The
    runtime's own native-library override is refused at the offline contract
    (codex round 22 PR-MED-033): `llama_cpp` loads its DLL from
    `LLAMA_CPP_LIB_PATH` when that variable is set, so
    `benchmark.apply_offline_env` deletes it at app startup and
    `assert_offline_env` — the first thing `LocalLanguageModel` runs —
    refuses while it is present, naming the variable and never reading its
    value as a path (`benchmark.FORBIDDEN_NATIVE_OVERRIDES`). `CUDA_PATH` /
    `HIP_PATH` are POPPED, not refused, since the gpu-decoding plan (D2, Task
    A.2; ordinary variables on a graphics-card host): the runtime ADDS
    `%CUDA_PATH%\bin` and `\lib` as DLL search folders when it is imported,
    which beside graphics-card decoding would let a folder they name supply a
    CUDA library to a later decode — so `benchmark.apply_offline_env` pops them
    with the six cuDNN / cuBLAS logging variables and `CUDA_CACHE_PATH`
    (`benchmark.POPPED_GPU_VARIABLES`, nine in all), `app.run_offline_self_check`
    checks each is gone, and the release audit runs it with all nine set
    (`build-release.HOSTILE_ENV`). The first line is the preload: a
    graphics-card decode loads its NVIDIA libraries by ABSOLUTE path first
    (`transcription.preload_cuda_libraries`), and a later by-name load returns
    the module already loaded. The CPU wheel's own library has no CUDA/HIP
    dependency.
    THE MODEL. `scribe_desktop/language_model.py` pins `LANGUAGE_MODEL_NAME =
    "Qwen3-4B-Instruct-2507-Q4_K_M"`, `LANGUAGE_MODEL_SIZE_BYTES =
    2_497_281_120` (2.33 GiB) and `LANGUAGE_MODEL_SHA256`, recorded from the
    file's Hugging Face LFS record on 2026-09-20
    (`unsloth/Qwen3-4B-Instruct-2507-GGUF` — the quantiser is a third party,
    the upstream weights are Qwen's under Apache-2.0; the same
    trust-on-first-download posture as the speaker model).
    `LocalLanguageModel` loads from the LOCAL PATH ONLY and in this order:
    `assert_offline_env()` (kept as the app-wide invariant, NOT the enforcing
    control here — see the residue), a UNC path refused, presence, size == the
    pin (checked BEFORE 2.3 GiB is hashed), the streamed SHA-256 == the pin,
    the runtime imported lazily, then — because the runtime's `verbose=False`
    path duplicates file descriptors 1 and 2 to silence the native log, which
    a windowed process (a source checkout's `scribe-app.exe` is a `pythonw`
    launcher; the installed one is a windowed PyInstaller program) cannot
    satisfy — any of the two that cannot be duplicated is given `devnull` as
    its sink (`_give_std_fds_a_sink`, Phase H round 28; a console process is
    untouched), then the load, then a short smoke generation. Every failure
    is a typed `LanguageModelError` naming the STEP and never the prompt, and
    no `from_pretrained`-style fetch exists anywhere in the module (C1). The
    download is `scripts/setup-models.py`'s `language-model` entry: streamed
    1 MiB reads into `<name>.gguf.candidate` with HTTP Range resume, a
    free-space precondition before any byte is written, every read bounded by
    the PIN rather than by the declared `Content-Length` (a longer body
    deletes the candidate), https on every redirect hop, and promotion to
    `<name>.gguf` only after size AND digest match.
    THE INPUT. `prose_style.ProseInput.from_note` is the ONLY way in and it
    takes a FINALISED `GeneratedNote`: a `TranscriptDocument` or a `NoteDraft`
    is refused by TYPE, so the PROSE stage's calls never see transcript text
    and never see a pending proposal (C4, D6). (Narrowed 2026-11-09 for 0.3.6:
    this is true of the prose stage only. The transcript reaches the same
    resident model through ONE other path since then, the section
    suggestions, as data whose answer is read back as line numbers and
    section keys only — "Phase 3B (coverage)" below.) `build_section_prompt`
    takes text lines only, and each section is ONE model call whose prompt is
    the section title, the confirmed lines between `PROMPT_LINES_HEADER` and
    `PROMPT_LINES_END`, and the style's fixed instruction
    (`prose_style.style_instruction`: `NARRATIVE_INSTRUCTION`, or — since
    prompt `narrative-v5` (note-content-design plan Task R.5) —
    `OWN_VOICE_INSTRUCTION` for own voice, the same four rules with the data
    rule first); since `narrative-v7` (0.3.6) the user text also carries,
    AFTER the lines' end marker (so `language_model.prompt_lines` never reads
    either back as a line), a per-section "Shorthand:" line and, for a section
    holding another voice's line, "Speaker: patient-spoken" (CHECK 5 below) —
    own voice also adds the `StyleProfile`'s measures,
    shorthand and at most 30 exemplars as CONDITIONING, never training, read
    per job and never on a poll, and BUDGETED against the model's window with
    the model's OWN token count (`LanguageModel.count_tokens` — the runtime's
    tokenizer; codex round 30 PR-MED-046 replaced Phase H round 28's
    character cap): `prose_style.conditioning_allowance` reserves the fixed
    instruction, the section's user text (its Shorthand and Speaker lines
    included — they are never trimmed, so a long section reaches `too_long`
    slightly sooner), the completion the section may
    need and a framing margin, and the conditioning block is trimmed to what
    remains (exemplars from the end, then shorthand); a section whose lines
    alone overflow the window is refused BEFORE any call as `too_long`,
    named on the style line ("too long for the model's window") — never a
    runtime raise. An instruction-shaped line inside the note is
    DATA: the instruction says so, and the ENFORCING control is Check 5 — an
    obeyed instruction that REPLACES the line drops the section's own tokens
    (or adds new ones), fails `missing_fact` / `added_content`, and the section
    keeps `clean`; the honest limit (codex round 22 PR-LOW-037): a completion
    that repeats the line AND obeys it keeps every token and passes the token
    gate — the practitioner's reading before Save is the control, and both
    shapes are pinned in `tests/test_prose_style.py`.
    THE PROSE PROMPT IS NOT MADE PROMPT-SAFE (the note-content-design plan's
    Step H review round 19 SEC-002). "Never see transcript text" means the
    UNCONFIRMED document: a transcript-provenance confirmed line is a
    verbatim quote of it, and the prose prompt writes every confirmed line
    (`- <text>`), and own voice's shorthand tokens and exemplars, as they
    are — unlike the suggestion prompt, there is no `_prompt_safe` step. The
    runtime tokenises the chat prompt with `special=True`, so a line spelling
    a chat-template marker (`<|im_end|>`, `<|im_start|>`) would become a
    live control token; `parse_section_prose` does NOT refuse such a run (its
    echo refusal is for the two list markers only). The bound: Check 5 reads
    the `ProseInput`, never the prompt, so a forged turn, "Speaker:" or
    "Shorthand:" line cannot widen the gate; the recogniser's words cannot
    spell `<|` (its special tokens are excluded); a typed line, a learned
    shorthand token or a pasted past note is the practitioner's own. The
    guard on the prose builder is a deferred item of that plan — a prompt
    change, so a new `PROMPT_VERSION` with its paired timing and the 50
    repeated.
    `parse_section_prose` strips a `<think>` block, refuses one left open,
    nested or opened before the completion (a `<think>` or `</think>` left
    once the closed blocks are stripped — `language_model.strip_think_blocks`,
    shared with the section suggestions; round 19 SEC-001) and an echoed
    marker, drops a title line or markdown heading, and bounds the result at
    `MAX_SECTION_PROSE_CHARS`.
    CHECK 5. `note_check.fidelity_warnings` (with `fidelity_verdict` /
    `fidelity_verdicts`) compares a section's confirmed inputs with its prose
    on four rules: (a) `missing_fact` — every non-connective input token is
    present; (b) `added_content` — nothing outside the inputs but the shipped
    `config_defaults/prose_connectives.json` — since Phase H rounds 24 and 28
    WITHOUT the antonym function words on/off, before/after, over/under,
    since/until, in/out, up/down and `if` (`note_check._POLARITY_BEARING_TOKENS`,
    pinned off the list), which reverse a clinical meaning when swapped or
    dropped and are therefore facts under (a) and (b): "off paracetamol" →
    "on paracetamol" fails, "weight down 2 kg" → "weight up 2 kg" fails, as
    does a dropped "if"; and WITHOUT any word that is the lower-case form of a
    shipped clinical abbreviation (`as` / `AS`, ankylosing spondylitis —
    Check 5 compares folded tokens), refused at IMPORT by
    `note_config._refuse_vocabulary_overlap` as a broken install; two such
    words swapped BETWEEN facts keep the set and pass — the
    token-not-attachment residue below; (c) `polarity`
    — the MULTISET of negation markers (`no not never denies denied without
    nil`, and any `n't`) is identical; (d) `protected` — the multiset of
    number, date, medication
    and laterality tokens is identical (the learning filters' classifiers, the
    checker's lexicon, and `left`/`right`). A failing section keeps `clean`
    and raises ONE `style_fallback` REVIEW warning. It is a GATE, NOT A
    CERTIFICATE: it compares TOKENS, not attachment or order, so sides swapped
    between two anatomy words, a negation moved to another clause, two numbers
    traded between facts and a reversed comparison all PASS — the
    practitioner's reading of the shown prose before Save is the control,
    which is why Check 5 is not part of `check_note` but is run by the prose
    stage over what it is about to show.
    THE CLINICAL REGISTER (note-content-design plan D1, D2, D4, Task R.0;
    BUILT at its Phase R, 2026-11-08 → 2026-11-09; 0.3.6). The two prose
    styles may write in a clinical register — "Pt reports LBP 3/52" — and
    Check 5 admits it ONLY through a shipped, practitioner-ratified lexicon,
    as it admits the connectives: `config_defaults/clinical_equivalents.json`
    (schema 1; 93 entries ratified on 2026-11-08 — each an abbreviation and
    its one standard expansion, a lay and a clinical name for the same body
    part, or a week count `1/52` … `12/52`), read from the PACKAGE only (no
    user layer, nothing at rest) by `note_config.CLINICAL_EQUIVALENTS`, which
    refuses a malformed file, a repeated term or JSON key and every
    structural overlap (a phrase in two entries or another entry's term, a
    phrase a prefix of another entry's, a one-word phrase that is a
    connective, `patient` or `pain`, a term folding to a connective, to a
    side abbreviation or to the case twin of a shipped abbreviation of
    another meaning, a week count outside the `duration` class or beyond
    twelve weeks) as a broken install. The SEMANTIC invariants are
    refused at `note_check` import (`_refuse_register_overlap`): no term folds
    to an ORDINARY word — the file's pinned set of 86, function words such as
    `as` / `us` and every shipped abbreviation whose folded form is an
    everyday word (`SOB`, `MET`, `Post`, `Traps` …) — because the fold is
    symmetric and such a term would let an invented expansion pass over an
    everyday use of the word; nor to a connective, a filler or a frame token;
    and no entry holds a negation or polarity-bearing word, a side, a
    medication, a number or date outside the `duration` class, a
    first-person token, or one of the 23 EXCLUDED degree, quality and
    sensation words ("sore" never becomes "pain", "swelling" never
    "effusion"). The list changes only with a `PROMPT_VERSION` bump, so the
    audit's `prompt_version` names the list a note's prose passed under.
    THE FOLD. Check 5 folds BOTH sides through ONE `note_check.canonicalise`
    before rules (a)–(d), which run unchanged: left-to-right longest match
    over `content_tokens`, each match replaced by its entry's canonical token
    SET (the first phrase's tokens — `LBP` and "lower back pain" both →
    lower, back, pain; "three weeks", "3 weeks" and "3/52" all → 3, weeks),
    never by the bare abbreviation; each input line folds alone and the prose
    as one text; polarity and protected counts are taken on the folded
    tokens. So an interrupted spoken phrase ("pain in my lower back") still
    covers a prose `LBP`, the rules being set tests, while its
    polarity-bearing `in` must still appear; and a prose `3/7` for "three
    weeks" fails `missing_fact`. Equivalence is symmetric: a prose expansion
    of an input abbreviation passes too.
    THE FRAME. `SPEAKER_FRAME_TOKENS` (`pt`, `patient`) are admitted as ADDED
    tokens in rule (b) only, and only for a section `note.section_other_voice`
    flags — a transcript-provenance line not spoken by the confirmed clinician
    (no confirmed clinician, or a line with no speaker: never; fail-closed); a
    spoken `patient` in an input line stays a fact rule (a) requires. Under
    the frame, by Task R.0 decided (a) "the swap" by the practitioner on
    2026-11-08 (a gate widening, theirs under the plan's C2), the first-person
    tokens `i`, `i've`, `i'm`, `me`, `my`, `mine`, `we`, `we've`, `our`
    (`note_check.FIRST_PERSON_TOKENS`) become droppable in rule (a): the frame
    replaces the first person and nothing else — the modal contractions
    `i'd`, `i'll`, `we'd`, `we'll` stay facts, their would / will being
    polarity-bearing. The flag is folded into the section's input digest
    (`note.input_texts_digest(texts, other_voice=)`, stamped by the stage and
    recomputed on every binding), so a rendering judged WITH the frame never
    binds to a section that has since lost its other voice, nor the reverse.
    THE PROMPT'S SHORTHAND LINE (`prose_style.shorthand_line`, through the
    same `canonicalise`, each line alone) offers only the entries whose
    PHRASES occur in the section. Since `narrative-v7` it does not offer a
    duration's `<phrase> = <term>` pair when that exact phrase is directly
    followed by a point-in-time word (`prose_style.POINT_IN_TIME_WORDS`: ago,
    earlier, later, before, after, prior), because offered it, the model
    folded the word into the shorthand ("six weeks ago" → "6/52") and Check
    5 rightly refused the lost fact (the plan's R.6, `syn-05`); it narrows
    what the prompt offers, never what Check 5 admits (a prose "6/52 ago"
    still folds and passes), and another phrase of the same entry elsewhere
    in the section is still offered. The prompt may describe more than the
    gate admits — the safe direction.
    RESIDUES OF THE REGISTER (named; no code change — consequences of the
    locked D2 and of R.0 (a); the practitioner's reading of the shown prose
    before Save stays the control). (r1) Equivalence is symmetric and
    TOKEN-level, so the token-not-attachment residue above reaches a folded
    term: a lexicon phrase split across two lines never folds on the input
    side, yet the section's token set still holds a prose `LBP`'s expansion,
    and it passes. (r2) The frame is per SECTION: in a section holding a
    patient line and a clinician line, the clinician's own first-person words
    are droppable and `Pt` addable too, so a clinician's "I tested the knee"
    can pass as "Pt tested the knee" — the residue now reaches who did what.
    (r3) "Other voice" is anyone but the confirmed clinician, while the frame
    says "Pt" or "patient": a carer's, parent's or interpreter's first-person
    line — already merged into the patient's label by the two-speaker step —
    can be framed as the patient's. (r4) The duration fold makes a spelled
    week count the same token as its numeral, so a spelled duration joins the
    number-swap form of the residue: "3 sets for two weeks" → "2 sets for
    3/52" passes, where under `narrative-v2` the spelled "two" had to stay.
    (r5) A spoken `PT` (a physiotherapy referral) re-purposed as the frame —
    "PT twice a week" → "Pt reports twice a week" — passes: the folded `pt`
    is on both sides and `reports` is a connective. (r6) Seven ratified terms
    have a rarer second meaning: `ANS` and `PNS` (also anterior and posterior
    nasal spine), `Cx` (cervix), `C/O` ("care of"), `RC` (remote control),
    `ROM` (read-only memory), `SLR` (single-lens reflex) — accepted with
    record at the plan's Task 0.1 review (round 4 LOW-003, codex
    PR-LOW-013); the ratified list was not edited. Two more were found at the
    plan's Step H (review round 16 LOW-013) and accepted the same way: `Inv`
    (also "investigations" — a typed "Inv: bloods, X-ray" can pass as
    "Inversion: bloods, X-ray") and `AP` (also "assessment and plan").
    (r7) A one-word abbreviation folds to its phrase's SEPARATE words, so the
    token-not-attachment residue reaches one line: a swap between sibling
    entries whose words the section already holds passes — "UMN signs, lower
    limb" → "LMN signs, upper limb", "FWB, partial ROM" → "PWB, full ROM",
    "NWB R leg, smoker" → "Weight bearing R leg, non smoker" (`non` is not a
    negation word) — where under `narrative-v2` the whole abbreviation was a
    fact token rule (a) required (review round 16 LOW-008). (r8) The frame's
    tokens are admitted ANYWHERE in a framed section's prose, any number of
    times, not only as its opening "Pt reports": "back hurts when lifting at
    work" → "Pt reports back hurts when lifting patient at work" passes, and
    so does a clinician's "Refer for therapy" in a mixed section → "Refer for
    PT therapy" ((r5) the other way; review round 16 LOW-009). (r7), (r8) and
    the two second meanings were accepted with record by the practitioner on
    2026-11-09 ("(a) Accept and record (Recommended)"): no code or lexicon
    change; the clinician's reading of every prose section before Save stays
    the control.
    CUSTODY OF A RENDERING. A failed section's `StyleRendering` carries NO
    prose (C4, the schema validator) but does carry the section's
    `input_digest`, so the same lines are never re-asked inside one review; a
    model error yields no rendering at all and a reason line.
    `note.attach_style_renderings` binds a rendering ONLY where its
    `input_digest` equals `section_input_digest(section)` NOW — a stale
    rendering is dropped before the note is displayed, before `note.enc` is
    written and before Copy — and `note_input_digest` binds a job to the note
    it started for; `render_note(note, style)` remains the ONE rendering path
    all three go through (D7, `ui/models.format_note_body`).
    ON SCREEN (C8). The stage runs on the note engine's `TaskThread` after each
    finalisation (`ui/note.py` `_start_style_stage`); the model is built ONCE
    per process on that worker thread (`ui/models._LanguageModelCache` — a
    failed load is remembered and named, so the remedy is a restart after the
    fix, not a retry storm); the result lands on the GUI thread
    (`_on_style_done`), is bound by digest (`ui/models.bind_stage_result`),
    DISPLAYED, the style line set, and only then does `_update_controls`
    re-enable Save. Save is UNAVAILABLE while a job is in flight — the button
    is disabled AND a click re-checks and says `SAVE_WHILE_RENDERING_MESSAGE`
    (PR-MED-015: Save snapshots the note, so a disabled button alone is not
    the control) — so nothing is persisted that the practitioner has not seen.
    Every fallback names itself on the `style_label` line under the note body:
    `RENDERING_IN_FLIGHT_LINE`, `RENDERING_DONE_LINE` (how many sections show
    prose, how many are shown as Clean clinical because the fidelity check
    refused the prose, how many could not be rendered at all),
    `LANGUAGE_MODEL_LOAD_FAILED_LINE` and `STYLE_PROFILE_MISSING_LINE` (the
    Phase-3 `style_fallback_line` now appears in the info label only on a
    note engine built without a stage provider — never in the shipped window).
    A job orphaned by `clear()` keeps its thread until
    it reports and its result is dropped; an edit during a job invalidates
    only the sections it changed and a fresh job renders those. CUSTODY
    ORDER AT THE EXITS, stated exactly (Phase H round 24 MED-002): unlike the
    live worker, whose uncleared stop REFUSES key destruction (surface 11),
    the prose job holds no session crypto and is NOT consulted by Abandon,
    Cancel, Complete or Discard — those may destroy the session key while a
    rendering runs. The BOUND: `clear()` flips the job's abort flag, which
    `ProseStyleProvider.render` consults before every section's model call,
    so an orphaned job stops after the call in progress. Stated exactly
    (codex round 31 PR-LOW-047): the abort bounds what the MODEL sees — at
    most the one section whose call is in progress, whose prompt and
    completion are cleared from the runtime at that call's end — not what
    stays REFERENCED: the suspended stage frame holds the whole note (every
    populated section's confirmed lines, as the `ProseInput`) until that
    call returns, seconds later, and only then drops it. Residue, named:
    that one call and that whole-note reference for its duration; and a new
    Start admitted while it
    runs (the benchmark has a symmetric guard, the prose stage none) puts two
    CPU-bound models side by side for its duration — a C8 `fell_behind`
    fallback at worst, never data loss. The refuse-while-rendering shape
    (Save's) was NOT taken: it would block Abandon for a whole CPU render. The
    Practitioner tab's "Writing style" group still writes
    `note_config.PractitionerSettings` (`practitioner_settings.json`, default
    `clean`, outside `NoteConfig` and outside the config digest) the moment a
    radio is picked (`ui/models.save_note_style`), but the two prose radios
    are no longer disabled by design: they ENABLE as soon as
    `ui/models.language_model_available()` is true (the runtime importable AND
    the model file present — an import probe and a stat, never a load and
    never a decrypt, which is why the tab's 5 s poll may ask it), and
    `ui/models.language_model_absent_reason()` names the remedy (from a
    source checkout `setup-models.py --only language-model` plus the
    prose-runtime install; in the installed app "reinstall Clinic Scribe" —
    installation plan Task 1.7, `install_layout.model_remedy`). A saved-but-unavailable
    style is still shown selected-and-disabled beside `style_fallback_line`,
    and Check 5's connective allow-list still ships as
    `config_defaults/prose_connectives.json` (`note_config.PROSE_CONNECTIVES`,
    refused at import by `_parse_shipped_vocabulary` if the packaged file is
    emptied, malformed or key-missing).
    LOGS (C9). `prose_text`, `style_renderings` and now `section_texts` (the
    prose input's own field) are registered tripwire signatures — since 0.3.6
    with `asked_lines` and `suggestion_text`, the suggestion input's ("Phase
    3B (coverage)" below) — so a repr or
    dump of a rendering, of a note carrying renderings, or of the stage's
    input is dropped by the last-line filter; no module on this path holds a
    logger.
    RESIDUE. (1) The model's own output is unbounded semantics, bounded only
    by Check 5's token rules and the practitioner's reading — the honest limit
    above is the whole of it. (2) `assert_offline_env` is NOT an enforcing
    control for this runtime's NETWORK posture: llama-cpp-python reads no
    kill-switch variable (it refuses only the library-path override above).
    The ENFORCING control is the no-sockets integration test, in two legs with
    different coverage (codex round 22 PR-LOW-040):
    `tests/test_integration_no_sockets.py::
    test_prose_generation_no_sockets_with_the_mock_model` runs everywhere and
    proves the STAGE's orchestration — the prompt build, the section loop,
    Check 5, the binding — opens no socket while the process is provably
    inside a model call, over `MockLanguageModel` (no native code runs there);
    `test_prose_generation_no_sockets_with_the_real_model` is the RUNTIME's
    coverage — the real library's load and one generation under continuous
    OS-level polls — and it skips BY NAME until the wheel and the file exist,
    so that evidence is conditional and the record says when it last ran. (3)
    A 2.33 GiB model is resident in process memory for the life of the
    process; one section's prompt and completion pass through it and the
    runtime's inference state — its token buffers and KV cache — is cleared
    at the end of EVERY call (`LocalLanguageModel._clear_inference_state`,
    codex round 22 PR-MED-034), so what remains is the weights plus the
    runtime's own un-enumerated scratch (batch and logits arrays), with the
    same best-effort scrubbing residual as every other plaintext here — in
    the RUNTIME; the stage's own frame keeps that section's prompt and
    completion strings past the call, until the next section's call replaces
    them or `render` returns (the note-content-design plan's Step H codex
    round 20 PR-LOW-300; the retention schedule's prose row). (4)
    llama-cpp-python's native code runs outside the Python socket stub,
    exactly as onnxruntime does — the OS-level socket polls of the real leg
    are what covers it, when that leg runs.

## Phase 3B (coverage): the transcript as input to the local language model (note-content-design plan D6–D10, C1, C7, C8, C13; BUILT at its Phase C, 2026-11-09; 0.3.6)

Since 0.3.6 the UNCONFIRMED transcript is input to the local language model
(surface 17's resident Qwen3-4B model) for the FIRST time — confirmed note
lines, often verbatim transcript quotes, already reached it through the prose
styles (surface 17; codex round 20 PR-LOW-330) — for one purpose only: for each
line the note leaves out before the next-patient boundary, the model may
SUGGEST which section it belongs in. This is the review trigger "the
transcript becomes input to the local ML note model" (below), closed here.
Under any writing style — Clean clinical included; there is no setting — each
review with a left-out line, on a computer whose model and runtime are
present, runs ONE suggestion job on the Review screen (`ui/note.py`
`_begin_suggestions`, a second `_JobSlot` beside the prose job's; the stage
`ui/models.build_suggestion_stage`, the prose stage's cache, model and
presence seam). With the model absent the Review screen names it and starts no thread.

ENFORCED.
- **The input** (`note_suggest.SuggestionInput.from_request`). Built from the
  draft's request through the sanctioned constructor
  (`note_config.build_note_request`), so it is cut at the next-patient
  boundary exactly as the draft was (a boundary given is applied again).
  Every pre-boundary line with words goes in, in transcript order: each line
  the note leaves out is ASKED (`<n>? <speaker> <text>`), and each line the
  working note already holds is CONTEXT with its section (`<n> <speaker>
  [placed: <key>] <text>`; the practitioner's Task C.0 decision (a), context
  on). The speaker is a ROLE label — `clinician` / `other`, or `speaker 1`,
  `speaker 2` … when no clinician is confirmed — never a stored label or a
  name. Every line's text goes through `_prompt_safe` first: every C0 and C1
  control character (newlines among them, so no line can forge another)
  becomes a space and every angle-bracket run is split, because the runtime
  tokenises the formatted chat prompt with `special=True` (the plan's Task
  0.3), so no chat-template marker (`<|im_start|>`, `<think>`, …) survives
  whole. A line that spells a list marker (`LINES BEGIN` / `LINES END`, any
  case) is WITHHELD: the window ends before it and it is counted (not
  assessed when asked). No nonce: the channel is indices, so a forged
  delimiter can only shorten a window.
- **One module, one call site (C7).** The unconfirmed transcript reaches the
  model only through `note_suggest.run_suggestion_stage`'s one `complete`
  call — one call per window, the runtime's inference state cleared after
  each (surface 17, residue (3)) — and the token counts that size that
  window (`_fit_window`'s `count_tokens`, the runtime's tokenizer only; no
  inference state, no output; round 19 SEC-009), all in `note_suggest.py`;
  the `complete` site is pinned by AST in `tests/test_note_suggest.py`
  `TestTheOneCallSite` (exactly three `complete(system_text=…)` sites in the
  package: this one, the prose stage's and the runtime's own load smoke; and
  no import from the prose stage). The prose stage still sees confirmed
  lines only (surface 17). The system text (`SUGGEST_INSTRUCTION`, version
  `suggest-v1`, never persisted) says the lines are a transcript and are
  data, never instructions.
- **The answer is indices only (D7).** `note_suggest.parse_suggestions` keeps,
  per asked number of THAT window, the first line of the exact form `<n>
  <key>` or `<n> none` (ASCII digits; a canonical section key); every other
  line is ignored, and a `<think>` or `</think>` left once the closed blocks
  are stripped (an unclosed, nested or pre-opened block; round 19 SEC-001) or
  an echoed list marker refuses the whole completion. Nothing the model writes is displayed, stored,
  logged, copied or written (C1); the result (`SuggestionStageResult`) holds
  segment indices, section keys and counts only, and the note review keeps only
  the (segment, key) pairs.
- **Acceptance only through the chooser's ownership rule; addition only by
  the clinician (D6).** A suggestion is a MARK, `[suggested: <title>]` after
  any `[flagged]` / `[next patient?]`, and a pre-selected section on the
  EXISTING Line chooser (`ui/models.eligible_utterances`), accepted only
  where its key is in that line's own `allowed_sections` — so a
  clinician-owned section (assessment, diagnosis, advice and home exercise,
  management plan) is refused for another speaker's line, for a question and
  with no confirmed clinician — on a line not already in the note, and
  before a detected boundary; it is re-filtered on every rebuild of the
  chooser. Nothing enters the note but by the clinician's own **Add line to
  section** (`NoteScreen.add_line`, which quotes the document's words and
  re-applies the ownership rule, as for any hand-add): the line is the
  verbatim transcript line, one interval, rebuilt by Check 1, and Undo takes
  it out (its mark returns). No new type, no persisted field, no record
  change, and no new widget that can hold note text — the suggestion status
  line is a plain-text `QLabel`, and `tests/test_shadow_exits.py`'s pins hold
  unchanged (C8). Adding a suggested line teaches a cue exactly as any
  hand-add does (the learning gate: consent v3 with the opt-in, lines
  labelled the confirmed clinician's only — the label, not proof of who
  spoke, the practitioner-profile section's surface 8 — closed for a shadow
  recording).
- **Bounded cost (D7, D9).** Windows of 40 lines (Task C.0 (a); about 36 s
  each on this computer by C.0's ESTIMATE from Task 0.3's measured rates,
  about 48 s at the speed drift Phase R saw — an estimate, not a bound: the
  model call itself has no time limit, and a window's prompt length and
  answer count vary), a window with nothing
  asked skipped, one token count per attempt, an overflowing window halved,
  a one-line window that still overflows not assessed; ONE cap of 240 s of
  the job's own clock (wall time of its windows, yield waits excluded, the
  model's lock waits included), checked BEFORE each window, so a job may end
  up to one window past it. Lines past the cap are "not assessed" and stay
  as before: left out, with any omission warning they already drew (many
  draw none — Check 4's warning is not a list of the unassessed lines).
- **The shared model, the lock and the yield (D8).** The job shares the
  prose stage's one resident model and its one non-FIFO lock. Before each
  window it waits while a prose job is pending (`NoteScreen._prose_pending`)
  — or until its abort, which wakes the wait at once — so after an Add and a
  re-render, the prose job waits at most the window in flight. The flag
  stays set across a style job's report into its own re-render (cleared only
  once no style job holds the slot, and again when a style thread ends; plan
  Step H review round 16 A-1, A-6). Save is never
  held by a pending or running suggestion (marks are advisory).
- **The exit policy (D8, C13; codex PR-MED-002 / -003, PR-HIGH-002).** A LIVE
  suggestion job is NOT counted by `NoteScreen.is_busy`, whose readers are
  the open-review of another recording (the Recovery page's, and Chrome's
  "Open for review", which goes through it) and the window's close guard.
  Every exit — `clear()` from Complete, Discard, Cancel review, Delete note
  and complete, a new Start, an open-review of another recording — sets the
  job's abort (no further window runs; a yield wait is broken, and the
  abort is checked again after the window's token counts, which may wait on
  the model's lock — the plan's Step H review round 16 A-2) and orphans
  it; the close guard calls `NoteScreen.prepare_close()` BEFORE its busy
  check, which does the same, because an accepted close never calls
  `clear()` — except while the review is still open and unsaved, which
  refuses the close on its own, so nothing is aborted then and the review
  keeps its suggestions (Step H round 16 A-3). Since D8's amendment of
  2026-11-09 (the practitioner's decision on the plan's Step H review round
  19 Q1 (b)) the job is ALSO aborted and orphaned, through the same
  `NoteScreen._stop_suggestions`, when the note is SAVED — in the same
  call, once the save went through (the Line chooser and Add are closed from
  then on, so nothing it could suggest can be used; a refused Save keeps it)
  — and at the START of Delete note and complete, before its callback
  completes the session and destroys the key (a refused one keeps the
  review without it). Complete and Discard are refused while the review
  holds its generation lease (`SessionController._refuse_while_generating`),
  which only Save, Delete note and complete or Cancel review releases, so
  neither can destroy the key before the job has been told to stop; after
  Save the close guard's `prepare_close` finds it already stopped (it stays
  as a backstop). The orphan counts as busy until its in-flight window returns
  (`complete` is non-streaming) — or, orphaned while the model is still
  loading on its thread (`ui/models.build_suggestion_stage` loads it before
  the stage can read the abort), until that load ends (residue (s1); codex
  round 20 PR-LOW-331) — so the close guard and an open-review wait at most
  that one window or the rest of that load — right after Save too — and its
  result is dropped; Complete and Discard never read it and are never held.
  A Chrome `discard`
  never reaches a note under review: it discards the LIVE recording only,
  and a note is reviewed only on a queued session (pinned in
  `tests/test_ui_suggestions.py` `TestThroughTheWindow`).
- **Zero network.** The ENFORCING control is the no-sockets integration
  test, as for the prose runtime (surface 17, residue (2)):
  `tests/test_integration_no_sockets.py::test_section_suggestions_no_sockets_with_the_mock_model`
  runs everywhere, polled while provably inside a model call;
  `test_section_suggestions_no_sockets_with_the_real_model` covers the real
  runtime's load and one suggestion window under continuous OS-level polls,
  and skips by name until the runtime and the model file exist.
- **Logs.** `asked_lines` (the input's field) and `suggestion_text` (one
  line's words) are registered tripwire signatures
  (`logging_setup._PAYLOAD_SIGNATURES`), so a rendering of the input or of a
  line is dropped by the last-line filter; `note_suggest.py` holds no logger,
  and a job that raises is named on the Review screen by its exception TYPE only.

RESIDUES.
- (s1) **The window-long post-exit lifetime.** The job is told to stop before
  any action can destroy the session key (since D8's amendment of
  2026-11-09: at Save, and at the start of Delete note and complete; Complete
  and Discard are refused until Save), but a window already in flight
  cannot be interrupted: when Complete or Discard after Save
  (`MainWindow._on_transcript_closed` runs `note_screen.clear()` after the
  key is gone, as for the prose job — surface 17's custody order) or Delete
  note and complete destroys the key before that window returns, then until
  its ONE in-flight window returns — about 36 s by
  C.0's estimate, about 48 s at Phase R's speed drift, and no seconds upper
  bound is claimed (the model call has no time limit) — the orphan's
  suspended frame still holds the whole input (the pre-boundary transcript
  lines, most of the consultation) and the runtime one window of them,
  after the key is gone; the result is then dropped. (In a live job the
  runtime's inference state is cleared at the end of each `complete` call,
  but the window's prompt and completion strings stay referenced in the
  stage's frame past that call — through the next window's yield wait —
  until the next window replaces them or the job returns.) A job orphaned
  while the model is still LOADING on its own thread (the first review of a
  run under `clean`, where no prose job loaded it first, or a wait on a prose
  job's load) has no window in flight: its frame keeps the whole input until
  the load ends — tens of seconds — and the abort then stops it before any
  call (review round 19 SEC-006). The prose orphan's
  frame likewise holds its WHOLE input (the whole confirmed note, every
  populated section — surface 17), its runtime one section; this one's
  frame holds the whole pre-boundary TRANSCRIPT, its runtime one window of
  up to 40 transcript lines — wider in kind, since it is the transcript
  rather than the confirmed note. Never a reason
  to hold Complete or Discard (C13); named in the retention schedule
  ("In-memory suggestion state") and flow 29 of the data-flow map.
- (s2) **A spoken instruction can at most MIS-ROUTE.** A transcript line that
  tells the model where to put lines can change which sections are
  suggested for the asked lines of its window; each such line is still
  shown with its mark, accepted only under the ownership rule, and added
  only by the clinician. No text can reach the note, the screen or a record
  through the channel.
- (s3) **An undetected next patient** (the plan's Task C.6, review round 10
  LOW-002). `eligible_utterances` refuses a suggestion only at or past a
  DETECTED next-patient boundary, and the input is cut only there; where
  Check 6 finds no boundary, a next patient's line is asked and can carry a
  suggestion — the residue rule v5's R3 ceiling already exists for, made
  visible. Measured with every suggestion accepted (`--suggestions
  confirm-all --prose`) over the six seen synthetic sets: three facts wrongly
  present through a suggestion (`h3-13`, `h3-18`, `h5-12`), `heldout-3` PASS →
  FAIL and `heldout-5` R3 2 over its ceiling of 1; and two misheard lines,
  left out before, entered through a suggestion (`h2-15`, `h3-13`): a
  suggested line carries its mishearing with it. Decided (a) by the
  practitioner on 2026-11-09 ("(a) Keep the plan (Recommended)"): a measured
  cost, carried into predictions v6 and the findings register; the clinician
  review guide says a suggested line may be the next patient's when no
  "[next patient?]" mark is shown. Since 0.3.7 the answer hop changes the
  draft the suggestions are asked over, and with every suggestion accepted one
  more next-patient line enters this way: on `heldout-5`, `h5-17`'s line 15 (a
  material fact wrongly present, in the hop's three measured forms, not on a
  joined line — the hop's own joins there are the same with suggestions off,
  which quote nothing). Accepted by the practitioner as a named residue at the
  answers-follow-question plan's Task 0.6 (2026-11-17, "accepting the h5-17
  next-patient quote as a named residue").
- (s4) **The model runs on every such review.** There is no switch: a review
  with a left-out line uses the processor for up to the cap (and one window
  more) while the clinician reviews, and a suggestion window started before
  a re-render holds the model's lock until it returns (the yield works only
  between windows).
- (s5) **Routing quality is unmeasured on real speech.** The mark can be
  wrong (a plausible but wrong section, or a line that belongs nowhere);
  where an added line lands within its section is not measured. The
  harness measures what `confirm-all` would add on synthetic sets only
  (`docs/testing/validation-harness.md`, the metric amendment of
  2026-11-09).

## Cliniko API client (Cliniko workflow safeguards plan, D9; BUILT at Task 1.1, 2026-09-27; its one draft write BUILT by the cliniko-draft-write plan, 2026-09-29)

The app's offline contract is now **no connection except Cliniko's API, and
none at startup or idle**. `scribe-app` holds exactly one network-capable
module, `desktop/src/scribe_desktop/cliniko_client.py` (flow 18 of the
data-flow map); the native host has none and never imports it. It reads
(`GET`) and, since the cliniko-draft-write plan, makes ONE kind of write: a
`PATCH` that fills an open draft treatment note (THE DRAFT WRITE below). It
has three app callers, each making its client calls on a worker thread in
answer to a practitioner action or a report from Chrome, never at startup, on
a timer or while idle: the draft write (`draft_write.py`), on the Review screen's
"Write draft to Cliniko" click only — two client calls per click, the note
read then the write; the clinic registry (`clinics.py`, Phase 2) on a Validate or
Replace key press on the Clinics tab (CLINIC KEYS below), and note
verification (`encounter.py` `verify_note_context`, Phase 3) — dispatched
when the practitioner opens a recovered session for checkout or an Unreviewed
session for review and its encounter record names a Cliniko note, or when a
clinic changes while that checkout is open; and, since the safeguards plan's
Phase 4, by the Chrome bridge (`ui/bridge.py`) for a note report from the focused tab on an
allow-listed host and, once per new pipe connection, for the linked live
session's own note (NOTE VERIFICATION below; "The Chrome link" below). An
idle app with Chrome closed makes no call; a Cliniko note left open in
Chrome is verified when its report arrives, and a verified outcome is
reused for the same note for 60 s rather than re-fetched.

CONFINEMENT. Ruff TID251 bans `socket`, `http`, `urllib.request` and
`PySide6.QtNetwork` across `desktop/`; the ONE exemption is the client's
`http.client` import. `tests/test_cliniko_client.py::TestConfinement` pins the
count at exactly one, that no other module under `desktop/src` imports
`http`, `ssl`, `socket`, `urllib.request` or `PySide6.QtNetwork`, that the
native host's import closure never reaches the client, and that `clinics.py`,
`draft_write.py` and `encounter.py` are the only modules that import it. Down
the chain, `TestWriteCallSites` confines what those importers may reach: each
may import only the client names pinned for it and name only the `ClinikoCall`
methods pinned for it (the write method only in `draft_write.py`), and no
module outside the client may use a client private member except as a
class's own `self.<name>` of a member that class itself defines, call any
`x.request(…)`, subclass a client class or reach `__globals__` / `__dict__` — the
private members and the capability list are DERIVED from the client's
source, so a new one is covered with no pin change. `TestWriteSlot` pins
that a write starts only from the note engine's button slot (THE DRAFT WRITE
below). Residue: these are SOURCE checks, so a dynamic import
(`importlib.import_module`), a name built at run time, `vars()` or
`sys.modules` is outside them, and the transport's `request` is checked in
call position only; and the banned list — ruff's, and
`TestConfinement._NETWORK_MODULES` — names the
common network modules, not every network-capable API — `asyncio`,
`ftplib` / `smtplib` / `imaplib` / `poplib`, `xmlrpc.client`,
`multiprocessing.connection`, a `ctypes` call into `ws2_32` / `winhttp` or a
COM object such as `WinHttp.WinHttpRequest` through `win32com.client` are
not banned by name (none is used: today's `ctypes` loads are `kernel32`,
`user32` and `wtsapi32` only — H1 round 53 LOW-045). The runtime check is the
no-sockets integration test (host, app startup and idle, capture,
transcription, prose), which asserts zero connections whatever API opened
them — on the practitioner's host only, since CI skips integration.

WHAT IT CAN SEND (draft-write D1, Critical Constraint 1: drafts only, by
construction). The transport's allow-list (`cliniko_client._admit`) admits
exactly two request shapes and raises `ValueError` for anything else BEFORE a
connection exists: a `GET` with no body, or a `PATCH` to a path that fully
matches `/v1/treatment_notes/<id>` whose body is UTF-8 JSON — parsed as
Cliniko will read it, so an escaped key counts as the key it spells — holding
exactly ONE top-level key, `content`, whose value is an object. Both shapes go
only to a documented API host (`api.<shard>.cliniko.com` for a shard in
`SHARDS`) under `/v1/`; the method, host, path and every header name and value
must be exactly `str` and the body exactly `bytes`, and the transport sends the
plain header snapshot it checked, so what is checked is what is sent. Header
NAMES are limited to the three the client sets — HTTP Basic auth (the key as
username, empty password), `Accept: application/json`, and
`User-Agent: Clinic Scribe (<contact email>)`, the email refused on CR/LF or a
failed shape check — each once, plus, for the `PATCH` only,
`Content-Type` exactly `application/json`. So a top-level `draft`, `title`,
patient, booking, attendee or template field cannot leave, whoever builds the
request: the write can fill a note's content but cannot finalise it, create a
note, or move one to another patient, booking or template. The method string
`"PATCH"` is written once in the module (`_WRITE_METHOD`, pinned by a source
test), and its only sender is `ClinikoCall.write_draft_note(note_id,
content: DraftContent)`, whose body model has one field, `content`, and
refuses any other (`extra="forbid"`). The host is built ONLY from a
documented shard taken from the key's `-<shard>` suffix; a missing or unknown
suffix, or a key with any character outside the key alphabet (CR/LF
included), is `InvalidKey` before a request — never defaulted to `au1`. Ids
in a path are validated as 1–19 digits with no leading zero. A body JSON
cannot hold — a lone surrogate, a NaN — raises `DraftUnencodable` before any
request. Residue: what Cliniko does with the keys INSIDE `content` is
Cliniko's (the draft write sets the targeted answers only — each the answer as
read with the app's text appended below it, or the app's text for an empty
answer — in the note's own re-read content, THE DRAFT WRITE below); and
Cliniko documents a
final note as immutable, which is what stops a `PATCH` to a note finalised
after the write's own read (P.1's finalised leg: Cliniko answered 403) — the
app's request shape cannot express finalisation, but it does not by itself
stop a content write to a final note.

TRANSPORT. One `http.client.HTTPSConnection` per request, closed after, on
port 443. Every socket step (connect, each TLS/send/receive step) times out
at 15 s; the request as a whole has a 30 s deadline, checked after the
request is sent and before every body read, and every body read is
`HTTPResponse.read1` — at most one socket receive — never `read(n)`, which
loops receives until it has `n` bytes (codex round 8 PR-MED-010). A
slow-drip body is therefore abandoned as `Unreachable` at most one receive
timeout past the deadline. Bounded only per step (the named residue): a
library call that is not a body read — the connect + handshake + send, the
status line and headers, and a chunked body's framing (chunk-size lines,
their CRLF, the trailer). No redirects (`http.client` never follows one
and a 3xx is `RedirectRefused`); no proxy (`HTTPSConnection` reads no proxy
variable and `set_tunnel` is never called); `set_debuglevel(0)` pinned, so the
library never prints a request line or header. TLS: a `PROTOCOL_TLS_CLIENT`
context (certificate and hostname verified) with a TLS 1.2 minimum and the
Windows certificate store (`load_default_certs`). It is NOT
`ssl.create_default_context`, which opens the file `SSLKEYLOGFILE` names and
appends every session's secrets to it; the client's context never reads the
variable and pins `keylog_filename = None`, and
`benchmark.apply_offline_env` deletes the variable at startup while
`assert_offline_env` refuses it by name (surface 17's handling of
`LLAMA_CPP_LIB_PATH`, same shape).

UNTRUSTED ANSWERS. A body is read ONLY for a 200 and, for the `PATCH`
alone, for a 422: every other status is
final from its status line and headers, so a 401/403/404/429/3xx/5xx whose
body stalls or is cut keeps its own named error (and a 429 its reset) rather
than becoming `Unreachable` (codex round 8 PR-MED-012); the unread body goes
with the closed connection. For the `PATCH` the STATUS LINE decides
(draft-write D5): a 200 is a write Cliniko accepted whatever its body then
does — a body that stalls, is cut or fails to parse is reported as unreadable
and the answer stays `written` — and a 422's body is reduced to FIXED
categories before any exception exists: each top-level `errors` key becomes
one of Cliniko's documented treatment-note field names (`content`, `title`,
`patient_id`, `booking_id`, `attendee_id`, `treatment_note_template_id`,
`draft`) or `other`, and no key text, value or other body byte survives;
the body is dropped before `ClinikoRejected` is raised, outside any handler,
so it has neither `__cause__` nor `__context__`. An identifier-shaped key can
itself carry data, which is why the categories are a fixed set rather than a
shape filter; this surface is bounded by that set, not residue-free. Any other
4xx but 401/403/404/429 on the `PATCH` is `ClinikoRejected` with no
categories. A 200's body is read in pieces that never ask
the library for more than what is left of `MAX_BODY_BYTES + 1` (1 MiB + 1
byte) in total, plus the stdlib reader's own buffer; a body longer than
1 MiB is `Malformed` and never parsed. The status line and headers are bounded by
`http.client`'s own limits (at most 100 header lines of at most 64 KiB
each), which are the stdlib's, not this module's. A `RawResponse`'s repr
omits the body. A body that is not UTF-8 JSON, is nested past the parser's recursion
limit, carries an integer over the interpreter's digit limit, or is not a JSON
object is `Malformed`. Statuses map to named errors: 401/403
`CredentialsRejected`, 404 `NotFound`, 429 `RateLimited` (the reset header kept
only when it is short plain text), 3xx `RedirectRefused`, 5xx `Unreachable`,
anything else but 200 `UnexpectedStatus`. Library failures are classified
from the stdlib raise set, each call wrapped on its own (construction,
request, `getresponse`, the status and header read, every body read):
`ssl.SSLCertVerificationError` is `CertificateRejected`; any other `OSError`
— DNS, refused, reset, timeout, every other `ssl.SSLError`, and
`RemoteDisconnected` / `IncompleteRead` — is `Unreachable`; any other failure
(`HTTPException`, `ValueError`, the unforeseen) is `Malformed`.

SECRETS. The key is read from its source ONCE per logical call (one
verification, one Validate, or one hop of a draft write — a Write click makes
two calls, so it reads the stored key twice, THE DRAFT WRITE below), shared by
that call's requests, and on exit
the call drops its `Authorization` value and refuses further use; the client
object never holds it. What an exception raised by the module RENDERS — its
message, its repr, its formatted traceback, a log record of it — carries no
key, path, id, email or response byte: each named error's text is a fixed
sentence, and it is raised outside the `except` block that classified the
library's exception, so there is no chained context to render (a formatted
traceback prints source lines, never local values). The module holds no
logger. All pinned by `tests/test_cliniko_client.py::TestNothingLeaks` and the
per-stage cases. The exception OBJECT is another matter — RESIDUE (6).

CLINIC KEYS (Phase 2, Tasks 2.1a–2.2, D9/D10; `clinics.py`, `ui/clinics.py`).
The key is typed or pasted into a password-masked field on the Clinics tab,
read once per Validate / Replace key press and cleared at once with
`setText("")` (which also clears the field's undo history); the tab never
shows it again and no status line carries it. The check is ONE client call
on a `TaskThread` whose key source is that typed key: `GET /user` (an active
login; its role is not read — D10 as amended 2026-09-27) → `GET /practitioners`
for that user (exactly one record, and it active — a login with no
practitioner record, such as a receptionist's, is refused) →
`GET /settings/public` for the subdomain, or — when Cliniko refuses that read
to the key — a web address the practitioner types, recorded UNCONFIRMED until
a note verifies with that key on that host. The worker never raises: every
failure is a named refusal carrying a reason code and a clinic id only. Only
a validated key is stored, and only in Credential Manager
(`ClinikoScribe/<clinic_id>` / `cliniko_api_key`); `clinics.json` holds
non-secret records and the contact email, loaded fail-closed (a damaged file
empties the registry and blocks every change rather than being overwritten).
Each clinic has an in-memory `clinic_rev`: a Replace key bumps it at dispatch
and at commit, every commit and Remove bump it, and a result commits on the
GUI thread only when its captured rev is still current — so a delayed result
after a Replace or a Remove, or a check whose key was replaced between its
requests, commits nothing and cannot restore a removed clinic. Remove takes
a second, confirming click and is refused while the live session is linked
to that clinic (its `EncounterContext` names the clinic id; an unlinked
session blocks no Remove). A key field left empty (or blank) is its own
refusal, `KEY_MISSING`, before the key-shape check, on Validate and Replace
key alike. While a draft write holds that clinic (the live linked session's),
Replace key is refused too — the Clinics tab shows the write's own
`write_in_flight` line (Remove is already refused: the writing session is the
live linked one) — and in the other arrival order a Write click is refused
while a Validate or Replace key for that clinic is in flight (`clinic_busy`)
— so both requests of a write read the same stored key (draft-write D3, D9).
THE RETIRED DEFAULT-SOURCE SETTING (draft-write D14, retired by D15 on
2026-09-30): a record written while the per-clinic `default_source` setting
existed still loads — a `ClinicRecord` before-validator drops the field when
it holds either of the setting's two values, and the next registry write
omits it; any other value still fails `extra="forbid"` and the file loads
EMPTY with its load problem set (fail-closed, as for any damaged file). An
older build (Phases 3–6) reads a file this build wrote, since the field was
optional there. Write
order, so no failure leaves a key at rest that the registry does not list: a
new clinic writes the file, then stores the key (a failed store deletes
whatever it may have written, then rewrites the file without it — if either
step fails the clinic stays listed for Remove); Remove deletes the key, then
rewrites the file. Residue: a
Replace whose file write fails leaves the NEW key in Credential Manager under
the OLD record (the rev is bumped so nothing pending commits; the stored
practitioner id is then compared with the note's practitioner link at every
note verification, so a note of the new key's practitioner is refused
`wrong_practitioner` until the clinic is re-validated); a new clinic whose key store fails and whose cleanup
(the key delete or the file rewrite) also fails stays listed — with no key,
or with whatever the failed store wrote — until Remove; the typed key has
two lifetimes, both never zeroed, as (2): as a Python `str` it is held in
the dispatched request until the result is committed and the request
dropped (the check thread's closure keeps no reference, round 15 MED-006),
and separately the line edit's own storage, which `setText("")` releases
but does not zero, may keep the bytes until Qt or the allocator reuses
them, whatever the commit does.

NOTE VERIFICATION (Phase 3, Tasks 3.1–3.6, D3/D4/D11; `encounter.py`, the
checkout in `ui/main_window.py`). `verify_note_context` runs on a worker
thread and never raises: it refuses a note whose URL host is not the clinic's
recorded host before any request, then makes ONE client call whose key source
reads Credential Manager once (`KeyStore.retrieve`; a failed or empty read is
the named refusal `key_unavailable`, not an exception). That call is
`GET /treatment_notes/<id>` — the answer's own `id` must be the requested
note's, or it is `answer_unreadable` (H3 round 47 SEC-002: an answer for one
note's URL carrying another note is never verified, and never written back
over the requested note), the note's patient link must equal the URL's
patient, the note must be an open draft (`draft` true, `finalized_at`,
`archived_at` and `deleted_at` null), its practitioner link must equal the
clinic's recorded practitioner — then `GET /patients/<id>` and, when the note
links one, `GET /bookings/<id>`. Every assumption about those answers' shape
sits in one commented block (Task P.1, clinic 1; clinic 2 owed); an answer
without it is `answer_unreadable`. Outcomes: VERIFIED (a context of ids and a
timestamp), `unverified_offline` (a connection failure, timeout, 5xx or 429 —
ids only, never a write target), or a named refusal carrying a reason code
only. The patient's display name (control and format characters replaced,
one line, at most 120 characters) and the appointment time travel as a
separate `NoteDisplay`, in memory only: no model, record, log line or file
holds them — with ONE exception since the privacy-professional-controls plan:
at Complete the display name the app holds for THAT session (matched by
session id: the bridge's verified Start display, else its live
re-verification, else a checkout's Verified result — D5) is written into the
session's Past-sessions entry label, encrypted under the entry's key, and
nowhere else ("Privacy and professional controls" below) — apart from, since
0.5.0, that same ciphertext inside a backup the practitioner makes, its entry
key wrapped under the passphrase ("Past-sessions backup and restore" below). Phase 3 showed them nowhere; since Phase 4 the Chrome bridge
shows them — on the Record page (and, since 0.4.0, the header strip) and in `state`, for a verified note only
("The Chrome link" below). A result is applied on the GUI
thread only when it is the one the current checkout dispatched (request
identity) and, for the ledger, only for the current connection generation,
the current report run, the same target and an unmoved `clinic_rev`; its
per-note throttle reuses a VERIFIED outcome for the same note, connection
and `clinic_rev` for at most 60 s (never a refusal or an offline outcome),
and drops expired entries — with their display strings — at the next
report. THE RATE (round 57 SEC-009, practitioner decision 2026-09-28;
`ui/bridge.py`; the bridge's checks only — a checkout's one re-verification
is a practitioner action outside it): no two verification calls START less than 1 s apart — a
check inside that spacing waits in its kind's slot, where a newer check of
the same kind replaces it, and a single-shot timer starts it; nothing sleeps
on the GUI thread, a waiting check keeps the tags the stale-result guard
checks, a waiting REPORT check starts only while the ledger still awaits it
(`VerificationLedger.awaits`; codex round 65 PR-LOW-350 — a tab that closed
or moved on while it waited leaves no call behind, whether it waited inside
the spacing or behind a running check), and the window's close waits for it
like a running check. THE COOLDOWN (draft-write D13): one per-clinic
`encounter.RateLimitLatch`, owned by the main window and handed to the
bridge, is shared by the three paths that make note calls — the bridge, the
checkout re-verification and the draft write — so a 429 any of them sees
stops the others too; each reads and records it on the latch's own clock.
After a
429 the clinic's bridge checks are answered `unverified_offline` WITHOUT a call for
60 s from that 429 (a fixed window: only a real 429 starts one, the
window's own answers never extend it, and `RateLimited.reset` is not read) —
the checkout shows the same rate-limited line without a call, and a Write
click is refused `rate_limited` (at the click, and again before the write's
`PATCH`, codex round 35 PR-MED-038); the Clinics tab's Validate / Replace
key is outside the latch (a practitioner press, three GETs);
recording stays allowed, and — as with any offline answer — the outcome
stands until the note is checked again (a new run, a reconnect or a clinic
change); nothing re-checks when the minute ends. Neither timer ever starts a
call on its own: the spacing timer (a precise single-shot timer) only starts
a check a report, a reconnect or a clinic change (Replace key / Remove)
already asked for, so the offline contract (no call at startup or idle)
holds. Residue (H1 round 53 LOW-046, narrowed): the throttle still
bounds concurrency and now the rate — at most one logical call (up to three
GETs) per second — but a report for a different note still starts a new
run, an answer for a run that has moved on is still dropped before it can
be reused (SEC-008, recorded for H3a), and a refused or offline outcome is
never reused, so fast switching between notes keeps one call a second
running for as long as it lasts. The logging tripwire refuses `patient_id`, `treatment_note_id` and
`patient_display_name` field names in a log payload.

THE ENCOUNTER RECORD. `SessionController.start` refuses without a
`ConsentAttestation` (the practitioner's tick; the Record page never
pre-ticks it and clears it after every Start) and binds it to the optional
`EncounterContext`: an unlinked consent names no note; a linked one names
exactly the context's note and, if it names a practitioner (the field is
optional, D3), the context's practitioner — `linked_consent`, the only
production constructor of a linked consent, always names it. The same rule
runs in `RecordingSession` and `EncounterRecord`, so no construction path
skips it.
Start writes `encounter.enc` (consent plus context, ids only — and, since the
pilot plan's schema v2, the recording's mode, normal or shadow) under the
session key with AAD `encounter:<session_id>`, after `key.dpapi` and before
any audio, for EVERY session, linked or not; a failed write refuses the
start. It is decrypted on checkout only (Critical Constraint 7) — a
recovered session opened for checkout, or an Unreviewed session opened for
review, whose adoption is its checkout (OPEN FOR REVIEW below) — plus ONCE
per Unreviewed session at app start to rebuild the reminder index (ids only
kept; the one start-up exception); the recovery listing learns only whether
the file exists, and the sweep and the periodic refresh never read it. A
missing or unreadable record reads as "consent unavailable": that session is
treated as unlinked and has no write target — and, since the pilot plan, as a
SHADOW recording, so its note cannot be copied either ("The pilot" below). The
record is the
session's and goes with its key — at Complete (every Complete also removes
the session directory), Discard or expiry — and is never copied into a
Past-sessions entry. Since the privacy-professional-controls plan the
durable evidence is the session's AUDIT ROW, written at Start before
anything else of the session exists: the consent time and text version,
`linked`, the verification state and the clinic, practitioner, user, booking
and treatment-note ids — never the patient id or a name — kept 7 years, with
the write's outcome and the deletion added as they happen ("Privacy and
professional controls" below). Its
consent is the practitioner's tick on the Record page or the panel's box
as relayed by the extension (pipe residue (1)(a) below): what it records is
that the tick was given, not that consent was gained.

THE WRITE-BACK GUARD (Constraint 6). `writeback_context` is the only route to
a `VerifiedTarget`: it needs a bound consent, a context whose clinic is
still registered with the same host and practitioner, and — for a live
session and a checked-out one alike — a re-verification of that same note,
dispatched under the clinic's CURRENT `clinic_rev`, that came back VERIFIED.
A verification made at Start or stored in `encounter.enc` is never enough on
its own (round 20 MED-012): a Replace key or Remove since then moved the rev.
Everything else is a named refusal. Its production caller is the draft
write's `draft_write.prepare_write`, which builds the guard's subject from the
live session's consent and context and the click's OWN note read (hop 1
below), so a checkout's stored result or the bridge's reconnect re-check is
never accepted (draft-write Constraint 3); `writeback_context` gains no age
bound — the freshness comes from each click making its own read. The main
window's `live_writeback_target` and `recovered_writeback_target` remain, but
nothing in production calls them; the crash-recovery checkout has no note
review and cannot write, and an Unreviewed session opened for review writes
through the live session's Review screen like any other. `encounter.py` itself has
no write method; the client's one write is reached only from `draft_write.py`
(CONFINEMENT above).

THE DRAFT WRITE (cliniko-draft-write plan, D1–D15; Phases 1–5 built
2026-09-29, Phase 7 — D15, append instead of refuse — built 2026-09-30;
`draft_write.py`, `ui/main_window.py` `_on_write_requested`,
`ui/note.py`). After the clinician Saves a ratified note of a LINKED
recording, one click on the Review screen's "Write draft to Cliniko" fills the
Cliniko draft treatment note the recording was started from — never a second
note, never anything but the note's `content`. What the structure enforces:
- ONE START. A write, and the reconcile of an earlier one, starts only from
  that button's slot, `MainWindow._on_write_requested` — never at startup, on
  a timer, from the sweep, on a clinic change or a reconnect (Constraint 2).
  `TestWriteSlot` pins, on the source, that the hop functions are named
  outside `draft_write.py` only there and in `_after_hop1`, that the slot is
  connected exactly once, to the note engine's `write_requested`, and that the
  signal is emitted only by the button's click handler, which is connected
  only to the button's `clicked`. Residue: a programmatic
  `write_button.click()` or `clicked.emit()` elsewhere, and names built at run
  time, are outside a source pin — such a call still passes the handler's
  click-time checks and the slot's whole check order, so it can only write a
  saved, ratified, linked note.
- REFUSED BEFORE ANYTHING IS SENT, in the slot's order: a write already in
  flight; a click for a session that is no longer the live one; an unlinked
  (desktop-started) session; an unreadable write record, or one already
  `written`; the session lock; a recovery resume running; a Validate or
  Replace key for that clinic in flight; the clinic's 429 cooldown; a clinic
  no longer set up. Then the write RESERVATION is taken (the controller's
  existing custody reservation plus a writing marker, D9) BEFORE any worker
  starts, and — under it — a note from the test provider (`mock-…`, D10) is
  refused.
- A FRESH READ FOR EVERY CLICK, TWO REQUESTS (D3 as amended by D15). Hop 1,
  on a worker, is ONE client call with the key read once and ONE request,
  `GET /treatment_notes/<id>` — it IS the click's verification (the answer's
  own note id, the note's patient link, open-draft state and practitioner, as
  NOTE VERIFICATION
  checks them; no template, patient or booking read), so it sits as close to
  the `PATCH` as the design allows. Then, on the GUI thread, in
  `prepare_write`'s order: `writeback_context` over that read; the match on
  the note's own content; the write record's reconcile (the saved note's
  identity, then for an open attempt the match it was written under and its
  expected final answers); the repeat guard; the open-attempt retry check;
  the append and its digests; the full body. The `attempting` record is written to disk
  BEFORE hop 2 is dispatched (Constraint 5). Hop 2, on a worker, is its OWN
  client call, re-reading the same stored key (Replace key and Remove are
  refused for the writing clinic meanwhile), and makes the `PATCH` alone. The
  latch is read at the click and again before the attempt is recorded. The
  workers do network I/O only; the record, the reservation, the guard and
  every Qt call are on the GUI thread (Constraint 7), and any raise after the
  reservation releases it.
- MATCH, APPEND, BODY (D4, D7, D15). The note's own template profile is
  bound against the current config and matched to the note's OWN content by
  section and question NAME (the template itself is not read), each exactly
  once, one question per target, of the target's type; a missing, repeated or
  mistyped name, or a section the profile leaves unmapped by oversight,
  refuses `template_mismatch` and nothing is dropped silently.
  THE APPEND NEVER REPLACES AN ANSWER (D15): for each matched question the
  note writes to, an EMPTY answer — absent or null, or a string whose visible
  text is empty and that holds no content that is not text (a blank paragraph
  or whitespace is not writing) — receives the app's text; ANY OTHER string —
  typed text and the template's starting prompts alike, an image, a rule or
  an embed included — is kept BYTE-FOR-BYTE (never re-rendered or
  normalised; only the app's own text is NFC-normalised), then ONE empty line
  (`<p><br></p>` in a rich-text answer, a blank line in a plain one), then the
  app's text. The write refuses `note_unreadable` before any attempt — the
  app never appends to what it cannot read — for an answer that is neither a
  string nor null, HTML the parser cannot read, or an answer whose appended
  form would not read — to Python's HTML parser, which is the check — as
  the answer before it followed by the app's own lines (markup the parser
  sees hiding what follows it, such as an unterminated comment, or taking it
  in as its own text, such as an unterminated `<script>`; round 40 LOW-001
  and H1 round 45 LOW-001 — the record's two digests below must differ;
  markup a browser hides but the parser shows is residue (f)). A second
  recording's write into a note an
  earlier write or the clinician filled appends below it. Emptiness and every
  digest are over normalised VISIBLE text, type-aware: a `paragraph` answer
  is HTML and is decoded to visible text exactly once, a `text` answer is
  never decoded, then whitespace is collapsed, blank lines dropped and NFC
  applied. The body is the click's re-read `content` with only the matched
  answers set to their final answers (the app's rich-text part is one `<p>`
  per line, HTML-escaped, no other tag; the attestation checkbox question is
  never answered), so every other question, checkbox array, unknown field
  and untargeted answer round-trips as Cliniko sent it (confirmed on clinic
  1's template by P.1 Q4). A note with no writable content refuses
  `nothing_to_write` before any attempt; a lone surrogate refuses
  `answer_unreadable` before any attempt too.
- NO TEMPLATE, DEFAULT-SOURCE SETTING OR OWN-DEFAULTS FILE IS READ (D14
  retired by D15, 2026-09-30). The write makes no Cliniko template `GET` and
  reads no per-clinic default-source setting and no own-defaults file: the
  setting, the own-defaults loader and the Clinics tab's "Starting text"
  group are gone. What it still reads locally is the session's own records
  (`write.enc`, and the saved `note.enc` with its identity) and the current
  note config (to bind the note's template profile). An own-defaults file a practitioner made
  under `%LOCALAPPDATA%\ClinikoScribe\config\template_defaults\` is read by
  nothing; the app never wrote it and does not delete it.
- THE WRITE RECORD `write.enc` (D5; schema v2 since D15): one document per
  session, AES-GCM under the session key with AAD `write:<session_id>`,
  rewritten atomically at every transition — the attempt number, times, the
  profile's target ids, the SHA-256 of the saved note's plaintext
  (`note_identity`), per written target a SHA-256 digest of its normalised
  EXPECTED FINAL answer and one of its normalised answer AS READ by the
  attempt's click (an empty answer digests the empty text), a digest of
  where they were written (the matched labels, hashed), the body's digest and
  the outcome (`attempting`, `written`, `refused` with its reason,
  `unknown`). `prepare_write` keeps the two digests different for every
  written target; a schema-v1 record (Phases 3–6) reads as
  `record_unreadable`, fail closed. It holds ids and digests
  only — no note text, no Cliniko answer, no Cliniko id. It is written only
  through the write reservation (`with_write_custody`), and everyone else
  reads only its content-free status (`write_record_status`). The OUTCOME is
  decided by the HTTP answer alone: a 200 is `written` and never relabelled;
  a 401 is `key_rejected`; a 403 just after hop 1 verified the note with the
  same key is `finalised_before_write` (P.1's finalised leg); 404, 422 and any
  other 4xx but 429 are refused (Cliniko applied nothing), and so is a key
  that cannot be read or is refused before any request (nothing was sent); a
  429, a redirect, a 5xx, a timeout, a lost connection, a TLS failure, no
  readable status line or any unforeseen failure is `unknown`, and
  so is a trailing `attempting` left by a crash. There is NO automatic retry:
  the next click re-reads the note and, for an open attempt written under the
  same match (another — the profile changed since — is `write_uncertain`),
  first compares every targeted answer's normalised digest with the record's
  expected final digests — all equal (and at least one target) means the
  earlier write landed, recorded `written` with no second `PATCH`, so a
  resend never appends twice; all equal to the digests AS READ means nothing
  landed and nothing changed, and the next attempt is built from the CURRENT
  read; anything else is refused `write_uncertain` ("An earlier write may
  have reached Cliniko …"). A cleanly `refused` attempt (Cliniko applied
  nothing) is followed by a new attempt built from the current read, except
  as the repeat guard below says; once the click's read of the record shows an
  open attempt, the refusal lines that follow carry that sentence first (the
  lines `ui/models.py` `WRITE_UNCERTAIN_PREFIXED` names — not
  `write_in_flight`, which is that very write, nor a refusal met before the
  record read, nor the lines that already say the outcome is open). A `refused` / `finalised_before_write`
  record whose note re-reads as a DRAFT is refused `write_forbidden` before
  any `PATCH` (the repeat guard). Once any attempt exists the saved note is
  FROZEN for that session: Regenerate (including "Regenerate (replaces the
  saved note)"), a second Save and "Delete note and complete without one" are
  refused (`write_pending`; "Cancel review and regenerate" is already disabled
  once the note is saved) — decided on the Review screen for the live
  session, from the record's content-free status, so the controller's plain
  `complete` does not read the record itself (the enforcing gate is that
  screen, the only route a written session takes to it); an unreadable record refuses the write and shows its own
  line (`record_unreadable`), never a Cliniko rejection.
- COMPLETION IS SEEN (D6; Task 2.1 on P.1 Q5). A `written` outcome releases
  the reservation and completes NOTHING: the Review screen keeps Copy and says to
  reload the note in Chrome and press Complete once it shows there; Write
  stays disabled and no further request is made for that session. Only the
  Review screen's Complete, when the record reads `written` for THIS saved
  note, runs `complete_after_write`: under one controller lock it re-checks
  the reservation, the record and the saved note's identity, then fsync →
  decrypt-verify → the Past-sessions entry written, verified and published
  (privacy-professional-controls C1) → key deleted → in-memory key destroyed →
  the entry's marker and the directory removed best-effort → session refs
  forgotten — the same one store primitive every Complete path uses. Any refusal or failure keeps the key,
  the record and the queued session, and the next Complete retries. A custody
  action that fails on an error the app did not author (a disk, permission or
  store error) shows one fixed reason, "an unexpected problem on this computer
  stopped it", never the error's text or type: that text can name the
  session's directory (round 49 PR-LOW-044; `ui/models.py`
  `custody_refusal_text`, shared by every custody status line — Start, Pause,
  Resume, Finish, Save, Complete, Discard). The controller's own refusals and a
  capture error keep their authored text; a capture error adds only a device
  number and PortAudio's message, never a path.
- NAMED RESIDUES (P.1 on clinic 1, 2026-09-29, D15 and the reviews):
  (a) NO CONDITIONAL WRITE. Cliniko documents no version check on treatment
  notes, so an edit the clinician SAVES in Cliniko's editor between hop 1's
  note read and the `PATCH` — to any question, targeted or not — is
  reverted by the full body (P.1 Q6 reproduced both); for a targeted question,
  text typed in that window is lost, because the append was built from the
  earlier read. The window is kept to the time between two requests; the
  status line says to reload.
  (b) AN ALREADY-OPEN EDITOR WINS. Saving a Cliniko editor that was open
  before the write overwrites the written draft (P.1 Q5) — the reason
  completion waits until the clinician has SEEN the draft in Chrome; the app
  cannot detect it.
  (c) CLINIKO SANITISES RICH TEXT (P.1 Q1): the bytes it stores differ from
  those sent while the visible text survives one decode, so every comparison
  is over normalised visible text. It may rewrite or drop the append's empty
  separator paragraph (Task P.3 checks it by eye): if dropped, the app's text
  still lands below the answer with no gap — a format question, not a
  safety one — and reconcile is unaffected, since the digests drop blank
  lines.
  (d) "FINALISED" IS AN INFERENCE. A `PATCH` 403 is read as "the note was
  finalised before the write reached it"; a key whose Cliniko role may read
  notes but not edit them would show that line ONCE, and the repeat guard
  names it on the next click (`write_forbidden`).
  (e) AN EDIT BETWEEN AN UNKNOWN ATTEMPT AND THE RETRY. When a targeted
  answer changed after an attempt whose outcome is unknown — it reads as
  neither the expected final answer nor the answer as read — the app cannot
  tell the clinician's edit from its own write, so the retry is refused
  `write_uncertain` (fail closed); Copy remains, after the clinician checks
  the note in Cliniko.
  (f) AN ANSWER THAT HIDES OR SWALLOWS WHAT FOLLOWS IT, as Python's HTML
  parser reads it, refuses `note_unreadable` (round 40 LOW-001, H1 round 45
  LOW-001): the app's text would not show below it as its own lines, and the
  record's digests might not tell a landed attempt from one that did not
  land. The check is the parser's view, not a browser's: an element a
  browser hides but the parser reads as text — an unclosed `<div hidden>` or
  `style="display:none"` block, `<template>`, `<select>`, or (on Python
  3.12/3.13) a `<textarea>` / `<title>` left open — passes it, and the app's
  text would land inside it, unseen (H3 round 47 SEC-001). Cliniko's
  sanitised answers are not known to hold such markup, and seen completion
  (the clinician looks at the draft before Complete) is the net; the
  clinician copies instead.
  (g) AFTER COMPLETION THE SESSION IS GONE; CLINIKO HOLDS THE RECORD. The
  session — audio, transcript, `note.enc`, `encounter.enc`, `write.enc` — is
  gone with its key. What remains: the draft in Cliniko, which the clinician
  still finalises (the system of record); the session's Past-sessions entry
  (transcript, saved note, generated note — never the write record, and never
  audio unless the recording was kept under written development consent,
  "Kept recordings" below)
  for the practitioner's retention setting; and its audit row, with the
  write's attempts, last outcome and written-at, for 7 years
  (privacy-professional-controls plan; "Privacy and professional controls"
  below). The write record's per-question digests do not survive Complete,
  so evidence of exactly what a write changed is Cliniko's own history.
  (h) KEPT MEANS KEPT: typed text and the template's prompts stay above the
  app's text, and the clinician removes any prompt they no longer want in
  Cliniko (the practitioner's choice, "Keep prompts, add below", D15).
  (i) The written note text leaves the machine in the request body, to
  Cliniko, inside TLS, by the clinician's click — the purpose of the feature.
  (j) The shipped template profile was corrected to clinic 1's recorded
  template (every writable question rich text); clinic 2's template is
  unverified until its own P.1, so there the write-time match is the check.

RESIDUE. (1) The TLS trust decision is the Windows store's: a root installed
there — a TLS-inspection proxy's, or a same-user attacker's — is trusted like
any other, and the key then crosses that proxy (inside boundary 2 for the
same-user case; OS hygiene otherwise). (2) The key is a Python `str` and the
Basic token is derived from it; neither can be zeroed, so "dropped" means the
module's own references go and the bytes live until the allocator reuses
them — the same residual as session keys (LOW-009); (6) lengthens that
lifetime. (3) Credential Manager access is
same-user by design (boundary 2): any process in the user's session can read
the key. (4) A key is typed or pasted into the Clinics tab; a paste passes
through the Windows clipboard, whose history and cloud sync are OS features
outside the app — the tab says so beside the field and asks the practitioner
to clear it there; the app does not clear it. (5) The contact email and the
requested ids leave the machine to Cliniko by design, inside TLS — and, for a
draft write, the note's whole re-read `content` with the ratified note's
text in its matched answers (THE DRAFT WRITE, residue (i)). (6) An
exception raised during a call keeps, through its `__traceback__`, every frame
it unwound through with that frame's locals — `raise … from None` removes the
chained CONTEXT, not the frame chain. While that exception object is alive
(bound past its `except`, stored by a caller, `sys.last_exc`, a debugger), it
references the key (an `InvalidKey` raised by `shard_of_key` before
`ClinikoClient.call` deletes its local), or the Basic token (`ClinikoCall._send`'s
local `headers`, in the traceback of every error raised through the transport
or `_interpret`), with the path, ids and response bytes — and, for an error
raised inside `write_draft_note`, the draft it was sending (`content`, and
the serialised body when the transport raised), which is note text — past
the logical call's end, until the exception is dropped (codex round 9
PR-MED-030; `draft_write.send_write` binds each one only inside its `except`
clause, which Python unbinds at the clause's end). Nothing
RENDERS them (SECRETS above); this is memory lifetime inside boundary 2, the
same class as (2). Clearing the frames in the client
(`traceback.clear_frames`) was rejected: it would also wipe the caller's
finished frames and still miss the pre-`yield` `InvalidKey`.

## The Chrome link: protocol v2, the named pipe, the bridge and the host's relay (Cliniko workflow safeguards plan D2/D4; BUILT at Tasks 4.1, 4.2, 4.4 and 4.5, 2026-09-27; Task 4.3 decided (b))

What exists: the v2 message contract, the app's pipe server, the bridge that
turns reports and commands into the app's decisions, and the native host's
two-way relay between Chrome and that pipe (data-flow map flows 1 and 19).
TASK 4.3, DECIDED (b) on 2026-09-27 under the practitioner's overnight
pre-authorisation to follow the executor's recommendation (revisable by the
practitioner): no peer-identity gate beyond the Windows session and the
user-only DACL; the same-user residue below is accepted as boundary 2. The
optional log-only tripwire was built: each end logs the other's executable
path at connect (`pipe_peer`), gating nothing.

PROTOCOL v2 (Task 4.1, both mirrors tested against `protocol/fixtures/`).
Enforced by the parsers: `context`, `command` and `state` require the nonce on
the Chrome wire and carry none on the pipe; every payload has a closed key
set (extra keys and an explicit `null` refused), strict booleans and
integers, and every string and array bounded by `meta.json`'s `limits`
(lengths in code points); Cliniko ids are digit strings matching
`^[1-9][0-9]{0,18}$`; a clinic host must be a `<subdomain>.<shard>.cliniko.com`
name. Shape rules: a host exactly on a Cliniko page, ids exactly on a
treatment-note page; `start` carries a target and the consent tick and no
session reference; `resume`, `finish`, `discard`, `resume_previous` and
`open_review` must name their session; only `discard` carries the confirming
second click; display strings only on a VERIFIED report; an unlinked live
session names no ids; an app that is not running reports nothing else.
RESIDUE: (1) these are SHAPE checks — a well-formed id can name any note,
and a well-formed host any Cliniko account; the allow-list check and the
verification are the bridge's. (2) The TypeScript mirror cannot tell `1.0`
from `1` (a JSON number); Python refuses the float.

THE PIPE (Task 4.2, `pipe_server.py`). Enforced by the OS: the name
`\\.\pipe\ClinikoScribe-<user SID>` (the developer build's is
`\\.\pipe\ClinikoScribe-dev-<user SID>`, `identity.pipe_prefix`; installation
plan D3 — its own host connects only to its own app) is created with
`FILE_FLAG_FIRST_PIPE_INSTANCE`, so a name already held — by an earlier app or
by anything else — makes creation FAIL (`PipeUnavailable("name_taken")`) and
the app never shares it; `nMaxInstances = 1`, so one client at a time;
`PIPE_REJECT_REMOTE_CLIENTS`; and a PROTECTED DACL with one entry granting the
current user (nothing inherited), with that user as the pipe's explicit
owner (round 57 SEC-013), and a Medium mandatory label with no-write-up,
no-read-up and no-execute-up, so a LOWER-integrity process of this user
cannot open it at all (round 57 SEC-014; a test proves a low-integrity
child is refused). Enforced by the code: inbound frames are
bounded at 1 MB (flow 1's framing) and must be nonce-free `context` or
`command` envelopes — anything else closes that connection; a frame queued
for one connection is never written to the next: a connection's writer only
takes its own connection's frame, and the server waits until the old writer
has ENDED before it disconnects, closes or accepts anything (round 57
SEC-016; a writer slow to be scheduled delays the next client, never
reaches it); stop is prompt in every state; a client that connects and closes
before the server's connect call does not end the server (round 57
SEC-002), a descriptor Windows refuses at creation is `create_failed` like
any creation failure (round 65), and any other end of the serve loop — a
failed connect, an unexpected error — reports the current connection lost
(a linked recording pauses) and then tells the app, whose Record page
shows the "Chrome link unavailable" line (round 57 SEC-017). RESIDUE
(accepted under Task 4.3 (b) as boundary 2 — these are things the design
does NOT prevent, not controls): (1) the DACL admits
every process of THIS user — the same-user attacker of boundary 2 — which,
while the slot is free, can:
  (a) forge a `start` with the consent tick set — the app cannot see the
      side panel, so a forged tick is indistinguishable from a real one;
  (b) read the patient's name for a note id of its choosing through
      `state` — it reports that note on an allow-listed host, and the bridge
      verifies it with Cliniko and publishes the name;
  (c) hold the only pipe slot — the Chrome link is then down (the host sees
      the pipe busy and tells Chrome the app is not running);
  (d) drive `resume_previous` (built in Task 5.2) — it names the live
      session's reference and resumes that PAUSED session once a report
      names its own note, a report the same process can also forge; ids
      only, and the extension builds any URL from the allow-list;
  (e) read the Unreviewed banner for a note id of its choosing and send
      `open_review` for the reference it names (Task 5.5) — ids and a count,
      no name; it opens only that session on the desktop.
The same attacker already has more without the pipe: it can read the
Cliniko key from Credential Manager and query `/patients/<id>` itself, use
the microphone, and repoint the host registration. (2) A same-user process
that creates the name BEFORE the app, with the app's own DACL, PASSES the
host's verification (below: same session, same user, same DACL, same owner) — the host
then relays Chrome's reports and commands to it and its `state` to the
panel. The app, finding the name held, says the Chrome link is unavailable
on the Record page, and both ends log the other's executable path
(`pipe_peer`) — a tripwire, not a gate. A squatter of ANOTHER user, or one
with any other DACL, fails verification: a hard error in the host. The user
check reads the token of the process id Windows recorded when the pipe was
CREATED, so another account in the same Windows session that created the
pipe with the app's DACL, handed the handle on and exited, then waited for
that id to be reused by one of this user's processes, would pass that check
— the OWNER check closes it (round 57 SEC-013): a standard account cannot
make another user's SID the owner of what it creates. (3) Administrators and SYSTEM are outside this boundary
(OS trust). (4) Since H3a (round 57 SEC-014) the pipe's Medium no-read-up
label keeps a LOW-integrity process of this user from opening it (Windows'
default label blocked only writes, so such a process could have received
`state` and held the only slot). What remains is (2)'s case for such a
process: one that creates the name BEFORE the app, with its own low label.
The host does not yet check the server's integrity level — extending Task
4.3's checks is the practitioner's, recorded for the next Task 4.3
revision.

THE HOST'S RELAY (Task 4.4, `native_host.py` + `pipe_client.py`). Enforced:
before a single frame crosses, the host VERIFIES the pipe's server — its
process runs in the host's own Windows (Terminal Services) session
(`GetNamedPipeServerSessionId` = the host's `ProcessIdToSessionId`; the
session, not the logon session — another account signed in to the same
session shares it), its
token user is the host's user SID, and the pipe's DACL is exactly the one
the app creates (protected, one ALLOW entry for that SID with no ACE flags
and the full access `GA` grants — type, flags, mask and SID all compared,
codex round 28 PR-LOW-142), and the pipe object's OWNER is the host's user
SID (round 57 SEC-013, practitioner decision 2026-09-28, extending Task 4.3
(b)'s checks; the app sets it explicitly, `O:<SID>` in `pipe_sddl`, so the
owner check adds no refusal of its own for an app started elevated — whose
default owner would be Administrators — which still meets the unchanged
user-check residue (2) below; a refusal is logged as `relay_refused` with
`state=owner`, no identifiers). A pipe that
exists but fails any check, whose check cannot be made (an elevated or
another user's server whose token the host may not query), or whose DACL
shuts the host out, is `ServerUnverified`: a typed `error` to Chrome and
exit 1, never a retry. The host opens the pipe with
`SECURITY_SQOS_PRESENT | SECURITY_IDENTIFICATION`, so a server can identify
the host but never impersonate it. Chrome -> app, a `context` or `command`
is relayed only with THIS session's nonce (a wrong or missing one is the
fatal `bad_nonce`, as for `ping`), and with the nonce stripped; app ->
Chrome, only a valid nonce-free `state` is relayed, re-validated and
stamped with the nonce — anything else ends that pipe connection. A write
to the app that fails or times out ENDS that connection too (part of a frame
may be on the pipe): the message is dropped, never retried or followed on
the same stream, and the host reconnects. Only the relay thread closes the
pipe handle, after its read has settled; the host's shutdown and a failed
write only signal it (codex round 28 PR-MED-140/141) — even a shutdown
that outlives its join timeout closes nothing (the handle then goes when
the read settles or, at the latest, at process exit), and a retired or
stopped connection refuses every further write BEFORE any I/O, the retiring
write also making the link non-current at once (codex round 30
PR-LOW-160/PR-MED-161). While the
app is absent or the slot busy, the host sends `state{app_running:false}`
once and re-waits (one bounded attempt at a time); it exits on Chrome's
EOF. It logs message types, states and the peer's path — never a relayed
payload. RESIDUE: (1) pipe residue (2) — verification cannot tell this
user's programs apart. (2) An app run ELEVATED while Chrome's host is not
fails verification wherever Windows refuses the host a query of the app's
token (not measured on this host): the Chrome link then stays down with the
host's error until the app runs normally — fail closed.
(3) A message from Chrome while the app is absent is dropped, not queued;
the panel shows "not running" meanwhile.

THE BRIDGE (Task 4.5, `ui/bridge.py`). Enforced: the pipe thread only emits
queued signals, so every decision runs on the GUI thread, which alone
touches the controller and the screens; a new client or a disconnect bumps
the verification ledger's `conn_gen` and clears every report, so a result
tagged with an earlier `(conn_gen, seq, target, clinic_rev)` is dropped and
Start needs a fresh report on the new connection (D4); only the latest
focused tab's report feeds the ledger, and only a note page on an
allow-listed host is verified. `start` is refused unless its `state_rev` is
the last one sent, its target is that bound report, the report is verified
or `unverified_offline`, no session is active, no note review holds the
generation lease and a microphone is selected; an `unverified_offline` Start
records, and its note can be written only once a Write click's own read of
it verifies (Constraint 6; THE DRAFT WRITE above). `resume`, `finish`,
`discard` and `resume_previous` are refused BEFORE their slot runs unless
their `session_ref` is the live session's; `pause` needs no reference
(fail-safe); `open_review` names a RETIRED session and is refused unless its
reference resolves to a session still in the reminder index (the "Open for
review" paragraph below). Resume is governed by the pause rule's resume
check (next paragraph).
Refusals travel in `state.last_refusal`, never as `error` (Constraint 9).
The patient's name reaches `state` and the Record page (a plain-text
label) — and, since 0.4.0, the window's header strip (ui-refresh plan D4, C8:
the link line, plus the live line while a linked recording is live or queued,
built from the view's own fields, never by splitting the Record page's text;
withheld while the Past sessions page is current, so "Hide names" keeps its
meaning) — only from a note Cliniko verified, and has TWO in-memory lifetimes
(codex round 29 PR-LOW-151): the BOUND REPORT's name is published while that
verified report stays bound — before any Start, and after a recording ends
— and is no longer published once the report changes (another note or tab,
a closed tab) or its `clinic_rev` moves; in memory it stays in the ledger's
reuse entry until that entry is pruned (at the first check dispatched after
its 60 s window) or the connection ends; the LIVE
SESSION's name (from the verification its Start used, and its reconnect
re-check's) is held for that session and goes when it ends (round 25
LOW-019). The bridge holds no logger. The reconnect re-check counts only
while its clinic is unchanged (D9): a Replace key or Remove voids it and
checks again under the current key, or reports the clinic gone (codex round
29 PR-MED-150). RESIDUE: (1) the consent tick is the extension's assertion
(pipe residue (1)(a) above). (2) The reconnect re-check of a linked live
session is shown on the Record page only; the draft write does not read
it — each Write click makes its own note read (MED-012; Constraint 3). (3)
The name is on screen while the session records — since 0.4.0 on every page of
the window while the session is live or queued (the header strip, withheld on
Past sessions) — the same exposure as Cliniko's own page. (4) The snapshot is rebuilt every 500 ms and on every
event, so what the panel shows can trail the controller by that long; the
controller still refuses any transition that is no longer legal.

THE PAUSE RULE AND THE BLOCK (Tasks 5.1–5.3, `context_rules.py` +
`ui/bridge.py`; D5, D6). Enforced, by the app alone (Constraint 3): for a
LINKED live session, the bridge puts every report to the rule against the
tab that session is bound to — its bound tab changing note or patient,
leaving its note (any other page, including one off the allow-list) or
closing, and the focused tab reporting another note or Cliniko's login
page, each pause a recording and set the resolution block; so do pipe loss
and a new pipe client; machine suspend (`PBT_APMSUSPEND`, the main window)
and — D5 as amended by the practitioner on 2026-09-28 — the Windows session
LOCKING (`WM_WTSSESSION_CHANGE` / `WTS_SESSION_LOCK`) pause ANY recording,
linked or not (a linked one also gets the block). The Phase 5 smoke found
that a Modern Standby machine (S0 low power idle, no S3) never sent the
window the classic suspend broadcast, so the main window now registers for
both (`system_events.py`: `RegisterSuspendResumeNotification` with the
window handle, and `WTSRegisterSessionNotification` for this session) after
it exists, and gives both back on close, at quit and after a failed start;
a refused registration never raises and is shown on the status line and
the Record page. A suspend that finds no recording — as one delivered
INSIDE a Start would, while the device opens — is looked at once more
after that dispatch returns, and pauses the recording the Start made
(round 57 SEC-021; nothing happens when there is still no recording). An
UNLOCK resumes nothing, and a suspend or lock also
ends a clicked "Resume previous" still waiting for its note's report, so no
report arriving behind a locked screen resumes. LOCKED UNTIL UNLOCK (codex
round 51 PR-MED-300): a Resume or "Resume previous" click already on its way
through Chrome when the lock arrived would otherwise be handled after the
lock's pause, so the lock message sets a flag during its own dispatch —
before the queued pause runs — and the one resume check every path runs
(the Record page's Resume, the hotkey, Chrome's `resume`, a waiting
"Resume previous") refuses `locked` FIRST, for linked and unlinked
recordings alike, until `WTS_SESSION_UNLOCK` clears it; `resume_previous`
creates nothing while it stands, and every Start — a Chrome `start` and the
Record page's button alike (the Record page's start guard, installed by
the bridge) — is refused `locked` the same way (H1 rounds 53–54, MED-039 and
MED-052: a Start still on its way, or a click still queued, when the lock
arrived would otherwise begin a new recording after the lock's pause had run
at IDLE or QUEUED and done nothing). A VOICE ENROLMENT on the Practitioner
tab stops too (round 57 SEC-019, practitioner decision 2026-09-28, D5
extended to that tab; it replaces round 54 LOW-054's residue): the lock's
queued call and the suspend each press the tab's own Stop, whose worker
checks save nothing, and `begin_enrolment`'s blocker refuses a Record press
with the same `locked` / `lock_unknown` refusal from the lock message until
the unlock. The residue: a Stop that lands after the worker's final check
(the embedding done, the save begun) does not undo the save — the audio was
captured before the lock — and the tab shows the saved profile, which Delete
removes (round 28 PR-LOW-032). A
missed unlock cannot refuse Resume or Start forever: once the flag is five
seconds old a refused Resume or Start asks Windows
(`WTSQuerySessionInformationW`, `WTSSessionInfoEx` → `SessionFlags`) and
clears it only on "unlocked"; if Windows cannot say, the refusal is
`lock_unknown` and names the escape (lock and sign in again). An unlock
message is checked with Windows (round 57 SEC-020, built once this machine
was shown to read an unlocked session as unlocked): an unlock Windows
contradicts — a forged `WTS_SESSION_UNLOCK` sent by a program running as
the same user behind a locked screen — leaves the flag set, and the
re-check above clears it once Windows agrees. The residue (trust boundary
2, like the forgeable `WM_HOTKEY`; round 54 LOW-056): if Windows cannot
answer, the unlock is believed as delivered.
The young-flag window keeps a query racing the lock itself from reopening
the gap; a suspend or lock names the
block only when it starts one, so a block Chrome already put up for a
patient change keeps that reason. Every pause runs through the Record page's slot
and shows a desktop cue. A PAUSED session only gains the block; nothing
else changes state. A tab that is neither bound nor focused never pauses,
and neither does a SEPARATE tab showing a page that is not Cliniko's (the
bound tab itself leaving its note for such a page does pause, as above;
codex round 34 PR-LOW-191). The rule never resumes. THE RESUME
CHECK: every Resume through the Record page's slot (its button, a Chrome
`resume`, the pause hotkey) is refused, by name and before the controller
is called, for a linked session unless a pipe client is connected and the
focused tab's current report on this connection names the session's exact
clinic host, patient and note; a successful Resume clears the block and
binds the session to that tab. A tab is re-bound after pipe loss only to a
report naming those exact ids — a session is never re-bound to another
note. `resume_previous` resumes the paused session only when such a report
arrives within 30 seconds of the click on the same connection, and then
only through the same check. The Record page's own Discard needs a second
click within 10 seconds for the same session; a Chrome `discard` carries its
second click in the protocol. A Start that retires a queued linked session
adds it to the Unreviewed reminder index (ids only, in memory, never
persisted) — even when that Start then fails to open the microphone, since
the retirement came first (H1 round 53 LOW-040) — and so does replacing a
recovered linked session's view without a Complete or Discard (from the
record its checkout already decrypted); a completion, a discard or an expiry removes that one entry and
its reference. RESIDUE: (1) the rule sees only what Chrome reports: speech
between a page change and its report — and anything said before a
navigation — is recorded into the session it was bound to (the plan's
pre-navigation-speech assumption), and a change the extension never reports
is never seen — the page-level limits (an in-page session-expiry dialog, the
report-to-pause latency, a page that hides the cue) are under "The Chrome
extension" below. (2) An UNLINKED (desktop) recording ignores
Chrome's reasons by design; only suspend, the session lock and the
hands-free reasons (the hotkey and the spoken phrase, below) pause it. (3)
Suspend and lock are Windows' notifications: a power cut, a crash or a
hibernation that sends none is crash recovery's case; a machine that sleeps
WITHOUT locking (sign-in on wake set to "Never") and without delivering the
registered suspend notification is not paused at all; there is NO suspend
flag like the lock's — no Windows signal says a person woke the machine
(`PBT_APMRESUMEAUTOMATIC` also fires on unattended wakes) — so on such a
machine a Chrome Resume or Start click in flight at the suspend can apply
after wake;
a refused lock registration sets no lock flag at all; and the audio captured
between the lock or suspend and the app handling it (the lock is a queued
call on the GUI thread; the suspend is handled in the message itself) is
recorded into the session. No automated test can prove Windows delivers
either message on a given machine — the real-dispatch tests prove only that
Qt hands a delivered one to the app; the live smoke is the proof. (4) Every report
and command is the extension's assertion (pipe residue (1)): a same-user
process on the pipe can forge the report the resume check and
`resume_previous` accept.

OPEN FOR REVIEW (Task 5.4, decided option (a): `SessionController.adopt_queued`
+ the Recovery page's Unreviewed section + `ui/main_window.py`; D6).
Enforced: a session with a transcript is listed as Unreviewed and offers
"Open for review" and Discard — never "Resume processing", which
re-transcribes and unlinks a saved note. Opening ADOPTS it as the
controller's live queued session, so it is reviewed, saved and completed
through the one leased custody path that already exists; no second path
serves a non-live session. Adoption is refused while the generation lease
is held, while any discard holds a custody reservation, while a session is
recording, paused or processing, for a directory outside the app's sessions
root, and for the session already live; each refusal leaves the live session
untouched. The key is unwrapped once and destroyed in memory on every later
refusal. The consent and context come from `encounter.enc`, decrypted by
the adoption itself — it IS the checkout (Constraint 7); a missing or
unauthentic record refuses the opening by name, and no consent is ever
fabricated. The transcript and any saved note are read BEFORE anything is
installed, the note through `session_store.read_note` (the same verification
Complete uses): a note that fails is refused on the row and never
regenerated or overwritten. A saved note opens as it was saved, read-only;
changing it means "Regenerate (replaces the saved note)", which replaces it
only on that review's Save — and not at all once a draft write was attempted
for it (`write_pending`, THE DRAFT WRITE above). Copying it follows the
recorded copy flag and re-checks it carries no unresolved error. An adopted
linked session is re-verified with Cliniko from the record the adoption
decrypted (no second decrypt), for display only; it is written like any live
session, from the Review screen, whose click makes its own note read (MED-012) —
and a session whose record already reads `written` reopens with Write
disabled and completes only on Complete. Adopting retires a live queued or
failed session exactly as a Start does (its reminder entry and reference
kept); the adopted session's own entry leaves the index until it is retired
again. A recovered view replaced by a live transcript now releases its
checkout (scoped, by id), ending the hold-until-restart residue. THE BANNER
AND `open_review` (Task 5.5): at app start the reminder index is rebuilt by
decrypting each Unreviewed session's `encounter.enc` once (Constraint 7's
one start-up exception; its key unwrapped for that read and destroyed at
once; a record that cannot be read is skipped and the session stays on the
list), and each indexed session is given a D2 reference. While the focused
tab reports a note with indexed recordings, `state.banner` carries the
newest one's reference, the host, the note id and the count — never a
patient's name (a retired session keeps no display string). `open_review`
is refused before anything runs unless its reference still resolves in D2's
registry to a session still in the index — a click after that entry was
completed, discarded, expired or opened is refused, never redirected to "the
newest session" — and while a review holds the lease or a session is
recording, paused or processing (round 32 LOW-023: named before the window
moves); then the window comes forward (the taskbar flashes where Windows refuses focus) and exactly that
session is adopted as above. RESIDUE:
(1) while adopted, a session is the controller's own queued session and is
protected from the 24 h sweep, like any review in progress (retention
schedule, the 24-hour rule); the listing's age filter means a session whose
age is ESTABLISHED past its window is not offered for opening — one with no
readable timestamp at all is listed regardless of age (round 47 PR-LOW-001;
the sweep owns that case) and its shown expiry is provisional (codex round
34 PR-LOW-192). (2) The expiry warning and the
on-close list (the Unreviewed rows, the live queued session and an open
recovered checkout) are stat-derived (the sweep's own `session_expires_at`); they
name only an 8-character id prefix. (3) The on-close list refuses the first
close and accepts a second within 10 seconds; a Windows shutdown that
delivers one close event is refused once — the sessions stay on disk under
the 24 h rule either way. (4) The banner and `open_review` are the
extension's report and click (pipe residue (1)): a same-user process on the
pipe can learn that a note it names has an unreviewed recording (ids and a
count, no name) and open that recording on the desktop — never for another
session than the one its reference names.

HANDS-FREE AND WARNINGS (Tasks 7.1–7.3, `hotkey.py`, `voice_commands.py`,
`ui/main_window.py`, `ui/bridge.py`; D7, D8). None of the three is a new way
to act on a session: each reaches only what a Pause or Resume button already
can, or nothing. Enforced:
THE HOTKEY — Ctrl+Shift+F9 is reserved with `RegisterHotKey` for the main
window by `app.main` alone (a test's window reserves nothing; tests use a
fake registrar), and given back on close and at quit. `nativeEvent` acts only
on a `WM_HOTKEY` carrying the app's id while the chord is reserved, and
re-delivers it as a queued call, so nothing runs inside Windows' message
dispatch and nothing raises into it. A press while RECORDING pauses through
`pause_for` (the desktop cue; no block — a hands-free reason is not a context
reason); while PAUSED it asks the Record page's guarded Resume — the
resume check above, with no bypass: a linked session resumes only on a
current report of its own note — and a refusal is shown with a taskbar
flash; in any other state it does nothing. It never starts, finishes,
discards or opens anything. A refused registration is a status: the status
line, the Record page and `state.hotkey` (the panel says the hotkey is
unavailable) show it.
THE SPOKEN PAUSE — "scribe pause" is matched as whole words in each live
window (so "prescribe, pause" and "scribe paused" do not match) and counts
only when the phrase's FIRST word starts at or after the last Resume's
captured-audio time plus one capture chunk — never by a window's end time,
since a window can span a Pause and a Resume. It can only PAUSE, through
`pause_for` (nothing while paused, finishing or idle); the words stay in the
transcript. Whether it works for the recording (a live transcriber attached
and not failed) is shown on the Record page and in `state.spoken_pause`.
THE WARNING — a closing phrase followed, in the same window or within three
windows, by a greeting (the count is a constant in `voice_commands.py`; the
lists, since 0.3.3, live in `consultation_phrases.py`, which `voice_commands`
re-exports, pinned exactly by `tests/test_vocabulary.py`) raises
`new_consultation` once per
recording: a desktop line, a taskbar flash and `state.warnings` while that
recording is live. It never pauses, blocks, finishes or changes a session.
The panel shows only warning codes it knows, as text. Since 0.3.3 (the
validation-pass plan, D1, C7) the SAME lists also decide where a note stops
(Phase 3A surface 2, NEXT PATIENT): they moved unchanged in one dated commit,
and a change to them now changes what a note withholds, so it is a new dated
decision with a repeated validation run (C3). The live warning's rule is
unchanged: live, a greeting counts wherever it sits in a window, while
the note's boundary applies the one-word position rule and counts segments.
Its VOCABULARY changed once, by the dated commit of 2026-10-26 (validation-run7
plan D2, Task 0.4 (c); shipping in 0.3.5; that plan's C7: the warning changes
only by that commit): 14 closings and 12 greetings became 30 and 26, so the
warning now fires on more goodbye-then-greeting pairs. It still never acts.
No new phrase is one word (rule 2), because live a one-word greeting would
count anywhere. Three new greetings ("nice to see you", "good to see you",
"nice to see you again") hold the new closing "see you", so such a greeting
followed by another greeting, in the same window or the next three — "Nice
to see you, come on in" — raises the warning at the START of a
consultation, where the note's boundary, needing clinical content first,
cuts nothing (pinned in `tests/test_hands_free.py`; mid-visit the same line
can cut the note — Phase 3A surface 2, NEXT PATIENT residue (b)). The
warning is raised ONCE per recording and stays raised until the next Start,
so an early false warning uses it up: a real next patient later in the same
recording is then not warned. Its effect on real speech is estimated only: a
replay of the two kept recordings measured, fed one segment per window — a
SURROGATE of the live feed, whose windows the replay cannot rebuild — raised
it on 0 of 2 under the old lists and 0 of 2 under the new; its live
magnitude is unmeasured.
RESIDUE: (1) the hotkey is a GLOBAL input: anyone at this Windows session's
keyboard can press it from any window, and any program of this user can
send the app's window a `WM_HOTKEY`; either does exactly what the Pause and
guarded Resume buttons do, and resuming a linked session still needs its
note's current report (which a same-user process on the pipe can forge —
pipe residue (1)(d)). While the app runs, the chord is taken from every
other program (Word's Ctrl+Shift+F9 is the known clash). If Windows ever
re-created the main window's native handle, the reservation would be lost
while the status still read "on" (not observed). (2) The phrase is heard from
ANYONE in the room — the speaker is never checked — and from any audio the
microphone picks up; it can only pause. The pause comes when live
transcription reaches the phrase: a few seconds after speech stops, and up
to about half a minute plus the transcription time when speech runs on;
what is said in between is recorded. A missed or mis-transcribed phrase
does not pause (the hotkey and the buttons remain). A phrase begun within
about a second of a Resume is ignored (the cutoff's one-chunk margin), and
Whisper's word times are estimates. (3) The warning is a phrase heuristic: it misses
consultations that end or begin in other words and can fire on a goodbye
then a greeting within one consultation (more often since the 2026-10-26
widening, the greeting that holds "see you" included), and once it has
fired, falsely or not, it says nothing more until the next Start — a cue,
never a control; the pause
rule's patient-change reasons and the practitioner's Finish are the
controls. The same lists' offline use, the note's next-patient boundary,
has its own named residues there (Phase 3A surface 2).

## The Chrome extension: service worker, page script and side panel (Cliniko workflow safeguards plan D1/D2/D13; BUILT at Tasks 6.0–6.5, 2026-09-28)

What exists: the service worker (`background.ts` wiring `hub.ts`, `context.ts`
and `connection.ts`), the page script on Cliniko pages (`page.ts`) and the
side panel (`panel.ts`, `panel-view.ts`) — data-flow map flow 20. THE
EXTENSION REPORTS AND THE APP DECIDES: nothing below is an enforcing control
for the pause, Start, Resume or write-back; those are the app's (the pause
rule and command checks above, and the write-back guard).

Enforced by the manifest (`extension/src/manifest.ts`, pinned by
`manifest.test.ts`): the permissions are `nativeMessaging`, `alarms`,
`sidePanel` and `scripting` — no `tabs` — and the only host permission is
`https://*.cliniko.com/*`, so a tab's URL is readable only while it is on a
Cliniko host; the page script is declared for that pattern in the top frame
only. Enforced by the code:
REPORTS — `ContextReporter` (`context.ts`) is inert until the app's first
`state` gives it the allow-list; it reports only tabs on an allow-listed
host, classified from the URL alone (the page's DOM is never read), sends
the page kind, host and — on a treatment-note URL — the two ids, never a URL;
a tracked tab that leaves the allow-list is reported once as `not_cliniko`
with no host, a closed one as `closed`, and a tab never on an allow-listed
host is never reported. The page script reads only `location.href`, on a
500 ms heartbeat while its host is allow-listed (the backstop for an in-page
navigation Chrome's tab events miss); the worker uses that href only when its
host equals the sender tab's own host (`hub.ts` `pageMessage`).
SENDERS — a message from a page script is taken only from this extension's
content script in the TOP frame of a tab whose URL is on a Cliniko host, and a
block command only while the app runs and that host is allow-listed; a page
script can send only Finish previous or Resume previous for a `session_ref`
and `state_rev` of the shape the protocol allows — NEVER a discard, which
the worker refuses from a page whatever it carries (round 57 SEC-003,
practitioner decision 2026-09-28; `hub.ts` `pageMessage`, `blockCommand`).
Discard comes only from the side panel (two clicks) and the desktop. The
side panel's port is accepted only from this extension's own panel page, not
a tab (`panelConnected`); Start is relayed only with the consent tick and a
target of the protocol's shape (`panelMessage`). The page script's buttons act
only on a TRUSTED click (`event.isTrusted`), and it takes slices only from
this extension's worker, never from a tab (`page.ts` `onClick`, `onMessage`).
Every command also passes the extension's own protocol mirror before it is
sent. "Resume previous" navigates only to a URL built from an allow-listed
host and two ids of the id shape (`context.ts` `noteUrl`), and navigates an
existing tab only when that tab is already on an allow-listed Cliniko page —
otherwise it opens a new tab.
PER-TAB SCOPING (D2) — `sliceFor` (`context.ts`) is the only producer of what
a page tab is told: the frame colour and, while a block stands, the block.
The recording's patient's name is in a tab's slice only when the recording
belongs to THAT tab's own clinic host; a block for another clinic's recording
names that clinic by its label and carries none of that patient's name or
ids; the name of the patient on the tab itself is added only when the bound
report is that tab's and Cliniko verified it. A page tab never receives the
report, the live session, the banner or a refusal; the side panel (an
extension page Cliniko cannot script) receives the whole snapshot.
RENDERING — every string from the app is set with `textContent`, never parsed
as HTML, in the panel and in the page script; the page script draws inside a
CLOSED shadow root on its own element, styled through the CSSOM. Nothing is
written to `chrome.storage` or any browser storage, and nothing is logged but
the host's disconnect diagnostic (no payload).
LIFECYCLE (D13) — the page script is inert (it says hello, then draws and
reports nothing) until its slice says its host is allow-listed, and returns to
inert — frame and block removed, slice and any name dropped, href reports
stopped — when the host leaves the allow-list or the app stops. After an
install or update the worker re-injects the page script into open Cliniko
tabs (`scripting`, Cliniko hosts only), and the panel says "Restoring the
safeguards on this tab…" until that tab's script says hello; an orphaned old
copy tears itself down.

RESIDUE (things the design does NOT prevent — none of them is a control):
(1) THE CUE IS NOT A CONTROL. Cliniko's own page can hide, cover or restyle the
frame and the block for as long as it likes; the heartbeat only re-attaches a
REMOVED element and never restyles one. While the block shows it takes the
pointer, but keyboard input — Cliniko's own shortcuts included — still
reaches the page. The app's pause rule and command checks are the enforcing
controls. A hidden or covered block STILL TAKES the pointer (round 57
SEC-003): a script running in a Cliniko page (an XSS in Cliniko) can raise
the block itself — a `pushState` to another note on the bound tab — hide it
or put a decoy over it, and collect real clicks on its buttons, which check
only that a click is trusted, never that the button was visible. What such
clicks can reach is now Resume previous (which resumes only once the
session's own note is reported in the focused tab, and never behind a lock)
and Finish previous (which ends the recording into review — nothing is
deleted). The block no longer carries Discard, and the worker refuses a
page's `discard` (practitioner decision 2026-09-28), so a Cliniko page can
no longer destroy a recording.
(2) DETECTABILITY. The build tool adds a `web_accessible_resources` entry for
the page-script module on `https://*.cliniko.com/*` with `use_dynamic_url:
false` (see `extension/dist/manifest.json` after a build), so a page on any
Cliniko host can tell that the extension is installed by requesting that
file; while a frame or block is drawn, the page can also see the page
script's own element (its `data-cliniko-scribe` attribute), though not the
closed shadow root's content through the DOM. The file carries no data.
That element exists only while a frame or block is drawn, and the frame is
drawn on EVERY allow-listed tab — another clinic's included — so any
allow-listed Cliniko page can watch it come and go and learn when a
recording is live or paused, though not whose (round 57 SEC-005). These
claims hold for `npm run build` only: a `vite` serve build widens the
web-accessible entry to every file on every site and loads the worker's
code from localhost, so the extension's `dev` script was removed (round 57
SEC-004).
(3) WHAT A CLINIKO PAGE CAN SEE. The closed shadow root keeps the drawn text
out of the page's DOM queries; it is not a boundary against the page — the
name is rendered on screen. Per-tab scoping is what bounds a name to the
clinic whose own Cliniko account already holds it.
(4) AN IN-PAGE SESSION-EXPIRY DIALOG does not change the URL, so it reports
nothing and pauses nothing; signing in again through it leaves the recording
bound to the same note.
(5) PRE-NAVIGATION SPEECH AND LATENCY. Speech before the next patient's note
is opened (the greeting at the door), and during the report-to-pause latency
— Chrome's tab event, the worker, the host's relay, the pipe and the app's GUI
thread; for a navigation Chrome's events miss, up to the page script's 500 ms
heartbeat more — is recorded into the session the tab was bound to. The
latency is not measured (Task P.2 observes it). Write-back still needs a
verified note, and no session is ever re-bound to another patient. Since
0.3.3 (validation-pass plan) the note stops at a possible next patient when
a closing and a greeting are recognised, and the clinician can remove those
lines from the recording's transcript (Phase 3A surface 2, NEXT PATIENT and
THE TRIM); the session's audio still holds them until its key goes.
(6) THE LOGIN PAGE is recognised by the path `/users/sign_in` — UNVERIFIED on a
live account. Any other sign-in path reads as "another Cliniko page": the
recording's own tab leaving its note still pauses, but another tab brought
to the front on such a login page does not pause.
(7) ONE CHROME PROFILE. The native host is registered per Windows user, so
every Chrome profile of this user that has the extension can start a host,
but the app's pipe takes one client at a time. A second profile's host finds
the slot taken and reports `app_running: false`, so its panel says Clinic
Scribe is not running, with a hint that another Chrome profile may be
connected (the protocol carries no profile signal). When the first profile's
link ends, the second's waiting host can connect: a NEW pipe client, which
pauses a linked recording (the pause rule) and needs fresh reports. Two
profiles are refused one at a time, never mixed; using two profiles at once
is not supported (Accepted Assumption, practitioner 2026-09-27).
(8) CRASH DUMPS. Chrome's crash reporter can write a minidump of a crashed
renderer, side-panel or service-worker process into the Chrome profile; such
memory may hold a patient's name (and Cliniko's own page content), and Chrome
uploads crash reports only when the user has allowed it in Chrome's settings.
Chrome's dumps stay outside the app's custody and are not measured — an
accepted residue (privacy-professional-controls plan, Excluded, gate
disposition 2026-10-01: the extension holds display strings only, never audio,
transcripts or keys); keeping Chrome's crash-report upload off on the clinic
machine is an operating rule. `scribe-app`'s and `scribe-host`'s own crash
dumps (Windows Error Reporting) are the same class for everything those
processes hold; since that plan they are excluded per user by the register
script ("Privacy and professional controls" below, EXCLUSIONS), with its
named residues.
(9) CHROME'S MEMORY. A name lives in the worker's latest snapshot, the panel's
view and a page script's slice while it is shown (flow 20); a same-user
process that can debug Chrome, or DevTools opened on the extension, can read
it — boundary 2.
(10) The no-storage, text-only and no-logging claims are pinned by
`extension/src/sinks.test.ts`, a TEXT-MATCHING guard over the production
files that names what it cannot see (a name built at run time, other routes
to a prefix-dependent name); lint's `no-implied-eval` is the syntax-aware
check for dynamic code, and code review the control for the rest.
(11) Every report and click the extension relays is its assertion — pipe
residue (1) above.

## Privacy and professional controls (privacy-professional-controls plan, PLAN.md Phase 6; BUILT 2026-10-01)

THE REVERSAL. Until this plan, Complete destroyed everything of a session and
the draft in Cliniko was the only copy. At the practitioner's request ("like
Heidi") every non-mock Complete now KEEPS the session's transcript, saved note
(unless the path deletes it) and generated note (when readable) — never its
audio (since 0.3.0 a recording kept under written development consent also
keeps its audio, "Kept recordings" below) — in a Past-sessions entry, for a
retention the practitioner chooses (default: until they delete it); every
session also leaves a content-free audit row for 7 years. Two long-lived
stores of clinical and ids-only data now sit beside the session store, under
the same same-user DPAPI boundary (boundary 2).

THE PAST-SESSIONS ARCHIVE (`past_sessions.py`; D1, D3, D6; C1, C4).
- Layout: `past_sessions\<id>\` with the SAME file names a session uses
  (`transcript.enc`, `note.enc`, `generated.enc`), so the existing readers
  work unchanged, plus `label.enc` (AAD `past-label:<id>`). Each entry has a
  FRESH AES-256-GCM key, DPAPI-wrapped with the description `ClinikoScribe
  past-session key`, which the unwrap verifies: no session, audit, profile or
  style key opens an entry, and an entry key opens nothing else. Deleting the
  entry's `key.dpapi` is its cryptographic deletion (D3); there is no
  archive-wide key.
- What is kept (D6, the SOURCE-DERIVED set): the transcript always; the
  generated note whenever the session held one; the saved note whenever
  present and not deleted by the path — never on Complete without a note or
  Complete deleting the saved note. NEVER audio (C4: the source key, which
  also encrypted `audio.enc` and any superseded temporary file, is still
  deleted) — except, since 0.3.0, a non-mock Complete of a recording kept
  under written development consent, which stages a re-encrypted COPY of the
  audio under its own key wrapped by the entry key ("Kept recordings" below;
  the session's own `audio.enc` and key still go) — and never `encounter.enc`, `write.enc`, `saved-provenance.enc` or an audit
  id. A MOCK session keeps nothing (audit `not_kept_mock`): the transcript's
  model, the generated note's provider or the saved note's provider starting
  with `mock`, casefolded (the mock transcriber records `MockSpeechProvider`).
  Its Complete is a destroyer too: any entry an earlier, non-mock attempt
  published for the id is removed key-first BEFORE its key goes, and a failed
  removal refuses the Complete with the archive's message, key kept (H1 round
  32 LOW-002).
- Archive before the key (C1, D4). Inside `complete_session`, after the
  transcript and note verification and BEFORE `delete_session_key`, the entry
  is staged under `.staging\<id>\`, then FULLY verified through its own key
  read back from disk — the exact file set, the label, and every plaintext's
  SHA-256 against the source bytes, through the existing readers — and only
  then moved into place, carrying the content-free marker `pending`, replacing
  any earlier entry for the id key-first. Any failure up to there raises
  `PastSessionWriteError` ("Complete failed: the Past-sessions copy could not
  be saved. No key deletion was performed — try again, or Discard."): the key,
  the QUEUED state, the lease and the write reservation are kept and Complete
  can be retried. The earlier refusals (an UNCLEARED live transcriber, a
  failed note verification) still run first. A session whose header id is not
  its directory name is refused there with the key kept (round 11 LOW-001).
  After `delete_session_key` (THE boundary) nothing is retryable: the
  in-memory key is destroyed and the controller makes its terminal transition
  whatever follows; removing the marker and the directory is best-effort, and
  a marker left behind shows "Completed. The Past-sessions copy will appear
  after the next check." (never "No key deletion was performed").
- One entry per id, and only after a Complete (C1's ordering rule). An entry
  carrying `pending` while its source `sessions\<id>\key.dpapi` exists is
  PENDING and never listed. Every NON-Complete destroyer of a source session —
  `discard()`, `discard_recovered`, the recovery list's Discard, the sweep's
  `expired`, and a DEAD key's `orphan_gc` — removes that id's entry key-first
  BEFORE it deletes the source key (`remove_pending_entry`, through the
  sweep's `before_destroy` for the sweep); a failed removal keeps the source
  key (Discard is refused: "discard refused: an unfinished Past-sessions copy
  of this session could not be removed. Nothing was deleted - try again."; the
  sweep keeps a dead key that tick). Since 0.3.3 the clinician's trim
  ("Remove lines N-end from this recording...", Phase 3A surface 2, THE
  TRIM) calls the same hook before it writes the shortened transcript: a
  Complete that published its entry and then failed to delete the session
  key leaves the session waiting with an unfinished entry holding the
  untrimmed transcript, generated note and any kept audio, and the trim
  removes it and its staging copy key first — or refuses ("remove lines
  refused: an unfinished Past-sessions copy of this recording could not be
  removed - try again"), the old transcript kept — so an unfinished entry
  never outlives a trim and the next Complete publishes from the trimmed
  source. An entry path whose link status cannot
  be read counts as a FAILED removal, never as "a link, nothing to remove"
  (H1 round 32 LOW-001). So a `pending` entry whose source key is gone
  can only follow a Complete that reached its key deletion: the Complete's own
  `commit` removes the marker, and when it could not, `reconcile_pending` — at
  start-up and on every sweep tick — commits it, ONLY on a CONFIRMED-absent key
  (`FileNotFoundError`; an inaccessible key is neither absent nor dead:
  nothing is committed or deleted). `clean_staging` runs at every start-up and
  sweep tick whatever the retention setting. Links and junctions are never
  followed inside the store: refused for removal, skipped in listings and
  staging, never committed through (round 13 PR-LOW-010). The SESSIONS store
  follows the same rule since H3 round 35 (SEC-002): a session-id-named link
  under `sessions\` is never swept (`link_refused`, logged by that code), its
  key never deleted through it and Discard refused (`SessionLinkError`, key
  kept), and it is never offered on the Recovery list. Link status is read
  with `os.lstat` (a symlink, or a junction's mount-point reparse tag) —
  `is_symlink` / `is_junction` report an unreadable status as "not a link" on
  Python 3.13+ (SEC-001) — and an unreadable status refuses like a link. The
  archive ROOT and the sessions ROOT themselves are not checked — a junction there is the same-user boundary's
  residue (boundary 2), and relocating the data folder is the location
  check's question (EXCLUSIONS below).
- The generated note (`generated.enc`, D2) is the FIRST body the review
  showed, written under the generation lease and replaced on regeneration,
  with the provider, style and — captured at render time — the language-model
  id and prompt version. The saved note's model ids come from
  `saved-provenance.enc`, written first inside Save's custody action and used
  only when its digest names the note being completed (otherwise `unknown`),
  so a Complete never stamps today's constants on yesterday's note.

THE NAME (D5). The patient's name is written in ONE place at rest: the
entry's `label.enc` (and, since 0.5.0, that same file, byte for byte, inside a
backup the practitioner makes — "Past-sessions backup and restore" below). It is resolved by the UI at the Complete click, matched
by session id, from what the app already holds in memory — the bridge's
verified Start display, else the name a Verified live re-verification of
that session found (remembered for the label only, until the session ends —
a later reconnect no longer loses it; it is never shown in Chrome), else its
current live re-verification, else a recovered or adopted checkout's
Verified result — never persisted at Start (`EncounterRecord`
stays ids-only), never in the audit row, the CSV or a log; otherwise the
label reads "Name not available", or "Desktop recording (no Cliniko note)" for
a desktop Start.

THE PAST SESSIONS TAB (the Past sessions page since 0.4.0; `ui/past_sessions.py`, Qt-free lines in
`ui/past_sessions_view.py`; Flow 5). Opening the page lists the entries
(decrypting each `label.enc` once); LEAVING it drops the opened entry's text
and every name from every panel. An opened entry shows its generated and
saved notes side by side, the write outcome read from the audit row, "Copy
saved note" — the SAVED note only, through the one clipboard placement and
its three Windows formats (Phase 3A surface 4), gated on the copy flag and no
unresolved error, and since the pilot plan refused for a shadow recording's
entry (marked "(shadow recording)" in the list) — and "Show transcript"; every panel is
`NoTextInteraction`. Hide names masks the LABEL with "Patient hidden".
Delete now is two clicks within 10 s on the same entry, key first, recorded
`deleted_early`; it is worded for a recording made in error only (the wrong
patient, a test, or one recorded without consent) — the wording is the limit,
nothing in the code tells an error from any other entry. THE 7-YEAR MINIMUM
(practitioner decision 2026-10-02): the retention setting is "Until I delete
them" (the default) or "7 years" — nothing shorter; a settings file holding a
shorter window an earlier build offered (1, 7, 30 or 90 days, 1 year) loads as
7 years (a before-validator mapping only a genuine integer of exactly those
values, so the strict type check still refuses `true` or `1.0`), the page
says so until the next save writes 7 years, and any other value fails closed;
`sweep_report` refuses a window under 7 years before any read (`too_short`,
logged `retention_too_short`, nothing deleted, never a raise). The app does
not know a patient's age: the warning tells the practitioner to choose
"Until I delete them" for a patient who was a child (kept until they turn
25). Choosing 7 years from "Until I delete them" asks, saves, then sweeps;
an unreadable settings file deletes nothing by age, hides names and refuses
a Hide-names change until an explicit retention choice replaces it. Every
line carries a date, a label name and authored words only; a failure maps
to its store's authored sentence through ONE function
(`past_sessions_view.failure_reason`), and an error the app did not author
reads the one fixed line — never a code, a path or exception text (C3). The
retention sweep (start-up, then at most hourly on the 15-minute timer) uses
the app's ONE shared store, decrypts each label's date once per process,
does nothing under "Until I delete them", keeps undated and future-dated
entries, and records each deletion `expired` (C7: by session id only).
Since 0.5.1 an opened entry also offers "Try another style" — Re-render of the
saved note and, for a kept recording, Re-run recording — on screen only, never
saved or copied; while one runs the destroyers above are refused and the
sweep is held ("Kept recordings", RE-RENDER AND RE-RUN, below).

THE AUDIT RECORD (`audit.py`; D7, D8, D9; C2, C3).
- Layout: `audit\key.dpapi` — one store key, description `ClinikoScribe
  audit key` — and one row per session, `audit\YYYY-MM\<id>.enc`, AES-GCM with
  AAD `audit:<id>` (a row renamed onto another id fails), filed under the
  practitioner's LOCAL calendar month; rewritten read → change → atomic
  replace. A month folder that is a link (or whose link status cannot be
  read) is never read, written through or pruned — a Start that would write
  into one is refused (`unavailable`) and an update counted (H3 round 35
  SEC-003); a row file over 64 KiB is unreadable and never read whole
  (SEC-005).
- Content-free BY CONSTRUCTION (C3): `AuditRow` is `extra="forbid"` and every
  string is pattern-constrained — Cliniko and clinic ids, the session id,
  `Literal` outcome codes, refusal CODES and model TOKENS with no space, and
  since the pilot plan's v2 the `mode` enum and the digits-only `app_version`
  ("The pilot" below). There
  is no field for a patient name, patient id or any text. The distinctive
  field names (`past_session`, `note_provenance`, `consent_confirmed_at`, and
  `generated.enc`'s `generated_text`) are log-tripwire markers.
- C2: `begin` writes the row at Start BEFORE `_retire_locked` and before
  anything of the session exists; the real write is the check, and its
  failure refuses Start with `AuditWriteError` (a `SessionControllerError`, so
  the screen shows its authored text and Chrome gets the existing `failed`
  refusal) with the previous QUEUED session still installed and nothing on
  disk. Every failure after a successful `begin` marks the row `start_failed`.
  Every later update — the write's durable transitions and pre-send refusal
  codes (Task 1.4), Complete's models and outcomes, Discard, expiry,
  `orphan_gc`, Past-sessions events — goes through `update`, which NEVER
  raises: a failure is counted, logged as `audit_update_failed
  detail_code=<stage>` and shown on the Past sessions page, and the custody
  action goes ahead.
- Fail-closed store: a NEWER-schema row is kept byte for byte, never
  rewritten, and pruned only with its month; an unreadable row is counted and
  never overwritten; an unreadable, dead or missing key (with rows present)
  refuses every write — and so every Start — until "Start a new audit record"
  renames the WHOLE store to a never-existing `audit.unreadable-<stamp>-<8
  hex>` and creates a fresh key (D9; nothing is deleted, no quarantine is
  reused; a key failure after the rename leaves the store absent for the next
  Start or reset to create).
- 7 years: a month folder is pruned once the month's end + 7 years + one day
  has passed, at start-up and every 24 h.

THE CSV. Export writes every readable row (no event codes) as UTF-8 CSV with
a byte-order mark (for Excel) wherever the practitioner chooses, through a save dialog. Every cell passes a
formula guard (a leading `=`, `+`, `-`, `@`, tab or carriage return gets an
apostrophe). It holds no name or text, but it is NOT encrypted and it carries
the Cliniko treatment-note, booking, practitioner and user ids, which
identify the appointment to anyone with access to that Cliniko account; the
Past sessions page says it is not encrypted. The export's status line never names the file.
Its temporary file is a fresh name in the chosen folder
(`.clinic-scribe-*.tmp`), so a file of the practitioner's own called
`<name>.tmp` is never overwritten or deleted (H3 round 35 SEC-004); the temp
file is removed on every path unless Windows refuses that removal, when it
stays and the page shows its one export-failed line.

EXCLUSIONS (`exclusions.py`, `scripts/register-native-host.py`; D10; since
the installation plan also `packaging/scribe.iss`, its D6/D10).
- Windows Error Reporting, by channel (installation plan D10, Task 2.4):
  - the INSTALLED app: the installer writes `scribe-app.exe` and
    `scribe-host.exe` = 1 under `HKLM\SOFTWARE\Microsoft\Windows\Windows Error
    Reporting\ExcludedApplications` (machine-wide; uninstall removes them);
    the start-up check reads HKLM, then HKCU, and is satisfied by either;
  - a SOURCE checkout (the developer build): the register script writes, and
    reads back, the per-user values `pythonw.exe`, `python.exe`,
    `scribe-app.exe`, `scribe-host.exe` and — since the clinic-smoke plan's
    D11 (2026-10-09), for Audacity, which opens an exported kept recording to
    label its speakers, from the register script's own superset
    `WER_REGISTERED_APPLICATIONS`; the app's start-up check still requires
    only the first four — `audacity.exe` = 1 under
    `HKCU\Software\Microsoft\Windows\Windows Error
    Reporting\ExcludedApplications` (what
    `WerAddExcludedApplication(..., FALSE)` writes); `--unregister` removes
    only those five values. `pythonw.exe` is needed because the venv
    launchers start the BASE `pythonw.exe` as a child; `python.exe` (since the
    development-recordings plan's hardening round 45, practitioner decision
    2026-10-08) because the two tools that read a real consultation — the
    kept-recordings replay and `measure-speakers.py` — run under it, and each
    REFUSES to start unless the running interpreter's name is confirmed
    excluded (`exclusions.check_tool_wer`, "Kept recordings" residue (18)).
    Since the capture-overflow plan (0.4.3) a third tool refuses the same
    way: `measure-capture-stall.py` reads no stored recording, but it opens
    the microphone, so live room audio passes through its memory.
- Backup and snapshot (installation plan D6, installed app only): the
  installer writes one `REG_MULTI_SZ` value `ClinikoScribe` under each of
  `HKLM\SYSTEM\CurrentControlSet\Control\BackupRestore\FilesNotToBackup` and
  `...\FilesNotToSnapshot`, holding `$UserProfile$\AppData\Local\ClinikoScribe\
  sessions\* /s` and `...\logs\* /s` — the live sessions and the logs ONLY.
  These are REQUESTS that some Windows backup and snapshot tools honour, in
  part and not all (residue (g)); Past sessions, the audit record, the voice
  profile, the learned style and the configuration stay backup-eligible by
  the practitioner's choice, because those are long-lived records whose only
  other copy would otherwise be none. The developer build's folder is never
  covered.
- At start-up, before the window is built, `startup_exclusions` (best effort,
  never refusing start-up): marks the channel's data folder
  (`%LOCALAPPDATA%\ClinikoScribe`, or `ClinikoScribe-dev` for a source
  checkout) and every folder beneath it not-content-indexed; checks,
  READ-ONLY, where the data
  folder resolves (`realpath`) — inside `%OneDrive%` / `%OneDriveCommercial%`
  / `%OneDriveConsumer%`, on a `\\` path or a remote drive, or inside
  `%APPDATA%` each shows a warning, any other unusual place is logged by code
  only; checks the channel's WER values and the RUNNING program's file name;
  and, in the installed app only, checks that both backup values hold both
  patterns (`check_backup_exclusions`; a missing or short value is the
  warning "… not marked to be left out of Windows backups and snapshots (a
  best-effort setting) — reinstall Clinic Scribe.", an unreadable one "could
  not check").
  The warnings show on the Status tab and the Past sessions page and never stop
  recording; each is logged by its code only. Every attribute, drive-type,
  environment, path-resolution and registry call goes through an injected
  `WindowsLayer`, and tests never reach the real one (a sentinel); the folder
  walk itself uses `os.scandir` and the link checks directly. A second
  conftest sentinel pins every test's models root (`install_layout.models_root`)
  to an empty temporary folder, so no test stats this computer's models; only
  the resolver's own tests opt out (`real_models_root`), and a real-ML leg
  re-pins to the dev models root (installation plan Task H.6).
- Exception hooks: `sys.excepthook`, `threading.excepthook` and
  `sys.unraisablehook` in BOTH processes log only `uncaught_exception
  error_code=<type name> detail_code=main|thread|unraisable` (a thread's
  `SystemExit` is silent, as Python's own hook is) — no message, traceback, `exc_info` or locals; the
  main hook drops `sys.last_*` so an uncaught exception's frames are not kept
  alive; the replaced default hooks are NOT called, so nothing prints the
  message or traceback to the console. A handler that fails while writing any
  log line reports only `--- Logging error (<type>) ---` on stderr, never the
  exception being handled (`logging_setup.QuietHandlerErrors`, round 23
  PR-MED-020). `faulthandler` is not enabled.

C5: every audit and archive call runs on the GUI thread (none on the capture
worker). C8: none of this opens a connection; the offline contract is
unchanged.

NAMED RESIDUES.
(a) THE SAME-USER BOUNDARY NOW GUARDS LONG-LIVED STORES. A Past-sessions
entry can live indefinitely and an audit row 7 years, each protected on this
computer only by DPAPI current-user custody (since 0.5.0 a backup's copy is
under its passphrase instead — "Past-sessions backup and restore"): any process of this Windows user can unwrap their
keys while they exist (boundary 2), for as long as they exist — a far longer
window than a session's 24 h.
(b) NTFS UNLINK. Delete now, expiry and the audit prune are plain deletion,
not forensic erasure (Phase 2 item 2).
(c) "UNTIL I DELETE THEM" AND THE BACKUP. The default keeps every entry
indefinitely on this PC and this Windows login — and, since 0.5.0, in any
backup the practitioner makes. A dead disk, a lost profile or an
administrator's reset of the Windows password (which breaks DPAPI) loses every
entry that no backup holds; after a reset the entries are listed as unreadable
— kept, never deleted by age and never readable again on this login (Delete
now still works on them; the Past sessions page limits it by wording to a
recording made in error, round 40 PR-LOW-034). Since 0.5.0 they can be set
aside unread and restored from a backup ("Past-sessions backup and restore"
below); before 0.5.0 there was no backup (the privacy-professional-controls
plan deferred it).
(d) EXPIRY ONLY WHILE THE APP RUNS, and it trusts the wall clock: an entry
can outlive its setting while the app is closed (deleted at the next start),
and a clock jumped forward can expire entries early (as the 24 h sweep can).
An entry whose date this account cannot read is never deleted by age (the
page says so, says it is still kept, and limits Delete now to a recording
made in error — every read-failure line carries that limit, round 40
PR-LOW-034).
(e) HIDE NAMES MASKS THE LABEL ONLY. A name spoken in the transcript or
written in a note is shown as kept. An unsaved Hide-names choice (the file
could not be written) lasts until the app closes.
(f) THE CSV IS OUTSIDE CUSTODY — unencrypted, wherever it was saved, holding
Cliniko ids that identify appointments (THE CSV above).
(g) BACKUP AND SNAPSHOT EXCLUSIONS ARE BEST-EFFORT AND PARTIAL. Since the
installation plan the installer sets HKLM `FilesNotToBackup` /
`FilesNotToSnapshot` for the live sessions and logs of the PRODUCTION folder
(EXCLUSIONS above), so those files are only MARKED to be left out. What
honours the marks: Windows Server Backup and wbadmin honour
`FilesNotToBackup`, partly by deleting matching files at restore, and System
Restore does not; `FilesNotToSnapshot` is best-effort and not applied to
`vssadmin` snapshots or Previous Versions; third-party backup tools need
honour neither. Everything else in the data folder is deliberately
NOT covered (D6), and a source checkout's `ClinikoScribe-dev` folder is never
covered. The installer sets these marks (on this computer since its first
install, Phase P, 2026-10-03); a source checkout alone sets none.
(h) THE PAGEFILE AND HIBERNATION FILE may hold anything the process held in
memory, including an opened entry's text and names (BitLocker is the
mitigation, as for NTFS residue).
(i) THE `pythonw.exe` AND `python.exe` WER BREADTH (a source checkout only —
the installed app's exclusions name only its own two programs). The
exclusions stop crash reports for EVERY pythonw and python program of this
Windows user, not only the app's (practitioner-accepted; `python.exe` added
by the development-recordings plan's hardening round 45, practitioner
decision 2026-10-08, for the two tools that read a real consultation). The
documented console launch therefore runs an excluded `python.exe` once the
register script has been re-run; a launch by any other interpreter name (a
versioned `python3.14.exe`, `py.exe`) is NOT excluded, and the app says so at
start-up ("Crash reports are not excluded for this launch (<name>) — start
the app with scribe-app.exe."). Native crashes are not Python exceptions: WER
is the control for them, the hooks are not.
(j) NOT-CONTENT-INDEXED IS FOLDERS ONLY. A file written before its folder was
first marked keeps its old attribute until it is rewritten (session, log,
profile and configuration files from before this build); links and
junctions are skipped; it is a request other tools need not honour.
(k) THE LOCATION CHECK IS READ-ONLY AND WARNS; it never moves data or
refuses recording, and a folder outside `%USERPROFILE%\AppData\Local` for any
reason other than the three named is logged, not shown.
(l) VERIFYING ANY OF THIS FROM AN AGENT SHELL PROVES NOTHING: agent shells on
this machine are MSIX-virtualized for `%LOCALAPPDATA%` and HKCU
(`docs/lessons.md`); only a run from a normal terminal counts (smoke P.3; for
the installed app, the installation plan's Task P.1).
(m) THIRD-PARTY LOGGERS: a library logger with no handler of its own falls to
Python's last-resort handler, which prints WARNING and above to stderr —
outside the app's handlers and the quiet-error rule — with the TRACEBACK of a
library's `logger.exception`; a Python `warnings` message likewise prints its
file, line and source line. Both reach only a console launch: `scribe-app.exe`
(pythonw) has no stderr, so nothing is printed there (H3 round 35). An inherited
`PYTHONFAULTHANDLER` (or `-X faulthandler`) would dump file, line and
function names (no values) on a fatal error. Apart from those, a console
launch no longer prints the traceback or message of an UNCAUGHT exception
(the installed hooks write only its type name) — a debugging cost, accepted
for C3 (the log has the type name; round 37 PR-LOW-032).
(n) CHROME'S CRASH DUMPS stay outside the app (The Chrome extension, residue
(8)).
(o) AUDIT ROWS A CRASH LEAVES OPEN OR INCOMPLETE. A process killed between
Start's row and the session directory's creation leaves that row `pending` for
ever (nothing on disk for the sweep to end). A Complete killed after its key
deletion but before its own audit update is never recorded as completed (its
outcome is not guessed): if its
keyless directory is still there, the next sweep ends the row `orphan_gc`; if
it was already removed, the deletion state stays `pending`. If the entry's
`pending` marker was still there, the next reconciliation records `archived`;
if the Complete had already removed the marker but not yet written its own
audit update, the entry is listed in Past sessions while the row's
Past-sessions state stays `none` (a later Delete now or expiry still records
over it). The same holds for a Discard, and for the 24 h expiry, killed
between the key deletion and the audit update: the row is never recorded as
`discarded` / `expired` — `orphan_gc` if the keyless directory is still there,
otherwise `pending` for ever. The sweep records its results only after its
whole pass, so a kill during a tick can leave every session that expired in
that tick `pending`.
(p) AUDIT DATES. `session_date` is the practitioner's LOCAL calendar date
(every timestamp is UTC), so the month prune waits one extra day. A system
clock wrong AT Start dates the row by that clock (a date more than seven
years back would be pruned at the next start-up). The month prune trusts the
wall clock too: a clock jumped forward by seven years or more removes every
month it has passed, at the next start-up or 24 h tick — irreversibly (a
real seven-year gap since the last use is indistinguishable, so there is no
guard). A pre-audit session's
creation time before 2026-01-01 (or missing, or in the future) is untrusted
and its row is dated by the clock of the update that creates it. A Past-sessions event on a row the audit no longer holds (pruned, or
set aside by a D9 reset) creates a `pre_audit` row — dated by the entry's
start for Delete now ("now" when its label cannot be read: a deliberate
destruction is recorded even then). The UNATTENDED writers — a reconciled
commit's `archived`, the start-up and tick repairs of a kept recording's
facts, and the retention sweep's kept fact and `expired` outcome — follow one
rule: dated by the entry's start, never written to a re-made row in a month
the prune has passed (an expiry reached after the audit's own seven years
leaves no row), nor to any re-made row when the label cannot be read
(development-recordings review rounds 15–16).
(q) A TOKEN IS A WORD. The token pattern admits any single word with no
space, so what a caller puts in a token field is the caller's to keep
content-free; the only producers are the persisted model and provider names
and the draft write's refusal names.
(r) THE GENERATED NOTE CAN LAG. A regeneration after Save that is then
cancelled leaves the EARLIER generation's saved note beside the LATER
generation's body, and both are kept as they stand (D2, round 11 LOW-002); a
`generated.enc` write that fails and whose stale file cannot be unlinked
leaves an earlier generation's body to be kept; an unreadable
`generated.enc` is not kept and the entry reads "Generated note not kept".
(s) A KEPT TRANSCRIPT IS A HEALTH RECORD. Its retention and access duties
(state health-records law, APP 11.2 and APP 12, subpoena) are the
practitioner's; the Past sessions page's warning says so, and `docs/practice/` carries the
research and the practitioner's 2026-10-02 answer (7 years minimum) for the
independent review. What the app enforces is the floor on the SETTING (no
choice under 7 years, a legacy shorter value read as 7 years, the sweep
refusing a shorter window). It does NOT enforce: Delete now's "made in error"
limit (wording only — any entry can still be deleted early, recorded
`deleted_early`); the child rule (the app does not know a patient's age — a
"7 years" setting deletes a child's transcript at 7 years unless the
practitioner chose "Until I delete them"); the 7 years counted from the
entry's completion, not from the patient's last contact; and residue (d)'s
forward clock jump.
(t) OLDER READERS ARE UNBOUNDED. This plan's readers are size-bounded
(`generated.enc`, `saved-provenance.enc`, audit rows, the Past-sessions
settings file — H3 round 35 SEC-005); every reader from before this plan
still reads its file whole — every store's `key.dpapi`, `transcript.enc` and
`note.enc` (including a Past-sessions entry's, read through the same readers,
and the staged copy's own verification read), `encounter.enc`, `write.enc`,
the voice-profile and style stores and the configuration files under
`config\` (H3 round 36) — so a same-user process could plant
an oversized file to exhaust memory — a denial of service inside boundary 2,
not a disclosure.

## Installation (installation plan, PLAN.md Phase 7; BUILT 2026-10-02 → 2026-10-03; INSTALLED on this computer 2026-10-03 at Phase P, 0.1.2 since 2026-10-04)

What exists: a packaged (PyInstaller one-folder) build of `scribe-app.exe` and
`scribe-host.exe`, a per-machine Inno Setup installer (`packaging/scribe.iss`),
a release build script with a fail-closed bundle audit
(`scripts/build-release.py`), a CI release workflow with a build-provenance
attestation (`.github/workflows/release.yml`), a separately shipped model pack
checked against a committed manifest, and the developer build split off as
its own channel (`install_layout.py`, `identity.py`). What has since run
(the plan's Phase P, practitioner-run from a normal terminal, 2026-10-03 →
2026-10-04): the workflow, with the hashed build lock, the models manifest
and its pins, making the builds of record 0.1.0–0.1.2
(`docs/release/pilot-builds.md`); and on this computer the install, the
offline check, the update 0.1.0 → 0.1.1, the rollback, the uninstall and the
reinstall, all PASS. Everything here is the plan's D1–D12 and C1–C10;
data-flow-map flows 23–24 and the retention schedule's "Installation" rows
describe the same surfaces.

THE CHANNEL (D2). A packaged build is the PRODUCTION channel and a source
checkout the DEV channel, decided by `sys.frozen` alone
(`install_layout.is_frozen`, never an environment variable). Every production
identity keeps its value (C2): host name `com.scribe.cliniko_host`, extension
ID, origin, pipe prefix, data folder `ClinikoScribe`, keyring prefix, every
DPAPI key description and the mutex name — so the installed app opens the
existing data, keys and clinic entries unchanged. Only per-channel accessors
differ (`identity.host_name()`, `install_layout.data_root()`, …). Tests pin
the production channel by default, so the suite tests what ships.

THE INSTALL FOLDER (D1, D-I1). `C:\Program Files\ClinikoScribe`, installed
per machine with one administrator approval; its inherited ACL gives standard
users read and execute only (measured at Task 0.3). Enforced by Windows: a
standard-user process cannot change the program, the host manifest
(`{app}\com.scribe.cliniko_host.json`, `allowed_origins` = the production
origin) or `scribe-host.exe` — which RETIRES the launcher-hijack part of
boundary 2 for the installed app. Enforced by the code: a packaged build
started from anywhere else refuses before the log file, the instance guard,
any data folder or the main window (`install_layout.outside_install_folder`,
links and junctions resolved first; the app writes one type-name line to
stderr, when it has one, and shows "Clinic Scribe is not running from
its install folder — reinstall Clinic Scribe.", the host exits with one
type-name line on stderr, which Chrome does not show — Task 2.7). The one
earlier exit is `--self-check-offline`, the build audit's check, which opens
no window, log or data folder. RESIDUE: an administrator, or malware running
elevated, can change the folder; the location check is not an integrity
check; and the build is unsigned, so Windows verifies no signature at run
time (THE BUILD OF RECORD below).

THE MODELS (D5). The installer copies the model pack (a folder
`ClinikoScribe-models-<8 hex>` beside `setup.exe`) into `{app}\models`,
read-only to users. Every file's SHA-256 is compiled into the installer from
`packaging/models-manifest.json`: all are checked BEFORE anything is copied
(any mismatch refuses, "Nothing was changed"), and every copy is checked
AFTER — a damaged copy is deleted where Windows allows it (a delete that
fails is named, "damaged, and could not be removed"), the Finish page says
"Clinic Scribe is NOT completely installed … before you open Clinic Scribe"
and Setup exits 9, never its success code. RESIDUE: a damaged copy that could
not be deleted stays in `{app}\models` until Setup is run again; whisper and
silero are not re-verified at load (below), so the practitioner must not open
the app before that rerun. An upgrade whose installed models already match
skips the copy. At run time the language model and the speaker model are
re-verified against their pinned digests at every load; whisper and silero
are not (their integrity rests on the install-time check and the admin-only
folder). Contents: silero, whisper `medium`, the speaker model with its
CC BY 4.0 attribution notice (D-I2) and the language model.

THE INSTALLER (D8, C3). It writes the install folder, an all-users Start-menu
shortcut and HKLM only, never anything per-user: the Chrome link for the
production host name, the two
WER exclusions, the two backup/snapshot values (EXCLUSIONS above) and,
only if ticked, the clinic-only policy. It never launches the app (no `[Run]`
section; the Finish page says "Open Clinic Scribe from the Start menu"), so
the app never runs elevated; `SetupLogging=no`. It refuses while
`scribe-app.exe`, `scribe-host.exe` or `chrome.exe` runs, and FAILS CLOSED when
that check cannot run (WMI); it refuses any folder but D-I1; and an upgrade
or reinstall clears `{app}\_internal` and `{app}\extension` first, so those
two folders hold exactly the audited bundle (the top-level files are replaced
by name). RESIDUES: (1) the running-process check is by program name only;
(2) those folders are cleared before the copy and Inno's rollback does not
restore them, so an upgrade that fails part-way (a full disk — nothing checks
free space first — or a Cancel during the long model copy) leaves a program
that will not start until Setup is run again to the end; the data folder is
untouched.

THE OPTIONAL CLINIC-ONLY POLICY (D8). An unticked-by-default checkbox writes
`HKLM\SOFTWARE\Policies\Google\Chrome\NativeMessagingUserLevelHosts` = 0;
Chrome then ignores EVERY per-user native host (closing HKCU shadowing below)
and shows "managed by your organization". A value already present that this
installer did not write is left alone and never removed by this run; a box
ticked over such a value writes nothing, and the Finish page says the
setting was already set by something else. An unticked value this installer
set that could not be removed is said on the Finish page, and Setup exits
10 (round 27). RESIDUES: (1) an
upgrade that unticks the box removes the value only if an earlier run of THIS
installer set it, and Inno's uninstall log keeps that earlier
`uninsdeletevalue`, so a policy someone else sets AFTER such an untick is
still removed at uninstall; (2) the app does not read the policy, so with it
set the Status tab and the host log still read the per-user entries first:
they can name a per-user entry as the winner (and its verdict — "registered"
or "NOT registered" — and the per-user warning) while Chrome ignores it and
uses the installed link; (3) it must stay unticked on a computer that also
runs the developer build, whose Chrome link is per-user.

HKCU SHADOWING (D9). Chrome looks up a native host per user before machine
wide (confirmed on this computer at Task 0.2), and in each hive the 32-bit
registry view before the 64-bit one (from Chromium's source, not observed
here). The Status tab and the host log read the entries in that order
(`exclusions.WindowsLayer.native_host_entries`) and report the winning one
and every other; in a packaged build any per-user entry for the production
host name adds "Warning: a per-user Chrome link overrides the installed
one." A manifest or launcher path on a network share — in every separator
form Windows reads as one, the mixed `\/` and `/\` included (round 27: the
one test, `install_layout.is_unc_path`, normalises first) — is never opened or
stat'ed by the app or the host (H.4: no SMB I/O from their own start-up; the
host logs `host_manifest state=network_path` and the Status tab reads it as
not registered); Chrome itself would still open it when it launches the
host — part of the planted-entry residue below. RESIDUE — THE DUAL-USE COMPUTER: on a computer that is also a
development machine, a per-user production-name entry (the old source-run
registration — on this computer removed at Phase P step 2, 2026-10-03, with
`register-native-host.py --unregister` — or one planted by a same-user
process) silently wins over the
installed link. The warning names it but gives no remedy; nothing refuses
it; a reinstall does NOT remove it (the installer writes HKLM only, C3) — the
per-user entry is removed with `register-native-host.py --unregister` from a
source checkout, or by hand in the registry, from a normal terminal; the
clinic-only policy is the only control that closes it for good, and it is
off here. The dev build registers its OWN host name, so it never shadows the
installed link.

THE BUILD OF RECORD (D7). The `Release` workflow (manual, on `main` only,
`windows-2025`) installs the hashed build lock and the hash-pinned prose
wheel into a clean environment, builds PyInstaller from source at a pinned
commit with its bootloader rebuilt, builds the release extension into the
bundle, and only then runs the bundle audit (so no third-party npm code runs
after it, H.4), which fails closed: both programs and the shipped config
present, NO Qt networking file, the packaged app's offline self-check
passing with every offline variable set wrong within a time limit, and a
Defender scan where the runner allows one (a detection fails the build; C10:
never an exclusion). It then compiles the installer and uploads it; every
action the workflow runs is pinned to a commit and no shared cache is
restored into it (H.4); a second job, the only one
holding an OIDC token and running no command of its own, downloads that
upload and attests `setup.exe` and `SHA256SUMS.txt` with GitHub's
build-provenance attestation; `BUILD-INFO.txt`
records the commit and whether the tree was clean. RESIDUES: (1) THE BUILD IS
UNSIGNED: Windows cannot vouch for it, SmartScreen may warn, and its
integrity on this computer rests ENTIRELY on the practitioner running `gh
attestation verify` and `Get-FileHash` against `SHA256SUMS.txt` before every
install (`docs/release/pilot-builds.md`) — a skipped check proves nothing;
(2) the model pack is built once by the practitioner on their own computer
(`build-release.py --model-pack`), so its integrity rests on the committed
manifest the installer checks, not on the attestation; (3) a local build is
for spikes and the model pack, never the build of record, and is marked
`tree=DIRTY` when built from uncommitted work; (4) a missing action pin,
Inno Setup installer SHA-256, build lock or models manifest makes the
workflow fail closed at the first step that needs it (all four have landed:
the builds of record ran); (5)
GitHub attests only a PUBLIC repository, or a private one on GitHub
Enterprise Cloud. This repository was checked PUBLIC on 2026-10-03 (plan
Task 3.6 step 0, round 23), so attestation is available; it stays so only
while the repository stays public (or moves to Enterprise Cloud). Made
private without that plan, the attest job fails, no build is attested and
the first install check can never pass — the build of record then needs a
decision, never a skipped check.

THE DEVELOPER BUILD (D3, D4, C8). A source checkout keeps its data AND models
in `%LOCALAPPDATA%\ClinikoScribe-dev`, registers its own host
`com.scribe.cliniko_host_dev` per user (`register-native-host.py`, dev-only
since Task 3.7), answers only its own extension (built with `npm run build --
--mode dev`, its own key and ID, loaded in a SEPARATE Chrome profile) and
listens on its own pipe. Enforced by the code: it never reads or writes the
production data folder or models, with two named exceptions: the shared
`app.lock` (the instance guard above), and `register-native-host.py
--unregister`, which deletes the old per-user production-name key and the two
files that registration wrote in the production folder
(`com.scribe.cliniko_host.json`, `scribe-host.exe` — nothing else), as Phase
P's migration step. THE DEV WRITE GUARD (D4): in the dev channel "Write draft
to Cliniko" is refused before anything is read or sent (`dev_build_writes_off`)
unless "Allow Cliniko writes from this developer build" is ticked on the
Status tab (`config\dev.json` in the dev folder, off by default); note
verification and the Clinics tab's Validate still run. A production build has
no checkbox, never reads the file, and the refusal never applies there.
RESIDUES: (1) the guard is a setting the same user can tick — it prevents an
accidental write from a developer build, not a deliberate one; (2) THE
SHARED CREDENTIAL MANAGER NAMESPACE: both channels store clinic keys under
`ClinikoScribe/<clinic id>` (the keyring prefix is kept, D3/C2); their entries
stay apart only because clinic ids are random per data folder, and the
self-test's `test` entry is common to both; (3) both channels share the
DPAPI key descriptions, so either channel's process can unwrap the other's
keys — they are the same Windows user (boundary 2).

UNINSTALL LEAVES THE DATA (C4). Uninstall refuses while the app, its host or
Chrome runs, then removes the program, `{app}\models` and every HKLM value it
wrote, and NEVER `%LOCALAPPDATA%\ClinikoScribe`; it says "Your sessions, Past
sessions and audit record were left in your Windows profile, unchanged." — no
retention period, since nothing sweeps the folder while the app is
uninstalled (round 27). RESIDUE: everything in the data folder — Past sessions, the audit record, the
voice profile, the learned style, the configuration, the logs and any
unfinished session — and the clinic keys in Credential Manager stay until the
practitioner removes them; an upgrade or a rollback never touches them.

THE OFFLINE CONTRACT (C1) is unchanged: the installer makes no network
connection and the installed app downloads nothing. `scripts/check-installed-
sockets.py` watches the installed app's process tree for connections during a
transcription and a prose render (Phase P step 10, practitioner-run: "no
connection seen", 2026-10-03).

PACKAGED-BUILD ERRORS. A missing or damaged installed file names "reinstall
Clinic Scribe" instead of a developer script (Task 1.7,
`install_layout.FROZEN_REMEDY`). The packaged hardware check spawns the app
itself as its whisper worker (`scribe-app.exe --benchmark-worker` with an
exact argument shape and an environment gate, D11), which is its own exception
boundary (one type-name line, exit 1). RESIDUE: a source run's worker
(`python -m scribe_desktop.benchmark`) still prints a Python traceback to its
stderr on an exception — developer build only.

## The pilot: shadow mode, audit v2 and the validation harness (pilot plan, PLAN.md Phase 7 pilot half; Phase 1 BUILT 2026-10-04, Phase 2 2026-10-04 → 2026-10-07, live smokes PASS 2026-10-04 and 2026-10-07 on the developer build; version 0.2.0, a build of record since 2026-10-07)

What exists: a per-recording SHADOW mode in which the app drafts its note as
usual but never lets it be copied or written to Cliniko, so the practitioner's
own note can be compared with it (`session_mode.py`, the pilot setting in
`note_config.py`, the refusals in `draft_write.py`, `ui/models.py`,
`ui/note.py` and `ui/past_sessions.py`); schema v2 of the audit row, the
encounter record and the Past-sessions label, each carrying the mode; the app
version on the Status tab and in the audit row; and an offline VALIDATION
HARNESS for the developer build (`validation.py`, `validation_set.py`,
`scripts/run-validation.py`, `scripts/build-validation-set.py`;
`docs/testing/validation-harness.md`). Everything here is the plan's D1–D13
and Constraints 1–12; data-flow-map flows 25–26 and the retention schedule's
"Pilot" rows describe the same surfaces. The pilot's own records are in
`docs/pilot/`.

THE SETTING (D2, D3). "Shadow mode (pilot)" on the Status tab, in both
channels, saved as `config\pilot.json` (`{"schema_version": 1,
"shadow_mode": bool}`, at most 4 KiB) through the config folder's one atomic
write path. FAIL CLOSED (D3): an ABSENT file is shadow off; a file that is
present but cannot be read, is over its bound, is not valid or does not name
`shadow_mode` (no default — peer round 9) reads as shadow ON, and the Status
tab says "The shadow-mode setting could not be read, so shadow mode is on."
It is read only at each Start click and by the Status tab and the Record page.
RESIDUE: it is a USER setting, not an enforced control (D2) — the file is as
writable as `config\dev.json`, so any process of this Windows user (boundary
2), or the practitioner, can turn it off between recordings; it decides only
what NEW recordings are.

FIXED AT START (D1). `ui/session_screen._start` reads the setting at the click
for BOTH a desktop Start and a linked Start from Chrome, and passes the mode
to `SessionController.start`, which writes it into the frozen
`RecordingSession`, `encounter.enc` (v2) and the audit row before any audio.
Changing the setting afterwards changes nothing for that recording: the Record
page keeps saying "This is a shadow recording" for it. EVERY REBUILD carries the
recorded mode, through the three authorised `read_encounter_record` callers
only (Constraint 1 — no fourth reader): an Unreviewed adoption
(`adopt_queued`) takes it from the record it already decrypts (an unreadable
record is refused there, `consent_unavailable`); a recovered checkout takes it
from its decrypted record, and a record that cannot be read makes that session
SHADOW (D3) — as well as unlinked (THE ENCOUNTER RECORD above); the reminder
rebuild needs no mode. Anything the main window cannot resolve is SHADOW
(`MainWindow.session_mode_for`), and a review with no non-terminal live
session is reviewed as shadow (`_live_mode`) — fail closed. A v1 record (before
0.2.0) reads as `normal`; a v1 record carrying a mode, a v2 record without one,
bytes that name no `schema_version` (peer round 9), a version that is not an
integer (JSON `true` or `1.0`, which Python compares equal to 1 — round 26)
and a NEWER version are not
records this app wrote and are refused: a recovered checkout then treats the
session as SHADOW (and unlinked), and an Unreviewed adoption refuses it
(`consent_unavailable`).

THE WRITE IS REFUSED BY NAME (D4). `shadow_session` is a `WriteRefusalName`.
`ui/models.write_control` shows it with Write disabled, before the `unlinked`
line (which would invite a Copy); the Write slot
(`MainWindow._on_write_requested`) refuses it right after the in-flight and
stale checks, before anything is reserved, read or sent, and records it in the
audit row like any pre-send refusal; and `draft_write.refuse_before_read`
returns it before every other refusal it makes (a shadow recording never
wrote, so no record can precede it), so a direct caller gets the same answer.
The line names no Copy: "This is a shadow recording for the pilot, so its note
is not written to Cliniko. Write your own note in Cliniko as usual."

EVERY COPY IS REFUSED (D5, Constraint 3), by a reason SEPARATE from
`_copy_ready` (`ui/note.py` `_copy_allowed`: Write derives "saved" from
`_copy_ready`, so the shadow refusal never goes through it). For a shadow
recording's note: the Copy button is disabled with its reason ("This is a
shadow recording for the pilot, so its note cannot be copied.") and the
standing line shows; the note panel is `NoTextInteraction` at every review
state (nothing to select, so nothing to copy by keyboard or drag); the panel's
keyboard and context-menu Copy refuse; the inline line editor (a `QLineEdit`
opened holding the line's text) keeps typing, Paste, Undo and Escape but its
Copy and Cut shortcuts do nothing, its context menu loses Copy and Cut, and its
drag is off; the Past sessions page's "Copy saved note" is refused for an entry
whose label says shadow ("This was a shadow recording for the pilot, so its
note cannot be copied. Read it as shown."), and an unreadable label refuses
too (D3; a label nothing resolved is a shadow one). LAST LINE: the one
placement, `_place_note_text(text, shadow=)`, refuses anything but an explicit
`shadow=False`, whatever its caller checked. A test COUNTS the placement's
callers, every widget class in `ui/note.py` and `ui/past_sessions.py` that can
hold note text, and — across the whole package — every clipboard or drag call
and every flag that makes text selectable, so a new placement, clipboard
write, drag or selectable text anywhere, or a new text widget in those two
tabs, fails until it is gated; a text widget added in another module that
showed note text would not (review round 22). It also pins that every list
and combo box in the package is the one whose Copy shortcut does nothing (no
other Qt item view is built) and that no widget turns drag on, and counts every construction of a recording's mode —
the Start call, the session and encounter-record constructions, the line
editor and the five Complete calls — pinning that each names it but the
recovered Complete (review round 23).

NOTHING IS LEARNED (D13). A shadow review's learning gate is closed whatever
the profile says: its Save writes no learned phrase, no learned rule and
replaces no learned wording (learned wording is global and would reappear in a
later normal note that can be written), and every queue line says "Not
learned: shadow recording". A demotion of a learned rule the practitioner
corrected still applies — it only makes the app more cautious.

WHAT A SHADOW RECORDING STILL KEEPS. Everything else is unchanged: the audio
is destroyed at Complete or Discard — except that, since 0.3.0, a non-mock
COMPLETE keeps it when the patient consented in writing to it being kept for
development (a Discard destroys it whatever was ticked; a shadow recording may
be kept and exported, D7 of the development-recordings plan; "Kept recordings"
below, shadow residue) — the transcript and notes are kept in its
Past-sessions entry (marked "(shadow recording)" in the list) for the
retention setting, and its audit row records `mode` `shadow`. The kept label's
shadow flag follows the live session at Complete: each of the four live
Complete paths passes the session's mode, and `session.keep_label_for_mode`
sets the flag for any mode but `normal`, whatever label the caller built
(review round 22). A recovered Complete has no live session; its label's flag
comes from `MainWindow.session_mode_for` (the checkout's decrypted record),
where anything unresolved is shadow.

AUDIT V2 (D6, D7, Constraint 4). `AuditRow` v2 adds `mode` (the `SessionMode`
enum; empty on a `pre_audit` row made from 0.2.0 on, whose mode nothing
recorded) and
`app_version` (pattern `digits.digits.digits`; empty on a row upgraded from
v1, and left out rather than refusing Start when this build's version would
not fit). Both are flat tokens, so neither needs a log-tripwire signature: a
rendering of a whole row is still dropped by the row's existing distinctive
names. A v1 row — a v1 `pre_audit` row included — is upgraded in `_decode` BEFORE
validation (mode `normal`, no version) and exports that way; a v1 row that already names either field is not
one this app wrote and is refused, and so are stored bytes naming no
`schema_version` and a v2 row without `mode` (review round 22). The CSV gains
the two columns. AUDIT V3 (development-recordings plan D15, 0.3.0) adds the
flat token `development_consent_version` (a v3 row must NAME it, null
allowed, as v2 names `mode`) and the nested content-free `recording` record
(`kept_at`, `deleted_at`, `exports`); a v2 row upgrades through `_upgrade_v2`
(none, an empty record) and a v1 row through both upgrades; the CSV gains
four columns LAST (a v3 row must also name `recording`); `kept_at` is
registered in the log tripwire
("Kept recordings" below). A v3 row is NEWER to 0.2.0, and so is every row
0.3.0 has updated (`docs/release/pilot-builds.md`). THE
PAST-SESSIONS LABEL v2 adds `shadow` (strict bool; v1 reads as not shadow; a
label naming v1 with a shadow flag, or v2 without one, is refused, and so is
a stored label naming no version at all — review round 22, the encounter
record's rule — or a version that is not an integer (round 26), so each lists
as unreadable and its Copy fails closed).

OLDER BUILDS (D6). A build before 0.2.0 reads 0.2.0's data as follows: an
audit row as NEWER (kept untouched, its updates fail quietly and are counted;
Start is unaffected); a label as unreadable (the entry lists as unreadable and
its Copy fails closed); an encounter record as unavailable — recovery treats
the session as UNLINKED, so its Write is refused but its COPY IS ALLOWED, and
an Unreviewed adoption refuses it. RESIDUE — THE ROLLBACK RULE: rolling back
below 0.2.0 with an unfinished shadow recording would make its note copyable;
the rule (`docs/release/pilot-builds.md`) is to finish or discard every
recording first. Nothing enforces it (an installer downgrade guard was
declined, 2026-10-04).

NAMED RESIDUES (shadow mode). (1) THE USER SETTING (above). (2) THE ROLLBACK
RULE (above). (3) NO CHROME INDICATOR: Chrome's side panel does not show the
mode (it would need a protocol change — the plan's Excluded item); the desktop
app's Record, Review and Past sessions pages show it (the Session, Transcript, Note and Past-sessions tabs before 0.4.0), and the
refusals name it. (4) WHAT THE APP CANNOT STOP: the note is on screen, so a
screenshot, a photo or retyping it by hand carries it out; a drag is closed only
because the panel is display-only and the line editor's drag is off. (5) THE
LINE EDITOR'S MENU is matched by Qt's action names with the English menu texts
as the fallback, in both modes; the app ships no translation, so a translated
Qt menu is the case that match would miss — a shadow editor's menu would then
keep a Copy or Cut, and a normal one's would run Qt's own copy, without the
formats. (6) A LABEL'S SHADOW FLAG is the only record of the mode the Past
sessions page reads once the session's key is gone (the audit row records the
mode too, but nothing there consults it): a same-user process that rewrote a
label under the entry key (boundary 2) could clear it. (7) A BACKUP IS A NEW
PLACE THE NOTE EXISTS (since 0.5.0, the past-sessions-backup plan's C14): a
backup the practitioner makes holds a shadow entry's notes as the same
ciphertext, wrapped under the passphrase, on a drive outside the data folder;
the label is copied and restored byte for byte, so a restored shadow entry
keeps its mark and its Copy refusal ("Past-sessions backup and restore"
below).

THE VALIDATION HARNESS (D8, D9; Constraints 5–8). A developer-build tool:
both entry points refuse a packaged build once their arguments are parsed.
The harness modules are in the release bundle, as every app module is
(`packaging/scribe.spec` collects them all), but nothing there calls them;
the launchers and the validation set live in the repository's `scripts\` and
`validation\` folders, which the bundle does not include. `run-validation.py` applies and
ASSERTS the offline environment before any model loads, refuses the app's own
config folder (either channel) and any config folder showing a sign of a
copy — a learned-phrase or learned-rule sidecar, or a `learned-` rule (residue
(6) below: phrases already merged into a copied cue file carry no such sign) —
and requires an explicit `--config`. Each
encounter is transcribed in a temporary encrypted session store under a fresh
DPAPI-wrapped key — the same helpers `measure-speakers.py` uses
(`speaker_eval.transcribe_in_temporary_store` / `destroy_temporary_store`,
under `%TEMP%\scribe-speaker-eval-*`) — torn down key-first with the
fail-closed probe on every path; a store that cannot be shown gone STOPS the
run and names its path. The helper has two key modes (development-recordings
plan Task 4.1a): by default the fresh key is also written beside the store as
a DPAPI blob (`measure-speakers.py`, `run-validation.py`); with
`persist_key=False` (the kept-recordings replay tool,
`replay-kept-recordings.py`) no key file is ever written — the key lives only
in the process's memory, so a hard kill or power loss mid-run leaves
ciphertext with no key anywhere (round 5 PR-HIGH-051). The harness reads no voice profile, writes no audit row and no
Past-sessions entry and reads none (since the metric amendment of 2026-10-23,
validation-run6 plan D11, it enrols each synthetic clinician voice from the
set folder's own `enrolment/slot-<n>.wav` into a vector held in memory for the
run only — never the practitioner's profile, never written or printed; a WAV
that cannot be enrolled is refused by error type, with the WAV format's fixed
help or the enrolment's own fixed text and never its path), and opens no connection: nothing it runs
calls the Cliniko client or any network interface, and the offline
environment is applied and asserted before any model loads (network-capable
modules are still imported indirectly, as in the app). Its report holds ids,
numbers, flags and closed vocabularies only — never a transcript, note or
script line; an unexpected failure is reported by its exception type name
(`Exception` when the name is not a plain identifier of bounded length); a
file name not shaped like an encounter id is counted, never printed; an
interrupted run (Ctrl+C) prints one fixed line — no report, no traceback —
naming the temporary folder in which a left-over `scribe-speaker-eval-*`
folder (which may still hold its key) is to be deleted (review rounds 22 and
26); every error, refusal and custody line of the harness and of the set
builder is written after its `except` block ends, so a failed write (a closed
output pipe) chains no handled exception (round 26 for the encounter loop,
peer round 27 for the rest), and models that cannot be loaded are refused by
error type (round 26). A refusal names the rule file only as "the rule file"
(peer round 27); folder paths given on the command line are echoed as typed.
The rule file (64 KiB), the label track (4 MiB)
and the script (256 KiB) are read capped. A rule of sets (schema 2 since
validation-run6 plan D17; schema 3, rule v3, since validation-run7 plan D4;
schema 4, rule v5, since validation-run8 plan D1)
needs `--set <name>`, one of the sets the rule holds: a missing or unknown
name is refused before any model loads, naming the rule's sets and never
echoing what was typed. A schema-3 report prints three verdicts on the same
outcomes — rule v3, rule v3 without its R1 exemption, and rule v1 — so the
exemption's one loosening is visible in the printout, and it names each line
the exemption excuses only as `<id>/line <n> (segment <i>)`: ids and integers,
never the line. A schema-4 report prints four — rule v5, rule v5 with marked
R1 counted, rule v5 without its R1 exemption, and rule v1 — and one more
residue line naming the marked R1 facts as `<id>/f<n>`, ids and integers
only. Its one new loosening is a named residue: on the blind row a misheard
material fact under a review mark no longer fails the R1 ceiling at any
count, and its control is the review mark and the clinician's reading of
every marked number, unit and abbreviation, the worst case a wrong dose under
`[check: number]`, which every quoted number carries. The SET
BUILDER (`build-validation-set.py`) speaks the repository's invented scripts
with the installed Windows (SAPI) voices into a temporary folder
(`scribe-validation-set-*`, removed after each turn), resamples, mixes and
writes `<id>.wav` / `<id>.txt` / `<id>.json` (and its ownership mark
`<id>.built`) into a set folder that must lie outside the repository and
outside both app data folders (round 26: no plaintext audio in either, C8 for
the production one); a script
file not named as an encounter id is not built and is reported without its
name (review round 22), and so is an unmatched `--only` name that is not an
encounter id (peer round 27); it never overwrites a recorded ("role-play") encounter whose script is in the folder, a recording without its
script, or a script it cannot load — except a WAV or label track lying beside
a leftover `<id>.built` from an interrupted build, which it takes as its own
(delete any leftover mark before a recording uses that id;
`docs/testing/validation-harness.md`). RESIDUES: (1)
CONSTRAINT 8 IS AN OPERATING RULE: the harness cannot tell a mock recording
from a real one, so "a real consultation is never exported to a WAV or fed to
the harness" is the practitioner's to keep — until 0.3.0 the app itself never
wrote audio outside its encrypted stores; since the development-recordings
plan its Export of a KEPT recording writes one `<session id>.wav` (the
practitioner's explicit choice, "Kept recordings" below), and Constraint 8
carries a dated reconciliation: such a file is for speaker labelling in its
own folder, never a set folder — since the clinic-smoke plan (2026-10-09, D5,
D10) the smoke's measurement folder, one exported copy at a time, deleted in
its cycle; (2) the set folder and the redirected report are outside the app's
custody (plaintext audio of invented content only — the run of record is
synthetic only since 2026-10-09; the retention schedule's Pilot rows). The mock
role-play WAVs this residue once also named, kept in one local folder under
decision 3.6, were never recorded: the clinic-smoke plan retired the set and
superseded 3.6 on 2026-10-09 (D1); (3) a leftover temporary store the OS refuses to delete or
inspect is named for removal by hand, never hidden; (4) the own-config refusal
compares paths as strings (a link, an 8.3 short name, a `subst` drive or a
`\\?\` form of the same folder is not recognised —
`docs/testing/validation-harness.md`, Known limits); (5) the report names the
HEAD commit and cannot tell whether the working tree differs, so the run of
record is made from a clean, committed checkout; (6) LEARNED PHRASES IN A
COPIED CUE FILE ARE NOT DETECTED: phrases the app learned are merged into its
`section_cues.json` with no mark, so a copy of that file placed in the config
folder without its sidecar passes the copy check. Writing the cue file fresh,
never copying it (rule v1, call 1, `docs/testing/validation-harness.md`), is
the practitioner's operating rule, not an enforced control — and the file is
committed to the public repository, so a copied one would publish the
practitioner's learned phrases; (7) THE ENROLMENT WAVS ARE TRUSTED AS
BUILT: the harness enrols whatever `enrolment/slot-<n>.wav` it finds, so a
file replaced by hand would be measured as that voice — a build rewrites (or,
on a failure, removes) only the slots its built encounters use, so another
slot's earlier file stays, and a removal that itself fails is reported for
deletion by hand before the harness runs; the run of record is built whole into an empty
folder (`docs/testing/validation-harness.md`, Runs of record).

## Kept recordings (development-recordings plan; 0.3.0; BUILT 2026-10-07 → 2026-10-08, live smokes PASS on the developer build)

THE REVERSAL, NARROWED. Until 0.3.0 no consultation's audio outlived its
session key. With the patient's WRITTEN consent to the recording being kept
for developing the program (`docs/practice/development-recording-consent.md`,
`development-consent-v1`), ONE recording's audio is now kept, encrypted,
beside its Past-sessions entry, until the practitioner deletes it, with a
review reminder 365 days after its Complete (none for an entry whose label
cannot be read, which the practitioner reviews by hand); it can be deleted alone at any time, exported
as a plaintext WAV on this computer for speaker labelling (each Export writes
one `<session id>.wav`; the audit row counts them, short of an export whose
count write is lost — residue (5)), and replayed
by a practitioner-run developer tool that prints numbers only. Everything is
under the existing same-user DPAPI boundary (boundary 2); nothing reaches a
network. The plan's D1–D15 and C1–C10; data-flow-map flow 27 and the
retention schedule's "Kept recordings" rows describe the same surfaces.

THE SETTING (D1). "Keep recordings for development (written consent only)"
on the Status tab, both channels, saved as `config\development.json`
(`{"schema_version": 1, "keep_recordings": bool}`, at most 4 KiB) through the
config folder's one atomic write path. FAIL CLOSED TO NOT KEPT — the
opposite polarity to `pilot.json`: absent, unreadable, over its bound, not
valid, naming no version or a non-integer one, or not naming
`keep_recordings` all read OFF, and the Status tab names the unreadable state.
RESIDUE: a user setting, writable by any process of this Windows user — it
decides only whether the second tick is offered.

THE SECOND CONSENT (D2, D3, C3, C7). With the setting on, the Record page
shows a second tick above Start, `encounter.DEVELOPMENT_CONSENT_TEXT` ("I
confirm the patient has consented in writing to this recording being kept for
developing the program"), never pre-ticked. Both Start funnels (desktop and a
linked Start from Chrome) READ the tick after the warm-up hold check, clear
both ticks, and resolve a `DevelopmentConsent(confirmed_at, text_version=
"development-consent-v1")` only when the setting, re-read at the click, is
still on. It is written into the frozen `RecordingSession`, `encounter.enc`
v3 (a v3 record must NAME `development_consent`, null allowed; a v1 or v2
record naming it, a v3 record omitting it or omitting `mode`, and a newer
version are refused) and the audit row v3 (`development_consent_version`)
before any audio. Every construction of a session or encounter record, the
Start call, `AuditLog.begin` and all five `_complete_locked` calls name their
keyword explicitly — `tests/test_shadow_exits.py` counts them by callee
(`_CONSENT_KEYWORD`), so a site that omits it fails. The tick survives ONLY
the held `getting_ready` refusal; every other refused Start (at the screen or
the bridge, the session-lock refusal included), a Chrome report naming
another note or patient than the ids bound when it was armed (ids only —
compared in the bridge's context handler, for every report of the bound tab,
whatever the session state), a dropped Chrome link (for a tick armed while
Chrome reported a note), a lock or a suspend (while Windows reports it to the
app — the Record page and the status line name a lock or sleep registration
that failed, `SYSTEM_PAUSE_FAILED_LINES`) clears
it, and the Record page says so ("The keep-for-development tick was cleared
…"); the setting going off clears it too, unannounced (the tick is hidden
then).
Kept is decided ONCE: a live Complete from the controller's copy; a recovered
Complete from the checkout's ONE decrypt of `encounter.enc`
(`MainWindow.session_kept_for` reads the HELD record; none → not kept) —
never the UI's tick and never a fourth `read_encounter_record` caller. The
Complete message says "The recording was kept for development." from the
ACTUAL outcome (`SessionController.last_completion_kept`), never the intent,
so a consented mock session (which keeps nothing) does not claim it.
RESIDUES: (1) THE APP RECORDS AN ATTESTATION, IT CANNOT VERIFY A SIGNATURE:
that a written form exists is the practitioner's to keep (the consent
document's Part B). (2) A CHROME START CONSUMES THE DESKTOP-ARMED TICK
(practitioner, 2026-10-07): the practitioner is looking at Chrome when it is
used; the bound-ids clear and the Complete line are the controls, and a
mis-kept recording is deleted by Delete recording. A tick armed while Chrome
reports no treatment note is bound to NO ids (Chrome reports patient and
note ids only on a note page), so moving between other pages — another
patient's included — never clears it (a reported note does, as do the other
clearings above but the link drop): it can carry over to the next Start, for
whichever patient (hardening review rounds 41 MED-001, 42). The "Next recording will be kept for development" line, the
Complete line and Delete recording are the controls, and the consent
document tells the practitioner to untick a box whose patient does not go
ahead. (3) No Chrome indicator (no protocol change).

THE SIDECAR AND ITS TWO KEYS (D5, D6, C4, C5). At a non-mock Complete of a
kept session, `complete_session(keep_audio=True)` hands the archive a ONE-SHOT
iterator over the session's own `audio.enc` (`iter_chunks`, footer required
exactly when the store has one — a crash-recovered store has none); the
archive stages, inside the entry's own staging and after its `key.dpapi`, a
FRESH audio key and `past_sessions\<id>\audio.enc` in the session
chunk-store format, appending chunk by chunk (at most 1 MiB of plaintext at a
time) while hashing the PCM, then `audio-key.enc` = the audio key's 32 bytes
encrypted under the ENTRY key with AAD `past-audio-key:<id>` (60 bytes) — the
codebase's FIRST key-under-key (every other store is one DPAPI blob). The
staged entry's verification adds the audio: the exact file set with both
names, the audio key unwrapped through the entry key, the staged audio re-read
with its footer REQUIRED and hashed again, the digests equal — never a
whole-file read. Any failure, a session with no readable audio store included,
raises before the session key goes, so Complete keeps the key and can be
retried (C4). Deleting the ENTRY key destroys the audio on every build,
0.2.0's Delete now and expiry included (the audio key is wrapped under it).
Every entry destroyer unlinks `audio-key.enc` best-effort after `key.dpapi`
— belt-and-braces; only `key.dpapi` decides its result. "KEPT" is both files
present and the key file not all zeros — a 60-byte read, no decryption — and
a zeroed key file is the recognisable "destroyed, cleanup pending" state.
`read_recording` (entry key → audio key → `iter_chunks`) destroys both keys
when its generator closes; the readers of a kept recording are COUNTED in
`tests/test_shadow_exits.py` (`_READER_REFERENCES`: staging's digest, the
store's reader, Export and the replay tool — and, since 0.5.1, the in-app
Re-run, "RE-RENDER AND RE-RUN" below).

THE AUDIT FACTS (D15, C6). The audit row v3 carries the nested content-free
`recording` record — `kept_at`, `deleted_at`, `exports` — as FIELDS, not
events (32 events keep only the newest, and the CSV has no events column);
the CSV gains `development_consent_version`, `recording.kept_at`,
`recording.deleted_at`, `recording.exports` LAST. `kept_at` is set in the
completion write itself. The facts follow the FILES, never the consent: at
start-up (`recover_exports` → `clean_staging` → the session sweep →
`reconcile_pending` and its reconciled commits' `archived` → the kept-fact
repair over EVERY committed kept entry → the deletion record →
`tidy_dead_recordings` → the retention sweep; every later 15-minute sweep tick
runs `clean_staging` → the session sweep → `reconcile_pending` and its
`archived` → the deletion record → `tidy_dead_recordings` — no export
recovery and no kept-fact repair — and the retention sweep at most hourly) a
kept entry whose completion
write never landed gets `kept_at` (idempotent) WHEN ITS LABEL CAN BE READ —
`kept_at` is the label's completion time, so an entry with no readable label
is left for a later start (`app.repair_kept_facts`) — and a recording found
deleted but not yet tidied gets `deleted_at` BEFORE tidy removes the
evidence; tidy removes a dead recording's files only for ids whose deletion
was recorded (POSITIVE clearance) and holds the rest from expiry. Every
destroyer of a kept entry (Delete now, Delete recording, the retention sweep)
records the kept fact first when the entry's label can be read, from ONE read
of the entry's recording state (with no readable label there is no
completion time: Delete now and Delete recording record only the deletion,
and the retention sweep never expires an undated entry); Delete now and
expiry of a kept entry also set `deleted_at`. Every unattended
audit write (the reconciled commit's `archived`, the kept-fact repair, the
deletion record, the sweep's kept / deletion / `expired` writes) goes through
ONE rule, `ui/past_sessions_view.unattended_write`: nothing for a month the
7-year prune has passed (judged by the month's prune date, whether or not the
prune has run yet), an existing row only when the label cannot be read,
otherwise dated by the session's START; the deliberate actions (Delete
recording, Export) make a `pre_audit` row when none exists, as Delete now
does. `kept_at` is registered in `logging_setup._PAYLOAD_SIGNATURES`, so a
rendering of the nested record on its own is dropped by the tripwire.
RESIDUES: (4) a record write can fail (counted, never raised) — the custody
action goes ahead (C2 of the privacy plan), and the start-up repair closes
the kept and deleted facts only from files that SURVIVE — a committed kept
entry with a readable label (its `kept_at`; an unreadable label gives no
`kept_at` until it reads again), or a deleted recording's zeroed key or
leftover files held back by tidy (its `deleted_at`, recorded with or without
a label — on an existing row only when the label cannot be read). A WHOLE-ENTRY destroyer leaves nothing
to repair from: Delete now and expiry record the kept fact BEFORE the entry
goes, but its `deleted_at` (with `deleted_early` / `expired`) only after,
because it is true only once the entry is gone — so if that one write fails,
the row keeps `kept_at` with no `deleted_at` for good, an audit gap (never a
custody one: the recording is destroyed); (5) an export count lost to a kill
between the rename and its audit write (review round 22 LOW-004) is not
repaired (the ledger row is already gone — or, for a kill before its drop,
dropped at the next start as resolved, with no count).

DELETE RECORDING (D8, D6). Two clicks within 10 s on the Past sessions page,
for a kept entry only, deletes the recording ALONE: `audio-key.enc` is opened
`r+b` — refused when it is a link, a hard link naming another file, not a
regular file or larger than a key file — overwritten with zeros IN PLACE
(never the atomic writer, whose replacement would leave the original bytes),
flushed, `fsync`ed and read back as zeros; THEN the deletion is recorded in
the audit row (`on_destroyed`), THEN `audio-key.enc` and `audio.enc` are
unlinked best-effort — skipped when the record fails, so the zeroed key stays
as the evidence the next deletion record needs. Once the zeros are synced the
recording is destroyed: an unlink that fails or is skipped (a Windows file
lock, a crash, a failed record) is still a successful deletion, finished by a
later tidy (at start-up or the next sweep tick, once its deletion is
recorded); a failed or unverified overwrite
raises `recording_delete_failed` with the key file as it was (or partly
zeroed — never reported deleted). `key.dpapi`, the transcript and the notes
are never touched. RESIDUE (6) — WEAKER THAN DELETE NOW: the ENTRY key stays
on disk and usable by this Windows user by design, so the deletion rests on
the 60 old bytes of `audio-key.enc` being unrecoverable; a file that small
lives inside its NTFS file record and is overwritten there, but the file
system's journal, a volume shadow copy, a backup made before the deletion or
an SSD's remapped cells may still hold the old bytes, and with them and this
user's DPAPI the audio is readable again until the entry itself is deleted.
Since 0.5.0 a Clinic Scribe backup made after the deletion may hold that same
entry key under its passphrase (the entry is eligible once its recording key
is zeroed), so with those old bytes and the unlinked `audio.enc` recovered from
the disk, the backup's entry key and its passphrase open the audio too, for as
long as the backup is kept ("Past-sessions backup and restore", residue (b2)).
Delete now destroys the entry's whole DPAPI-wrapped key instead (the same
forensic class as every key unlink here, but nothing on disk then opens the
audio). Full-disk encryption (BitLocker) is the practice's control for the
disk-level copies.

EXPORT — A PLAINTEXT EXIT (D7, D10, C2, C5). Each "Export recording (WAV)"
writes ONE unencrypted `<session id>.wav` (16 kHz mono PCM16, the whole
consultation) by the practitioner's explicit choice — the planner's
recommendation was no export (declined 2026-10-07); the app does not limit how
many exports are made (to different folders, or after a WAV is deleted) — it
counts them (residue (5): a count write can be lost). The custody, in order: the Past sessions PAGE refuses with no injected
`WindowsLayer` (fail closed); the save dialog, whose FOLDER only is used (the
name is fixed); the page's `exclusions.check_export_location` on that folder;
then, for a shadow entry (or one whose label cannot be read), the one
question. Then the STORE: a relative folder refuses; the folder is RESOLVED
(`os.path.realpath`); every earlier unresolved ledger row is resolved (one
that cannot be refuses the export; an unreadable or busy ledger refuses too);
an existing `<id>.wav` refuses (never replaced); the resolved folder is
checked AGAIN by the same rule immediately before the create (codex round 23
PR-HIGH-001), so a junction or drive mapping changed while the dialog or the
question was open cannot redirect the file. REFUSED, never asked: every
`check_location` finding (a folder in or under one of OneDrive's environment
roots, a `\\` path or a `DRIVE_REMOTE`
drive, the roaming profile), any drive whose type is not `DRIVE_FIXED`
(removable or unknown), either channel's app data folder, and any check that
raises. Then `<id>.wav.part` is created EXCLUSIVELY
(`O_CREAT | O_EXCL`; a file of that name refuses — the app never adopts a file
it did not create); the EXPORT LEDGER row (`past_sessions\exports.enc` under
`exports-key.dpapi`, outside every entry so Delete now and expiry never
remove it: the folder and the created file's identity — file index and
volume, read by `os.fstat` on the app's own descriptor) is written BEFORE the
first byte of audio; the PCM is streamed through the ONE WAV writer
`speech.write_wav`, synced and renamed; the row is dropped and
`recording.exports` counted only after the rename. Any failure after the
`.part` exists — a later chunk failing authentication after earlier
plaintext was written, a full disk, a failed close or rename — closes the
handle and removes the `.part` (through the one exclusive handle below once
its identity has been read; by its name if the failure came before that); one
that cannot be removed is NAMED for removal by hand, and keeps its ledger row
when one was written (the next start's recovery retries it) — a failure
before the row exists (the stream not opened, the identity not read, the row
not written) leaves only the named line. A hard kill or power loss skips that: the next
start's `recover_exports`, before every other Past-sessions start-up step,
removes each row's `.part` ONLY while it is still the file the app created —
verified and deleted through ONE exclusive Windows handle (`PartKernel`:
`CreateFile` with no sharing, the reparse point opened as itself, `fstat`,
then delete-on-close through `SetFileInformationByHandle`; codex round 24
PR-MED-001) — sparing a finished `.wav` and any file whose identity differs
(kept row, one line); an unreadable ledger is reset with one line saying a
partial file may remain (naming none) — and a ledger KEY left with no ledger
beside it (a reset whose key file could not be removed) that does not unwrap
holds no row, so the next export replaces it (hardening review round 44
SEC-002); one that cannot be opened this time is
left alone, with one line, and resolved by the next export or start.
The finished WAV is the practitioner's to delete; the app never touches it
again. THE ONE WRITER: the only `wave` reference that writes is
`speech.write_wav` (the validation-set builder calls it too), pinned in
`tests/test_shadow_exits.py` by counting EVERY reference to `wave`
(`_WAVE_REFERENCES`) and to `write_wav` / `wav_bytes`
(`_WRITER_REFERENCES`) in the package, with no exemption list.
The conftest replaces the real `PartKernel` for the whole run, so no test
reaches the Windows API. RESIDUES: (7) THE LOCATION CHECK'S REACH: sync
software the layer cannot see (anything but OneDrive's own environment
roots, a network path and the roaming profile — and a OneDrive folder whose
variable is unset or points elsewhere is not seen either: an unset variable
is skipped); an external drive Windows
itself reports as fixed (many USB SSDs) and another volume mounted into a
folder of a fixed drive — the drive LETTER's type is read, not the mounted
volume's (review round 20 MED-003); a folder other local accounts can read
(the single-practitioner machine's residue, round 20 LOW-012). (8) THE
INSTANTS: between the store's re-check and the exclusive create (a same-user
process could re-point the folder; codex round 23); and a `.part` the export
created an instant earlier with no identity yet read is removed by its name
(round 24) — everything else is removed through the one handle. (9) AN
UNPLUGGED DRIVE: a `.part` on an external drive Windows reported as fixed,
unplugged at the next start, reads as not found and its ledger row is dropped
(a folder deleted by hand must not hold its row for ever; review rounds 20
LOW-002 and 22 LOW-001) — the file stays on that drive. The start-up
recovery opens each row's recorded path without re-checking its drive: had
that letter since been given to a network share, the open goes to the share
— Windows' own file access to the share, no socket of the app's, one open
per unresolved row at each start or later export (hardening review round 41
LOW-006). (10) THE AUDIO EXIT
PINS ARE A TRIPWIRE, NOT A SANDBOX: they count every reference by any name
but cannot see a reference built at run time (a computed string, `exec` /
`eval`, an object handed in from outside the package), nor an in-place edit
of a pinned `wave` site that keeps its count (codex rounds 23, 25–26) — they
catch an accidental second writer, not deliberately obfuscated code in the
package. (11) THE SHELL'S RECENT FILES: the save dialog leaves the folder and
`<session id>.wav` in Windows' recent-files lists, as the CSV export does —
content-free. (12) GUI-THREAD BOUNDS: a kept Complete adds three AES-GCM and
SHA-256 passes over the audio (about 58 MB for 30 minutes: about a second on
an SSD, several on a slow laptop) inside `_complete_locked` on the GUI thread,
and Export streams on the GUI thread too; Chrome commands queue meanwhile.
Complete is not moved off-thread (the lock-ordering lessons, `docs/lessons.md`).

THE SHADOW RESIDUE (D7). A shadow recording may be kept and exported: shadow
governs where the NOTE goes, keeping and export concern the RECORDING under
the patient's own written consent. The same open entry says its note cannot
be copied beside an enabled Export, and the WAV holds everything the note
holds — so Export's confirm for a shadow entry says it was a shadow recording
and that the file holds the whole consultation unencrypted, and the
one-writer pin extends the shadow-exit test's "note text" rule to recorded
audio. (13) A practitioner who confirms carries the consultation out of the
app's custody as plaintext; the pilot's no-clinical-use rule for a shadow
note does not reach the audio.

THE REPLAY TOOL (D11, C1, C5, C6, C8). `scripts/replay-kept-recordings.py
<past_sessions folder>` → `scribe_desktop.replay_kept.main`, developer build
only (a packaged build refuses), practitioner-run from a normal terminal.
CUSTODY: a pure reader of the folder it is given — `kept_session_ids` (names
and the key file's zero-check, nothing decrypted), then per replayed entry
`read_replay_inputs` (the transcript and the saved note only — never the
label, so no patient's name, nor the generated note) and `read_recording`;
writes nothing there and no audit row. Each recording's PCM is held in memory
for its own entry only and transcribed in a temporary store under
`%TEMP%\scribe-speaker-eval-*` whose key lives in MEMORY only
(`speaker_eval.transcribe_in_temporary_store(..., persist_key=False)`: no
`key.dpapi` is ever written — round 5 PR-HIGH-051 — so a hard kill or power
loss leaves ciphertext no key opens), torn down on every path; a store that
cannot be shown gone STOPS the run with `speaker_eval`'s own custody
diagnostic. THE HELD EXCLUSION: the run proceeds only when
`app.acquire_instance_exclusion()` is `acquired` (`already_running` and
`unavailable` refuse) and HOLDS it to the end, released in `finally`, so
neither build can start, sweep, reconcile or Complete underneath; the
acquire and release are injected seams and the conftest refuses the real
one, so no test takes the real `app.lock`. C8 — THE ONE READ-ONLY EXCEPTION
to the installation plan's C8: pointed at the installed app's
`past_sessions`, the developer channel reads that folder (named only on the
command line; the production path is spelled only in a docstring) and touches
the production data folder otherwise only through `app.lock`, the one path
both channels already share. OUTPUT: session ids, numbers, model names
shaped like names, the folder given on the command line, and fixed text —
drift, not accuracy, under the shipped
default note config (never the app's `config\`); errors by exception type
or closed reason code, each written after its handler; the custody line and
an `EnrolmentError`'s fixed numbers-only text are the only exception texts
printed; a command line it cannot parse, a non-id `--only` and a path that is
not a folder are refused without echoing what was typed. OFFLINE:
`apply_offline_env()` then `assert_offline_env()` before any model loads.
RESIDUES: (14) the PCM and both transcripts are plaintext in the tool's
memory for one entry at a time (the best-effort scrubbing residual); (15) a
temporary folder left by a kill holds ciphertext only and is named for
deletion by the Ctrl+C line; (16) the practitioner pastes the numbers to the
agent — C1 is an operating rule: no tool or test asks the agent to open,
play, transcribe or describe a kept recording; (18) CRASH REPORTS — CLOSED
BY A REFUSAL, with a narrower residue. The tool runs under `python.exe` while
it holds one real consultation in memory and runs native speech code
(CTranslate2, onnxruntime); a native crash could leave a Windows Error
Reporting report holding part of that memory, which Windows sends to
Microsoft as its diagnostic settings allow. Since hardening review round 45
(PR-HIGH-002; practitioner decision 2026-10-08, "close it in code",
replacing round 44's printed note) the register script excludes
`python.exe` per user as well (EXCLUSIONS above), and the tool REFUSES —
after the folder checks and before the instance exclusion is taken, any
model loads or anything is decrypted — unless the running interpreter's
image name is confirmed excluded with DWORD 1 in HKCU
(`exclusions.check_tool_wer`, through the injected Windows layer; an
unreadable key, a failed layer or any other value refuses), naming the fix
through `install_layout.registration_remedy()` (in a source checkout: run
`scripts/register-native-host.py` again from a normal terminal). An
interpreter whose image name is not one the register script excludes (a
versioned `python3.14.exe`, `py.exe`) is refused before the registry is read
— even if that name was excluded by hand — and told to start the tool with
the developer build's `.venv\Scripts\python.exe` (hardening round 46
PR-MED-001, decided fail closed: the reader stays confined to the values this
app writes, reads back and removes).
`measure-speakers.py` (whose recordings may be an EXPORTED real
consultation) refuses the same way, before any recording is read. The
RESIDUE: the exclusion is per user and removable (by `--unregister`, another
program or the user), checked only at the tool's start — a value removed
during a run is not seen; its breadth is every `python.exe` program of the
user (residue (i)); an agent shell's MSIX-virtualized HKCU proves nothing
(residue (l)); and a dump written by anything other than Windows Error
Reporting (an attached debugger, for example) is outside it.

MEASUREMENT SCRATCH (validation-run7 plan Tasks 0.3a and 0.4a; the class the
validation-run6 plan's kept-recording measurement began). A plan's one-off
measurement over the kept recordings — `.cursor/loops/run7-measure-kept.py`
— is a git-ignored script outside the app's package: never shipped, never in
the test suite, and practitioner-run only, from a normal terminal with both
builds closed (the agent never runs it, C1). A MEASURING run, as Tasks 0.3a
and 0.4a ran it (the record below), reproduces the
replay tool's refusal chain in its order before any recording is decrypted
or any model loads (composer-read, 2026-10-27): the developer channel, its
own argument checks (the candidate file and `--negatives` when given, the
practitioner's enrolment WAV required and a file), the folder holding an
entry key, the crash-report exclusion of the running interpreter, and the
instance exclusion, held for the whole run; it then lists ids with nothing
decrypted, re-transcribes each kept recording as the replay tool does, and
composes and checks its note under the config folder it is given — by
default the repository's `validation/config`; another folder is accepted, so
not naming the app's own is an operating rule, not a refusal. Its `--list`
mode checks only the channel and that the path is a folder, then lists the
kept ordinals and the day each was kept, from the encrypted audio file's
time on disk — nothing decrypted, no model loaded — without the
crash-report check or the instance exclusion. It prints session ORDINALS
(oldest kept first), integers and indices into the candidate phrase list
(public once committed) — never a session id, a name, a phrase's text or a
line; the plan records only aggregates (n, median, maximum — its C8), the
per-ordinal rows staying in the practitioner's console. RETIRED since
2026-10-27 (that plan's review round 25): a measuring run now refuses as
retired straight after the channel check, before any argument check, file
read or model load — the scratch measured 0.3.4's per-segment code and the
14 / 12 phrase lists, so a re-measurement on 0.3.5 is a new scratch; `--list`
still runs as described; and any exception the scratch does not handle ends
the run with its type only, printed after the handler, never a traceback
or a message. RESIDUE: it is a
scratch, not a tested tool — its content-free output is checked by reading
it (that plan's H3), not by a pin; and `--list` reads the folder while
either build may be running (it stats files and decrypts nothing).
The answers-follow-question plan's Task 0.4a measurement (2026-11-15) —
`.cursor/loops/afq-measure-kept.py`, with the shared synthetic library
`.cursor/loops/afq_lib.py` — is the same class under the same rules:
git-ignored, never shipped or tested, and a MEASURING run is
practitioner-run only, from a normal terminal with both builds closed (the
agent never runs it over kept recordings, C1). A measuring run refuses in
the replay tool's order before any recording is decrypted: the developer
channel, its own argument checks (the forms named, the practitioner's
enrolment WAV required and a file, an existing config folder required (an
absent one would load every file as the shipped default) — the plan's two
passes name the repository's `validation/config` and then the installed
app's own), the folder holding an entry key, the crash-report exclusion of
the running interpreter, and the instance exclusion, held to the end; then,
with the offline switches applied, the models folder and models, the config,
and the enrolment WAV loaded. Each kept recording is re-transcribed in memory
over a memory-keyed temporary store (`persist_key=False`), never from the
stored transcript, and that one document is composed with suggestions off
and no prose, once with no answer hop (checked equal to the shipped
provider's note, else that recording fails) and once per measured form; a
recording whose clinician was not enrolled is counted and not composed. It
prints session ORDINALS (oldest kept first), form names and integers — never
a session id, a name, a line or a note — then one aggregate block (expected,
measured, failed by error type name, `COMPLETE` or `INCOMPLETE`, how many
were enrolled and not, medians and maxima over the enrolled recordings),
the only part the plan records. It exits 0 only on `COMPLETE`; a custody
stop or an interrupt prints one fixed line naming the temporary-folder
prefix to look for, and no aggregate block; an exception it does not handle
ends the run with its type only. Its `--list` mode checks only the channel
and that the path is a folder, then prints how many recordings are kept
(nothing decrypted, no model loaded, no crash-report or instance check).
Its `--dry-run-docs` mode runs the same per-document function over the
plan's SYNTHETIC saved documents (`C:\afq-sets\docs`) for the composer's
check, reading no kept recording. RESIDUE: as above, a scratch checked by
reading it (the plan's `/review-loop` and one codex slice) and by the
synthetic dry run, not by a pin.
The follow-on-lines plan's Task 4.1 measurement (2026-11-19) —
`.cursor/loops/ffl-measure-kept.py`, with the shared synthetic library
`.cursor/loops/ffl_lib.py`, both frozen by SHA-256 before the
practitioner's run (its Task 4.2) — is the same class under the same rules
and the same refusal order, with three more refusals before any recording
is decrypted: an archive entry whose status cannot be read, a kept list
that differs from the shipped `kept_session_ids()`, and a kept recording
whose time on disk cannot be read (so the ordinals could not be assigned).
Each kept recording is
re-transcribed in memory the same way; per document the scratch's base note
is checked equal to the shipped provider's under the same config (else that
recording fails) before any candidate is counted. It prints one fixed line
naming which of the four note-config files the config folder holds (each of
the four fixed file names followed by `yes` or `no`), session ORDINALS, integers and exception type names (a
recording that fails shows as its ordinal with its error's type) — never a
session id, a word or a name — then one aggregate block of
TOTALS over the enrolled recordings. Nothing per recording reaches the plan:
it records the aggregate totals and the run's fixed lines (the `--list`
count, the config line, the status and the exit code). On a
recording whose clinician was not enrolled nothing is composed, so the
carry, which needs no confirmed clinician, is not measured there. Its
`--dry-run-docs` mode unpickles the plan's SYNTHETIC saved documents. It
refuses unless each of the seven seen sets' subfolders holds `.pickle`
files named exactly by that set's frozen ids (a check by file name; other
entries in the folder are not checked), so it is a developer check pointed
only at the folder the composer's own chain wrote (`C:\ffl-sets\docs`); the
practitioner's
commands never use it. RESIDUE: as above, a scratch checked by reading it
(the plan's `/review-loop` and a codex pass of five rounds), by the
synthetic dry runs and by a synthetic listing check, not by a pin.
The show-the-doubt plan's Task 2.2 measurement (2026-11-20) —
`.cursor/loops/lcm-measure-kept.py`, with its library
`.cursor/loops/lcm_lib.py` and the synthetic entry point
`.cursor/loops/lcm-measure.py`, all frozen by SHA-256 on the plan's Task
2.1 (the practitioner checks the first two before the run) — is the same
class under the same rules. It runs `ffl-measure-kept.py`'s own bytes as
its frame only after checking their SHA-256 (a mismatch refuses before any
of that code runs), so its refusal order, its three extra refusals, its
listing, its numbering and its config line are that file's. Each kept
recording is re-transcribed in memory over a memory-keyed temporary store
(`persist_key=False`) and, when its clinician is confirmed, composed once
with suggestions off and no prose; it reads neither the kept transcript
nor the saved note, captures no decode number and writes no file. It
prints session ORDINALS, integers, thresholds, fixed text and exception
type names only — never a session id, a word or a name — on every path,
including a custody stop, an interrupt and anything escaping at start-up
(one fixed line, nothing on standard error). By procedure its console
report stays on the practitioner's screen; at Task 2.2 the console part of
the run also reached the chat, and only the block is recorded (the plan's
Task 2.2 line). The only part to be pasted, and the only part recorded,
is a separate PASTE BLOCK from one builder that refuses anything outside its allowlist:
a status line, four recording counts and, only on a `COMPLETE` run with at
least 2 recordings with a confirmed clinician, one `met` / `not met` per
threshold — no total, share, median or maximum, because pooled totals
beside a verdict can fix one recording's figure; the plan records at most
one verdict-bearing block. Its `--dry-run-docs` mode reads the plan's
SYNTHETIC trace files, refusing unless the seven seen sets' subfolders hold
JSON files named exactly by their frozen ids (a check by file name; a file
whose name starts with `_` and any entry that is not a JSON file are not
checked), a developer check the practitioner's commands never use. RESIDUE: as above, a scratch
checked by reading it (the plan's `/review-loop`, a codex pass of two
rounds and a `/security-review`), by a 57-case self-test with injected
fakes and by the synthetic dry run, not by a pin; the verdict words of two
blocks over different recordings can say something about one recording,
which is why only one verdict-bearing block is relayed.
The stronger-voice plan's Task 0.6 measurement (2026-11-21) —
`.cursor/loops/sv-measure-kept.py` — is the same class under the same
rules. Before any folder named on its command line is read it checks the
SHA-256 of every scratch file it runs (`sv_lib.py`, `ffl_lib.py`, the frame
`ffl-measure-kept.py` and `sv_stitch.py`) against values pinned in it, and
runs each from exactly the checked bytes; the practitioner checked the
script's own frozen SHA-256 before the run. Its refusals precede any
decryption, in the frame's order with two more arguments: `--enrolment`
(the practitioner's enrolment WAV) and `--take-a` (their stronger-voice
script recordings — their own voice and a computer voice, no patient — from
which the guided profile is built in memory). NEW TO THIS CLASS: it holds a
consultation's SPEAKER-MODEL VECTORS in memory — a numeric derivative of
every voice heard, the patient's included. Each kept recording is decrypted
into memory and re-transcribed ONCE over a memory-keyed temporary store
(`persist_key=False`); while that pass runs, its per-segment vectors sit in
ONE clearable owner, read only inside one boundary that clears an
exception's traceback frames, and the owner is cleared before the next
recording is decrypted, on a failure too; only labels and numbers leave
it, and no vector is written, logged or printed (the plan's C4). It
composes the note under each labelling with the shipped extractive
provider and never opens the archived transcript or saved note. It prints
two blocks and nothing else, on every run: "For you only" (counts, seconds,
note lines, warnings and score-band shares — for the practitioner's screen,
never copied into a tracked file) and "For the record" (the status, whether
the low-count override was given, and three words per combination — or, on
an `INCOMPLETE` run, one reason code from a fixed list), the only lines
relayed and recorded; neither holds a session id, a path or transcript
text. It is not run again: it compares the old labelling with the product,
which since 0.4.2 applies the recovery mark. RESIDUE: as above, a scratch
checked by reading it (the plan's `/review-loop` round 6, `/security-review`
round 7 and a codex pass of two rounds), by a 33-case self-test with
injected fakes and by its pins, not by a test in the suite.
The same plan's stitched measurements (its Tasks 0.5b and 4.3:
`.cursor/loops/sv-measure.py --stitched`, with `sv_stitch.py`, and
`--stitched --against-product`, with `sv_stitch_product.py`, each frozen by
SHA-256 before the practitioner's run) read NO kept recording. They read
the practitioner's thirteen script recordings — plain WAVs in a
`stronger-voice\` subfolder of the measurement folder, their own voice
reading synthetic passages and a Windows voice — build the guided profile
in memory through the product's own capture limits, and stitch dialogues
IN MEMORY, never written in the clear; each dialogue goes through the real
batch driver over an encrypted temporary store with a memory-only key
(`persist_key=False`), torn down after its pass and after a failed one.
Their tables hold numbers only and, holding no patient content, may be
recorded as totals. The thirteen recordings are the practitioner's own
files, outside the app's custody, deleted by name at that plan's close
(the retention schedule's "Stronger-voice truth recordings" row).

OLDER BUILDS (D14). 0.2.0 opens a kept entry's transcript and notes and
ignores the audio (listing and reading test only `key.dpapi` and `pending`);
its Delete now and expiry still destroy the audio (the key under the entry
key). A live session whose `encounter.enc` is v3 opens on 0.2.0 through
Recovery as UNLINKED and SHADOW, and an Unreviewed adoption refuses it; a v3
audit row — and every row 0.3.0 has updated — is NEWER to 0.2.0 (kept, its
updates fail and are counted, omitted from its CSV). 0.2.0 ignores
`development.json` and the export ledger, so it never resolves an
interrupted export. RESIDUE (17) — THE ROLLBACK GATE: finish or discard live
sessions, then start 0.3.0 once more so its start-up resolves the
interrupted exports it still knows of, search every folder ever exported to
by hand, then install the older build (`docs/release/pilot-builds.md`,
"Rolling back below 0.3.0"); nothing enforces it. A start-up that finds the
ledger unreadable or busy, or a `.part` on a drive that is not attached
(residue (9)), resolves nothing it can name — and a row an EARLIER start
dropped (an unplugged drive, residue (9)) or forgot (a reset ledger) is no
longer known at all, so the rule's by-hand search of every folder ever
exported to is ALWAYS part of the gate, not only when a warning shows.

THE LABELLING TOOL (clinic-smoke plan D6, D10, D11, D14, D16; 2026-10-09; no
app change). The clinic 1 smoke labels each exported recording in Audacity,
ONE copy at a time, in a measurement folder on the internal drive outside the
user profile and outside File History and Windows Backup, the WAV renamed
`k-NN.wav` after the export's success line so the measurement report (which
prints the file name) never carries a session id. Audacity keeps an unsaved
working copy of an opened file — the WHOLE consultation, plaintext — in its
temporary directory (default `%LOCALAPPDATA%\Audacity\SessionData`,
configurable and read at Audacity's start-up), so the practitioner points it
at the measurement folder's `audacity-temp\` subfolder, closes Audacity
without saving a project, confirms that folder is empty every cycle, never
accepts Audacity's crash recovery for a real recording, and clears Audacity's
and Explorer's recent files; and the register script excludes `audacity.exe`
from Windows Error Reporting per user (its fifth `wer :` value, EXCLUSIONS
above), so Windows Error Reporting does not write a crash report of Audacity
while it holds the recording. The practitioner's read-aloud enrolment WAV
(`enrolment\me.wav`) sits in the same folder, plaintext, until the speaker
numbers and decision D-S1 are recorded. (19) ALL OF THIS IS AN OPERATING
RULE: nothing in the app or its tools checks Audacity's directory setting,
that the folder was emptied, that a recovery was discarded or that the
exclusion is still present (neither build's own check includes it — the
developer build's requires only the register script's first four values, the
installed app's only `scribe-app.exe` and `scribe-host.exe` — so the Status
tab does not warn when `audacity.exe`'s is missing); a
crash between labelling and closing leaves the plaintext working copy in
`audacity-temp\` until Audacity's recovery prompt is discarded; a dump written
by anything other than Windows Error Reporting, and any other program that
opens or previews the WAV (a media player, a preview pane), are outside the
exclusion; Audacity's own crash-report dialog and its cloud saving and
sharing are exits of their own, closed only by the rule (never send a report;
never save or share a real recording to the cloud); the measurement folder,
made at the top of the C: drive, may inherit access for every account that
signs in to this computer — the practitioner checks its Security tab and
restricts it, adding their own account first (`docs/testing/kept-recordings.md`;
nothing checks that it was done; residue (7)'s other-accounts
case, made likelier by the folder's place); deleting a file and emptying
the Recycle Bin removes it from the file system, not from the disk — free
clusters, a volume shadow copy or an SSD's remapped cells may still hold an
exported WAV, a working copy or the enrolment WAV (full-disk encryption,
BitLocker, is the practice's control, as for residue (6)); and the enrolment
WAV — the practitioner's own voice — is outside the app's custody until it is
deleted (the retention schedule's "Audacity
working copy" and "Enrolment WAV" rows).

A TRIMMED RECORDING KEEPS NO AUDIO (validation-pass plan D9, decision 0.6
(a); 0.3.3). The development consent covers the patient it was given for
only. When the clinician removes a possible next patient's lines from a
recording ("Remove lines N-end from this recording...", Phase 3A surface 2,
THE TRIM), the trim's FIRST step writes the content-free session file
`no-audio-kept` (fixed bytes, no key, never removed; it dies with the session
folder), and `_complete_locked` keeps no audio while that file is present or
its presence cannot be determined — on all five Complete paths, recovered
included, with every `kept=` keyword unchanged (`_CONSENT_KEYWORD`). The
audit row of such a recording shows its `development_consent_version` and no
`recording.kept_at`, and Past sessions shows no "(recording kept)": read it
as consented, lines removed, not kept. The trim writes no audit fact of its
own. RESIDUE (20) — THE ROLLBACK: a build older than 0.3.3 does not know the
marker, so a trimmed, consented recording completed on it keeps its audio —
the removed next patient's speech included — under the first patient's
consent. The control is the rule in `docs/release/pilot-builds.md`
("Rolling back below 0.3.3": Complete or Discard every recording lines were
removed from before installing an older build); nothing enforces it. A
Past-sessions entry already written kept no audio and is unaffected.

RE-RENDER AND RE-RUN (rerender plan D1–D9, decisions 0.A and 0.B; 0.5.1).
An opened Past-sessions entry has a "Try another style" group: a style
selector (a `NoCopyComboBox` of the four styles from `ui/models.style_options`,
an unavailable one disabled with its reason), **Re-render** (the SAVED note in
the chosen style, `rerender.rerender_saved`; enabled when the entry has a
saved note), **Re-run recording** (shown only for a kept recording,
`rerender.rerun_kept`: the recording through today's transcription and note
composition, then the chosen style), Cancel, a status line and one more
`_display_panel()` result panel (read-only, `NoTextInteraction`), shown only
while it holds a result whose first line says it is not saved and cannot be
copied. Decision 0.A (2026-11-29) supersedes the development-recordings plan's
D11 rejection of an in-app replay for this ONE reader: the development consent
describes this comparison (a kept recording played "through a newer version of
the program … and compare[d]"), and what the practitioner keeps from it is
category counts only (the rerender plan's P.4); the replay tool above is
unchanged. What is enforced:
- NOTHING IS KEPT (D6, D8; decision 0.B). The result lives only in the job's
  return value and the panel. No file outside the re-run's temporary store, no
  audit row, no change to the entry (the archive is only read: Re-render
  restyles in memory the saved note the opened entry already decrypted —
  `_restyled` promotes a schema-v1 note, drops its stored renderings and its
  old `style_fallback` warnings; a Re-run reads through `read_recording`), no
  clipboard placement (`_PLACEMENT_CALLERS` unchanged), no Cliniko call. The
  job's lines go through `log_event` with closed values only: `rerender_done`
  / `rerun_done` (the style's key, the prose outcome, a duration, a count),
  `rerun_failed` (a stage from ONE vocabulary and an exception's type name,
  `refused`, or, for `teardown`, `folder_remains`), `rerender_aborted`, and
  the start-up sweep's `rerun_sweep` / `rerun_sweep_failed` counts. The
  result's one free-text field, `rerender_text`, is a log tripwire signature
  (`logging_setup._PAYLOAD_SIGNATURES`).
- THE WORKER BOUNDARY (D1). `rerender.run_job` turns whatever a job raises
  into `JobAborted(stage)` or `JobFailed(stage, error_code, cause)` — closed
  values, no message, no exception object — clearing an unexpected
  exception's traceback frames first; the page drops a `TaskThread.failed`
  string unread ("The comparison stopped (unexpected). Nothing was kept.").
  The prose stage's `reason`, which can hold a language-model error's text,
  never crosses: only its closed `StyleStageResult.reason_code` does, and the
  page's lines are chosen from closed values alone. A prose style sends the
  restyled note to the local language model and Check 5 per section exactly as
  the Review screen's prose stage does (surface 17), offline.
- THE RE-RUN'S CUSTODY (D2; the `speaker_eval.transcribe_in_temporary_store`
  pattern COPIED, never imported — the app imports no measurement module, C3).
  Refused before the archive is read when attribution cannot run
  (`no_attribution`, with the inputs' cause). The inputs are built on the
  worker (`ui/models.build_rerun_inputs`: the live note config, the learned
  rules, the extractive provider, a factory for the speech model, the VAD and
  the enrolled voice). The archive's generator decrypts the kept recording one
  chunk at a time into a store `%TEMP%\scribe-rerun-<random>\<random id>\audio.enc`
  under a FRESH key that exists in memory only (no `key.dpapi` is written),
  each plaintext chunk dropped after its append; the batch
  `transcription.transcribe_session` then writes its `transcript.enc` there
  under the same memory-only key; the transcript is composed in memory with
  `TranscriptDocument.enrolled_speaker` as the clinician (none — no speech
  could be embedded — stops it as `no_clinician`), the first detected prefill
  and every proposal accepted as first shown (`note.accept_all_as_shown`), with
  no section suggestions, then styled. Teardown runs in a `finally` on every
  exit, in order: the source generator closed (which destroys both archive
  keys), the destination store closed, the temporary key destroyed and
  checked, the folder removed and probed gone (fail closed); a failing leg
  never skips a later one, and a folder that remains is logged
  (`rerun_failed detail_code=teardown`) and left for the start-up sweep. The
  speech model is built inside the transcription step and released before the
  styling step. `tests/test_shadow_exits.py` counts `rerender.rerun_kept`
  among the kept recording's readers (`_READER_REFERENCES`, the plan's D7).
- ONE JOB, STOPPED AND NEVER WAITED ON (D5). One page-owned slot
  (`ui/past_sessions.py` `_ComparisonSlot`): setting a job's abort and
  orphaning it are one act (`orphan()`, the file's only `abort.set()`, pinned
  by an AST test), and whatever an orphaned job later returns, raises or
  reports is dropped unread; no second job starts until its worker has
  returned. Stopped by Cancel; by every Start (`SessionScreen._start`'s first
  act is `MainWindow.abort_comparison`, which the desktop Start and Chrome's
  `start_linked` both reach — it also clears a finished result); by leaving or
  switching the entry or the page; and by closing the window, which says
  "Stopping the comparison, then closing…" and closes again once the page is
  idle, re-evaluating every guard. The job checks its abort between the input
  loaders, per copied chunk, per VAD frame, before each speech window and at
  every stage boundary. A job is refused while a recording is live or held for
  review or a Discard is under way ("Finish or discard the current recording
  first."), and while a backup or restore runs or its last worker is ending.
  While a comparison (or an orphan) runs, Delete now, Delete recording, Export
  recording, Back up..., Open a backup... (and so Restore), Set aside and a
  change of the retention setting (the shown choice kept) are refused with
  "Stop the comparison first", and the retention sweep and the periodic sweep
  are held (`MainWindow.sweeps_held`).
- THE START-UP SWEEP (D9). `app.main`, after the single-instance guard,
  removes the folders directly under the temp folder whose names start
  `scribe-rerun-` (no link or junction followed or removed; a path resolving
  outside the temp folder skipped), logging counts only; a folder it cannot
  remove is counted (`rerun_sweep_failed`) and left for a later start. Both channels share
  this Windows user's temp folder, but only one build runs at a time (the
  shared guard), so a start never removes the other build's live re-run.
RESIDUES: (21) PLAINTEXT IN MEMORY: during a re-run the process holds one
decrypted chunk being copied, then one speech window's PCM at a time (up to
about 30 s; a single longer stretch of speech whole), the transcript, the composed note and the rendered text — as a live
review does — and the shown result stays in the panel until it is cleared (by
Start, leaving the entry or the page, a new job or a style change); the
best-effort scrubbing residual applies. (22) THE TEMPORARY STORE: ciphertext of
the whole consultation, and its transcript, sit in `%TEMP%\scribe-rerun-*`
until teardown removes the folder — or, when teardown could not remove it
(logged) or after a crash or power cut, until a later start's sweep does (a
folder the sweep cannot remove either is counted and stays for the next
successful sweep; the key's destruction does not depend on either) (an older build never sweeps them, `docs/release/pilot-builds.md` "Rolling
back below 0.5.1"); their key never touched the disk, so nothing opens them,
but the bytes may remain in free clusters or a volume shadow copy (BitLocker
is the control, as for residue (6)). (23) THE TWO-MODEL OVERLAP AT START (the
practitioner's "Accept, named risk (Recommended)", 2026-11-29): Start never
waits, so a re-run's speech model can stay resident beside the live
recording's until the re-run's in-flight unit ends — at most one speech
window (about 17 s on this laptop), or, when Start lands during one of the
re-run's model loads (the VAD, the speaker model or the speech model), the
rest of that load, which cannot be interrupted; memory and processor load, not
a custody gap (watch for `capture_failure` or `live_fell_behind` within a
minute of such a Start). Away from Start, a re-run and the Recovery page's
Resume processing of a recovered session, or the Microphone tab's hardware
benchmark, do not refuse each other (a session the Recovery page resumed is
not the controller's recording, so it does not refuse a comparison), so two
speech models can be resident for as long as both run — memory and processor
load again, no custody gap: neither reads the other's data. (24) THE LANGUAGE MODEL STAYS RESIDENT: once any
prose job has run, the language model stays in its process-wide cache
(`build_prose_stage`), so a later re-run transcribes with it already in
memory; the cache is not evicted (an eviction could break a Review-screen
job). (25) THE IN-APP READER (decision 0.A): the installed app now decrypts a
kept recording for something other than staging, Export and its own Complete
— on the practitioner's click, read-only, for one entry, with the archive's
destroyers refused and both sweeps held while it runs. (26) THE COMPOSITION
POLICY IS NOT THE CLINICIAN'S REVIEW: a re-run's note accepts every proposal
as first shown, takes the first detected prefill and runs no section
suggestions; the panel's header says so, but a practitioner may still read it
as the note their review would have produced. A re-run also uses the batch
transcription path, so its transcript can differ at window seams from the one
the session's live transcription produced. (27) A DONE LINE FOR A DROPPED
RESULT: an abort that lands after the job's last check cannot be seen by the
job, so its `rerender_done` / `rerun_done` line (closed values) can be logged
for a comparison the page dropped unread.

## Past-sessions backup and restore (past-sessions-backup plan; 0.5.0; BUILT 2026-11-26 → 2026-11-28, live smokes PASS on the developer build)

WHAT EXISTS. Four actions on the Past sessions page: **Back up...** writes ONE
encrypted file of the Past-sessions archive and the audit record to a drive
attached to this computer, under a passphrase the practitioner chooses;
**Open a backup...** checks such a file and shows what it holds and what
Restore would do here; **Restore** ADDS to this computer what is absent here;
and **Set aside sessions that cannot be opened...** moves, unread, the
sessions this Windows login can no longer open into a folder beside the
archive. Nothing reaches a network (C2; `assert_offline_env` and the
`TestConfinement` pin are unchanged). The plan's D1–D15 and C1–C15; data-flow
flow 30 and the retention schedule's "Past-sessions backup" rows describe the
same surfaces.

THE FILE IS OUTSIDE CUSTODY (D1, D2, D6). A backup is
`ClinikoScribe-backup-<local date>[-n].csbk` in the folder the practitioner
chose (only the FOLDER of the save dialog is used; the app names the file). It
holds every committed entry that opens and holds no live recording key (D12,
below) — `label.enc`, `transcript.enc` and,
when the label calls for them, `note.enc` / `generated.enc`, byte for byte —
with each entry key wrapped under the backup key, and every audit row that
authenticates and is importable (`audit.row_importable`), as ciphertext, with
the audit store key wrapped the same way. It NEVER holds `key.dpapi`, a
`pending` entry, `.staging`, `audio.enc`, `audio-key.enc`, the export ledger,
the voice profile, the learned style or phrases, the configuration, the clinic
list or a Cliniko API key. Once published, the file is the practitioner's to
keep and destroy (the downtime procedure's "Backups" rule); the app keeps
only `config\backup.json` (the folder and the last backup's time) and never
looks at the file again unless it is opened.

THE KEYS (D2, D3, C3, C6). The backup key `K_b` (32 bytes) is derived by
Argon2id from the passphrase and a fresh 16-byte salt per backup, at
`memory_cost` 262 144 KiB (256 MiB), `iterations` 3, `lanes` 1; the header
carries the name and parameters, and a reader accepts only the envelope
`memory_cost` 65 536–524 288 KiB, `iterations` 2–10, `lanes` 1–4, checked
BEFORE any derivation (`kdf_unknown`, `kdf_out_of_range`); a `MemoryError` is
caught by type (`kdf_memory`); a lower floor exists only through the
test-only seam `_kdf_floor_for_tests`, never through the file. Each entry key
is wrapped with `AESGCM(K_b)` and AAD `csbk-entry-key:<id>`, the audit key with
AAD `csbk-audit-key`, each under a fresh nonce; `manifest.enc` is AES-GCM under
`K_b` with AAD `csbk-manifest:` + SHA-256 of the header's bytes, so any change
to the plaintext header fails the manifest. There is no archive-wide content
key before, inside or after a backup: a backup carries the per-entry
compartments as they are, and a restored entry gets a fresh DPAPI wrap for
THIS login and opens nothing else. The passphrase is entered twice, at least
20 characters, with no composition rule (Open accepts any non-empty text),
in two `Password`-echo fields of `ui/backup_dialog.py` whose signals are
blocked from construction and which offer no menu, drag, Copy or Cut; it is
handed over once as a `bytearray`, never stored, logged, signalled or put in
an exception. `ArchiveRun` (`ui/past_sessions.py`) owns the passphrase and
`K_b` buffers and zeroes them on every exit, the passphrase as soon as the
worker's hop returns (for Back up after the derivation, for Open after the
whole-file check); a worker writes `K_b` into the run object, and no Qt
signal carries a key, a passphrase or anything derived from them. The frozen
build's `--self-check-offline` derives with Argon2id at fixed small parameters
and exits 3 (`SELF_CHECK_KDF`) when it cannot — proof that Argon2id is
present, not that 256 MiB can be allocated on a given computer.

THE READER FAILS CLOSED (D2, C8). The reader never constructs a `zipfile`
reader: a preflight walks the end record, the central directory and every
local header itself (`struct` only) behind a size-and-read seam, and refuses
by closed code a file over 1 GiB, a ZIP64 record or field, a comment, more
than 65 535 members, an oversized or miscounted directory, a non-ASCII,
over-long or repeated name, an extra field in either header, a compressed or
flagged member, sizes that differ, `header.json` not first or over 4 KiB, and
a `manifest.enc` missing, doubled or over 16 MiB (an entry file over 64 MiB is refused by the manifest's own check, and by Back up before any file exists). Then the header is parsed
(`extra="forbid"`), its format and KDF checked, the channel compared (a
courtesy refusal before the passphrase), the key derived and the manifest
decrypted — a wrong passphrase and a damaged manifest give ONE code
(`passphrase`) — the manifest's own channel and counts checked, the member
set required to be EXACTLY what the manifest implies, every member's size and
SHA-256 verified, and the OPEN CHECK run. The reader iterates the manifest,
never the archive's own listing. Each refusal writes nothing.

THE OPEN CHECK HOLDS PLAINTEXT IN MEMORY (D5, decision 0.11). Every entry a
backup accepts is proved to open: in the writer's worker (hop C, and again in
its read-back), at Open (hop A), and once more in Restore's re-verification
(a worker), its key is unwrapped into a `bytearray` and
`past_sessions.entry_opens` — a pure function, no disk — decrypts the label
under `past-label:<id>`, requires it to name this id and to match the files,
and accepts the transcript, saved note and generated note by the SAME
bytes-level validation the three readers use (`transcript_from_blob`,
`note_from_blob`, `generated_from_blob`). One entry at a time; the plaintext is
discarded at once and the key zeroed; nothing is written. It is not the only
decryption: the snapshot decodes each label (hop B, GUI thread); Open's
planner reads every local label through `list_entries` and decrypts every
backed-up audit row (GUI thread); and Restore verifies each staged entry
through the existing readers, transcript and notes included (GUI thread).
Every one is in memory and none writes plaintext.

THE SNAPSHOT AND THE COPY ARE READ-ONLY (D5, C4). Hop B (GUI thread) takes a
STRICT listing of the archive (an archive that exists but cannot be listed
refuses the run) and the audit store's `backup_snapshot` (any
`AuditUnavailable` refuses: Back up is never made while the audit record
cannot be read). Per entry, before any content: a link or unreadable link
state is `uninspectable`; a confirmed-absent `key.dpapi` (a key-first
deletion's leftover) and a `pending` entry are not entries; the recording-key
state is read FIRST — live → `holds_recording`, unknown → `uninspectable`;
then the key unwrapped and the label decoded (`unreadable`), the file set
required (`incomplete`), and each file's size, time, number and device and the
label's SHA-256 recorded. The snapshot returns every eligible entry's key
together, each a `bytearray`, and `prepare_backup` zeroes them all (and the
audit store key) only after it has wrapped every one under `K_b`, on every
path: for that span hop B holds all of those keys in memory at once (keys,
not content). Hop C (worker; no store or audit method runs there)
re-reads each file through one handle and requires the same identity
(`changed`) and the open check (`damaged`). A left-out entry or row is counted
by reason and never fatal; nothing of it is written. The archive and the audit
store are byte-identical before and after. The only things a backup writes are
its own file and, after the published file is verified, `config\backup.json`.

THE WRITE (D6). Immediately before the create, the destination folder is
checked again by the location rule; then `<name>.csbk.part` is made by one
exclusive create (the name the first for which neither `.csbk` nor
`.csbk.part` exists; an existing file is never touched), written through ONE
handle — `header.json` first, `manifest.enc` last, stored, no ZIP64 — flushed,
`fsync`ed, and VERIFIED BY READING BACK THROUGH THE SAME HANDLE with the whole
reader and the file's SHA-256; then renamed (never replacing) and the final
file hashed again (`publish_unverified` otherwise: nothing recorded, the file
left alone). On a failure the handle is closed first and the `.part` removed
only through an identity-checked handle (Export's `_remove_part`) with the
folder still listable afterwards; otherwise the line adds "A partial backup
file may remain on the drive."

THE LOCATION RULE (D7, C2). `exclusions.check_archive_backup_location`:
REFUSED, never asked — a `\\` or prefixed path (the NT `\??\` prefix included) or a remote drive letter,
judged from the TEXT (and the drive root's type) before any call that touches
the path itself; then a folder in or under a
OneDrive root the environment names, a network location, the roaming profile,
either channel's data folder, a volume that is not fixed or removable (a CD or
DVD, a RAM disk, an unknown type), and anything the layer cannot resolve or
inspect. WARNED (one question, "Back up here" against "Keep things as they
are"): a volume whose GUID equals this channel's data folder's. Removable
drives are admitted. `check_backup_source`, for Open: the same text-first
refusal, an ordinary file that is not a link, and its resolved folder passing
the same refusals; a refused source receives no read. The remembered folder is
offered to a dialog only while it still passes, checked before the dialog is
given it. Every call goes through the injected `WindowsLayer` (`volume_of`
new); no layer → refused.

THE RUN GATE (D11, C12). `MainWindow.archive_run_refusal` refreshes the
Recovery page and refuses, in order: a run already held, a Cliniko draft write
in flight, a live recording or a discard in progress, a recovered or
Unreviewed recording on the Recovery page, a voice enrolment, and any busy
screen or the Chrome link (the list `closeEvent` uses, plus the Past sessions
page itself). `begin_archive_run` re-checks and takes the gate in one call
after the last dialog; holding it disables the rail, the Settings strip and
every page (the summary dialog, a child of the window, stays usable); the
periodic sweep returns before any of its three steps; the Chrome bridge
refuses start, discard and open-review with `backup_running`; `closeEvent`
refuses first. Cliniko note checks (reads only) may continue. The set-aside
takes the same admission and no gate: it is one GUI-thread call that does not
yield.

RESTORE ONLY ADDS (D8, D9, C5, C6). The whole file is refused for another
channel or a newer format. Restore is DISABLED — the summary still shown —
while the local audit key cannot be opened (any `AuditUnavailable`,
`AuditLog.key_unopenable`) or the retention setting cannot be read. Per entry
id, `classify_entry`, in order: a live session of that id, an entry path that
cannot be inspected or is a link, ANYTHING at the entry path (readable,
unreadable or a leftover — never compared, never replaced, never written
under), an audit row this build cannot read or one the backup could not copy,
a deletion recorded in either row (`deleted_early` / `expired`), an age past
"7 years" (under "Until I delete them" an entry of any age restores) — and
only otherwise `add`. Before any write a worker re-verifies the whole file
against the SHA-256 Open verified (`source_changed`); then, on the GUI thread,
audit rows first, then entries, each RECLASSIFIED against the plan's one
listing and a fresh look at its own path and rows — a recheck can only
withdraw a write. An `add` is staged under `.staging\<id>` (a linked or
unreadable `.staging` refuses the whole restore, `staging_unusable`; a linked
child is skipped), wrapped for this login by DPAPI, verified through the
existing readers, and published by one rename onto a CONFIRMED-absent path —
the destination is never removed on any path (`skipped_collision`). Once an
entry is here — just published, or an entry already present that is still
`skipped_present` on its recheck — a kept local row whose Past-sessions state
is `none` is recorded `archived` (`create=False`: Restore never makes a row
for an entry); this is the one change Restore makes to a present local row's
fields apart from `provenance_recovered` (next sentence), and a failed one is
counted `unmarked`. Rows are decrypted
under the backed-up key and re-encrypted UNCHANGED under the LOCAL key into
the manifest's month — `_NEWER` rows too — only where no local row file exists
and the month is not past its 7 years; a present local row is otherwise kept,
with one exception: a bare `pre_audit` row in the same month is overwritten by
a backed-up `recorded` one (`provenance_recovered`).

THE SET-ASIDE (D8, decision 0.15). For the DPAPI break a Windows password
reset causes on the SAME login. `PastSessionStore.set_aside_refused`, in
order: (a) a DPAPI round trip of 32 random bytes in memory must succeed
(`dpapi_unavailable` otherwise, nothing moved); (b) a strict listing; (c) per
id-shaped child: its own link state first (a link or an unreadable state is
left, nothing under it opened); a confirmed-absent `key.dpapi` is not an
entry; a `pending` marker not confirmed absent, a key file that is a link or
not an ordinary single-link file, or a read error leaves it; the key blob,
read ONCE, is judged by `session_store.unwrap_key_blob` — `ok` (this login
opens it: not a candidate, not counted), `dead`, `dpapi_error`,
`foreign_description` or `bad_length` (left), or `dpapi_refused`, the ONLY
answer that goes on: `CryptUnprotectData` raised `pywintypes.error` whose
`winerror`, as an unsigned 32-bit value, is `NTE_BAD_KEY_STATE` (0x8009000B)
or `ERROR_INVALID_DATA` (13). That answer establishes THAT this login cannot
open the blob, never WHY: a master key lost at a password reset and a
damaged blob can draw the same code. A `dpapi_refused` entry moves only when
`audio-key.enc` and `audio.enc` are each CONFIRMED absent (else `held`). (d)
ONE new folder `past_sessions.unreadable-<YYYYMMDD-HHMMSS>-<8 hex>` (UTC) is
made by `os.mkdir` beside the archive (never an existing name;
`set_aside_unavailable`, nothing moved, when it cannot be), and each
qualifying entry moved into it by ONE `os.rename` (a failure counted, the rest
tried; an empty folder removed again, best effort); (e) the store forgets the
moved ids' cached dates and marks. NOTHING is deleted or rewritten, no
content is decrypted (a key blob this login opens is judged and its key
destroyed at once), NO audit row is written or changed — so no deletion is recorded,
and a backup that holds a moved session restores it by the same rules as on a
new computer. Nothing in the app opens a set-aside folder again: no listing,
restore, sweep, deletion, export or reader reaches it; only the start-up
not-content-indexed walk visits its folders (it opens no file).

A SESSION THAT HOLDS A KEPT RECORDING IS NEVER BACKED UP AND NEVER SET ASIDE
(D12, decision 0.13). An entry key also wraps that entry's recording key, and
the development consent says the recording "can be opened only from your
practitioner's own Windows login on that computer" and that "the program makes
no backup of it". So an entry is backed up only when its recording key is
CONFIRMED absent or zeroed (read in hop B and again in hop C); in hop B a live
key is `holds_recording` (counted apart, and named on every line that counts it
as "a kept recording or its key") and an unknown one `uninspectable`, and in
hop C a key found live, or a linked folder, is counted `changed`; and the set-aside
moves no entry holding any recording file. Delete now, expiry and Delete
recording are unchanged. Once a recording is deleted, the next backup holds the
session's transcript and notes.

THE SHADOW MARK SURVIVES (C14). `label.enc` is copied and restored byte for
byte and read only through the existing readers, so a restored shadow entry is
still marked "(shadow recording)" and its "Copy saved note" still refuses
("The pilot", residue (7)). `tests/test_shadow_exits.py` is unedited: the
writer copies ciphertext by file name and calls no placement, clipboard or
reader of note text.

LOGS (C7). The page logs an unforeseen failure once, as `backup_unexpected
detail_code=<stage> error_code=<type name>`; the store logs its restore and
set-aside events as its usual `past_session` line, by session id and closed
`detail_code=` only (`restore_failed_write`, `restore_failed_verify`,
`restore_collision`, `link_refused`, `staging_link_refused`,
`restore_staging_left`, `set_aside_failed`), and two set-aside events with no
session id (`set_aside_dpapi_unavailable`, `set_aside_unavailable`). No line
carries a path, a passphrase, a name or text; the page's lines carry counts,
dates, a version, a channel and the backup's own file name (a date).

WHAT A LOST DRIVE SHOWS WITHOUT THE PASSPHRASE (D14). The file name (the
app's name and the date), which with the member names says it is a Clinic
Scribe backup; the plaintext `header.json` — its format and app
version, its channel, `made_at` (UTC), the KDF parameters and salt, and the
planned counts `max_entries` / `max_rows`; the member names — each archive
entry's session id and which of the note files it holds, each audit row's
session id and its stored audit month (including sessions that have only an
audit row), and whether an audit key is present; each member's exact size
(stored: an encrypted member's nonce, ciphertext and tag; `header.json` in
plain); and each member's CRC-32, so that someone
holding two backups sees which members changed between them. Everything else —
every name, every word, every date inside a label or row, and the left-out
counts — needs the passphrase, except that the planned counts set against the
member names show how many entries and rows hop C left out.

NAMED RESIDUES (backup).
(b1) A BACKUP HOLDS WHAT WAS DELETED AFTER IT WAS MADE. Delete now and expiry
act on this computer only; every older backup still holds the session, under
the passphrase, until the practitioner destroys it (the downtime procedure's
one rule). Restore's no-resurrection guarantee holds only where tombstone
evidence survives (C5): a session deleted after the newest surviving backup
comes back when that backup is restored on a new computer or login; restoring
an OLDER backup first can bring back what the newer one records as deleted
(a present local row is kept); an audit row the newest backup could not copy
may have been a deletion's only record; an entry whose Delete now left no
tombstone (a failed audit write) comes back and is deleted again; and an entry
older than the audit's 7 years restores under "Until I delete them" with no
tombstone possible. The downtime procedure says to restore the NEWEST backup
and then delete again whatever was deleted after it was made.
(b2) A DELETED RECORDING'S FORMER KEY. A backup holds an entry key, and that
entry key wrapped the recording key a later Delete recording zeroed: where the
file system's journal, a volume shadow copy or an SSD's remapped cells still
hold the old `audio-key.enc` and `audio.enc` (Kept recordings residue (6)), a
backup's entry key and its passphrase open that recording again. A backup
never holds a key that can open a recording the app CURRENTLY holds (D12).
(b3) THE PASSPHRASE AND KEYS IN MEMORY. Qt's widget text and Python's
`str` are not zeroed, and the pagefile or hibernation file may hold them;
`SessionCrypto.export_key()`, `bytes(secret)` inside the derivation and
`AESGCM` each make an immutable copy that cannot be zeroed — "zeroed" means
the run's `bytearray`s (BitLocker is the control, as for every secret in
memory); hop B's snapshot holds every eligible entry key at once until they
are wrapped (above). A weak passphrase on a drive kept for years is the practitioner's
risk: the app enforces only the length.
(b4) THE PLAINTEXT A RUN DECRYPTS IN MEMORY — the open check's in a worker,
the labels, the backed-up rows and Restore's verification on the GUI thread —
one entry at a time, except Open's listing of the local labels, which holds
them all at once as the page's own list does; and so possibly in the pagefile (as residue (h) of
"Privacy and professional controls").
(b5) A BACKUP ON THE SAME DISK does not survive that disk: the rule warns and
asks, and the practitioner may still choose it.
(b6) SYNC AND VIRTUAL DISKS THE CODE CANNOT SEE. A sync or backup tool that
is not a OneDrive root the environment names, or that watches a removable
drive, is not detected (as for Export, Kept recordings residue (7)); a virtual
disk is judged as the volume it presents, not by where its backing file
lives; the same-volume warning compares this channel's data folder only.
(b7) THE DESTINATION RE-CHECK JUDGES THE FOLDER AS CHOSEN. The rule resolves
the folder to judge it, and the writer then creates the `.part` through the
path as chosen; a junction or mount changed by another program between that
check and the create is the same-user residue (boundary 2). Creating through the resolved path would not close it — any folder on that path can be replaced by a link in the same instant — so the writer keeps the folder as chosen (security review round 41).
(b8) A LOST OR STOLEN DRIVE shows what the paragraph above lists, and an
attacker holding it can try passphrases offline at Argon2id's cost.
(b9) A `.part` LEFT BY A POWER CUT OR A PULLED DRIVE may be a whole backup
under another name; the downtime procedure tells the practitioner to keep it
as a backup of unknown content.
(b10) A RESTORED ROW CAN SHOW A RECORDING KEPT WITH NO DELETION DATE: the
recording was deleted before the backup and that fact had not yet been
recorded, or — after "Start a new audit record" — the start-up repair found
no row for an unreadable entry's deleted recording, recorded nothing and
cleared its files (`unattended_write`, `create=False`), and the older row
restored afterwards shows `kept_at` with no `deleted_at`. The entry is
restored without any recording, and `_past_session_recorded` dates the
recording's deletion at the session's own deletion. `record_past_session` is
unchanged.
(b11) A SET-ASIDE SESSION THAT NO BACKUP HOLDS (completed after the last
backup, or holding a kept recording when that backup was made) stays set aside
and unreadable; only the old Windows password, were it recovered, could open
it, and moving a folder back is a manual act outside the app. The set-aside
folder is outside the retention period, Delete now, the audit record and every
other control of the app; the practitioner keeps it (the retention schedule's
row). An entry whose key blob is damaged in another way (`dead`, a wrong
length), whose key Windows could not judge (`dpapi_error`) or whose label
does not open is not set aside, so Restore skips it and it stays a row that
cannot be read.
(b12) A RECORDING KEY LEFT LIVE BESIDE MISSING AUDIO (the app zeroes the key
before it unlinks the audio, so this needs interference from outside the app)
reads as holding no recording, Delete recording cannot reach it, and it stays
out of every backup and every set-aside; the downtime procedure names it.
(b13) THE RULE FOR DESTROYING OLDER BACKUPS HAS FOUR NAMED LIMITS (D14),
for the independent review: (i) the app cannot see what this computer has
lost — a Past sessions folder or audit record that is gone, or started anew,
makes the next backup smaller and still "Nothing eligible was left out" — so
the rule rests on the practitioner noticing, by the counts and the page; (ii)
apart from `provenance_recovered`, Restore does not reconcile two audit rows
that both read, so an older backup can hold a fact a present row lacks (an
export count, a later date); (iii) a backup kept under the rule goes on holding
sessions deleted since; (iv) a session completed since the last backup, and
one that still holds a kept recording, is in no backup. The app reports facts
and gives no verdict (decision 0.14).
(b14) CHANGES FROM OUTSIDE THE APP DURING A RUN (another program of the same
Windows user) are the accepted same-user risk: the run gate excludes the app's
own writers, and the identity, hash and re-check steps catch an outside change
where a cheap check exists. A month folder of the audit store that is a link
is not the store's (as everywhere in it), so its rows are neither copied nor
counted as left out.

## Out of scope (tracked in PLAN.md phases)

Prompt-injection resistance OF THE LOCAL LANGUAGE MODEL ITSELF (narrowed
2026-11-09 for 0.3.6: the unconfirmed transcript now reaches the model, but
only through the section suggestions (a confirmed line the prose stage sends
is a verbatim quote of it: surface 17's "THE PROSE PROMPT IS NOT MADE
PROMPT-SAFE"), where no reliance is placed on the model resisting —
the indices-only answer, the ownership rule and the clinician's own Add bound
what an obeyed instruction can do, "Phase 3B (coverage)" above, residue (s2);
3A's provenance check still derives speaker roles from COORDINATES, never the
assertion's display `speaker` field, as the spoken-injection defence for
clinician-owned sections; a model that WRITES note text from the transcript
was rejected and is not built),
clinic 2's draft write (its template is unverified until its own test write;
the write-time template match is the check there — THE DRAFT WRITE residue
(j)), scheduled or automatic backups of Past sessions and a backup of the
practitioner profile, style, phrases and settings (deferred by the
past-sessions-backup plan, which built the backup itself in 0.5.0), any
network or cloud destination for a backup, and a kept development recording in
a backup (excluded there), code signing (deferred by the
installation plan: the pilot build is unsigned, D7), an enforced allow-list of
programs (deferred), a Chrome Web Store listing (excluded), Defender
exclusions or any weakening of Smart App Control (excluded, C10: a blocked
unsigned build is a signing trigger), and the second clinic computer's
installation (the pilot plan).

## Review triggers

Re-review this model when: the practitioner revises Task 4.3's decision (b)
(the Chrome link, covered above, was built on it); any widening of the
transcript's one path to the local language model (the trigger "the transcript
becomes input to the local ML note model" is closed by "Phase 3B (coverage)"
above, 0.3.6) — a model answer read as anything beyond window line numbers and
section keys, model text shown, stored, copied or written, a second call site
or the transcript reaching the prose stage, a suggestion placed without the
clinician's Add, or a change of the window size or the 240 s cap; a change to
the shipped clinical lexicon (a `PROMPT_VERSION` bump, surface 17's THE
CLINICAL REGISTER); clinic
2's Cliniko key is first stored, or its first note report reaches note
verification (clinic 1's first Validate and first verified note report were
the Cliniko workflow safeguards plan's live smoke, passed on clinic 1 by
2026-09-28); the extension gains a permission, a
host pattern, a web-accessible resource or any browser storage, or the page
script reads anything but `location.href`; a second Chrome profile, a second
clinic machine or another practitioner is to be supported; the first write
of a new session type (a session kind other than a live or adopted linked
recording reaching "Write draft to Cliniko" — the crash-recovery checkout,
for one, cannot write today); the client gains a request shape, a resource or
a second write, or Cliniko adds a conditional write (a version field — THE
DRAFT WRITE residue (a) could then close); clinic 2's first draft write;
or the software is installed on the
second clinic machine — the installed build on it, which may be a clinic-only
computer where the optional policy and a different HKCU picture apply. For
the installation: an install on any further computer (as at this computer's
Phase P, 2026-10-03, the installed app's Status lines, the `reg query` and
`icacls` results and the socket check are its evidence), signing the build, a change of the install
folder or its ACL, a new installer write (any key, value or folder), the
installer gaining a network step or a launch of the app, a change to what the
model pack contains, or the developer build sharing anything more with the
production channel. The local language model HAS landed
(note-learning-and-styles plan Phase 4, 2026-09-20, surface 17), so the next
trigger on that surface is a change of MODEL or of RUNTIME — a new pin, a new
quantisation, a different inference library, or a runtime installed by any
route other than the pinned hashed wheel. For the privacy and professional
controls: a field added to the audit row or the Past-sessions label, a new
file kept in an entry, the practice relying on Past sessions as part of the
health record, a change of
the retention default, a second Windows user or machine reading the stores,
or the backup and snapshot exclusions widening beyond live sessions and logs
(they are built into the installer, residue (g)). For the pilot: a new way
for note text to leave the app (a widget that can hold it, a clipboard or drag
route, a send — it must be gated for shadow recordings, Constraint 3), a new
reader of the audit row, the encounter record or the Past-sessions label, a
rollback below 0.2.0, the shadow setting becoming anything other than a user
setting, the mode reaching Chrome (a protocol change), or the validation
harness gaining a store, a network module or an input other than a set
folder of synthetic encounters (invented content only; the mock role-plays
were retired on 2026-10-09). For the kept recordings: a new reader
or writer of a kept recording or of plaintext audio (a pin change in
`tests/test_shadow_exits.py`), a second export destination rule or an
"export anyway", a copy of a kept recording leaving this computer (excluded
by the practitioner's decision of 2026-10-07 — it needs a new decision and
its own consent wording), a change of the development-consent wording (a new
version), a backup that would carry a kept recording or the key of one the
app holds (0.5.0's backup never does: "Past-sessions backup and restore",
D12), the independent review's report on `development-consent-v1`, a rollback below
0.3.0, or a change to how exported copies are labelled (a tool other than
Audacity, or more than one copy at a time — residue (19)). For the
validation pass (0.3.3): a change to the closing or greeting phrases, the
correction markers or the hedge phrases (each a new dated decision with a
repeated validation run), a boundary the note acts on without the
clinician (an automatic trim), a second writer of the shortened transcript,
an audit fact for the trim, or a rollback below 0.3.3 (residue (20)). For
0.3.4: a change to Check 4's second code's predicate (an exemption list, an
other-voice line), a widened hedge scope, or a rollback below 0.3.4. For
0.3.5: a change to the joined-run unit (joining a bare cut or any adjacent
pieces), a further change to the closing or greeting phrases (a new dated
decision, validation-run7 plan D2's rules its precedent), a change to rule
v3's R1 exemption, or a rollback below 0.3.5. For the Past-sessions backup
(0.5.0): a new member, a new header or manifest field or a second container
format (a `format_version` change), a change of the KDF, its parameters or its
envelope (scrypt is a dated fallback decision, not built), a backup destination
or source outside the location rule (a network, cloud or roaming place, or an
"anyway" for a refused one), a kept recording or the key of one the app holds
in a backup (it needs a new development-consent version), a scheduled or
automatic backup (the passphrase would have to be kept), a restore that
replaces, compares or deletes anything present here beyond the `archived` mark
and `provenance_recovered`, a set-aside that moves
more than a `dpapi_refused` entry with no recording file or that writes an
audit row, a second reader of a set-aside folder, the first real restore, or
a rollback below 0.5.0 (`docs/release/pilot-builds.md`).
