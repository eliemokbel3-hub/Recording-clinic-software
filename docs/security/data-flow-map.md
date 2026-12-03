# Data-Flow Map (Phases 1–3A, practitioner profile, note learning, Cliniko workflow safeguards, Cliniko draft write, privacy and professional controls, installation, pilot, kept recordings, invented-text guard, validation pass, validation runs 6 and 7, note content design, stronger voice, past-sessions backup, re-render)

Every place data lives or moves in the implemented system. Since Phase 2 the
desktop app carries **clinical data**: consultation audio, transcripts, and —
since Phase 3A — the composed note artifact, all encrypted at rest under
per-session keys; an unprotected recovery store expires at ~24 h (eligible at
24 h, destroyed by the next successful sweep), while a live or under-review
session is sweep-exempt (flow 10; retention schedule). Since the
privacy-professional-controls plan (PLAN.md Phase 6) every non-mock Complete
copies the session's transcript, saved note and generated note — never audio,
except (since the development-recordings plan, 0.3.0) a recording kept under
the patient's written development consent, whose audio is re-encrypted into
the same entry under a key wrapped by the entry key (flow 27) —
into an encrypted Past-sessions entry kept for the practitioner's retention
setting, with the patient's name in that entry's label, and every session
leaves a content-free audit row for 7 years (flow 22). Phase 3A also adds **clinician-authored config** (plaintext,
INTENDED as non-patient boilerplate — an unenforced operational rule, flow 11).
There is
**no status file** (that design was cut in plan hardening). **Network: no
connection except Cliniko's API, and none at startup or idle** (Cliniko
workflow safeguards plan, D9; rewritten as a class at Task 1.2, 2026-09-27).
The native host has no network code at all. `scribe-app` holds exactly ONE
network-capable module, the Cliniko client (`cliniko_client.py`, flow 18):
HTTPS to `api.<shard>.cliniko.com` only, as a `GET` with no body or — since
the cliniko-draft-write plan — ONE kind of write, a `PATCH` of a
`{"content": {...}}` body to `/v1/treatment_notes/<id>` that fills an open
draft note (the transport refuses every other shape before connecting). What enforces that:
ruff's import bans (`socket`, `http`, `urllib.request`, `PySide6.QtNetwork`)
with exactly one exemption, on that module's `http.client` import, and a test
that no other module imports a network module (both in
`desktop/tests/test_cliniko_client.py`; a DYNAMIC import is outside what a
source check sees — the named residue). What the process does at runtime is
pinned separately: `desktop/tests/test_integration_no_sockets.py` asserts zero
connections from the host, from `scribe-app` at startup and idle, and during
capture, transcription and prose generation, and the offline env
kill-switches (flow 7) keep the ML stack off the network. The client has three
app callers (flow 18): the clinic registry, on a Validate or Replace key
pressed on the Clinics tab; note verification (the safeguards plan's Phase 3), on a
recovered or Unreviewed session opened for checkout or review whose encounter
record names a Cliniko note, and — through the Chrome bridge (flow 19) — on a
note report from the focused Chrome tab and on a new pipe connection under a
linked live session; and the draft write, on the Review screen's "Write draft to
Cliniko" click only (its reads, then its one `PATCH`); each runs on a
practitioner action or a Chrome report,
never on startup or a timer. The other network users are TWO explicit SETUP-TIME steps outside the
running app, the model-setup script and the one-off pinned prose-runtime
wheel install, both in flow 9, and — since the installation plan (PLAN.md
Phase 7) — the BUILD-time steps that make a release (flow 9 (c)), and one
developer measurement's calls to a cloud model on invented text only
(2026-12-03; "Explicit non-flows", below); the
installer and the installed app download nothing (flow 23). Since that plan a
source checkout is the developer build, a separate channel with its own data
and models folder `%LOCALAPPDATA%\ClinikoScribe-dev` (flow 24): every
`%LOCALAPPDATA%\ClinikoScribe` path below is the installed (production) app's,
and a source checkout uses the same layout under `ClinikoScribe-dev`. The
installed app has been in clinical use on this computer since its Phase P
install, 2026-10-03 (0.1.2 since 2026-10-04; `docs/release/pilot-builds.md`). The note pipeline (flows 10–11) is in-process
and adds no network surface and no new logging channel, and so is the prose
rendering the language model does (flow 17), and — since 0.3.6 — the
section suggestions it makes from transcript lines (flow 29). Since the pilot plan (PLAN.md
Phase 7's pilot half) a recording started while "Shadow mode (pilot)" is
ticked is a SHADOW recording, whose note never leaves the app by Copy or by
the draft write (flow 25), and the developer build carries an offline
validation harness that runs the pipeline over synthetic recordings of
invented scripts outside the app's own stores (flow 26; the mock role-plays
first planned for it were retired on 2026-10-09 by the clinic-smoke plan). Since the development-recordings plan
(0.3.0) a recording the patient consented in writing to keep is kept,
encrypted, beside its Past-sessions entry, can be deleted alone or exported
as an unencrypted WAV on this computer, and can be replayed by a
practitioner-run developer tool that prints numbers only (flow 27) — and,
since 0.5.1, re-run in the app on the Past sessions page, with the result on
screen only (flow 31). Since the
invented-text guard plan (0.3.2) transcription marks a short segment it judges
possibly not speech — on both the batch and the live path, in memory, keeping
every word (flows 7 and 14) — and the developer build carries a
practitioner-run measurement tool over synthetic audio only (flow 28).

## Components

| Component | Process | Trust context |
|---|---|---|
| Chrome extension (`extension/`): the service worker, the side panel (an extension page) and the page script on Cliniko pages (flow 20) | Chrome's service-worker, extension-page and Cliniko-tab renderer processes | Sandboxed by Chrome; ID pinned `mbmhglgadhdohpgbmpbjnaifjagfdfid` (the developer build's own extension: `pecfiifdlmdbkifmjkbkeiaflpenfejd`, flow 24); host access `https://*.cliniko.com/*` only, no `tabs` permission |
| Native host (`scribe-host`) | Spawned by Chrome per connection | Runs as the logged-in Windows user |
| Recorder app (`scribe-app`) | Standalone PySide6 process (multi-screen: microphone / session / recovery / transcript / note / past sessions / practitioner / clinics / status); single instance per user enforced by a per-user lock file every instance must hold (`%LOCALAPPDATA%\ClinikoScribe\app.lock`, empty, held open with no sharing; unopenable → the app refuses to start; rounds 69–70; since the installation plan the SAME file for the installed app and the developer build, so only one of them runs at a time — flow 24), behind a named mutex that only refuses a normal second launch early; the Phase-3A note pipeline (compose → confirm → check → write), the practitioner-profile voice enrolment (flow 12) and the consented phrase learning (flow 13) run in-process here; its one network-capable module is the Cliniko client — reads and the one draft write (flow 18); it listens on one per-user named pipe for the native host (flow 19) | Runs as the logged-in Windows user |
| Model setup script (`scripts/setup-models.py`) | Separate explicit process, run once per machine BY THE USER from a normal terminal — for a source checkout only (the installed app's models come in its model pack, flow 23) | Runs as the logged-in Windows user; setup-time only, never at runtime |
| Prose-runtime install (`pip` over `desktop/requirements-ml-prose.txt`) | Separate explicit process, run once per machine BY THE USER from a normal terminal — for a source checkout only (the installed app is built with the runtime inside it, flow 9 (c)) | Runs as the logged-in Windows user; setup-time only, never at runtime — the app never installs, updates or checks for a runtime |
| Release build (`scripts/build-release.py`, `scripts/lock-build-requirements.py`, the `Release` workflow) | Build-time processes on a GitHub Windows runner or, for spikes and the model pack, the practitioner's own normal terminal (flow 9 (c)) | Build-time only; never on the clinic computer at run time |
| Installer (`ClinikoScribe-<version>-setup.exe`, Inno Setup) | Run once per install or upgrade by the practitioner, elevated with one administrator approval (flow 23) | Writes the install folder, an all-users Start-menu shortcut and HKLM only, nothing per user; makes no network connection; never launches the app |

## Flows

1. **Chrome ↔ native host (stdio, the ONLY browser transport).**
   Chrome spawns the registered host (`scribe-host.exe`, flow 5) and connects stdin/stdout pipes.
   Framed JSON (4-byte native-order length prefix + UTF-8, ≤1 MB per frame,
   project policy both directions). Phase-1 messages: `hello`, `hello_ack`,
   `ping`, `pong`, `error`. Contains: protocol version, request IDs, a random
   per-session nonce — the handshake itself carries NO secrets and NO
   clinical data. Since protocol v2 (Cliniko workflow safeguards plan Tasks
   4.1 and 4.4, D2) the same wire also carries `context`, `command` and
   `state`, which the host RELAYS to and from `scribe-app`'s pipe (flow 19,
   which says what they contain — patient and note ids, and in `state` a
   verified patient's display name); the host stamps and checks this
   session's nonce on them and strips it toward the app. The host
   originates one message of its own, `state{app_running:false}`, while the
   app's pipe is absent. A v1 extension is refused at `hello`
   (`version_below_floor`).

2. **Host/app → log files.** `%LOCALAPPDATA%\ClinikoScribe\logs\scribe-host.log`
   and `scribe-app.log`, rotating at 1 MB with 3 backups. Content is
   structurally restricted to whitelisted metadata (event names, message
   types, versions, byte sizes, states, error codes, filesystem paths, PIDs)
   via `logging_setup.py`'s wrapper + tripwire filter. Protocol payloads and
   nonces are actively dropped if ever formatted into a record. Stdout is
   NEVER a log destination (it carries only protocol frames). Since the
   privacy-professional-controls plan's Task 4.1 both processes replace
   Python's exception hooks: an uncaught exception reaches the log (and the
   console's stderr, when there is one) as ONE line,
   `uncaught_exception error_code=<type name>
   detail_code=main|thread|unraisable` (a thread's `SystemExit` is silent),
   never its message or traceback, and a failing log handler reports `--- Logging error (<type>)
   ---` on stderr only (flow 22, EXCLUSIONS). The transcription guard of
   0.3.2 (flow 7) logs nothing; `decode_no_speech_prob` is registered as a
   tripwire marker, so a rendering of an in-memory provider word is dropped.

3. **Desktop → Windows Credential Manager.** Durable secrets via `keyring`,
   keyed `ClinikoScribe/<clinic_id>` + secret name. Phase 1 stores only the
   transient self-test credential (`test/probe`), deleted by the test itself.
   Real Cliniko API keys are entered on the Clinics tab (the Cliniko workflow
   safeguards plan's Phase 2) and, at rest, live ONLY here, under
   `ClinikoScribe/<clinic_id>` / `cliniko_api_key` — stored only after
   Cliniko has validated them, deleted by the tab's Remove, overwritten by
   its Replace key. A Validate or Replace key reads the TYPED key (never
   this store); note verification (Phase 3) reads the stored one, once per
   logical call, on its worker thread, and so does the draft write, once
   per hop — twice per Write click (flow 18). Either way the client's own references go when the call
   ends — in memory only, and a still-live exception from the call keeps its
   frames (and so the key or token) referenced until it is dropped (flow 18).

4. **Session crypto.** AES-256-GCM keys from `os.urandom`; `destroy()`
   drops the in-memory key, making anything encrypted under it
   unrecoverable. UNWRAPPED keys exist only in process memory; since
   Phase 2 a DPAPI-wrapped copy lives on disk for the crash-recovery
   window (`key.dpapi`, flow 6) and encrypted artifacts persist under
   `sessions\<id>\` (flows 6–7) — deleting the wrapped key is the
   cryptographic deletion of those artifacts. Since the
   privacy-professional-controls plan two more DPAPI-wrapped key kinds live
   on disk, each with its own description the unwrap verifies: one per
   Past-sessions entry (`past_sessions\<id>\key.dpapi`, deleting it is that
   entry's cryptographic deletion) and one for the audit store
   (`audit\key.dpapi`) — flow 22.

5. **Registration artifacts (machine-local, outside the repo).**
   The INSTALLED app's Chrome link is the installer's: the host manifest
   `com.scribe.cliniko_host.json` beside `scribe-host.exe` in
   `C:\Program Files\ClinikoScribe`, referenced from
   `HKLM\SOFTWARE\Google\Chrome\NativeMessagingHosts\com.scribe.cliniko_host`
   (flow 23). A SOURCE checkout (the developer build, flow 24) registers its
   own host with `scripts/register-native-host.py` (dev-only since the
   installation plan's Task 3.7): `%LOCALAPPDATA%\ClinikoScribe-dev\` holds
   the dev host manifest `com.scribe.cliniko_host_dev.json` and a copy of the
   venv's `scribe-host.exe`, referenced from
   `HKCU\Software\Google\Chrome\NativeMessagingHosts\com.scribe.cliniko_host_dev`.
   Both contain paths and the pinned extension ID of their channel — no
   secrets. (The developer build's host folder is kept space-free as a
   conservative guard from the Phase-1 gate; a space alone is not Chrome's
   rule — the installed host links from `C:\Program Files\ClinikoScribe`,
   installation plan Task 0.2.) Chrome reads a per-user entry before the machine-wide
   one, so a per-user entry under the PRODUCTION name would shadow the
   installed link (threat model, "Installation", HKCU SHADOWING); the
   register script's `--unregister` also removes the old per-user
   production-name key and its two files in `%LOCALAPPDATA%\ClinikoScribe\`
   (`com.scribe.cliniko_host.json`, `scribe-host.exe`) that earlier builds of
   the script wrote — the installation's migration step. Since the
   privacy-professional-controls plan's Task 4.2 the script also writes three
   per-user Windows Error Reporting values (flow 22, EXCLUSIONS);
   `--unregister` removes them with the rest.

6. **Microphone → encrypted session store (Phase 2).** `scribe-app` captures
   16 kHz mono PCM16 (sounddevice on PortAudio's MME host, as measured on
   this computer in 2026-11; 100 ms device blocks packed into ~1 s chunks;
   since 0.4.3 the recording's stream asks MME for a 2.5 s input buffer,
   `audio_capture.INPUT_LATENCY_SECONDS`, so up to that much room audio can
   wait in the device's buffers, in memory only). Each chunk is
   AES-256-GCM-encrypted IN MEMORY and appended to
   `%LOCALAPPDATA%\ClinikoScribe\sessions\<id>\audio.enc` (fresh random
   nonce per record, chunk index as AAD, sealed footer at Finish). The
   per-session key is DPAPI-wrapped (current-user) at
   `sessions\<id>\key.dpapi`, written durably BEFORE the first chunk.
   Between the key and `audio.enc`, Start writes `sessions\<id>\encounter.enc`
   (Cliniko workflow safeguards plan, D11; every session, linked or not): the
   practitioner's recording-consent attestation (time, text version, and the
   note and practitioner it names, if any) and, for a linked recording, the
   encounter context — clinic id and web host, patient, treatment note,
   booking, template and practitioner ids, and how it was verified; no name
   or other display text; since the pilot plan (schema v2, flow 25) also the
   recording's mode, `normal` or `shadow` (a v1 record reads as `normal`; an
   unreadable one makes a recovered checkout shadow, and an Unreviewed
   adoption refuses it). AES-256-GCM under the session key, AAD
   `encounter:<session_id>`; a failed write refuses the start. It is
   decrypted ONLY when a recovered session is opened for checkout, or an
   Unreviewed session is opened for review (Task 5.4: the controller's
   `adopt_queued` decrypts it once — the adoption is the checkout — and the
   consent and context live on the in-memory session until it completes, is
   discarded or is retired again), plus ONCE per Unreviewed session at app
   start to rebuild the reminder index (Task 5.5: the key unwrapped for that
   one read and destroyed at once; only the clinic, note and session ids are
   kept, in memory). The recovery listing reads only whether the file
   exists; the sweep and the periodic refresh never read it. It goes with the session's key
   like every other artifact, and is never copied into a Past-sessions
   entry; its consent time and version, `linked`, verification state and
   ids (never the patient id) are ALSO written into the session's audit row
   at Start, before the key (flow 22).
   Plaintext audio exists ONLY in transient capture/processing buffers —
   never on disk, never in logs. Deleting `key.dpapi` is the cryptographic
   deletion of the session (same-user boundary; NTFS unlink residual — see
   the threat model). The microphone screen's idle level monitor feeds the
   meter only; monitor audio is never stored. Accepted same-user
   deployment residual: a folder-redirected/UNC `%LOCALAPPDATA%` would
   place `sessions\` (and the model cache) on SMB storage — runtime
   assumes the local profile; refusing here would block recording
   entirely, unlike the model paths, which DO refuse UNC before any stat
   (cheap, report-only; the benchmark's model, audio and worker paths too
   since round 27, and its temporary folder since round 28, in every
   separator form `install_layout.is_unc_path` normalises; an extended
   `\\?\C:\…` drive path counts as local, every other device form as
   network).

   The recording buffer (capture-overflow plan, 0.4.3). Only the
   recording's stream asks for the 2.5 s buffer, and only on MME; the
   Microphone tab's level meter and a voice enrolment open with the
   default, as before. If PortAudio refuses the buffer, one open with the
   default follows. The device lists show MME entries only when any input
   is on MME. A stream's life is logged as `capture_stream` lines
   (`state=opened` with a host word and the buffer in ms, or
   `state=default_latency`; `state=closed` with the number of blocks and
   the longest time between two callbacks; `state=backlog_dropped` when a
   stop lands more than 250 ms after the last callback): numbers and fixed
   words only, a device by its PortAudio number and never its name. Dropped
   frames still fail the recording. Named residues (the threat model's
   "THE RECORDING BUFFER"): audio waiting behind a held-up callback at
   Pause or Finish is dropped without a flag, up to the buffer's length;
   a stall straddling Resume can put up to about 2.5 s of sound captured
   while paused into the recording, unlogged (accepted by the
   practitioner by name, 2026-11-27); `state=backlog_dropped` misses a
   stop just after a stall and also appears after a device is lost.

   The measurement tool (developer build only, practitioner-run from a
   normal terminal with both builds closed):
   `scripts/measure-capture-stall.py` opens the microphone with the app's
   stream arguments, counts each block's length and drops the block. No
   audio is kept, it writes no file of its own (holding the app's lock
   opens the app's empty `app.lock`) and no logger is called; its printed
   block holds numbers, a device number, a host word, library versions and
   whether the imported code is this checkout's, never a device name or a
   folder path, and an error during the measurement prints only its type's
   name (Ctrl+C prints `interrupted`; an error in its start-up checks is an
   ordinary Python error). It refuses before any
   stream unless `python.exe` is excluded from Windows crash reporting and
   holds the app's single-instance lock for its run.

7. **Local transcription (Phase 2, in-process, zero network).** On Finish,
   chunks are decrypted streamwise → silero-VAD segmentation → faster-whisper
   (CTranslate2, model `medium` per D6 as REVISED at the Step 13 gate;
   `small` stays the visible fallback when the medium snapshot is absent)
   with word timestamps, transcribed in packed ≤30 s windows (a lone VAD
   segment longer than the budget is its own oversized window) →
   uncertainty marks (low-confidence words, numbers, names) → 2-speaker
   labels → `sessions\<id>\transcript.enc`, written atomically under the
   SAME session key. The transcript renders in a display-only view; the
   explicit Complete action runs fsync → decrypt-verify → (non-mock) the
   Past-sessions entry written, verified and published under its own key →
   key deletion → directory removal (flow 22).
   Since the practitioner-profile plan's Phase 2 the SAME in-process flow
   optionally applies the practitioner's voice profile: the worker reads
   `profile\voice.enc` (flow 12, mapped at that plan's Task 3.3) and loads
   the speaker model from the cache (flow 8) INSIDE the transcription call,
   each VAD segment slice is embedded by that model inside the same
   transcription window as its spectral embedding (packed to ≤30 s; a lone
   longer VAD segment is its own oversized window) and reduced to one cosine
   against the enrolled vector before the window is dropped, labels become
   practitioner-vs-others (`speaker_1` is the practitioner, `speaker_2` is
   everyone else — one label for the whole remainder; D-S1, measured and
   not built on 2026-11-29 (`plan-third-voice.md` Task 0.9), keeps it so;
   D13 as amended 2026-09-16), and the
   transcript artefact carries three additional non-content fields (a
   cluster label, a cosine, a model id) under the same key — the recovery
   path (resume-processing) applies the profile identically. No profile, an
   absent model or a profile made by another model leaves this flow exactly
   as before and the Review screen names the fallback; nothing about the
   profile is written back and no audio or embedding is retained.
   Since 0.4.2 (stronger-voice plan D4, row B1-35; threat model,
   practitioner-profile surface 8, THE RECOVERY MARK) the assembly's one
   speaker pass, shared by this flow and the live tail drain (flow 14), also
   applies the recovery mark: once at least one segment scored at or above
   the pass mark (0.50) and the practitioner is confirmed, every segment
   scoring from 0.35 up to 0.50 is labelled `speaker_1` too
   (`transcription.recover_practitioner_labels`). It reads the cosines
   already computed — no vector is kept, nothing new is written — and, when
   it runs, the transcript's three attribution fields keep the values the
   direct matches gave (the cosine is the mean of the segments at or above
   0.50); with no direct match the mark does not run and the unchanged
   fallback's cluster and mean stand.
   Offline enforcement: `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`,
   `HF_HUB_DISABLE_TELEMETRY=1` set AND asserted at startup and before every
   ML import; models load from explicit local paths with
   `local_files_only=True`; the real-model tests run entirely under the
   enforced-offline env. The Phase-2 Step 13 proof suite added the
   network-stubbed-to-fail transcription test and socket polling during
   capture and transcription (landed; the manual completion gate passed
   2026-08-02). Env enforcement is the primary proof — socket polling
   alone can miss short-lived telemetry.
   **The guard against invented text (invented-text guard plan, 0.3.2; BUILT
   2026-10-12; threat model Phase 3A surface 5).** faster-whisper decodes with
   a vocabulary-only primer (no example sentence, number or routing cue). Each
   provider word carries its decode window's `no_speech_prob`, `avg_logprob`
   and `compression_ratio` IN MEMORY only (`speech.TranscribedWord`); the guard
   (`transcription.mark_segment_words`, one call per VAD segment, the batch
   path's only marking step) reads the words, the VAD segment, the primer and
   the previous segment's emptiness, and sets `suspect` on every word of a
   segment it judges possibly not speech — no word is dropped or reordered.
   The decode numbers go with the window; only `suspect` reaches
   `transcript.enc` (written only when true, so a transcript with no suspect
   word is byte-identical to 0.3.1's). Downstream, Check 4, the autofill and
   pre-fill triggers, phrase learning, the spoken pause and the
   new-consultation warning (flow 14) skip suspect words, and the bounded
   carry never starts from a segment holding one; since 0.3.7 the answer hop
   neither opens after nor joins a segment holding one, and the validation
   harness's reply credit skips them (the chooser's reply flag still marks
   such a reply; flow 10); the router and Check 2 still read them.
   **The trim — a second, clinician-confirmed writer of `transcript.enc`
   (validation-pass plan D9, decision 0.6 (a); 0.3.3; threat model Phase 3A
   surface 2, THE TRIM).** When a live session's transcript shows a possible
   next patient (flow 10), the Review screen's "Remove lines N-end from this
   recording..." — after its confirmation, with no review open and no note
   saved — rewrites the transcript to hold only the lines before N, in one
   controller operation under the session lock: (1) the content-free
   `sessions\<id>\no-audio-kept` marker (fixed bytes, no key) written and read
   back; (2) `generated.enc` removed; (3) any unfinished Past-sessions entry
   and staging copy for the id removed key first (flow 22); (4) the shortened
   document written through the same `write_transcript` (same key, same
   schema; it unlinks a stale `note.enc` first). The removed lines' audio
   stays in `audio.enc` until the session key goes, and the marker means no
   Complete keeps that audio (flow 27). Nothing is logged and no audit fact
   records the trim; recovery never re-transcribes a session that has a
   transcript, so the shortened transcript is the session's from then on.

8. **Model cache (read-only at runtime).**
   Where it is (installation plan D5, `install_layout.models_root`): for the
   INSTALLED app, `C:\Program Files\ClinikoScribe\models\` — copied there
   from the model pack by the installer, each file checked against the
   manifest's SHA-256 before and after the copy (flow 23), and read-only to
   standard users; for a SOURCE checkout (the developer build, flow 24),
   `%LOCALAPPDATA%\ClinikoScribe-dev\models\`. (Before the installation plan a
   source run used `%LOCALAPPDATA%\ClinikoScribe\models\`; the practitioner
   copies it to the dev folder (Task 2.6) and deletes the old copy at Phase
   P, after the installed app's models verify.) Contents: `silero-vad\silero_vad.onnx`
   (~2 MiB) plus CTranslate2 whisper snapshots (runtime default
   `whisper\medium`, ~1.43 GiB, with `whisper\small` ~465 MiB as the
   visible fallback; with all four benchmark candidates those come to
   ~3.0 GiB), for voice enrolment (practitioner-profile plan),
   `speaker-embedding\wespeaker-voxceleb-resnet34-LM.onnx` (~25 MiB; promoted
   from the practitioner's digest-verified candidate at that plan's Task 0.6,
   2026-09-15) and, for the prose styles (note-learning-and-styles plan Phase
   4), `language-model\Qwen3-4B-Instruct-2507-Q4_K_M.gguf` (~2.33 GiB; size
   and SHA-256 verified again at every load, flow 17) — so the whole cache is
   ~5.3 GiB with all four benchmark candidates and the language model; the
   larger-model plan's three candidates, measured in 2026-11 and not chosen,
   add ~6.0 GiB while they are kept (of the
   whisper models, the installed app's model pack holds only `medium`; it
   also carries the speaker model's CC BY 4.0 attribution notice). Static
   program data, no clinical content. Written ONLY by flow 9 (a source
   checkout) or the installer (flow 23); runtime processes never write
   here. The speaker model and the language model are re-verified against
   their pinned SHA-256 at every load; silero and whisper are not. The hardware benchmark additionally synthesizes its fixed
   NON-CLINICAL sample script to a transient plaintext WAV (Windows SAPI)
   inside an auto-deleted temp directory — no clinical content ever takes
   that path. Since the installation plan (D11, Task 2.5) the same hardware
   check also times the prose stage in-process over fixed NON-CLINICAL lines
   held in memory (`ui/hardware_check.py`), through the note review's one loaded
   language model; nothing is written, and its report holds timings only,
   never text the model wrote. A packaged build runs whisper's timing by
   starting itself as the worker (`scribe-app.exe --benchmark-worker …`); a
   source checkout starts `python -m scribe_desktop.benchmark`.

9. **The setup-time network steps — (a) and (b), and since the gpu-decoding
   plan (d) on a computer with an NVIDIA graphics card (separate processes the
   user runs; the app's own network use is flow 18 alone) — plus, since the
   installation plan, the build-time steps in (c).**
   (a) `scripts/setup-models.py`. Explicit one-time HTTPS downloads into
   the model cache of a source checkout (`ClinikoScribe-dev\models`, flow
   24) or, with `--root DIR`, into a staging folder for the release model
   pack (nothing under `%LOCALAPPDATA%` is then touched): silero-vad from its pinned GitHub release tag
   (SHA-256-verified), whisper snapshots from Hugging Face pinned to
   immutable commit SHAs (since the larger-model plan, 2026-11-05, a plain
   run fetches only the shipped `medium`; every other candidate, including
   the three larger ones, the turbo one a conversion by
   `deepdml/faster-whisper-large-v3-turbo-ct2` rather than Systran and trusted
   by its commit pin and recorded digests, only by `--only <name>`, after a
   free-space check against the Hub's sizes at that commit), the speaker-embedding model (WeSpeaker
   VoxCeleb ResNet34-LM ONNX export, `Wespeaker/wespeaker-voxceleb-resnet34-LM`
   on Hugging Face) pinned by SHA-256 exactly like silero — a
   trust-on-first-download digest recorded from the practitioner's own
   candidate fetch (practitioner-profile plan Tasks 0.4–0.5, 2026-09-15) —
   and, since the note-learning-and-styles plan's Phase 4 (2026-09-20), the
   local language model `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` from
   `unsloth/Qwen3-4B-Instruct-2507-GGUF` (2 497 281 120 bytes, ~2.33 GiB),
   pinned by SIZE and SHA-256 in `scribe_desktop.language_model` and fetched
   as streamed 1 MiB reads into `language-model\<name>.gguf.candidate` with
   HTTP Range resume, a free-space precondition (needed bytes + a 256 MiB
   margin) before any byte is written, and every read bounded by the PIN —
   the declared `Content-Length` is checked but never trusted as an
   allocation bound, and a longer body deletes the candidate. A digest
   mismatch refuses the bytes and promotes nothing; promotion to the real
   filename happens only after size AND SHA-256 match. The
   speaker-embedding and language-model downloads — candidate and pinned
   alike — must be https on every redirect hop: a redirect to http is
   refused before it is fetched (the same handler class serves both; silero-
   vad and the whisper snapshots rely on their pre-existing pins, not on a
   redirect guard). Idempotent; never invoked by the app, and the app never
   downloads a model. It must be run BY THE USER from a normal
   terminal — agent/MSIX-virtualized shells write to a package-private
   location invisible to user-launched processes (see `docs/lessons.md`).
   (b) The prose runtime's wheel install, `pip install --require-hashes
   --no-deps -r desktop\requirements-ml-prose.txt`. ONE requirement: the
   prebuilt CPU wheel `llama_cpp_python-0.3.35-py3-none-win_amd64.whl` as a
   GitHub release asset, pinned by URL AND SHA-256 (`--require-hashes`, so
   pip refuses anything else), followed by its two pure-Python dependencies
   from PyPI as wheels only (`--only-binary=:all:`) and a `pip check`. It is
   deliberately NOT part of the `[ml]` extra: PyPI carries only an sdist for
   this package, so a plain `[dev,ml]` install would BUILD it from source
   (forbidden by that plan's D8). An installed copy whose PEP 610
   `direct_url.json` does not name the pinned URL and hash is refused by
   `desktop/tests/test_language_model_runtime.py::TestInstalledRuntimeGate`.
   Run once per machine BY THE USER from a normal terminal, exactly like
   (a); the app never installs, updates or checks for a runtime, and never
   downloads a model.
   (c) BUILD TIME (installation plan D7, Tasks 3.1–3.6; none of it on the
   clinic computer at run time, and none of it run yet). `scripts/lock-
   build-requirements.py` downloads one Windows wheel per dependency from
   PyPI to write the hashed `desktop/requirements-build.txt`, pinned to the
   versions of an environment already proved (practitioner-run, normal
   terminal). `scripts/build-release.py`'s build installs that lock and the
   prose wheel (`--require-hashes`) into a clean build environment, takes
   PyInstaller from a git clone at a pinned tag that must match its pinned
   commit, and runs `npm ci` for the extension. The `Release` workflow does
   the same on a GitHub Windows runner (every action pinned to a commit, no
   restored cache), after downloading Inno Setup 6.7.3 and checking its
   SHA-256; the extension is built into the bundle BEFORE the bundle audit,
   so no npm code runs after it. It then uploads `setup.exe`, `SHA256SUMS.txt`,
   `BUILD-INFO.txt` and `models-manifest.json` and records a build-provenance
   attestation with GitHub (Sigstore). `build-release.py --write-manifest`
   and `--model-pack` read and copy local model files only — no network.
   None of these carries clinical data: they read the repository, the
   package indexes and the model files.
   (d) The graphics-card libraries (gpu-decoding plan D2, Task A.1,
   2026-11-07; a developer venv on a computer with an NVIDIA card only — NOT
   part of `[ml]`, so CI never downloads them, and not yet in the build lock or
   the bundle). `pip install --require-hashes --no-deps` of two PyPI wheels
   pinned by version AND SHA-256 (`nvidia-cublas-cu12==12.9.2.10`,
   `nvidia-cudnn-cu12==9.10.2.21`; the lines are in `AGENTS.md`'s run step 2),
   run once BY THE USER from a normal terminal, like (a) and (b). At run time
   nothing is downloaded: a graphics-card decode loads their DLLs by ABSOLUTE
   path from the venv's `site-packages\nvidia\cublas\bin` and
   `…\cudnn\bin` (`install_layout.native_library_dirs`,
   `transcription.preload_cuda_libraries`; NVIDIA's own `cudnn64_9.dll` is
   never loaded — CTranslate2's shim of that name stays), never from a folder
   an environment variable or `PATH` names, and every process pops the nine
   GPU variables at its offline step (`benchmark.POPPED_GPU_VARIABLES`:
   `CUDA_PATH`, `HIP_PATH`, the six cuDNN / cuBLAS logging variables, whose
   files would otherwise be written, and `CUDA_CACHE_PATH`). The driver keeps
   its compiled-kernel cache in `%APPDATA%\NVIDIA\ComputeCache` (kernels,
   never audio or text — a named residue). Only the developer build's tools
   decode on the card (`--device cuda`, flow 24); the app has no setting for
   it yet.

10. **Note pipeline (Phase 3A, in-process, zero network).** After transcription,
    `scribe-app` composes a draft note from the immutable transcript
    (`note.py` `compose_draft`: verbatim transcript spans under canonical
    headings, plus autofill/prefill PROPOSALS from config, flow 11). The
    clinician then confirms or declines each non-`transcript` line on the
    Review screen (`ui/note.py`, `ui/review.py`), the exact rendered wording is digested from the
    widget, and `note_check.py` runs four pure, digest-gated, LOG-FREE checks
    over the confirmed note (reconstruction, contradiction, provenance,
    omission — see the threat model for what each does and does NOT establish).
    On save, `session_store.write_note` encrypts the note to
    `%LOCALAPPDATA%\ClinikoScribe\sessions\<id>\note.enc` under the SAME
    per-session key as the audio and transcript (via `atomic_write_bytes`, no
    AAD), re-verifying every non-`transcript` assertion's confirmation evidence
    and refusing any unresolved `error`. `write_transcript` unlinks a stale
    `note.enc` FIRST (and fails closed if it cannot) so a note can never
    describe a superseded transcript. Complete verifies `note.enc` when one
    exists (decrypt → parse → session binding → transcript-digest match) BEFORE
    key deletion, so deleting `key.dpapi` is the cryptographic deletion of the
    SESSION's copy of the note along with the audio and transcript (same custody
    and retention posture as the audio and transcript — the 24 h cap governs
    unprotected recovery stores; see the retention schedule). Since the
    privacy-professional-controls plan a non-mock Complete first copies the
    note (unless the path deletes it), the transcript and the generated note
    into the session's Past-sessions entry under the entry's own key, and Save
    also writes `saved-provenance.enc` (the saved note's model ids and digest,
    no text) and the review writes `generated.enc` (the first body shown,
    replaced by each regeneration) under
    the session key (flow 22).
    **The next-patient cut (validation-pass plan D2–D6; 0.3.3).** Since 0.3.3
    the composed note reads the transcript only up to a possible next patient,
    found by one role-free, in-memory rule over the transcript and the config's
    cues (`note_config.next_patient_boundary`; the phrase lists are flow 14's):
    the provider's request holds only the segments before it, autofill and
    pre-fill ignore everything after it, and Check 6, a review check, says
    the note stops there; Check 4 still reads the withheld lines, and
    nothing is deleted — the stored transcript is unchanged unless the
    clinician trims it (flow 7). The boundary is one index, computed again by
    each reader and never logged or sent; Check 6's warning, which names its
    segment by position (no text), is saved with the note's other warnings in
    `note.enc`.
    **Check 4's second code and the hedge scope (validation-run6 plan D1, D5;
    0.3.4).** Check 4 also raises `clinician_line_omitted`, a review warning,
    once per segment the confirmed clinician said that no part of the note
    quotes (before the next-patient cut; the same in-memory reads as the first
    code); Check 1's `hedged_source` also reads the adjacent segment of the
    same speaker for a hedge joined mid-sentence (`note.segment_hedged`). Both
    are pure functions of the note and transcript already in memory: no new
    store, field, log line or network use. The new warning names its segment
    by position (`source_coords`, no text) and is saved with the note's other
    warnings in `note.enc` — the stored note's only change; 0.3.3 or 0.3.2
    reads it as a review warning from a newer version, and a build below
    0.3.2 refuses the note (threat model, Phase 3A surface 5, "Rolling
    back"). Since 0.3.5 (validation-run7 plan D1) the second code is raised
    once per joined run — the pieces of one line the recogniser split, each
    but the last ending mid-sentence — rather than once per segment, so fewer warnings of
    the same code, with the same fields, are saved; nothing else in this flow
    changes.
    **The answer hop and the reply flag (answers-follow-question plan D1–D5;
    0.3.7).** The provider also places a reply no cue routes, said by someone
    other than the confirmed clinician, in the section of the clinician's
    cue-routed question before it (threat model, Phase 3A surface 2, THE
    ANSWER HOP): one more in-memory routing rule over the request's own
    segments, before the next-patient cut like every other. A joined reply is
    an ordinary verbatim `transcript` assertion with its own coordinates, so
    `note.enc`'s shape, fields and schema are unchanged and 0.3.6 reads it.
    The Review screen's Line chooser also marks `[flagged]` the reply to a
    left-out question of the clinician's (THE REPLY FLAG), computed on display
    from the note's warnings and the transcript in memory — indices only,
    never stored, logged or sent; the count line and the left-out-line hint
    say so (wording approved by the practitioner 2026-11-17). No new store,
    field, log line or network use.
    Inside the app, the plaintext note and the full transcript coexist in memory
    only for the review window (threat model, Phase 3A §3) and, since the
    privacy-professional-controls plan, while an opened Past-sessions entry is
    on screen (flow 22, THE TAB), and the app never
    logs the note and never writes it outside the encrypted stores (the
    session's, then its Past-sessions entry's) — with TWO
    exceptions, both the clinician's own action on a ratified note: the Copy
    below, whose clipboard copy outlives the review and which the app does
    not hold; and, for a linked recording, "Write draft to Cliniko", which
    sends the note's text to Cliniko's API as the content of the open draft
    treatment note (flow 18), after which Cliniko holds it. The write keeps a
    record of its own beside `note.enc`, `write.enc` (ids and digests only,
    flow 18), and every Complete — the one after a confirmed write included —
    removes the session directory after the key. Copy-to-Cliniko ships enabled since the
    practitioner's 2026-09-27 decision and is offered only for a fully ratified
    note; the copied text goes to the Windows clipboard by the clinician's own
    action and is outside the app's custody from there. Since Task 8.2 every
    copy of note text — the Copy button, and the keyboard's Copy or the
    context menu's Copy over the ratified note panel's selection, and (since
    the privacy-professional-controls plan) the Past sessions page's "Copy saved
    note", and (since pilot review round 22) the inline line editor's Copy and
    Cut of the selected text of a line being typed over, which needs the copy
    flag but is not gated on ratification — carries three registered Windows
    formats
    (`ExcludeClipboardContentFromMonitorProcessing`,
    `CanIncludeInClipboardHistory` = 0, `CanUploadToCloudClipboard` = 0) that
    Windows clipboard history and cloud clipboard sync honour, so the copy is
    not kept in history or uploaded. They do NOT stop any same-user process
    reading the current clipboard, a third-party clipboard manager may ignore
    the first of them, the note stays on the clipboard until something
    replaces it and nothing is cleared; a drag of the selected text out of the
    ratified note panel is Qt's own (no formats, no clipboard — the text lands
    where it is dropped), while the line editor starts no drag. No list or
    combo box in the app copies its rows (rounds 23–24: every list's and
    combo-box popup's Copy shortcut does nothing, so a patient's name in Past
    sessions, Recover or Unreviewed, or a transcript line's first words in the
    Review screen's "Line:" choice, never reaches the clipboard that way) — see the
    threat model, Phase 3A surface 4, and the
    retention schedule. THE SHADOW
    BRANCH (pilot plan, flow 25): for a shadow recording neither exception
    exists — every Copy route, the inline line editor's Copy, Cut and drag,
    and the placement itself refuse, the note panel is display-only (nothing
    to select or drag), and "Write draft to Cliniko" is refused before
    anything is reserved or sent; its note leaves the session only into its
    Past-sessions entry.

11. **Config load (Phase 3A, read-only, plaintext, intended non-patient boilerplate — unenforced).**
    `note_config.load_note_config` reads clinician-authored config from
    `%LOCALAPPDATA%\ClinikoScribe\config\` — `template_profiles.json`
    (canonical-section → Cliniko-template-field mapping), `autofill_rules.json`,
    `prefill_templates.json` and, since the practitioner-profile plan's Phase 4,
    `section_cues.json` (the phrases that route a transcript utterance into a
    canonical section; since 0.3.1 routing tries a user file's phrases first
    and the shipped cues for an utterance they route nowhere — the shipped
    layer is package data bound by the build, not the config digest — and
    since that plan's D11 an utterance no cue matches may follow the same
    speaker's cue-routed utterance that ended mid-sentence, one hop, never into
    a clinician-owned section, and since 0.3.7 (answers-follow-question plan
    D1) another speaker's uncued reply may follow the confirmed clinician's
    cue-routed question, never into a clinician-owned section (flow 10); the
    phrases still only select verbatim utterances) — falling back to shipped package defaults per
    filename. It is INTENDED as non-patient boilerplate, deliberately OUTSIDE
    the encrypted session store and the 24 h rule so it survives session
    destruction. Patient data and secrets are prohibited by policy, but the
    loader validates only STRUCTURE (schema, length, control/format characters,
    atomic-claim shape) and cannot detect semantic misuse — so this is an
    operational rule, not an enforced guarantee: whatever a clinician hand-edits
    in is retained verbatim in plaintext. The load is all-or-nothing and fails
    CLOSED (a malformed or unreadable user file raises a typed error and applies
    nothing — never a silent partial apply of the shipped default). `config_digest` over
    the resolved config binds a generation run to the exact config that drove
    it — the cue set included, so a note is bound to the cues that routed it.
    Autofill and prefill text feeds the note pipeline (flow 10) only as
    PROPOSALS; nothing from those files reaches `note.enc` without per-assertion
    clinician confirmation. Cue phrases never enter a note at all: they select
    which VERBATIM transcript utterance is placed in which section (a
    `transcript`-provenance assertion, reconstructed exactly by Check 1), so a
    hand-edited cue file can misplace transcript text but cannot add text to
    the note. The loader itself stays read-only; since the practitioner-profile
    plan's Phase 5 the app WRITES the cue file through one path of its own —
    flow 13 — and reads it back only through this loader.

12. **Voice enrolment → profile store (practitioner-profile plan Phase 3,
    in-process, zero network).** On the Practitioner tab (`ui/practitioner.py`),
    with the consent box ticked, `enrolment.record_enrolment` opens the capture
    backend's stream for the chosen microphone on a worker thread under
    `SessionController.begin_enrolment` and buffers the read-aloud as PCM IN
    PROCESS MEMORY — VAD-gated to 30 s of speech, capped at 90 s of audio; only
    numbers (speech seconds, seconds captured, a level) reach the tab, over a Qt
    signal. `enrolment.enrol` embeds each VAD segment with the pinned speaker
    model (flow 8) and averages one L2-normalised vector; the worker then drops
    its PCM reference. Since 0.4.2 (stronger-voice plan D3, Phase 1) the tab's
    "Record your voice" card captures the six parts of the reading script
    (`ui/models.py` `ENROLMENT_SCRIPT`) in turn, one `record_enrolment` call
    per attempt with that part's limits — a speech target of 30 / 15 / 12 /
    15 / 12 / 15 s and a cap of three times the target, at least 45 s
    (90 / 45 / 45 / 45 / 45 / 45 s) — separated by a 3-second get-ready beat
    with no stream open, all under the ONE lease. Each part's PCM is embedded
    (`enrolment.enrol_part`) and dropped before the next part starts, so at
    most one part's audio is in memory at a time; what stays until the save
    is numbers (each part's mean vector, speech seconds and per-segment
    vectors). The weakest part under the consistency figure
    (`enrolment.PART_CONSISTENCY_FIGURE`, 0.651) is recorded once more; the
    quiet and moving-away parts are left out when they reach their cap
    short of their target. The saved vector is the normalised equal-weight
    mean of the kept parts' vectors (`enrolment.combine_parts`) and the
    speech seconds their sum; the strength line shown after saving is
    computed in memory and not stored. Then `practitioner_profile.save_profile` writes
    `%LOCALAPPDATA%\ClinikoScribe\profile\key.dpapi` (first enrolment only —
    DPAPI-wrapped, current-user, with the profile description) and `voice.enc`
    (AES-256-GCM under that key: the vector, the embedder identity, the
    creation time, speech seconds, the device name and the consent record —
    the CURRENT text's version, `consent-v3` since the note-learning plan's
    Phase 0 (`consent-v2` was current from Phase 5 until then; a `consent-v1`
    or `consent-v2` record is readable but not current: the tab asks for a
    fresh tick and phrase learning stays off until re-consent), acceptance
    time, learning
    opt-in). The lease is
    released after the tab's own status update, on every path. Re-record
    replaces `voice.enc` under the existing key; "Confirm consent" (Phase 5)
    re-saves the SAME vector under the existing key with a current consent
    record and the learning opt-in as ticked — one atomic replace of
    `voice.enc`, no microphone, no lease; Delete (confirmed) unlinks the
    key first, then the blob. Read back by flow 7 (attribution, inside the
    transcription worker), by the readiness probe that renders the tab's
    status and the microphone screen's voice-profile report line (a stat and
    one profile read on the GUI thread; no model is loaded there — the tab
    reads at construction and after each of its own actions, the microphone
    screen at construction, on a device refresh, when the tab reports a
    change and, from its 5 s model-file poll, only when the speaker model's
    presence has flipped since the last read — the line names that presence,
    so an install or removal is one re-read, a steady poll none), and by the
    note review's
    learning-status read (flow 13). Nothing about the
    profile is logged (flow 2's tripwire markers), and no audio from this flow
    touches disk (the non-flow below).

13. **Review edit → queued phrase → Save → cue file + sidecar (practitioner-
    profile plan Phase 5, D9 as amended; in-process, zero network).** On the
    Review screen (`ui/note.py`), the clinician adds a whole transcript utterance
    to a section, or moves a routed line to another section, through the
    "Edit the note" controls (the transcript panel stays display-only). If
    the utterance carries the CONFIRMED clinician's speaker label
    (`note.spoken_by_confirmed_clinician` — a line labelled as any other
    speaker stops here; the label is the voice match's, so a patient's line
    the match labelled the clinician's goes on, more often since 0.4.2's
    recovery mark, flow 7) and the learning
    status — read at review start and re-read at this add or move
    (`ui.models.learning_status`: a readable profile, the current consent
    version, the opt-in) — says learning is on, the utterance's leading two
    to four content tokens
    (`note_config.propose_learning_phrase`) are checked by
    `note_config.refuse_learning_candidate` — a name-like, numeric,
    date-shaped or medication-shaped source token refuses the candidate with
    a "not learned" note on the Review screen's status line — and an accepted phrase is
    QUEUED in memory on the screen with its section. Undo drops it; Cancel,
    Delete-and-complete and a new transcript clear the queue. On Save, after
    `write_note` has committed `note.enc` (flow 10), the status is re-read
    and `note_config.append_user_cues` reads the user `section_cues.json` (or
    the shipped default when there is none), appends the normalised phrases
    (duplicates under the loader's normalisation skipped), validates the
    exact bytes by the loader's rules, and replaces `%LOCALAPPDATA%\
    ClinikoScribe\config\section_cues.json` atomically (`session_store.
    atomic_write_bytes`), then the sidecar `section_cues.learned.json`
    (`{phrase: {section, learned_at}}`) the same way. The Practitioner tab
    lists the sidecar's recent entries and every non-shipped phrase in the
    cue file (`note_config.load_learned_phrases`) and deletes one from both
    files (`delete_user_cue`). Only the words of lines labelled the
    practitioner's leave the review — their own, unless the voice match
    labelled someone else's line as theirs (threat model,
    practitioner-profile surface 8, THE RECOVERY MARK) — as config
    plaintext, by their consent (text v3 — the current
    version; v2 was current when this flow was built); nothing here is
    logged (the phrase is shown on the local UI only).

14. **Capture → live transcription worker → live view (note-learning-and-styles
    plan, D1–D3; BUILT, Phase 1, 2026-09-19; in-process, zero network).** The
    capture sink is `session._tee_sink`: the store's encrypting `append_chunk`
    runs FIRST (its failure fails the session as before), then the SAME
    plaintext chunk goes to `LiveTranscriber.feed` inside a boundary that
    never raises into the capture thread — so the worker never holds
    `SessionCrypto`, never reads the encrypted store and never writes a file.
    In the worker the PCM lives as the open VAD span, the packed ~30 s windows
    and the queued chunks (capped at `LIVE_QUEUE_CAP_BYTES`, three windows'
    worth — over the cap the worker fails itself as `fell_behind`), dropped
    per window as it is transcribed; VAD segments with their embeddings and
    enrolment cosines stay in process memory for the session. Each transcribed
    window is posted through a queued Qt signal to the display-only transcript
    widget (`ui/transcript.py`; a post after the view closed is dropped, and
    so is one carrying an earlier Start's token — round 57 SEC-022: a window
    the retired worker posted never reaches the next patient's view or the
    phrase rules; the view is cleared on the Record page's Discard and replaced wholesale by
    the final document). The same queued signal also reaches the main
    window's phrase rules (Cliniko workflow safeguards plan Tasks 7.2–7.3,
    `voice_commands.py`) while the recording is live: they read each window's
    words in memory to pause on "scribe pause" or raise the new-consultation
    warning, change no word, write nothing and log nothing; between windows
    they keep only the last normalised word of the latest window that held
    words (since 0.3.2, words not marked suspect; for a phrase split across two) until the next Resume or Start, the
    resume cutoff (a number of seconds) and a window count. Since 0.3.3
    (validation-pass plan D1) the closing and greeting lists the warning
    reads live in `consultation_phrases.py` (re-exported by
    `voice_commands`), unchanged, and the note's next-patient boundary reads
    the same lists over the final transcript (flow 10); neither changes what
    this flow holds. The lists were widened once, by the dated vocabulary
    commit of 2026-10-26 (validation-run7 plan D2, Task 0.4 (c): 30 closings
    and 26 greetings) — more phrases matched, nothing more held or written. Finish seals capture as before and the TAIL DRAIN
    (the last open span and any queued windows) runs on the processing
    `TaskThread` inside the transcriber callable (`ui/models._live_transcript`
    via `claim_live_transcriber`), never on the GUI thread, and writes
    `transcript.enc` once through `assemble_transcript` (since 0.4.2 that
    one speaker pass also applies the recovery mark, exactly as flow 7, over
    the cosines the worker already holds — no vector is kept; a fixture run
    through both drivers pins that they agree); the worker's models
    are released before the batch fallback builds its own. Discard stops and
    joins the worker and requires its buffers CONFIRMED cleared
    (`buffers_cleared`) BEFORE the session key is destroyed — an uncleared
    stop refuses the key deletion, routes the recording to FAILED with key +
    chunks intact and is retried by the next Discard. Since installation plan
    round 40 LOW-002 that wait runs on a `TaskThread`, with the Record
    page's controls, Chrome's commands and "Open for review" held until it
    ends; it is never retried automatically. The same verdict gates
    the three Complete paths and retirement on a new Start (threat-model
    surface 11). A load failure, `fell_behind`, a worker error or a drain error
    falls back to the batch stage (flow 7) with its reason on the Record
    page. No new logging channel: the one new record is
    `live_transcriber_stop_timeout` (session id and state only). Since
    installation plan round 35 MED-001 the stack's imports (numpy,
    onnxruntime, faster-whisper) are warmed once per process at app start on
    their own thread (`ml_warmup.py`: modules only — no model file, no audio,
    no session, no connection; offline switches asserted first; logged as
    `ml_warmup` with state, duration and, on a failure, the type name).
    While it runs every Start (Record page and Chrome) is refused as
    "still getting ready" before anything is made — no audit row, no session
    folder, no key (round 36 MED-001, the practitioner's option (b)) — for
    at most 60 s from its start; a Start admitted after that bound while it
    still runs attaches NO worker (logged `live_transcriber
    state=not_attached` with the session id) and the session takes the batch
    path at Finish, the empty live view saying why (the warm-up's imports
    still run beside such a recording — the threat model's surface 11
    residue).
    A capture failure is logged as `capture_failure` with the exception's
    type name and a fixed detail word (`audio_capture.CAPTURE_DETAIL_CODES`),
    never its message; since 0.4.3 a dropped-frames failure also carries
    `duration_ms`, the largest of the last three times between microphone
    callbacks, when there is one (a number; flow 6). Since 0.3.2 (invented-text guard plan) each window's
    VAD segments pass through the SAME guard as flow 7
    (`transcription.mark_segment_words`, with the worker's accumulated
    segments as "the previous segment") BEFORE the window is posted, so the
    posted words carry `suspect` and the live view shows the
    `[possibly not speech]` prefix; the decode numbers are dropped with the
    window, never posted. The phrase rules drop suspect words before they
    look for "scribe pause" or a new-consultation phrase. The tail drain
    assembles the same marked segments, so the live and batch documents
    agree (the live forced cut is the one difference in their inputs).
    Flows 15–16
    and the note-learning non-flows below are likewise BUILT — the Phase 0
    stubs were finalised at that plan's Phase H (task H3, 2026-09-25).

15. **Typed edit → typed line → (on Save) learned rule (note-learning-and-styles
    plan, D4, D5, D11; in-process, zero network).** Phase 0 BUILT the carriers:
    a `clinician`-provenance assertion in `note.py` whose span text is the typed
    text, with `proposal_id = None`, its decision naming the line itself and an
    optional `replaces`; `compose_draft`'s `_confine_provider_output` keeps a
    provider to transcript provenance; `write_note` verifies a typed line's
    `shown_text_digest` and `config_digest`; and `note_config.
    refuse_typed_wording` (numbers, dates, medication tokens; NO name
    heuristic) with `LEARNED_RULE_AUTO_CONFIRM_AFTER = 3`. Phase 2 BUILT the
    flow: the Review screen's Edit control (`ui/note.py` `edit_line`) produces the
    typed line over a note line or proposal (in memory, beside the draft — the
    same review-window plaintext as the rest of the note review); when the replaced
    line is an utterance labelled the confirmed clinician's (the label, not
    proof of who spoke: a patient's line the voice match labelled the
    clinician's qualifies too — threat model, practitioner-profile surface 8,
    THE RECOVERY MARK, consequence (3)) the trigger (its tail
    through `refuse_learning_candidate`) and the typed wording (through
    `refuse_typed_wording`) are QUEUED in memory and written by the Save-time
    writer `append_learned_rules` — and only by it — into
    `%LOCALAPPDATA%\ClinikoScribe\config\autofill_rules.json` with the metadata
    sidecar `autofill_rules.learned.json` (two atomic replaces, rules file first,
    as flow 13 does for cues; every candidate validated as an `AutofillRule` and
    duplicate-checked before any write); an edit over a LEARNED rule's own line
    queues an in-place wording replacement instead (`replace_learned_rule_wording`,
    sidecar first); each Save also counts the learned rules whose lines stood
    (`record_rule_outcomes`, the sidecar only). Next generation,
    `note_fill.config_decisions` reads the sidecar (fail-safe: an unreadable
    sidecar means every learned rule proposes) and pre-fills an auto-confirmed
    learned rule's wording with a `decided_by="config"` decision carried on the
    draft. The Practitioner tab reads both files (`load_learned_rules`) and
    deletes through `delete_learned_rule`. Nothing in this flow is logged: typed
    wording is note-model text and carries the note tripwire markers (flow 2),
    and the learned-rule carriers' `typed_wording` / `previous_expansion` are
    registered markers too. No network, no new channel.

16. **Sample notes → learner → `style\style.enc` (note-learning-and-styles plan,
    D9, D10; in-process, zero network).** Phase 0 BUILT the destination:
    `%LOCALAPPDATA%\ClinikoScribe\style\key.dpapi` (DPAPI-wrapped, current-user,
    with the style-specific description the unwrap verifies) and `style.enc`
    (AES-256-GCM under that key, its own AAD), written and read by
    `practitioner_profile.save_style_profile` / `load_style_profile` and removed
    key-first by `delete_style_profile`, independently of the voice profile
    (flow 12); the session, voice and style keys cannot open each other's store.
    Phase 3 BUILT the flow into it. The Practitioner tab's "Learn from my
    notes" group reads 1–5 chosen `.txt`/`.docx`/`.pdf` files (a `.pdf` — the
    Cliniko export — text-extracted by `pypdf`, never OCR'd; Phase 4 live
    smoke, practitioner decision 2026-09-20) and/or one pasted note
    through `sample_notes.read_sample_note` — into memory only, never copied
    and never moved (a whole-tree before/after snapshot test pins it) — and
    `learn_style_profile`, pure over those texts, derives the section order and
    headings, the shorthand split by exact membership of
    `note_config.CLINICAL_ABBREVIATIONS`, simple count measures and up to
    `MAX_STYLE_EXEMPLARS = 30` exemplar sentences, each one passed UNCHANGED to
    `refuse_learning_candidate` and dropped whole on any refusal class.
    `ui/style_review.run_style_review` then shows the draft for review
    (unrecognised abbreviations as tick-to-keep rows, unticked by default;
    per-sentence remove) and only its Save writes: `build_style_profile` —
    which refuses anything the draft did not itself list, so the review can
    only remove — plus a fresh `ConsentRecord` under text v3 from the tab's
    consent tick (no voice profile needed or read), sealed by
    `save_style_profile` under the style key. AFTER a successful save, and only
    when files were the source, a SEPARATE confirmation names the paths with
    "Delete these files now" unticked by default
    (`ui/style_review.DeleteOriginalsDialog`); a ticked, accepted dialog calls
    `delete_sample_files`, which unlinks exactly those paths and reports every
    failure. The tab's learned-style summary and lists come from ONE decrypt
    (`refresh_style_profile_state` → `load_style_profile`, re-run after a learn,
    a remove, a delete or a consent renewal — "Confirm consent" re-saves the
    same profile with a current consent record, content untouched — and on no
    timer), each per-item Remove re-saves the
    profile under the same key, and "Delete learned style" removes the store
    key-first through `delete_style_profile`, independently of the voice
    profile. Nothing in this flow is logged (`sample_text`,
    `recognised_shorthand`, `unrecognised_shorthand` and `exemplar_text` are
    registered tripwire markers and none of these modules holds a logger).
    No network, no new channel. Since Phase 4 the prose stage READS this
    profile (per job, never on a poll) as conditioning for the Own-voice
    style — the style profile and confirmed assertion text only, never the
    transcript (flow 17).

17. **Prose rendering (note-learning-and-styles plan Phase 4, D6, D7, D8;
    in-process, zero network).** Input: the confirmed assertion TEXTS of a
    FINALISED note, grouped by section — never the transcript and never a
    pending proposal, refused BY TYPE (`prose_style.ProseInput.from_note`
    takes a `GeneratedNote`; a `TranscriptDocument` or a `NoteDraft` raises).
    (Narrowed 2026-11-09 for 0.3.6: "never the transcript" is true of THIS
    stage, and means the transcript DOCUMENT — a transcript-provenance
    confirmed line is a verbatim quote of it, written into the prompt
    unchanged (the threat model's surface 17, "THE PROSE PROMPT IS NOT MADE
    PROMPT-SAFE"; codex round 20 PR-LOW-330). The same resident model is
    also given UNCONFIRMED transcript lines by the section suggestions, flow
    29, whose answer is read back as line numbers and section keys only.)
    Since 0.3.6 (prompt `narrative-v7`, the
    note-content-design plan's Phase R) the input also carries one flag per
    section, `ProseInput.other_voice` (a transcript line of the section not
    spoken by the confirmed clinician; a flag, never a speaker label), and
    each section's user text adds, after its lines, a "Shorthand:" line —
    the shipped lexicon's entries whose phrases occur in the section (a week
    count directly before ago, earlier, later, before, after or prior is not
    offered), from the PACKAGE's `config_defaults/clinical_equivalents.json`,
    nothing read from the data folder — and "Speaker: patient-spoken" for a
    flagged section; Check 5 folds both sides through that lexicon and admits
    the frame (`Pt`, `patient`) for a flagged section only. Since 0.3.7 a
    reply the answer hop joined (flow 10) is such a line, so a section that
    gains one is flagged `other_voice` (the "Pt" frame) and its input digest
    differs from the same section without the reply. Nothing else in this
    flow changes.
    The note review (`ui/note.py`) starts ONE stage job per finalisation on its `TaskThread`
    (`ui/note.py` `_start_style_stage`; `ui/models.build_prose_stage`): the
    model is built once per process on that worker thread from the LOCAL file
    only — `assert_offline_env`, UNC refused, presence, size and SHA-256
    against the pins in `scribe_desktop.language_model`, then a smoke
    generation — and for Own voice the style profile is decrypted per job
    through `load_style_profile` (flow 16), never on a poll. Each section is
    ONE call: the prompt is the section title, its confirmed lines between
    `PROMPT_LINES_HEADER` / `PROMPT_LINES_END` and a fixed narrative
    instruction (plus the profile's measures, shorthand and ≤ 30 exemplars as
    conditioning for Own voice). The completion goes through
    `prose_style.parse_section_prose` and then Check 5
    (`note_check.fidelity_warnings` — missing fact, added content, polarity,
    protected tokens); a refused section's prose is DROPPED before the result
    is built and the section is shown as Clean clinical with a review warning.
    What survives is a `StyleRendering` bound to that section's input digest,
    attached only while the digest still matches
    (`note.attach_style_renderings`), displayed and persisted through
    `note.render_note` with the rest of the note in `note.enc` under the SAME
    per-session key (flow 10) — so a rendering has exactly the note's custody,
    lifetime and deletion, and Copy shows the same bytes. In memory only, with
    the lifetimes stated exactly (codex round 22 PR-MED-034): one section's
    prompt and completion in the runtime for that `complete` call, at whose
    end the runtime's inference state — token buffers and KV cache — is
    cleared (`LocalLanguageModel._clear_inference_state`), and as strings in
    the stage's own frame past that call (`ProseStyleProvider.render`'s
    `system_text` / `user_text` and `raw`) until the next section's call
    replaces them or `render` returns (note-content-design Step H codex round
    20 PR-LOW-300; flow 29 states the same for the suggestions); every section's parsed
    prose, refused prose included, for the one `render` call that judges the
    batch (the refused text is dropped before the result is built); the loaded
    model stays resident for the life of the process (~2.5 GiB of process
    memory) and is freed with it.
    Nothing here is written outside `note.enc`, nothing is logged
    (`section_texts`, `prose_text` and `style_renderings` are registered
    tripwire markers), and no socket is opened — pinned by the prose legs of
    `desktop/tests/test_integration_no_sockets.py`.

18. **Cliniko API reads and the one draft write (Cliniko workflow safeguards
    plan, D9; client BUILT at Task 1.1, 2026-09-27; the draft write BUILT by
    the cliniko-draft-write plan, 2026-09-29; memory only, except the write's
    own record `write.enc`).** `scribe-app` → HTTPS →
    `https://api.<shard>.cliniko.com/v1/...` through `cliniko_client.py`, the
    app's one network-capable module. Reads (`GET`, no body): `/user`,
    `/practitioners?q[]=user_id:=<id>`, `/settings/public`, `/settings`,
    `/treatment_notes/<id>`, `/patients/<id>`, `/bookings/<id>`, and
    `/treatment_note_templates/<id>` — since D15 (2026-09-30) read only by the
    practitioner-run probe's test write, never by the app. The ONE write: `PATCH
    /treatment_notes/<id>` with a JSON body whose only top-level key is
    `content` (THE DRAFT WRITE below); the transport refuses every other
    method, path, body and header set before connecting. WHAT LEAVES the machine: the clinic's API key (HTTP Basic
    username, inside TLS), the requested ids in the path (digits only,
    validated), the practitioner's contact email in the required
    `User-Agent: Clinic Scribe (<email>)` (refused on CR/LF or a failed shape
    check), and — for a write only — the draft's content: the note's own
    re-read content with the ratified note's text added to the matched
    answers (below any answer already there — D15).
    WHAT RETURNS: the key user's role and practitioner record, the
    account subdomain, for a note its draft state, links (patient,
    practitioner, booking, template) and content, for the probe alone a
    template's sections, questions and default answers, the patient's record (the
    display name) and the booking's time; for a write, a status (and
    Cliniko's echo of the note, which nothing keeps). Every answer is held in memory
    only: the client writes nothing to disk, logs nothing and returns the parsed JSON
    object to its caller; only a 200's body is read — and, for the write, a
    422's, reduced at once to fixed field-name categories (any other status is
    classified from its status line and headers), and a body over 1 MiB is
    refused unread past 1 MiB + 1 byte. Controls (threat-model "Cliniko API
    client"): the host only from a documented shard (an unknown or missing
    key suffix is refused, never defaulted), TLS 1.2+ verified against the
    Windows certificate store, a 15 s per-step timeout and a 30 s request
    deadline over the body read (one socket receive per read), no redirects,
    no proxy, `http.client` debug output pinned off, `SSLKEYLOGFILE` removed
    at startup and refused, the key read once per logical call and never in a
    log line, the client's state, or any exception's rendered text (message,
    repr, formatted traceback) — a still-live exception from the call does
    keep its frames, and so the key or Basic token, the path, ids,
    response bytes and, for the write, the draft it was sending, referenced
    in memory until it is dropped (threat-model residue (6)). CALLERS:
    `clinics.py`, `draft_write.py` and `encounter.py` are the only app
    modules that import the client, each confined to the client names and
    methods pinned for it (`test_cliniko_client.py` `TestConfinement`,
    `TestWriteCallSites`). A Validate or Replace
    key on the Clinics tab is ONE client call on a worker thread, with the
    key the practitioner just typed: `GET /user`, `GET /practitioners` for
    that user and `GET /settings/public`. What it keeps: on success, the
    key (Credential Manager only, flow 3) and a non-secret record in
    `clinics.json` — the clinic id, the name the practitioner typed, the
    subdomain and shard, the key user's user and practitioner ids, the
    validation time, whether the subdomain is confirmed, and the contact
    email; on a refusal by Cliniko or a local check, nothing. A failed
    Credential Manager store or file write can leave the partial states the
    threat model's CLINIC KEYS paragraph names (a listed clinic with no key;
    a replaced key under the old record). The role, the practitioner list and the
    rest of each answer are dropped with the call. Nothing calls the client
    at startup, on a timer or while idle (the registry's construction reads
    `clinics.json` only). NOTE VERIFICATION (Phase 3, `encounter.py`
    `verify_note_context`) is ONE client call on a worker thread with the
    key read once from Credential Manager: `GET /treatment_notes/<id>`,
    `GET /patients/<id>` and, when the note links one, `GET /bookings/<id>`.
    It runs when the practitioner opens a recovered session for checkout, or
    an Unreviewed session for review, whose encounter record (flow 6) names a
    note, again if a clinic changes while that checkout is open, and for the
    Chrome triggers below. What it keeps: an outcome in memory — ids,
    a verification state and time, or a reason code — and, beside it, a
    separate display value (the patient's name, cleaned to one line of at
    most 120 characters, and the appointment time) that no model, record,
    log or file holds and Phase 3 showed nowhere — save that a session's
    name is written, at its Complete, into its Past-sessions label (flow
    22); the note's content and
    the rest of each answer are dropped with the call. A checkout's outcome
    is dropped when the checkout ends. The practitioner-run feasibility script
    `scripts/probe-cliniko.py` (Task 1.3) is a separate process built on the
    same client that prints structure only — never a name, id value, answer
    text or the key; with no argument it only reads, and its separately
    typed `--test-write` / `--test-write-final` modes (the draft-write plan's
    Task P.1, run once per clinic on a dummy patient's note) write a test
    marker through the client's own write method, after a typed `yes`. Since Task 4.5 the Chrome bridge (flow 19) is a second
    trigger for the same call: a note report from the bound Chrome tab on an
    allow-listed host, and — once per new pipe connection — the linked live
    session's own note; the display value then reaches the pipe's `state`
    and the Record page — and, since 0.4.0, the window's header strip, which
    withholds it while the Past sessions page is current — for the verified
    note only (flow 19). The
    bridge's calls start at least one second apart, and for 60 s after a
    429 that clinic's bridge checks (Chrome reports, a reconnect's re-check,
    a clinic change) make no call and read `unverified_offline` until the
    note is checked again (round 57 SEC-009) — fewer calls, never a new
    trigger. That 60 s cooldown is one per-clinic latch shared with the
    checkout re-verification and the draft write (draft-write D13): a 429 any
    of the three sees makes the others wait too.
    THE DRAFT WRITE (cliniko-draft-write plan; threat model, "THE DRAFT
    WRITE"). Trigger: ONLY the Review screen's "Write draft to Cliniko" click on a
    saved, ratified note of a LINKED recording (live, or an Unreviewed one
    opened for review) — never at startup, idle, on a timer, a reconnect or a
    clinic change; a desktop-started (unlinked) recording and a note from the
    test provider never write, and neither does a SHADOW recording (pilot
    plan, flow 25: the click is refused as `shadow_session` right after the
    in-flight and stale checks, before any reservation, read or request, and
    recorded in the audit row like any pre-send refusal). Per click, two client calls on worker
    threads, each reading the clinic's key from Credential Manager once:
    hop 1 — ONE request, `GET /treatment_notes/<id>` (the click's own
    verification of the note; since D15 no template is read); hop 2 — the
    `PATCH`. In between, on the GUI thread, the app matches the profile to
    the note's own content, APPENDS to each matched question it writes — an
    empty answer takes the app's text; any other answer is kept byte-for-byte
    with one empty line and the app's text below it; an answer it cannot
    read refuses the write (D15) — builds the body from the re-read content
    with only the matched answers set, and writes the `attempting` record.
    What it KEEPS: in memory, for that click only — the note's re-read
    content until the body is built, the body until hop 2 returns; nothing of
    Cliniko's answers is logged or written. At rest, `sessions\<id>\write.enc`
    — one document under the session key (AES-256-GCM, AAD
    `write:<session_id>`), rewritten atomically at each step (schema v2): the
    attempt number and times, the template profile's target ids, a SHA-256 of
    the saved note, per written target a SHA-256 of its normalised expected
    final answer and of its normalised answer as read, a SHA-256 of where
    they were written, the body's SHA-256 and the outcome (`attempting` /
    `written` / `refused` + reason / `unknown`) — ids and digests only, never
    note text, a Cliniko answer or a Cliniko id. It lives and dies with its
    session (retention schedule); its transitions and any pre-send refusal
    code are also recorded, best-effort, in the session's audit row
    (attempts, last outcome, last refusal, written-at — flow 22).
    After the clinician has seen the written draft in Chrome and pressed
    Complete, the session's Past-sessions entry is published, its key is
    destroyed and its directory removed: the draft in Cliniko is the clinical
    record, the entry keeps the transcript and notes for the practitioner's
    retention setting, and the audit row keeps the write's outcome — the
    write record's digests are gone.

19. **Native host ↔ `scribe-app` over a named pipe (Cliniko workflow
    safeguards plan D2/D4; BUILT at Tasks 4.1, 4.2, 4.4 and 4.5,
    2026-09-27; memory only).** Local IPC, not a network endpoint: the
    no-sockets legs poll the app with the pipe listening AND a client
    connected (`test_scribe_app_with_the_chrome_link_open_has_no_sockets`),
    and a real host process relaying to a real app over it
    (`test_host_relays_to_an_open_app_pipe_with_no_sockets`).
    The app creates `\\.\pipe\ClinikoScribe-<user SID>` (the developer
    build's is `\\.\pipe\ClinikoScribe-dev-<user SID>`, flow 24) after its
    single-instance guard (`pipe_server.py`): first instance only (a held name
    is refused, never shared — the Record page then says the Chrome link is
    unavailable and desktop recording still works), one instance, remote
    clients rejected, a protected DACL granting only the current user, and a
    Medium no-read-up integrity label, so no lower-integrity process can open
    it (round 57 SEC-014). If the server stops serving for any reason but the
    app's own stop, the current connection is reported lost and the Record
    page shows the Chrome link unavailable (round 57 SEC-017); a frame for
    one connection never reaches the next (round 57 SEC-016).
    Its client is the native host (Task 4.4), which relays flow 1's v2
    messages, and which connects only after VERIFYING the server — the same
    Windows session, the same user, exactly that DACL, and the user as the
    pipe's owner, which the app sets explicitly (round 57 SEC-013; Task 4.3, decided
    (b): any process of this user can still connect or squat the name — the
    threat model's accepted residue). Frames are flow 1's framing, WITHOUT a
    nonce (the host strips and stamps it), and only `context` and `command`
    are accepted inbound — any other frame, a framing fault or an invalid
    payload closes that connection; the host likewise relays only a valid
    `state` back.
    WHAT CROSSES, inbound: a `context` report per Chrome tab (a sequence
    number, tab and window numbers, focus, the page kind, and for a Cliniko
    page its host, plus the patient and note ids on a treatment-note page —
    never a URL) and a `command` (the action, the snapshot revision it
    answers, the session reference it acts on, and for `start` the target
    ids and the panel's consent tick). Outbound, one `state` snapshot, sent on
    change and in full to every new connection: the allow-list of clinic
    hosts, the bound report (ids, the verification state or refusal code, the
    clinic's label, and ONLY for a note Cliniko verified the patient's display
    name and the appointment time), the live session (an opaque 24-character
    reference — never the session id — its phase, recorded seconds, consent
    time, and when linked its ids, verification and clinic label, plus the
    patient's name when that session was started from a verified note), the
    resolution block while a linked session is paused by the pause rule
    (Task 5.1–5.2: the reason code, the live session's reference, its OWN
    clinic host and label, and that same session's name under the same
    rule), the Unreviewed banner while the focused tab reports a note that
    has retired recordings (Task 5.5: the newest one's reference, the host,
    the note id and the count — no patient's name), a notice code, the
    last refusal (a code and a fixed message), and the hands-free status
    (Phase 7: whether the pause hotkey is reserved and its chord's name,
    whether the spoken pause works for the live recording, and the
    `new_consultation` warning code while the recording it was raised on is
    live — codes and a key name, never a word of the transcript).
    Every field is bounded by `protocol/fixtures/meta.json`'s `limits`, and
    ids match `^[1-9][0-9]{0,18}$`. WHAT IS KEPT: in the bridge's memory only —
    the latest report per open tab and the bound tab, cleared on every new
    connection or disconnect; the bound report's verification outcome (flow
    18's display value beside it); the live session's display name, dropped
    when that session ends (and the name a Verified live re-verification of
    that session found, kept for the Past-sessions label only — never sent to
    Chrome — and dropped when the session ends); the tab the linked live session is bound to (a
    tab number, forgotten on every new connection or disconnect and when the
    session ends), its block (a reason code, while it is paused) and a
    clicked "Resume previous" (a time, lapsing after 30 seconds); the hotkey's
    status and the session id a warning was raised on (dropped when that
    recording finishes or ends); and the
    last snapshot sent, for change detection. Since 0.4.0 (ui-refresh plan D4,
    C8) the window's header strip holds two strings built from the same view —
    the Chrome link line with the live line (the patient's display name and
    the clinic, while a linked recording is live or queued) and the same
    without it — until the next view replaces them; it shows the second while
    the Past sessions page is current. It holds nothing the Record page does
    not already show. The main window keeps the
    Unreviewed reminder index (Task 5.3: clinic id, note id and session id
    per retired linked queued session — and per recovered linked session
    whose view is replaced without a Complete or Discard, from its
    checkout's record (H1 round 53) — never persisted; rebuilt at app start
    from each Unreviewed session's `encounter.enc`, Task 5.5), which loses an
    entry when that session is completed, discarded, expires or is opened
    for review.
    Nothing is written to disk — except that a Complete writes the display
    name the app holds for that session into the Past-sessions entry's
    encrypted `label.enc` (flow 22; H3 round 35) — and nothing is logged beyond a connection's
    state or close reason with its connection number (`pipe_client`), the
    server's own state (`pipe_server`), a failed connect's Windows error
    code and, at each end, the OTHER end's executable path (`pipe_peer`,
    Task 4.3's tripwire) — never a frame. The host is a pass-through: it
    keeps no message, and its log holds message types, relay states and that
    path only (`scribe-host.log`). `patient_name` and `note_id` are
    registered tripwire markers. What Chrome does with `state` is flow 20.

20. **`state` inside Chrome: the service worker, the page script and the side
    panel (Cliniko workflow safeguards plan D1/D2/D13; BUILT at Tasks
    6.0–6.5, 2026-09-28; memory only).** WHAT CHROME READS: the URL of a tab
    only while it is on a `*.cliniko.com` host (the extension holds no `tabs`
    permission), and — from the page script — that page's `location.href`;
    never Cliniko's DOM or content. The service worker turns those into
    `context` reports (flow 19; no URL leaves Chrome) and sends the app's
    `command`s for the panel's and the block's clicks — the block's only
    Resume previous and Finish previous, never a discard (round 57 SEC-003).
    WHAT THE APP'S `state`
    BECOMES: the service worker keeps the LATEST snapshot of the current
    connection (`ConnectionManager.appState`) — so, while the app publishes
    them, the verified patient's name and appointment time of the bound
    report and of the live or blocked session — and a table of open tabs
    (ids, window, whether active, and a Cliniko tab's URL), plus the report
    it last sent for each tracked tab and the text of the slice it last sent
    to each Cliniko tab (for change detection — so it may hold that tab's
    clinic's patient name; dropped when the tab closes, on a resync or when
    the tab's page script says hello). From that it sends: to the SIDE PANEL
    (this extension's own page), the whole snapshot with the focused tab's
    kind, over a port the worker accepts only from that page; to EACH page
    tab on an allow-listed host, only that tab's slice (`context.ts`
    `sliceFor`): the frame colour and, while a block stands, the block —
    naming the recording's patient only when the recording belongs to that
    tab's own clinic host (else that clinic's label only, with no name or ids
    of that patient), and the patient on the tab itself only when the app's
    bound report is that tab's and Cliniko verified it. A page tab never
    receives the report, the live session, the banner or a refusal. The panel
    and the page script draw every string with `textContent` (the page script
    inside a closed shadow root); the side panel also keeps, while its Ready
    layout stands, that note's key (the tab number, host, patient and note
    ids and the verification state) so that any change clears the consent
    tick. WHAT IS KEPT: memory
    only — the worker's snapshot until the next one, a disconnect or the
    worker's stop; the panel's view until it closes; a page script's slice
    until the next slice, its return to inert (its host leaves the
    allow-list, the app stops) or the page unloads. Nothing is written to
    `chrome.storage` or other browser storage and nothing is logged but the
    native host's disconnect diagnostic (no payload) — pinned by
    `extension/src/sinks.test.ts`, a text-matching guard with named limits.
    OUTSIDE THE APP'S CUSTODY: a Chrome crash dump of those processes may
    hold what they held (threat model, "The Chrome extension" residue (8)),
    and a Cliniko page can see the page script's own element and detect the
    installed extension through its web-accessible module (residue (2)).

21. **RETIRED 2026-09-30 (cliniko-draft-write D15).** The own template
    defaults file under `%LOCALAPPDATA%\ClinikoScribe\config\template_defaults\`
    is no longer read by anything (the loader, the Clinics tab's setting and
    "Check file" are gone); a practitioner's file may stay on disk, unread.

22. **Audit record, Past sessions and exclusions (privacy-professional-controls
    plan, PLAN.md Phase 6; BUILT 2026-10-01; in-process, zero network, GUI
    thread only).**
    - AUDIT. At Start, BEFORE the previous session is retired and before any
      file of the new one exists, `AuditLog.begin` writes the session's row:
      `%LOCALAPPDATA%\ClinikoScribe\audit\YYYY-MM\<id>.enc` (the
      practitioner's local month), AES-256-GCM under the one audit key
      (`audit\key.dpapi`, DPAPI current-user, description `ClinikoScribe audit
      key`), AAD `audit:<id>`. Content: the session id and local date, origin,
      the consent time and text version, `linked`, the verification state, the
      app's clinic id and the Cliniko practitioner, user (from the clinic
      registry), booking and treatment-note ids, and since the pilot plan's v2
      the recording's `mode` and the app's `app_version` (flow 25), and since
      the development-recordings plan's v3 the `development_consent_version`
      token and the nested `recording` record (`kept_at`, `deleted_at`,
      `exports` — fields, not events, all four exported last in the CSV; flow
      27) — never the patient id, a name or any text. A failed write refuses Start. Later, best-effort and never
      blocking: the draft write's transitions (`MainWindow._store_write_record`)
      and pre-send refusal codes (`AuditLog.record_write_refusal`, from
      `_on_write_requested` / `_prepare_attempt`), Complete's model and provider tokens
      and outcome (from `CompletionFacts`: the transcript's model ids, the
      generated note's from `generated.enc`, the saved note's from
      `saved-provenance.enc` only when its digest names the completed note),
      Discard, expiry and `orphan_gc` (from the sweep, by session id only —
      `encounter.enc` is never decrypted for it), and the Past-sessions
      events. Kept 7 years by month; pruned at start-up and every 24 h. An
      unreadable key refuses every Start until "Start a new audit record"
      renames the whole store aside (`audit.unreadable-…`) unread.
    - EXPORT. "Export audit record (CSV)" on the Past sessions page writes every
      readable row (no event codes; a spreadsheet-formula guard on every cell)
      as UTF-8 CSV with a byte-order mark to the path the practitioner picks in a save dialog
      (starting in Documents). The file is NOT encrypted and leaves the app's
      custody: no name or text, but Cliniko ids that identify the appointment
      to anyone with that Cliniko account. Its temporary file is a fresh name
      in that folder (`.clinic-scribe-*.tmp`), removed on every path unless
      Windows refuses the removal (H3 round 35 SEC-004).
    - KEEP AT COMPLETE. The review writes `sessions\<id>\generated.enc` (the
      first note body shown — a regeneration replaces it — its provider, style and render-time model ids;
      session key, AAD `generated:<id>`); Save writes
      `sessions\<id>\saved-provenance.enc` (the saved note's model ids and
      SHA-256, no text) before `note.enc`. At a non-mock Complete,
      `complete_session` re-encrypts the transcript, `generated.enc` when
      present and readable and `note.enc` when present and not deleted by the path, byte
      for byte, under a FRESH per-entry key into `past_sessions\.staging\<id>\`,
      with `label.enc` (AAD `past-label:<id>`: dates, linked / desktop /
      unknown, the clinic id, the patient's display name or none, which
      notes are held and, since the pilot plan's v2, whether it was a shadow
      recording). The name comes from memory at the Complete click,
      matched by session id (the Chrome bridge's verified Start display, the
      name a Verified live re-verification of that session found, or a
      recovered or adopted checkout's Verified result); it was
      never persisted at Start. The staged entry is verified through its own
      key read back from disk, moved to `past_sessions\<id>\` with a
      `pending` marker, and only THEN is the session key deleted; the marker
      and the session directory are removed after it. `encounter.enc`,
      `write.enc` and `saved-provenance.enc` are never copied, and neither is
      audio — except, since 0.3.0, a recording kept under written development
      consent, whose audio is re-encrypted into the staged entry and verified
      with it (flow 27). Discard (live
      and `discard_recovered`), the recovery list's Discard, the sweep's expiry, a dead key's
      `orphan_gc` and a mock Complete (which keeps nothing) remove any
      unfinished entry for the id, key first, BEFORE the source key goes — a
      removal that fails, or an entry path that cannot be inspected, keeps the
      source key; since 0.3.3 the clinician's trim (flow 7) removes it the
      same way before it writes the shortened transcript, and refuses (the old
      transcript kept) when it cannot, so an unfinished entry holding the
      removed lines never outlives a trim; reconciliation (start-up and every sweep tick) commits
      a `pending` entry once its source key is confirmed absent, and staging
      leftovers are cleaned at every start-up and tick. A linked FOLDER
      (symlink or junction) where a session, an entry, a staging copy or an
      audit month would be is never followed: not swept, keyed away,
      discarded, listed, read, written through or pruned (H3 round 35
      SEC-002/SEC-003). The three roots themselves are not checked, and a
      linked audit row FILE is read like any row (its AAD binds it to its
      session id).
    - THE TAB (the Past sessions page since 0.4.0). Opening the Past sessions page decrypts each entry's
      `label.enc` to list date + name ("Patient hidden" under Hide names);
      opening an entry decrypts its notes AND its transcript into memory (the
      notes shown at once, the transcript only behind "Show transcript"), in
      `NoTextInteraction` panels; leaving the page drops all of it. "Copy saved note" places the kept SAVED note on the Windows clipboard
      through the one placement with the three history- and sync-excluding
      formats (flow 10) — never for an entry marked "(shadow recording)" or
      one whose label cannot be read (flow 25). Delete now (two clicks; worded for a recording made
      in error only) and the retention sweep (start-up, then at most hourly
      while the app runs; nothing under "Until I delete them"; 7 years
      minimum — a shorter window is refused before any read) delete the
      entry's key first, then its files, and update its audit row
      (`deleted_early` / `expired`). Settings: `config\past_sessions.json`
      (`retention_days` — null or 7 years; a removed shorter value loads as
      7 years — and `hide_names`). Since 0.5.0 the page also holds Back up...,
      Open a backup... with Restore, and Set aside sessions that cannot be
      opened... (flow 30), with their own settings file `config\backup.json`.
    - EXCLUSIONS. For a source checkout (the developer build),
      `scripts/register-native-host.py` (run from a normal
      terminal) writes and reads back `pythonw.exe`, `python.exe`,
      `scribe-app.exe`, `scribe-host.exe` and `audacity.exe` = DWORD 1 under
      `HKCU\Software\Microsoft\Windows\Windows Error
      Reporting\ExcludedApplications`; `--unregister` removes them
      (`python.exe` since the development-recordings plan's hardening round
      45: the two tools that read a real consultation run under it and refuse
      without it — flow 27; since 0.4.3 the microphone measurement tool of
      flow 6 refuses the same way; `audacity.exe` since the clinic-smoke plan's
      D11, for Audacity labelling an exported kept recording — the app's own
      start-up check requires only the first four). For the installed app the installer writes `scribe-app.exe` and
      `scribe-host.exe` = DWORD 1 under the same key in HKLM, plus the
      backup and snapshot values for live sessions and logs (flow 23). At
      every start-up, before the window, `app.main` marks the channel's data
      folder (`%LOCALAPPDATA%\ClinikoScribe`, or `ClinikoScribe-dev`) and its
      folders not-content-indexed (best effort, folders only, links skipped)
      and runs READ-ONLY checks — the data folder's resolved location
      (OneDrive, a network path or drive, the roaming profile), the
      channel's WER values (HKLM then HKCU for the installed app, HKCU for a
      source checkout) plus the running program's name, and, installed app
      only, the two HKLM backup and snapshot values — whose warning lines
      show on the Status tab and the Past sessions page and are logged by code only;
      nothing is moved and recording is never refused. Both processes install the type-name-only exception hooks
      (flow 2). Every attribute, drive-type, environment, path-resolution and
      registry call goes through one injected layer, which tests replace (C6);
      the folder walk itself uses `os.scandir` and the link checks directly.

23. **Installer → install folder and HKLM (installation plan D1, D5, D6, D8,
    C3, C4; `packaging/scribe.iss`; BUILT, compiled with Inno Setup 6.7.3;
    run on this computer at Phase P, 2026-10-03 → 2026-10-04).** No clinical data and no network
    connection. Run elevated by the practitioner (one administrator
    approval), after checking the download (`gh attestation verify`,
    `Get-FileHash` against `SHA256SUMS.txt` — `docs/release/pilot-builds.md`).
    It first refuses while `scribe-app.exe`, `scribe-host.exe` or
    `chrome.exe` runs (or when it cannot check), for any folder but
    `C:\Program Files\ClinikoScribe`, and — when the installed models do not
    already match — when the model pack beside `setup.exe` is missing or any
    of its files fails the manifest's SHA-256; a refusal changes nothing.
    WRITES: the packaged program into `C:\Program Files\ClinikoScribe`
    (`scribe-app.exe`, `scribe-host.exe`, `_internal\`, the host manifest,
    the release extension in `extension\`; an upgrade clears `_internal\` and
    `extension\` first); the models into `{app}\models\` (every copy checked
    again, a damaged one deleted where Windows allows it — one that could not
    be removed is named — the Finish page saying the app is NOT completely
    installed and Setup exiting 9); a Start-menu shortcut for all users; Inno's own
    uninstaller (`unins000.*` in `{app}`, its HKLM Uninstall entry, which
    holds whether this installer set the policy); and in HKLM only — the
    Chrome link for `com.scribe.cliniko_host`, the WER values for its two
    programs, the `ClinikoScribe` value under `BackupRestore\FilesNotToBackup`
    and `\FilesNotToSnapshot` (`$UserProfile$\AppData\Local\ClinikoScribe\
    sessions\* /s` and `...\logs\* /s`, a best-effort request — threat model
    residue (g)), and, only when ticked, the clinic-only Chrome policy
    `NativeMessagingUserLevelHosts` = 0. It writes NOTHING per user and
    never launches the app. Its own log is off (`SetupLogging=no`).
    UNINSTALL removes the program, `{app}\models` and those HKLM values (a
    policy value only if this installer set it) and never
    `%LOCALAPPDATA%\ClinikoScribe`, which it says stays. The installed app
    then reads the same data folder as before — the installation changed no
    persisted schema (the pilot's 0.2.0 schema v2 is flow 25's).

24. **The developer build (installation plan D2–D4, C8; BUILT).** Any source
    checkout (not frozen) is the DEV channel; nothing selects it but
    `sys.frozen`. Its data AND models live in
    `%LOCALAPPDATA%\ClinikoScribe-dev` (the same layout as the production
    folder), its Chrome host is `com.scribe.cliniko_host_dev` (registered per
    user, flow 5), its extension is the dev build (`npm run build -- --mode
    dev` → `extension/dist-dev`, its own key `extension/key-dev.pem`, its own
    ID; loaded in a SEPARATE Chrome profile) and its pipe is
    `\\.\pipe\ClinikoScribe-dev-<user SID>`. It reads and writes nothing in
    the production folder except the shared `app.lock` (the Components
    table: one app at a time across both channels) and, through
    `register-native-host.py --unregister` only, the two old registration
    files named in flow 5. Its "Write draft to Cliniko" is refused before any
    read or request unless the Status tab's "Allow Cliniko writes from this
    developer build" is ticked, saved as `config\dev.json` in the dev folder
    (`{"schema_version": 1, "allow_cliniko_writes": bool}`, default false);
    note verification and the Clinics tab's Validate still call Cliniko
    (flow 18). It SHARES with production the Credential Manager namespace
    `ClinikoScribe/<clinic id>` (entries apart only because clinic ids are
    random per data folder; the self-test's `test` entry is common) and the
    DPAPI key descriptions — the same Windows user either way (threat model,
    "Installation"). Since the gpu-decoding plan (D7, Task A.2) the developer
    build's measurement tools — the validation harness, the transcription-guard
    measurement, the kept-recordings replay — and the hardware benchmark's
    command line (`python -m scribe_desktop.benchmark`; the Microphone panel's
    run stays on the processor) take `--device cpu|cuda` (default `cpu`):
    `cuda` decodes on the NVIDIA graphics card with the libraries of flow 9 (d)
    preloaded first, and a card that cannot decode is REFUSED — by the tools
    with a code (no device, a missing or refused library, a failed load or warm
    decode), by the benchmark as a failed run — never replaced by the
    processor, so a measurement is always what it says. The three measurement
    tools' reports name a graphics-card model as `<model>@cuda` (a label in
    the existing model string — no new field: the harness's run-information
    line, the guard measurement's run table, the replay's header and its new
    model column); their processor reports are unchanged. The benchmark
    instead prints the device in a column of its own (`BenchmarkResult.device`,
    carried in the worker's JSON on stdout; nothing is stored): its table gains a `device` column after the
    model's, filled on every row, only when at least one result was decoded
    off the processor — a processor-only table, the Microphone panel's
    included, is unchanged. The app itself, either channel, still decodes on
    the processor only.

25. **Shadow mode (pilot plan D1–D5, D13; BUILT 2026-10-04; in-process, zero
    network).** The Status tab's "Shadow mode (pilot)" box writes
    `config\pilot.json` (`{"schema_version": 1, "shadow_mode": bool}`, at most
    4 KiB, no patient data) in the channel's data folder through the config
    folder's atomic write path. It is READ only at each Start click (desktop
    or linked) and by the Status tab and the Record page; absent = off, present but
    unreadable or invalid = ON (named on the Status tab). At Start the mode is
    fixed for the recording and goes into the in-memory session,
    `encounter.enc` (flow 6) and the audit row (flow 22). Every rebuild takes
    it from the record one of the three authorised readers already decrypts
    (a recovery checkout or an Unreviewed adoption; the third reader, the
    reminder rebuild, needs no mode); an unresolved mode is shadow.
    For a shadow recording: no note text reaches the clipboard (every Copy
    route, the line editor's Copy and Cut, and the one placement refuse;
    the note panel is display-only — flow 10's shadow branch); nothing is sent
    to Cliniko (flow 18 — the click is refused before any reservation, read or
    request); a Save writes no learned phrase or rule and replaces no learned
    wording (flows 13 and 15 do not run; a demotion still does); and at
    Complete its Past-sessions entry's label records `shadow` — forced from the
    live session's mode, whatever label the caller built (review round 22) —
    so "Copy saved note" is refused for it (flow 22). Audio, transcript, notes, the entry and
    the audit row otherwise follow the normal flows. Chrome is not told the
    mode (no protocol change).

26. **The validation harness (pilot plan Phase 2, D8–D10; BUILT 2026-10-04 → 2026-10-07;
    developer build only, zero network).** Two practitioner-run tools,
    started from a normal terminal in a source checkout (both refuse a
    packaged build):
    - BUILD. `scripts/build-validation-set.py <scripts> <set-folder>` reads
      the repository's invented encounter scripts (`validation/scripts/`),
      lists the installed Windows (SAPI) voices, speaks each line into a
      temporary WAV under `%TEMP%\scribe-validation-set-*` (removed after each
      turn), resamples it with PyAV, mixes the turns with seeded noise and
      overlap, and writes `<id>.wav` (16 kHz mono PCM16), `<id>.txt` (the
      timed label track), a byte-exact `<id>.json` and the ownership mark
      `<id>.built` into the set folder — which it refuses inside the
      repository; each file is written to `<name>.tmp` and moved into place.
      A script file not named as an encounter id writes nothing and is
      reported without its name; a set folder inside either app data folder
      is refused (round 26). Since the metric amendment of 2026-10-23
      (validation-run6 plan D11) it last writes `enrolment/slot-<n>.wav` into
      the set folder for each clinician voice slot the built encounters use:
      a fixed invented passage (`validation_set.ENROLMENT_PASSAGE`) spoken by
      that voice the same way, written whole and moved into place.
      Since the clinic-smoke plan (2026-10-09, D1, D5) the set folder holds
      the synthetic set only and is deleted after the run: no recording is
      added to it by hand. (Until then mock role-play recordings, with their
      own scripts and label tracks, were to be added to it under decision
      3.6 — retired before any was recorded.)
    - RUN. `scripts/run-validation.py <set-folder> --config <folder> --rule
      <file>` (and, with a schema-2 rule since validation-run6 plan D17, a
      schema-3 rule since validation-run7 plan D4 or a schema-4 rule since
      validation-run8 plan D1, `--set <name>`, a name the
      rule holds) applies and asserts the offline
      environment, reads the rule
      file, the explicit config folder (never the app's own) and the models,
      and for each encounter reads its WAV, label track and script, then
      transcribes it in a temporary encrypted session store
      (`%TEMP%\scribe-speaker-eval-*\<id>\`: `key.dpapi`, `audio.enc`,
      `transcript.enc`, under a fresh DPAPI-wrapped key — the
      speaker-measurement store, retention schedule) torn down key-first on
      every path; the transcript document, the composed and finalised note
      and the metrics live in memory for that encounter only. Since
      validation-run6 plan D8 and D14 it also composes, checks and judges a
      second note, in memory and before the label track is read, over the
      script's own invented words (`validation.reference_reading` over
      `reference_document`: no audio, no store, nothing written), for the
      residue classes; only fact indices, a boundary, a tail start and one
      flag are kept from it. Under the
      default `--attribution enrolment` (since 2026-10-23) it first reads
      each needed `enrolment/slot-<n>.wav` and enrols it with the
      speaker-embedding model into an enrolment vector held in memory for
      the run only — never written, never a voice profile, never logged — and
      transcribes each encounter with its clinician voice's vector. It reads the
      commit from `.git` and hashes `packaging/models-manifest.json`, and
      prints a text-free Markdown report (ids, numbers, flags, closed
      vocabularies) to standard output, which the practitioner may redirect
      to a file; under a schema-3 rule (rule v3, validation-run7 plan D4) it
      also prints the verdict without the R1 exemption and rule v1's, and
      names each line the exemption excuses by id, line number and segment
      index only; under a schema-4 rule (rule v5, validation-run8 plan D1) it
      also prints the verdict with marked R1 counted and names each marked R1
      fact by id and fact index only (rule v6, the note-content-design plan's
      D11 for run 9, is schema 4 too — rule v5's predicates and ceilings with
      `heldout-6` its blind gate set — and is read the same way; its file is
      written at that plan's Task F.1). With `--prose` it also runs the
      narrative prose stage over each finalised note (flow 17, the note review's
      own stage and lexicon) and keeps its section counts only; with
      `--suggestions confirm-all` (since 0.3.6, the metric amendment of
      2026-11-09) it builds each encounter's suggestion input as the note review
      does and sends its pre-boundary transcript lines to the local language
      model (flow 29: one call per window, no abort, no yield), adds every
      suggestion the chooser's ownership rule accepts before the one
      finalisation, and keeps counts only — never a model answer, a line or a
      section key in the report. Since the metric amendment of 2026-11-17
      (answers-follow-question plan D4, D5; 0.3.7) a left-out fact's
      `warned` also holds on a non-suspect word of the reply to a flagged
      question (the chooser's own reply-flag helper, without the replies
      after a question added by hand), and where that credit reached a
      segment (with the script's own reading made) the encounter's metrics
      are computed a second time, in memory, without it; a set's report adds one residue line of counts
      and that verdict — numbers and ids only, no column added. It reads no voice profile, and writes no audit row, no
      Past-sessions entry and nothing into either data folder. A run stopped
      with Ctrl+C prints no report and no traceback — one fixed line naming
      the temporary folder and the `scribe-speaker-eval-*` prefix for a
      left-over store (which may still hold its key) to delete.

27. **Kept recordings (development-recordings plan, D1–D15; BUILT 2026-10-07 →
    2026-10-08, version 0.3.0; zero network).** With the patient's WRITTEN
    consent (`docs/practice/development-recording-consent.md`,
    `development-consent-v1`), one recording's audio outlives its Complete.
    - SETTING. The Status tab's "Keep recordings for development (written
      consent only)" writes `config\development.json` (`{"schema_version": 1,
      "keep_recordings": bool}`, at most 4 KiB, no patient data) through the
      config folder's atomic write path; absent, unreadable or invalid = OFF
      (the opposite polarity to flow 25's `pilot.json`).
    - START. With the setting on, the Record page shows a second, never
      pre-ticked tick above Start (`encounter.DEVELOPMENT_CONSENT_TEXT`). At
      the click — desktop or linked from Chrome — the setting is re-read and
      the tick read then cleared; both → a `DevelopmentConsent` (time,
      `development-consent-v1`) in the in-memory session, `encounter.enc` v3
      (flow 6) and the audit row v3 (`development_consent_version`, flow 22);
      otherwise none. Only the warm-up hold keeps the tick; any other refused
      Start, a Chrome report naming another note or patient than the ids bound
      when it was armed (ids only, no names), a dropped Chrome link (for a
      tick armed on a Chrome note), a lock or a suspend (while Windows reports
      it) clears it, with a line; the setting going off clears it unannounced.
      A tick armed with no Chrome note open is bound to no ids: other pages
      (another patient's included) never clear it, a reported note does
      (threat model residue (2)). Chrome is not told (no protocol change).
    - COMPLETE. A non-mock Complete of a session carrying the consent — the
      four live paths from the controller's copy, a recovered one from the
      checkout's ONE decrypt — streams the session's `audio.enc` chunk by
      chunk (decrypted under the session key, hashed, re-encrypted) into the
      staged entry as `past_sessions\<id>\audio.enc` under a FRESH audio key,
      whose 32 bytes are encrypted under the ENTRY key into `audio-key.enc`
      (AAD `past-audio-key:<id>`); verification re-reads the staged audio and
      compares digests BEFORE the session key goes (flow 22's ordering). The
      audit row's `recording.kept_at` is set in the completion write (or
      repaired at start-up from the committed files, when the entry's label
      can be read — `kept_at` is its completion time). Discard, expiry, a mock
      session or no consent: no audio is kept. Since 0.3.3 (validation-pass
      plan decision 0.6 (a)) neither is it for a session whose lines the
      clinician removed (flow 7): the trim's `no-audio-kept` marker, present
      or undeterminable, turns every Complete path's `kept` off, so the audit
      row carries the consent version and no `kept_at`. A build older than
      0.3.3 ignores the marker (threat model, "Kept recordings", residue (20);
      `docs/release/pilot-builds.md`, "Rolling back below 0.3.3").
    - PAST SESSIONS. The row says "(recording kept)" from two files'
      existence and a zero-check of the key file (nothing decrypted). DELETE
      RECORDING zeroes `audio-key.enc` in place, syncs and reads it back,
      records `recording.deleted_at`, then unlinks both files (a failed unlink,
      or one skipped because the record failed, is finished by a later tidy —
      at start-up or a sweep tick — once the deletion is recorded); Delete now
      and expiry destroy the audio with the entry key, recording `deleted_at`
      too — once the entry is gone, so a failed write there is not repaired
      (threat model, "Kept recordings", residue (4)). A status line counts the kept recordings 365 days or more past
      their Complete, and the opened entry says "Review due." (an entry whose
      label cannot be read has no date, so it is never counted or marked —
      the practitioner reviews it by hand, `docs/practice/development-recording-consent.md`)
    - EXPORT. "Export recording (WAV)": a save dialog; the RESOLVED folder is
      checked (`exclusions.check_export_location` — a folder in one of the
      OneDrive roots the environment names (one it does not name is not
      detected, residue (7)), a network share
      or remote drive, the roaming profile, any drive not `DRIVE_FIXED`, and
      either app data folder are REFUSED) by the page and again by the store
      just before the exclusive create of `<folder>\<id>.wav.part`; a row in
      the export ledger (`past_sessions\exports.enc` under
      `exports-key.dpapi`: the folder and the file's identity, no content)
      precedes the first byte; the audio is decrypted chunk by chunk and
      written through the ONE WAV writer `speech.write_wav` (16 kHz mono
      PCM16), synced and renamed to `<id>.wav`; the row is dropped and
      `recording.exports` counted. A failure removes the `.part` through one
      exclusive handle (by its name if no identity was read yet); a hard kill
      leaves the row, and the next start's
      `recover_exports` (before every other Past-sessions start-up step) removes the `.part`
      while it is still the file the app created, or names it for deletion by
      hand. The WAV is the practitioner's to delete; the app never touches it
      again. A shadow recording asks first. In the clinic 1 smoke (clinic-smoke
      plan D6, D10, D11, D16; no app change) the WAV goes to a measurement
      folder outside the user profile, one at a time, is renamed `k-NN.wav`
      after the success line, opened in Audacity (whose plaintext working copy
      lands in the folder's `audacity-temp\`; `audacity.exe` excluded from
      Windows Error Reporting per user), labelled, measured by
      `measure-speakers.py` and deleted in its cycle — operating rules,
      threat-model "Kept recordings" residue (19).
    - REPLAY. `scripts/replay-kept-recordings.py <past_sessions folder>`
      (developer build, practitioner-run, app closed): refuses, before
      anything else is read, unless the running interpreter is confirmed
      excluded from Windows Error Reporting in HKCU (read-only; since
      hardening round 45, threat-model residue (18)); holds the app's
      instance exclusion for its run; lists kept ids with nothing decrypted;
      per entry decrypts only the transcript, the saved note and the audio
      (never the label or the generated note), holds the PCM in memory for that
      entry, transcribes it in a temporary store under
      `%TEMP%\scribe-speaker-eval-*` whose key lives in MEMORY only
      (`persist_key=False`: no `key.dpapi`), its teardown attempted on every
      path — a leftover it cannot remove, or one an interrupted run leaves,
      is ciphertext with no key anywhere, named for deletion by hand; prints a
      numbers-only drift table to standard output; writes nothing in the folder
      and no audit row. Since 0.3.7 its regenerated note includes the answer
      hop's joined replies, so its note numbers drift against a replay made
      before it by design (`docs/testing/kept-recordings.md`); nothing it
      reads or writes changes.
    - RE-RUN IN THE APP (since 0.5.1; rerender plan decision 0.A, D2). The
      one in-app reader besides Complete's staging and Export: the Past
      sessions page's "Re-run recording", on the practitioner's click, for one
      opened kept entry, reads the recording through `read_recording` on the
      page's worker, copies it chunk by chunk into a memory-keyed temporary
      store, transcribes it with today's models and shows the composed note
      on screen only — nothing written in the archive, no audit row (flow 31).
    - MEASUREMENT SCRATCH (validation-run7 plan Tasks 0.3a and 0.4a; threat
      model, "Kept recordings", MEASUREMENT SCRATCH). A plan's one-off
      measurement over the same folder (`.cursor/loops/run7-measure-kept.py`,
      git-ignored, outside the app's package, practitioner-run from a normal
      terminal with both builds closed): a measuring run refuses in the
      replay's order (the crash-report exclusion and the held instance
      exclusion included) before any recording is decrypted, lists ids with
      nothing decrypted, re-transcribes each kept recording as the replay does
      and composes and checks its note in memory under the config folder it
      is given (by default the repository's `validation/config`); its
      `--list` mode only stats each entry's encrypted audio file for the day
      it was kept, with neither exclusion; it prints session
      ordinals, integers and indices into the candidate phrase list to the
      console only — no id, name, phrase text or line — and writes nothing in
      the folder and no audit row. Only aggregates reach the plan (its C8).
      That is how Tasks 0.3a and 0.4a ran it; since 2026-10-27 (that plan's
      review round 25) a measuring run refuses as retired straight after the
      channel check, before any argument check, file read or model load (it
      measured 0.3.4's per-segment code and the 14 / 12 phrase lists, so a
      re-measurement on 0.3.5 is a new scratch); `--list` still runs as
      described, and an exception it does not handle ends the run with its
      type only. The answers-follow-question plan's Task 0.4a measurement
      (`.cursor/loops/afq-measure-kept.py`, 2026-11-15, git-ignored) is a
      scratch of the same kind under the same rules: the replay's refusals in
      its order first, `--enrolment` and `--config` both required, each kept
      recording re-transcribed in memory, ordinals and integers only on the
      console, and one aggregate block — the only part written into that
      plan; its `--list` mode prints only how many recordings are kept and
      decrypts nothing. The follow-on-lines plan's Task 4.1 measurement
      (`.cursor/loops/ffl-measure-kept.py`, 2026-11-19, git-ignored; it and
      its library `ffl_lib.py` frozen by SHA-256 before the practitioner's
      run) is a scratch of the same kind under the same rules, with three
      more refusals before any decryption (an archive entry whose status
      cannot be read; a kept list that differs from the shipped listing; a
      kept recording whose time on disk cannot be read) and one
      line naming which of the four note-config files the config folder
      holds (each of the four fixed file names followed by `yes` or `no`);
      it prints ordinals, integers, fixed text and
      exception type names only on the console (a recording that fails
      shows as its ordinal with its error's type), never a session id, a
      word or a name, and one aggregate block of totals. Nothing per recording is
      written into that plan: it records the aggregate totals and the run's
      fixed lines (the `--list` count, the config line, the status and the
      exit code). The show-the-doubt plan's Task 2.2 measurement
      (`.cursor/loops/lcm-measure-kept.py`, 2026-11-20, git-ignored; it, its
      library `lcm_lib.py` and the synthetic `lcm-measure.py` frozen by
      SHA-256 before the practitioner's run) is a scratch of the same kind
      under the same rules, built on `ffl-measure-kept.py`'s frame (it runs
      that file's bytes only after checking their SHA-256, so the refusals,
      listing, numbering and config line are the same): each kept recording
      re-transcribed in memory and, with a confirmed clinician, composed once
      with suggestions off and no prose; ordinals, integers, thresholds, fixed
      text and exception type names only on the console, never a session id,
      a word or a name. By procedure its console report is never pasted (at
      Task 2.2 it also reached the chat; only the block is recorded, the
      plan's Task 2.2 line). Only a separate paste block reaches the plan:
      a status line, four recording counts and, on a `COMPLETE` run with at least 2 recordings whose clinician is
      confirmed, one `met` or
      `not met` per threshold, refused by its builder if it holds anything
      else (no total, share, median or maximum). The stronger-voice plan's
      Task 0.6 measurement (`.cursor/loops/sv-measure-kept.py`, 2026-11-21,
      git-ignored; it and the four scratch files it runs frozen by SHA-256
      and checked again before any folder is read) is a scratch of the same
      kind under the same rules, with `--enrolment` and `--take-a` (the
      practitioner's own script recordings) beside the folder and `--config`.
      Each kept recording is re-transcribed once in memory over a memory-keyed
      temporary store, and — new to this kind — its per-segment
      SPEAKER-MODEL VECTORS (a numeric derivative of every voice heard) are
      held in one clearable owner for that pass only, cleared before the next
      recording is decrypted and on a failure, never written, logged or
      printed; the note is composed under each labelling with the shipped
      provider, and the archived transcript and saved note are never opened.
      It prints a "For you only" block (counts and seconds, never copied into
      a tracked file) and a "For the record" block — the status, the
      low-count override and three words per combination, or one reason code
      — the only part relayed and written into that plan. It is not run
      again (threat model, "Kept recordings", MEASUREMENT SCRATCH). The same
      plan's stitched measurements (`sv-measure.py --stitched`, and
      `--stitched --against-product`) read no kept recording: they read the
      practitioner's thirteen script recordings (their own voice and a
      Windows voice, no patient), stitch dialogues in memory and run each
      through the real batch driver over a memory-keyed temporary store torn
      down after its pass; their number tables may be recorded as totals.

28. **The transcription-guard measurement (invented-text guard plan Task 1.5,
    D7, C12; BUILT 2026-10-12; developer build only, practitioner-run, zero
    network).** `scripts/measure-transcription-guard.py --set <set-folder>`
    (thin launcher for `guard_eval.py`), from a normal terminal with the
    installed app closed: refuses a packaged build, applies and asserts the
    offline environment, resolves the models by name, and refuses a set
    holding any script without synthetic conditions — so it never reads a
    real consultation and never reads a Past-sessions folder. Its non-speech
    beds (silence, noise, a chord, a sung vowel) are generated in memory; its
    short lines are spoken through the installed Windows voices into SAPI's
    temporary WAV under `%TEMP%\scribe-validation-set-*` (flow 26's helper,
    removed after each line); the set's WAVs and label tracks are read through
    the harness's own readers. Every case is transcribed by the SHIPPED
    pipeline (VAD, packing, the primer, the guard of flow 7) in a temporary
    store under `%TEMP%\scribe-speaker-eval-*` whose key lives in memory only
    (`persist_key=False`, as the replay of flow 27), torn down after each case;
    a wrapper keeps each window's provider words and decode numbers in memory
    for that case. Output: Markdown tables of numbers, yes/no and case ids on
    standard output — no word, line or primer text; errors by type name only.
    `guard_eval.py` opens no file itself and logs nothing. Its tables were
    decision 0.4's evidence (the plan's Task 3.1).

29. **Section suggestions: transcript lines → the local language model →
    line numbers and section keys (note-content-design plan D6–D9, C1, C7,
    C13; BUILT 2026-11-09, version 0.3.6; in-process, in memory only, zero
    network).** At the end of each review's `begin_review` — or once a
    writing-style job in flight has reported — under any writing style, the
    note review builds ONE input from the draft's request
    (`note_config.build_note_request`, cut at the next-patient boundary):
    `note_suggest.SuggestionInput.from_request`, every pre-boundary line with
    words, the lines the note leaves out ASKED and the lines it holds as
    context with their section key, each under a role label (`clinician` /
    `other`, or `speaker N`), its text made prompt-safe (control characters
    spaced, angle-bracket runs split); a line spelling a list marker is
    withheld. Nothing asked, or the model or runtime absent: no job, no
    load, no call. Otherwise the job runs on a worker thread
    (`ui/models.build_suggestion_stage`: the prose stage's ONE resident model,
    built once from the LOCAL file as in flow 17), window by window — 40
    lines a window, one token count per attempt, an overflowing window
    halved, one `complete` call per window from ONE call site
    (`note_suggest.run_suggestion_stage`), the runtime's inference state
    cleared after each call, ONE 240 s cap over the job's own clock, a wait
    before each window while a prose job is pending. The completion is read
    by `note_suggest.parse_suggestions` as `<n> <key>` / `<n> none` lines for
    THAT window's asked numbers only; nothing else is taken from it (nothing
    at all when it echoes a list marker or leaves a `<think>` or `</think>`
    once the closed blocks are stripped), and the
    completion stays in the stage's own frame only until the next window
    replaces it or the job returns. What crosses back to the GUI thread is
    a `SuggestionStageResult`: segment indices, section keys and counts. The
    note review keeps the (segment, key) pairs beside the draft and shows each
    one the chooser's ownership rule accepts (`ui/models.eligible_utterances`)
    as a `[suggested: <title>]` mark and a pre-selected section on the Line
    chooser; a line enters the note only by the clinician's Add, as any
    hand-add does (the verbatim transcript line, flow 10's custody from
    there). Since 0.3.7 a reply the answer hop joined (flow 10) is a line the
    note holds, so it is sent as context with its section key, not asked;
    the hop changes the draft the suggestions are asked over, which is how
    one more next-patient line entered the harness's every-suggestion-
    accepted run (the threat model's "Phase 3B (coverage)" residue (s3)).
    In memory only, with the lifetimes stated exactly: the input —
    the pre-boundary transcript lines, most of the consultation — in the
    job's frame for the job; one window's prompt and completion in the
    runtime for its `complete` call (its inference state cleared at the
    call's end), and as strings in the stage's frame past that call —
    through the next window's yield wait — until the next window replaces
    them or the job returns; the pairs beside
    the draft until the review ends (`clear()`) or the window closes. Every
    exit of the review aborts the job (no further window runs) and orphans
    it — and since the plan's D8 amendment of 2026-11-09 (review round 19
    Q1 (b)) so does Save, once the note is saved, and Delete note and
    complete BEFORE it destroys the key; Complete and Discard are refused
    until Save, so the job has always been told to stop before a key goes.
    A window already in flight cannot be stopped: when the key is destroyed
    before it returns (Complete or Discard after Save, Delete note and
    complete), the orphan's
    frame keeps the whole input, and the runtime one window of it, until its
    ONE in-flight window returns — about 36 s by the plan's Task C.0
    estimate, about 48 s at the speed drift Phase R saw; an estimate, not a
    bound, since the model call has no time limit — after the key is gone
    (a job orphaned while the model is still LOADING on its thread — the
    first review of a run under `clean` — keeps the input until the load
    ends, then stops before any call; review round 19 SEC-006), and its
    result is then dropped (the threat model's
    "Phase 3B (coverage)" residue (s1); the retention schedule's "In-memory
    suggestion state"). Nothing here is written to any file — no store, no
    record, no log — nothing reaches Copy, the Cliniko write, the audit row
    or Past sessions but a line the clinician added; `asked_lines` and
    `suggestion_text` are registered tripwire markers, and no socket is
    opened — pinned by the suggestion legs of
    `desktop/tests/test_integration_no_sockets.py`. The validation harness's
    `--suggestions confirm-all` makes the same call over synthetic sets
    (flow 26), and so does `scripts/measure-suggestions.py` (the
    suggestion-repair plan's Task 0.2; developer build, synthetic sets only,
    a set holding any other script refused before the model loads) at text
    level, through a recorder held in the script, not a second call site
    in the package. It prints counts, ids and section keys only, writes no
    file and calls no logger; its `--verbose` prints the raw completions,
    which are synthetic text, to the console.

30. **Past-sessions backup, Open a backup, Restore and the set-aside
    (past-sessions-backup plan D1–D15, C1–C15; BUILT 2026-11-26 → 2026-11-28,
    version 0.5.0; in-process, zero network).** Every archive and audit call
    runs on the GUI thread; workers derive the key, read and write files and
    verify, holding ciphertext, wrapped keys, `K_b` and — one entry at a time —
    an entry key and its plaintext in memory. While a run holds the gate
    (`MainWindow.begin_archive_run`) the rail, the Settings strip and every page
    are disabled, the periodic sweep skips its steps and the Chrome bridge
    refuses start, discard and open-review (`backup_running`).
    - BACK UP. The passphrase (twice, at least 20 characters) goes from the
      dialog's fields into `ArchiveRun` as a `bytearray`; a worker derives
      `K_b` = Argon2id(passphrase, fresh 16-byte salt; 256 MiB, t = 3, p = 1)
      into the run object and the passphrase buffer is zeroed. Hop B (GUI
      thread) snapshots, read-only: `PastSessionStore.backup_snapshot` (a strict
      listing; per entry the recording-key state first, then `key.dpapi`
      unwrapped once by DPAPI and the label decoded, the required file set and
      each file's size, time, number, device and the label's SHA-256; every
      eligible entry's key returned together, each a `bytearray`);
      `AuditLog.backup_snapshot` (the store key and one descriptor per row
      file). `prepare_backup` wraps every entry key and the store key under
      `K_b`, and only then zeroes all of those buffers (on every path, a
      failure included): until then hop B holds every eligible entry key in
      memory at once (keys, not content).
      `prepare_backup` plans the counts and refuses over 1 GiB or 65 535
      members, or an entry file over 64 MiB, before any file exists. Hop C (worker) re-reads each entry's files
      through one handle each, proves the entry opens in memory
      (`past_sessions.entry_opens`) and each row authenticates and is
      importable, and writes them as ciphertext into
      `<chosen folder>\ClinikoScribe-backup-<local date>[-n].csbk.part` —
      members `header.json` (plaintext), `keys/<id>.enc`,
      `entries/<id>/<label|transcript|note|generated>.enc`, `audit-key.enc`,
      `audit/<YYYY-MM>/<id>.enc` and `manifest.enc` (AES-GCM under `K_b`, AAD
      bound to the header's hash) — through ONE handle, reads it back through
      that handle with the whole reader, renames it to `.csbk` (never
      replacing) and hashes the published file again. Never copied:
      `key.dpapi`, `pending` entries, `.staging`, `audio.enc`, `audio-key.enc`
      (an entry whose recording key is live is left out — `holds_recording`
      in hop B, `changed` when hop C finds it live — and one whose key
      cannot be inspected, `uninspectable`),
      the export ledger, and everything outside the archive and the audit
      store. Hop D (GUI thread) writes `config\backup.json`
      (`{"schema_version": 1, "folder": <the chosen folder>, "last_backup_at":
      <made_at>}`, at most 4 KiB, the config folder's atomic write) and shows
      the success line (counts and the file's name). The destination must pass
      `exclusions.check_archive_backup_location` (fixed or removable drives
      only; flow 22's OneDrive, network and roaming refusals, either data
      folder, a CD, a RAM disk or an unknown drive refused; the data folder's
      own volume warned) when chosen and again immediately before the create.
    - OPEN A BACKUP. The chosen file must pass `check_backup_source` (an
      ordinary file, not a link, in a folder the same rule admits) before any
      byte is read; the header's preflight runs on the GUI thread before the
      passphrase (bounded reads of the end record, the directory, the local
      headers and `header.json`); then a worker derives `K_b`, decrypts and
      checks the manifest, verifies every member's size and SHA-256 and proves
      every audit row and every entry opens (in memory, one at a time; the
      plaintext discarded, the key zeroed), returning dates and counts only.
      The GUI thread lists the archive once (`list_entries`, which decrypts
      each local label) and plans the restore (`plan_restore`, reading each
      backed-up row under the backed-up audit key, one key at a time). The
      summary dialog shows counts, dates, the backup's app version and its
      channel only; Close writes nothing.
    - RESTORE. A worker re-verifies the whole file against the SHA-256 Open
      verified. Then, on the GUI thread, rows first: each backed-up row is
      decrypted and re-encrypted UNCHANGED under the LOCAL audit key
      (`audit\YYYY-MM\<id>.enc`, AAD `audit:<id>`) where no local row file
      exists and its month is not past 7 years (`AuditLog.restore_row`); then
      entries: each `add` is staged under `past_sessions\.staging\<id>\` —
      its key wrapped for THIS login by DPAPI into `key.dpapi`, its files
      written byte for byte — verified through the existing readers, and
      published by one rename onto a confirmed-absent `past_sessions\<id>\`
      (no `pending` marker). For each entry published, and each entry already
      present that is still `skipped_present` on its recheck, a kept local row
      still reading `none` is then recorded `archived`. No present entry is
      read further, compared, replaced or deleted; a present local row changes
      only by that mark, or when it is a bare `pre_audit` row overwritten by
      a backed-up `recorded` one of the same month (`provenance_recovered`).
      `config\backup.json`'s `last_backup_at` advances to
      the file's `made_at` when that is later (the folder kept).
    - SET ASIDE. A DPAPI round trip of 32 random bytes in memory (no file);
      a strict listing; each entry's `key.dpapi` read once and judged by
      `session_store.unwrap_key_blob` (the key destroyed at once); an entry
      whose blob DPAPI refuses (one of two named Windows error codes), with no
      recording file, is moved by one `os.rename` into a new folder
      `%LOCALAPPDATA%\ClinikoScribe\past_sessions.unreadable-<YYYYMMDD-HHMMSS>-<8
      hex>\` beside the archive. No content file is decrypted, and no file is
      rewritten or deleted; none is read past the key blob except
      `audio-key.enc`, read (not decrypted) when present, and any
      recording-key file there — live, zeroed or unreadable — holds the entry
      back; no audit row is written. No listing, restore,
      sweep, deletion, export or reader reaches that folder again; the
      start-up not-content-indexed walk visits its folders (flow 22).
    - LOGS: `backup_unexpected detail_code=<stage> error_code=<type name>`,
      and the store's restore and set-aside events as its `past_session` line
      by session id and closed `detail_code=` only, two set-aside events with
      no session id (flow 2). No line, log, signal or exception carries the
      passphrase, `K_b`, a path, a name or text.
    - THE FILE once written is outside custody: on a drive the practitioner
      chose, readable with the passphrase on any computer running 0.5.0 or
      later of the same channel. Without the passphrase it shows what the
      threat model's "Past-sessions backup and restore" lists (the header,
      the session ids and audit months in the member names, each member's
      size and CRC-32).

31. **Re-render and Re-run on the Past sessions page (rerender plan D1–D9;
    BUILT 2026-11-30, version 0.5.1; in-process, zero network; in memory
    only).** An opened entry's "Try another style" group runs ONE comparison
    at a time on the page's worker (`rerender.run_job`), its result shown in
    one read-only panel and its status line, never saved, copied, logged as
    text or sent to Cliniko.
    - RE-RENDER. The saved `GeneratedNote` the opened entry already decrypted
      (flow 22) is handed to the worker and restyled in memory
      (`rerender._restyled`: promoted to the current schema, stored renderings
      and old `style_fallback` warnings dropped); a prose style runs the
      prose stage (flow 17: the local language model and Check 5 per section,
      offline); the text is `render_note`'s on-screen rendering, plus, for a
      prose style, one line naming the sections shown as their clean lines.
    - RE-RUN. Inputs built on the worker (`ui/models.build_rerun_inputs`: the
      live `config\` note config and learned rules read, the VAD and speaker
      models loaded, the enrolled voice profile read — flow 12; a factory for
      the speech model). Refused before the archive is read when attribution
      cannot run. Then the kept recording (flow 27) is read through
      `read_recording` and re-encrypted chunk by chunk into
      `%TEMP%\scribe-rerun-<random>\<random id>\audio.enc` under a fresh key
      held in memory only (no `key.dpapi`); the batch transcription (flow 7)
      writes `transcript.enc` there under the same key; the note is composed
      in memory (flow 10's `compose_draft` and `finalise_note`, every
      proposal accepted as first shown, the first detected prefill, no
      section suggestions) and styled as Re-render styles. The temporary
      store's teardown runs key first on every exit (source closed, store
      closed, key destroyed, folder removed and probed gone); a folder
      teardown could not remove (logged) or a crash left is removed by a
      later `app.main` start-up sweep after the single-instance guard
      (`rerender.sweep_orphaned_rerun_folders`: only `scribe-rerun-*`
      directories directly under the temp folder; one it cannot remove is
      counted and left for the next start) — keyless ciphertext meanwhile.
    - STOPS. Cancel, every Start (desktop or Chrome), leaving or switching
      the entry or the page, and window close set the job's abort and orphan
      it in one act; an orphan's result is dropped unread. While one runs the
      archive's destroyers, Export recording, Back up, Open a backup, Set
      aside and a change of the retention setting are refused, and the
      retention and periodic sweeps are held.
    - LOGS: `rerender_done` / `rerun_done` (style key, prose outcome,
      duration, a count), `rerun_failed` (a stage and an exception's type
      name, `refused` or, for `teardown`, `folder_remains`), `rerender_aborted`, `rerun_sweep` /
      `rerun_sweep_failed` (counts) — closed values only (flow 2);
      `rerender_text` is a tripwire signature.
    - NOTHING ELSE: no audit row, no change to the entry, no clipboard, no
      file outside the temporary store (threat model, "Kept recordings",
      RE-RENDER AND RE-RUN, residues (21)–(27)).

## Explicit non-flows

- No application-generated plaintext clinical content at rest — the
  clinical artifacts this app produces (audio, transcripts, and the composed
  note `note.enc`, flow 10) exist on disk ONLY encrypted under per-session keys
  inside `sessions\<id>\`, beside `encounter.enc` (ids, flow 6) and the draft
  write's record `write.enc` (ids and digests, flow 18) — and, since the
  privacy-professional-controls plan, ONLY encrypted under per-entry keys
  inside `past_sessions\<id>\` (the kept transcript and notes, and the label
  with the patient's name), plus the content-free audit rows encrypted under
  the audit key (flow 22) — and, since the development-recordings plan, a kept
  recording's audio, ONLY encrypted inside its entry under an audio key that
  is itself encrypted under the entry key (flow 27) — and, since 0.5.0, a
  backup file the practitioner makes on a drive attached to this computer,
  which holds those entries' and rows' SAME ciphertext with each entry key and
  the audit key wrapped under a key derived from the passphrase, plus a
  plaintext header and member names of ids, months and sizes (flow 30); it
  never holds a kept recording. The plaintext exports
  are TWO: the audit CSV, which holds no text or name but Cliniko ids, and
  lands only where the practitioner saves it (flow 22); and, since 0.3.0, a
  kept recording's `<session id>.wav`, the whole consultation unencrypted,
  written only by the practitioner's Export into a folder on a drive Windows
  reports as fixed, outside both app data folders (the check's limits are the
  threat model's "Kept recordings" residue (7)),
  and the practitioner's to delete after labelling (flow 27). Config files (flow
  11) are a SEPARATE,
  operator-authored plaintext class: INTENDED as clinician-authored non-patient
  boilerplate, but that is an operational rule the loader cannot enforce
  semantically (it validates structure only), so it is NOT a content guarantee —
  whatever a clinician hand-edits in is retained verbatim. The app itself
  writes TWO things into that class, both by consent and both reviewable and
  deletable on the Practitioner tab rather than guaranteed non-clinical:
  (1) a learned phrase (flow 13): two to four words from the start of a line
  LABELLED the practitioner's and added or moved during review — structurally
  never a line labelled as another speaker, but the label is the voice
  match's, so a patient's line the match labelled the practitioner's can
  teach (more often since 0.4.2's recovery mark; threat model,
  practitioner-profile surface 8) — and shape-filtered against names,
  numbers, dates and medication names, but the filter cannot judge meaning
  or who spoke; (2) a learned rule
  (threat-model note-learning surface 13): its trigger is taken from an
  utterance labelled the practitioner's, through the same refusal filter
  (`refuse_learning_candidate`), and its wording is text the practitioner
  TYPED over a line, through the narrower `refuse_typed_wording` — numbers,
  dates and medication names refused, and NO name check (D11) — written
  only on the Review screen's Save into `autofill_rules.json`, with its metadata
  sidecar `autofill_rules.learned.json` (retention: the learned-rules row).
  Since the note-learning-and-styles plan's Phase 0 there is a SECOND encrypted
  practitioner store beside the voice profile: `style\style.enc` under its own
  DPAPI-wrapped key (`practitioner_profile.save_style_profile`; the session,
  voice and style keys cannot open each other's store). Since Phase 3 it holds
  what the learner derived from the practitioner's OWN chosen past notes —
  headings, shorthand, measures and up to 30 practitioner-reviewed exemplar
  sentences that passed the shape filter unchanged — under the practitioner's
  consent (text v3), never under a session key and never a copy of a chosen
  note; it is written only by the Practitioner tab's Save after the review, by
  that tab's per-item Remove re-saving the same profile (flow 16), and by its
  "Confirm consent" re-saving the same profile with a current consent record
  (content untouched; codex round 31 PR-LOW-048).
- No network traffic from either desktop process at runtime EXCEPT
  `scribe-app`'s calls to Cliniko's API (flow 18) — reads, and the one draft
  write, which follows only a "Write draft to Cliniko" click — and none at
  startup or idle — a call follows only a practitioner action, a note
  report from Chrome, or a new Chrome link connection while a LINKED
  recording is in progress (its own note is re-checked, with or without a
  Cliniko tab open — round 54 LOW-055), so an app started while Chrome
  shows a Cliniko treatment note verifies it once that report arrives, and the no-sockets
  legs measure startup and idle with no Chrome link (no-sockets integration test on host and app, plus offline
  env kill-switches set and asserted; the during-capture/during-transcription
  poll and the network-stubbed transcription test landed with Step 13, and the
  manual completion gate's independent monitor run passed 2026-08-02; since
  the note-learning plan's Phase 4 the poll also runs inside a prose
  generation). No other destination: the client's host is built only from a
  documented Cliniko shard, and no other module may import a network module
  (flow 18). Model downloads and the prose-runtime install happen only in the
  separate setup-time processes (flow 9), the release build's network use
  only at build time (flow 9 (c)), and the installer makes no connection
  (flow 23).
- No cloud AI services in the app, and none ever given clinical data. One
  developer measurement (the pick-model plan's ceiling, 2026-12-03) sent
  invented text only (the tuning set, and one fixed smoke prompt), from
  git-ignored scratch outside the package, to a cloud model through the
  Claude CLI (`docs/testing/validation-harness.md`
  "Pick-model measurement"). No telemetry (HF telemetry disabled; onnxruntime
  telemetry off).
- No clinical content in logs — the whitelist + tripwire now also drops
  transcript-model markers (`transcript_segments`/`transcript_words`/
  `word_text`) and `encounter_context`, and the Phase-3A note-model markers
  (`note_sections`/`note_assertions`/`note_spans`/`span_text`/`note_excerpt`/
  `note_warnings`/`note_warning_code`/`note_confirmation`), and — since the
  practitioner-profile plan's Phase 1 — the voice-profile markers
  (`embedding`/`enrolment_speech_seconds`/`consent_text_version`), and — since
  the note-learning-and-styles plan — the learned-style markers `exemplar_text`
  (Phase 0) with `sample_text`, `recognised_shorthand` and
  `unrecognised_shorthand` beside it (Phase 3, flow 16), and — since the
  privacy-professional-controls plan — the audit and archive markers
  (`past_session`, `note_provenance`, `consent_confirmed_at`,
  `generated_text`, and the patient-identifier names), so a stray
  repr or `model_dump` of a note model, of the practitioner's profile, of a
  sample note or style draft, of an audit row or of a kept generated note is
  dropped by the last-line filter. An uncaught exception logs its type name
  only (flow 2). Neither the note pipeline nor the profile
  path opens a logging channel, and none of `sample_notes.py`,
  `ui/style_review.py` or the Practitioner tab holds a logger. The Phase-2 attribution fields on the
  transcript (`enrolled_speaker` / `enrolment_similarity` /
  `speaker_model_id`) are a cluster label, a number and a model name — no
  content, so they register no marker; a transcript repr is still caught by
  the transcript markers it already carries. (The profile store and the
  enrolment flow are flow 12; the custody and attribution surfaces are in the
  threat model.)
- No enrolment audio on disk. The Practitioner tab's read-aloud (flow 12) is
  buffered in process memory only — never a session store, a chunk file, a
  WAV or a temp file — and the buffers, the VAD's recurrent state and the
  worker's PCM reference are all dropped before the profile is written; the
  only artefacts a completed enrolment leaves are `key.dpapi` and `voice.enc`.
  Since 0.4.2's guided enrolment the same holds for each of the six parts and
  the one redo: a part's PCM is dropped once it is embedded, before the next
  part starts, and nothing of any part is written (the stronger-voice plan's
  C2).
  Pinned with a mock backend under a temporary `LOCALAPPDATA`
  (`desktop/tests/test_enrolment.py`) and at the tab level with a fake capture
  over a temporary profile root (`desktop/tests/test_ui_screens.py`).
- No data in Chrome extension storage: credentials, models, audio,
  transcripts and patient names never enter `chrome.storage` or any browser
  storage (flow 20; `extension/src/sinks.test.ts`, a text-matching guard).
  The Chrome-side recording surface — the side panel, the page frame and the
  block — holds what it shows in memory only; the Cliniko API key never
  reaches Chrome at all (no protocol field carries it).
- Log/temp locations are user-local. Since the privacy-professional-controls
  plan the app marks its data folder not-content-indexed and WARNS (never
  refuses) at start-up when that folder resolves inside OneDrive, onto a
  network drive or into the roaming profile, and the app's programs are
  excluded from Windows Error Reporting (per user by the register script for
  a source checkout; machine-wide by the installer for the installed app —
  flow 22). Since the installation plan the installer also asks Windows
  backup and snapshot tools to leave out the installed app's live sessions
  and logs — a best-effort request that not every tool honours, covering
  nothing else in the data folder (flow 23; threat model residue (g)); a
  source checkout's folder is never covered.
- No uploaded sample note on disk (note-learning-and-styles plan, D9; BUILT,
  Phase 3): the 1–5 notes the practitioner chooses are read into memory by
  `sample_notes.read_sample_note`, never copied and never moved — pinned by a
  before/after snapshot of the whole temporary tree
  (`tests/test_sample_notes.py::TestReadSampleNote::
  test_a_txt_file_is_read_into_memory_and_the_tree_is_untouched`) — and only
  the derived, reviewed style profile is written (flow 16). Deletion of the
  originals is a separate explicit confirmation naming the paths, unticked by
  default, and unlinks exactly the listed paths through
  `sample_notes.delete_sample_files` (a directory is refused, never walked;
  `TestDeleteSampleFiles::test_exactly_the_listed_paths_go`).
- No transcript text to the language model FROM THE PROSE STAGE
  (note-learning-and-styles plan, D6, D8; BUILT, Phase 4; narrowed 2026-11-09
  for 0.3.6 — until then it read "No transcript text to the language model":
  since the note-content-design plan the section suggestions give the model
  pre-boundary transcript lines through ONE other call site and read its
  answer back as line numbers and section keys only, flow 29). The prose stage's ONLY input is
  `prose_style.ProseInput.from_note`, which takes a FINALISED `GeneratedNote`
  and refuses a `TranscriptDocument` or a `NoteDraft` BY TYPE — so neither
  the unconfirmed transcript nor a pending proposal can reach the model (a
  CONFIRMED transcript-provenance line does, a verbatim quote of the
  transcript; codex round 20 PR-LOW-330) — and
  `build_section_prompt` takes text LINES only (a section title, the confirmed
  lines, the fixed narrative instruction, and for Own voice the style
  profile's measures, shorthand and exemplars as conditioning). Flow 17.
- No network from the prose runtime (note-learning-and-styles plan, D8; BUILT,
  Phase 4). The runtime is installed ONCE, by the practitioner, from the
  pinned hashed wheel (flow 9b); the app process opens no socket during a
  prose generation. `assert_offline_env` is NOT the enforcing control here —
  llama-cpp-python reads no kill-switch variable (the contract does refuse its
  `LLAMA_CPP_LIB_PATH` library override, threat-model surface 17) — the
  enforcing control is `desktop/tests/test_integration_no_sockets.py` in two
  legs (codex round 22 PR-LOW-040): the mock-model leg polls the OS socket
  table while the process is inside a model call and covers the STAGE's
  orchestration (no native code runs there); the real-model leg covers the
  RUNTIME — the real library's load and one generation under continuous polls
  — and skips BY NAME until the wheel and the file exist, so that evidence is
  conditional.
- No real consultation in the validation harness (pilot plan Constraint 8;
  flow 26). Until 0.3.0 the app never wrote a consultation's audio outside its
  encrypted stores; since the development-recordings plan the practitioner's
  Export of a KEPT recording writes one (flow 27), so keeping exported real
  recordings out of a set folder is part of the same operating rule (the
  development-recordings plan's dated reconciliation of Constraint 8 in
  `.cursor/plans/plan-pilot.md`). The harness reads only the set folder it is
  given. That a
  set folder holds only invented scripts' synthetic speech (since 2026-10-09;
  the mock role-plays were retired by the clinic-smoke plan) is an
  OPERATING RULE the practitioner keeps — the harness cannot tell a mock
  recording from a real one (threat model, "The pilot", harness residue (1)).
  The filled pilot log stays off the repository and the findings register in
  the repository holds no clinical content (`docs/pilot/`).
- No network and no second root for a kept recording (development-recordings
  plan, C2, D5; flow 27). A kept recording lives only in its own
  Past-sessions entry, in the channel's data folder — never a separate store,
  never a copy the app makes elsewhere except the practitioner's own Export
  and the replay tool's temporary store (a re-encrypted copy under `%TEMP%`
  for one entry at a time, under a key held only in memory and never written,
  its teardown attempted on every path, a leftover being keyless ciphertext
  named for deletion by hand — flow 27, REPLAY), and, since 0.5.1, the
  in-app Re-run's temporary store (the same kind of re-encrypted copy under
  `%TEMP%\scribe-rerun-*`, for one entry at a time, its teardown attempted
  on every exit and a leftover — keyless ciphertext — removed by a later
  start's sweep — flow 31),
  never a backup (the Past-sessions backup of flow 30 leaves out every entry
  whose recording key is live or cannot be inspected) — and nothing that
  reads or writes it opens a connection: the archive, the Past sessions page,
  the Re-run and the export import no network module (the confinement test of flow 18
  covers them), and the replay tool applies and asserts the offline
  environment before any model loads. Export is the only path to a plaintext
  copy, refused for any destination positively identified as synced, remote,
  roaming, removable or unknown; sync software the location check cannot see,
  an external drive Windows reports as fixed and a volume mounted into a
  folder of a fixed drive are the named residue (threat model, "Kept
  recordings", residue (7)). Windows' own crash reporting is closed by a
  refusal: the replay tool (and `measure-speakers.py`) runs under
  `python.exe` and refuses before it reads anything unless that name is
  confirmed excluded from Windows Error Reporting for this user — the
  register script's `python.exe` value, checked once at the tool's start
  (residue (18): per user, removable, not re-checked during a run).

## The Chrome side at a glance

Chrome ↔ native host over stdio (flow 1) ↔ `scribe-app` over the per-user
named pipe (flow 19), with what Chrome keeps and draws in flow 20. The
Chrome-spawned host is a thin, stateless relay; the app alone decides every
pause, Start, Resume and refusal; a patient's name crosses only for a note
Cliniko verified, lives in memory only on the Chrome side and in the app
until that session's Complete — when the app writes it, encrypted, into the
session's Past-sessions label and nowhere else (flow 22; since 0.5.0 that
same encrypted label is also copied into any backup the practitioner makes,
flow 30) — and reaches a
Cliniko tab only for that tab's own clinic.
