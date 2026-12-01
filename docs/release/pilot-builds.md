# Pilot builds

The record of every Clinic Scribe installer built for the pilot (installation
plan Task 3.9, D7). The build of record is the GitHub `Release` workflow's
artifact: a manual run on `main`, attested by GitHub. The build is unsigned
for the pilot, so the two checks below are what prove a download is that
build. Run both before every install.

Add one row per build, newest first, when the run is green. The model pack is
built once by the practitioner and changes only when a model pin changes; its
row names the manifest it was checked against.

| Version | Commit | CI run | Installer SHA-256 | Model-pack manifest SHA-256 | Date | Notes |
|---|---|---|---|---|---|---|
| 0.1.0 | `e730cd552e937149104db6261dd083a7cc78767d` | [37081519723](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/37081519723) | `e48a6602a08b6bfd43834937a713542896e607a290f7a511f5410677e880ac99` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-03 | First build of record. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-03); the hash matches `SHA256SUMS.txt`. Installed on this computer 2026-10-03 (Phase P.1). |
| 0.1.1 | `f9f7642903524d9475a6652d0388fe97ff5d3dab` | [37108950093](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/37108950093) | `4c5b7455861946c96a7e832f68f4da8adb1d9bbe84f497d40cd848f246b04d9d` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-03 | The first-recording fix (plan rounds 35–39). `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-03); the hash matches `SHA256SUMS.txt`; models manifest unchanged from 0.1.0. Task P.3 passed on it (upgrade, rollback, uninstall, reinstall), 2026-10-03. |
| 0.1.2 | `a6a66db1332d7f5757f94af94a159a95810b839f` | [37117373944](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/37117373944) | `c24af1e6aa75781b2799f8850710d7204de9ff9eefb3acdc69a19531243a2dda` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-03 | The Finish-page and Discard fixes (plan rounds 40–43). `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-03); the hash matches `SHA256SUMS.txt`; models manifest unchanged. Installed on this computer 2026-10-04. |
| 0.2.0 | `a8fdd157a5dfa866285abfd1a73b11800111fa57` | [37546310076](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/37546310076) | `1f211f0323eec4a2156c0b18c34c30a6fa50c74a1d27e85a219c32df3f5482ab` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-07 | The pilot build (pilot plan Phases 1–3 and hardening H1–H4, review rounds 6–28): shadow mode, schema v2 for the encounter record, audit row and Past-sessions label, the line editor's Copy and Cut out of clipboard history, lists and drop-downs that refuse Copy. Read "Rolling back below 0.2.0" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-07; source `refs/heads/main` at `a8fdd15`, run 37546310076); the hash matches `SHA256SUMS.txt`; models manifest unchanged, so the existing model pack serves it. CI run 37546301715 green on the same commit. Not yet installed (pilot plan Phase P). |
| 0.3.0 | `a29820e87267668455d91bf6af95e4d1caca4193` | [37748447840](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/37748447840) | `5eb255fb90570666cffca5e916295b87201d86ff321fbbbfc5e2a04c548cd54b` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-08 | Development recordings (development-recordings plan Phases 1–5 and hardening H1–H4, review rounds 8–48): with the patient's written consent a recording's audio is kept encrypted in its Past-sessions entry (the Status-tab setting and the Session tab's second tick), with Delete recording, Export recording (WAV) and the practitioner-run replay tool; schema v3 for the encounter record and audit row; the replay tool and `measure-speakers.py` refuse unless `python.exe` is excluded from Windows crash reporting (re-run `register-native-host.py` once on a developer computer). Read "Rolling back below 0.3.0" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-08; source `refs/heads/main` at `a29820e`, run 37748447840); the hash matches `SHA256SUMS.txt`; models manifest unchanged, so the existing model pack serves it. CI run 37748448162 green on the same commit. Installed on this computer 2026-10-08 (the development-recordings plan's Phase P). |
| 0.3.1 | `1031452b594f1773bfb23b09cc3fa8d14e943e57` | [38162111889](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/38162111889) | `1aa5c51fd383660324e20379ab2cf9f7fd3a1974e005aa2692750eb377920d8a` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-12 | No silent omissions from note routing (note-routing-omissions plan Phases 1–4 and hardening H1–H9, review rounds 4–29): a note line is routed by the practitioner's own cue file first and by the shipped cues only for a line those cues route nowhere; the omission check reads every speaker's lines (sides, numbers, doses, units, negations, medications) and its warning has its own Acknowledge; a flagged line is marked `[flagged]` in the Note tab's chooser with a "Show flagged lines only" tick; a same-speaker sentence the recogniser splits at a comma is carried whole into its cued section (never into a clinician-owned section); the validation harness compares spelling canonically (its measurement only). No schema change; a 0.3.0 reinstall reads everything. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (composer, 2026-10-12; source `refs/heads/main` at `1031452`, run 38162111889); the hash matches `SHA256SUMS.txt`; models manifest unchanged, so the existing model pack serves it. CI run 38161573539 green on the same commit. Validation run 3 (2026-10-12, `e9c1536`, code identical) FAILED as predicted on the five next-patient encounters and met the plan's D12. Installed on this computer 2026-10-12 and smoked the same day (note-routing-omissions plan P.2, PASS). |
| 0.3.2 | `d34f685a1dd32210e3c6260a0dc820f105463945` | [38287760115](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/38287760115) | `25c62b64e288c77a1e44be309edd6ec2c4168382550af5fc1b8b8cb9039b2a24` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-13 | The invented-text guard (invented-text guard plan Phases 1–6 and hardening stages 1–2, review rounds 1–22): Whisper's primer holds vocabulary only (no example sentence, number or routing cue); a short burst over background sound that looks invented is marked "possibly not speech" and its note line carries a `[check: …]` mark that no copy or Cliniko draft carries and "Acknowledge all" never clears; the shipped cue "out of 10" beside "out of ten". Validation run 4 repeated at `6e78c31` met the plan's acceptance (0 suspect segments). Read "Rolling back below 0.3.2" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (source `refs/heads/main` at `d34f685`; composer, 2026-10-13); every hash matches `SHA256SUMS.txt`; models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-10-13 (the invented-text guard plan's P.2: PASS). |
| 0.3.3 | `3da26ee2e618ef2694dc55819b1873f334f006c6` | [39650345676](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/39650345676) | `4dbf1807340e9e7a09be62d694a1848b710f2cef1a13077867b8fedc20d04087` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-22 | The validation pass (validation-pass plan Phases 1–5 and hardening H1–H4, review rounds 5–31): a possible next patient stops the note and raises its own warning, with the chooser's `[after possible next patient]` mark and the clinician's confirmed removal of the transcript's tail (which keeps no audio for that recording); a line opening with a self-correction follows the line it corrects; a patient line holding a listed hedge is marked `[check: unsure]`. Validation run 5 at `1e5707d` (the run of record): FAIL under rule v1 as amended 2026-10-13 (2), 44 passed / 6 failed, exactly as predicted; P.5 stays in shadow by the practitioner's decision (a), 2026-10-22. Read "Rolling back below 0.3.3" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`; `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (source `refs/heads/main` at `3da26ee`; composer, 2026-10-22); every hash matches `SHA256SUMS.txt`; CI green on the same commit; models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-10-22 (the validation-pass plan's P.2: PASS). |
| 0.3.5 | `edb2724a5204366da7d62ae7fea16269db76df1b` | [40606350246](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/40606350246) | `06640d3360900b8ab684317eb94d5a8bafab90f41ce30bb579c107918caeee4a` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-10-28 | Validation run 7 (validation-run7 plan Phases 1–3 and hardening H1–H4, review rounds 1–27). It is the first build to carry 0.3.4's changes, which never had a build of record: the review warning "A line you said is not in the note" with its own Acknowledge, a line joined mid-sentence to a hedged one marked `[check: unsure]`, and the shorter `[next patient?]` mark. Then 0.3.5's own changes: that warning drawn once per line the recogniser split, and the longer closing and greeting lists (30 and 26). Validation run 7 at `c985857` (the run of record) did NOT meet rule v3's gate: the 50 pass; `heldout-4` fails on R1 alone (two misheard facts, each under a review mark). P.5 stays in shadow (decision (a)). Built of record on the practitioner's word after the failed gate, so the install smoke owed for 0.3.4 and 0.3.5 (P.2) can run. `edb2724` is `c985857` plus documents and the plans only. Read "Rolling back below 0.3.5" (and below 0.3.4) before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (source `refs/heads/main` at `edb2724`, run 40606350246; composer, agent shell, 2026-10-28 — re-verify from a normal terminal before installing). Every hash matches `SHA256SUMS.txt`. CI run 40606305700 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-11-04 over 0.3.3, after `gh attestation verify` and `Get-FileHash` were re-run from a normal terminal. The validation-run7 plan's P.2 smoke PASSED; the joined-hedge `[check: unsure]` mark was not exercised live. |
| 0.3.6 | `b130df757d2ab1ebb79255f72930277499ab16d3` | [42686865234](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/42686865234) | `c0cc0d877162e808cd44adb0922ea91b2a0750b624f1dc113a07fffb5ec52e67` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-10 | The note-content-design build (Phases 0, R, C and D, hardening H1–H4, review rounds 4–21). The prose styles write in a governed clinical register: the ratified lexicon, Check 5's fold, and the Pt / patient speaker frame. The local model also suggests a section for a left-out line, by line number only (`[suggested: …]` on the line chooser). Built BEFORE validation run 9 (the note-content-design plan's H5), at run 9's run-of-record commit. `b130df7` is the blind `heldout-6`'s commit `38af5c2` plus one `.gitattributes` line that keeps the rule files LF on a Windows checkout. That line ended CI's red run since `5edcefa`, on the practitioner's decision of 2026-11-10. Read "Rolling back below 0.3.6" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `b130df7`, run 42686865234; composer, agent shell, 2026-11-10). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 42684787019 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer over 0.3.5 by 2026-11-14, after `gh attestation verify` and `Get-FileHash` were re-run from a normal terminal; shadow mode stays on. The plan's P.3 smoke (2026-11-14, two mock consultations): the register, Add clearing a left-out-line warning, Save, a Complete while the suggestion job ran (immediate), Copy refused and the audit CSV's `app_version` / `prompt_version` PASSED; the `[suggested: …]` mark and Save while marks pend were not observed (both mocks ended "No suggestions."; on a short note the job ends before Save is offered). |
| 0.3.7 | `e79be57401b2b49af172e98e463ec09f1d48a6a3` | [44031862110](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/44031862110) | `6ac7747fbdea16a5e0c8c40103ba695a96ec3156e29013a421d2cb72d48136d2` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-17 | The answers-follow-question build (Phases 1, V, M and D, review rounds 1–24). A patient's uncued answer to the confirmed clinician's cue-routed question joins the note beside it as an ordinary quoted line (the answer hop), and the answer to a left-out clinician question is marked `[flagged]` on the line chooser (the reply flag). An improvement measured at the plan's Task 0.6 and reproduced on the built product by its M.1 (0 differences over the seven seen sets), but not gate-capable: shadow mode stays on, and there is no validation run 10. `e79be57` is the hardened commit `4a0081d` plus documents, the plan and two code comments only. Read "Rolling back below 0.3.7" before installing any older build afterwards. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `e79be57`, run 44031862110; composer, agent shell, 2026-11-17). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 44030371305 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer over 0.3.6 on 2026-11-17 (the answers-follow-question plan's P.3), after `gh attestation verify` for the installer and `SHA256SUMS.txt` and the installer's SHA-256 were re-checked from a normal terminal by the practitioner; no model pack was needed; shadow mode stays on. The plan's P.3 smoke (2026-11-17, one mock consultation) PASSED on all four checks: the answer beside its question, the `[flagged]` answer after a left-out question, nothing extra in Copy (Copy and Write refused for the shadow recording) and the audit CSV's `app_version` 0.3.7. |
| 0.4.0 | `b8dac3d6322f541e20eec8cd7c3abed019b768ab` | [44218247601](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/44218247601) | `32e273e42c2a7d43023e51a1369ed373b6a8408362d63743cfbac360c4504e72` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-18 | The UI refresh (ui-refresh plan Phases 1–5, S and M, hardening H1–H4 and M.5, review rounds 4–56), on top of 0.3.7 (Phase M merged `main`'s 0.3.4–0.3.7 into it). Presentation only: a navigation rail (Record, Review, Past sessions, Recovery and the Settings gear), a header strip, one Review screen in place of the Transcript and Note tabs, a light and a dark theme that follow Windows, and the app's own taskbar identity. No store, record, setting file, consent text, model or Cliniko call changes. Read "Rolling back below 0.4.0" before installing any older build afterwards. `b8dac3d` is the live-smoked `6da43b9` (the ui-refresh plan's M.6, PASS on all eight steps) plus the plan and `AGENTS.md` only. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `b8dac3d`, run 44218247601; composer, agent shell, 2026-11-18). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 44208237935 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-11-18 over 0.3.7 (the ui-refresh plan's decision 0.3 and P.1; re-verified from a normal terminal; shadow mode on). |
| 0.4.2 | `2fbb0521a3fde153ce48c72098274bb2e6427193` | [45377119380](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/45377119380) | `d7b707cfb660213cad50946c9c9e65df89724d0f8a3f7d67bd7c8c51d6aeb67f` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-24 | The stronger-voice build (stronger-voice plan Phases 0, 1, 2, 4 and 5, hardening H1–H4, review rounds 10–36), on top of 0.4.0. A guided six-part voice enrolment on the Practitioner screen (still one saved voice vector, no schema change), and the recovery mark: once the practitioner's voice has matched at the unchanged 0.50 pass mark, a segment scoring from 0.35 up to 0.50 is labelled theirs too. The guided card's passage is in larger text (the held live smoke, 2026-11-24). Read "Rolling back below 0.4.2" before installing any older build afterwards. `2fbb052` is the live-smoked `24415e4` plus the plan only; `git diff 4c29283 2fbb052` (Task 4.1's verified commit) holds outside documents and tests only version lines, comments and docstrings, two display strings and the theme's reading size, so no measurement was repeated (the plan's Task P.1). `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `2fbb052`, run 45377119380; composer, agent shell, 2026-11-24). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 45377108062 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Re-record the voice with the guided flow after installing (the plan's Task P.3). |
| 0.4.3 | `ee4ae605fd2fcdd19e15e85afa20f1326ad76ef1` | [46083359087](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/46083359087) | `f916e44f4032a2638c03956a9aaf76d470e3f67383d8db6220e00f5db57c061a` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-28 | The capture-overflow build (capture-overflow plan Phases 0–3, hardening H1–H4, review rounds 7–9), on top of 0.4.2. A recording's microphone stream on MME is opened with a 2.5 s input buffer (one retry with the default if PortAudio refuses it), so a held-up callback of up to about 2.5 s no longer ends the recording; dropped frames beyond that still stop it with its message and the audio kept for recovery. The level meter and the voice enrolment keep the default buffer; the device lists show MME entries only; content-free `capture_stream` log lines and `duration_ms` on `capture_failure`. Nothing at rest changes shape, so rolling back to 0.4.2 needs only that every recording is finished or discarded first, then the extension reloaded and Chrome restarted (no "Rolling back below 0.4.3" section, the plan's D9). `ee4ae60` is `3ad0a11` (the full suite after review round 8: 11343 passed / 9 skipped) plus the stall script's docstring command and its pin. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `ee4ae60`, run 46083359087; agent shell, 2026-11-28). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 46083358558 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-11-28 over 0.4.2 after the practitioner's re-verify from a normal terminal (the capture-overflow plan's P.2), shadow mode on. |
| 0.5.0 | `aef738ed8ee2171cf0c85e7fb8195f685f0c2a27` | [46203777398](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/46203777398) | `936ccc9f750e0165aeea26d2986958b160ee0bfd6bbe14510260e3289d7ee803` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-11-29 | The Past-sessions backup build (past-sessions-backup plan Phases 0-4, hardening H1-H4, review rounds 18-42), built on its own branch from 0.4.2 and merged on top of 0.4.3 (`aef738e`, the merge commit; desktop 11829 passed / 10 skipped, ruff and mypy clean, extension 313 passed on the merged tree). Back up..., Open a backup..., Restore and Set aside sessions that cannot be opened... on the Past sessions page; nothing at rest changes shape (see "Rolling back below 0.5.0"). The installer-build step passed, so the frozen self-check passed, Argon2id included (code 3; the plan's Task 1.7). `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `aef738e`, run 46203777398; agent shell, 2026-11-29). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 46127915148 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Not installed: the install (the plan's P.1) waits for the stronger-voice plan's tenth Task 9.1 consultation. [2026-12-01] Never installed on its own: 0.5.1, which carries it, was installed instead (the re-render plan's P.3). |
| 0.5.1 | `bb004f3115a0b0d12f57626841474174bf7a23c1` | [46483457658](https://github.com/eliemokbel3-hub/Recording-clinic-software/actions/runs/46483457658) | `4dcd92912002f33e9b6fa28955ac2358db592ba1ef93475709a9bc524573602c` | `10a834937fe8c783d3e387dcdb4c2b74c3c290db97c626e38be4deba3fa9930a` | 2026-12-01 | The re-render build (rerender plan Phases 1–3, hardening H1–H4, review rounds 6–19), on top of 0.5.0. The Past sessions page's "Try another style" group: Re-render (the saved note in any of the four writing styles) and Re-run recording (a kept recording through today's transcription and note composition), both on screen only; nothing at rest changes shape (see "Rolling back below 0.5.1"). `bb004f3` is the live-smoked `66965c2` (the plan's P.1, PASS 2026-12-01) plus the plan, `AGENTS.md`, the CHANGELOG and the two approved practice-document lines only. `BUILD-INFO.txt` says `tree=clean`. `gh attestation verify` passed for the installer and `SHA256SUMS.txt` (exit 0; source `refs/heads/main` at `bb004f3`, run 46483457658; agent shell, 2026-12-01). Re-verify from a normal terminal before installing. Every hash matches `SHA256SUMS.txt`. CI run 46483442521 green on the same commit. Models manifest unchanged, so the existing model pack serves it. Installed on this computer 2026-12-01 over 0.4.3 after the practitioner's re-verify from a normal terminal (the plan's P.3, on the practitioner's "Install now", which waived 0.5.0's tenth-consultation condition), shadow mode on. |

- **Version**: the `AppVersion` the installer shows; it comes from `desktop/pyproject.toml`.
- **Commit**: the full commit the run built. The run's `BUILD-INFO.txt` names it too, and must say `tree=clean`; a build that says `DIRTY` or `unknown` is never recorded here.
- **CI run**: the run's link.
- **Installer SHA-256**: the `.exe` line of the run's `SHA256SUMS.txt`.
- **Model-pack manifest SHA-256**: the `models-manifest.json` line of the same file. Its first 8 characters name the model pack folder (`ClinikoScribe-models-<first 8>`) that goes beside `setup.exe`.

## Verifying a download

From a normal PowerShell, in the folder holding the downloaded `setup.exe` and
`SHA256SUMS.txt`:

1. Check GitHub's provenance attestation (needs the GitHub CLI, signed in):

   ```powershell
   gh attestation verify .\ClinikoScribe-<version>-setup.exe --repo eliemokbel3-hub/Recording-clinic-software --signer-workflow eliemokbel3-hub/Recording-clinic-software/.github/workflows/release.yml --source-ref refs/heads/main
   ```

   It must report that the attestation is verified. The two extra options make
   the check itself refuse an attestation from any other workflow, or from a run
   of any branch but `main`, so you do not have to read that from the output.

2. Check the file's SHA-256 against the run's list and this table:

   ```powershell
   Get-FileHash .\ClinikoScribe-<version>-setup.exe -Algorithm SHA256
   ```

   The hash must equal the `.exe` line of `SHA256SUMS.txt` and this table's row.
   `Get-FileHash` prints it in capitals and `SHA256SUMS.txt` in small letters:
   compare the letters and digits, ignoring capitals.

If either check fails, do not run the installer.

GitHub can attest a build only for a public repository, or a private one on
GitHub Enterprise Cloud. This repository was checked public on 2026-10-03, so
attestation is available; it stays so only while the repository stays public
(or moves to Enterprise Cloud). The installation plan's Task 3.6 step 0
checked it before the first run; check it again before a release run whenever
the repository's visibility may have changed. If no attestation can be made, the first
check above can never pass, and the build of record needs a decision — never an
install without that check.

## Rolling back below 0.5.1

0.5.1 (the re-render build: the "Try another style" group on the Past
sessions page — Re-render, the saved note in another writing style, and
Re-run recording, a kept recording through today's transcription and note
composition, both on screen only; on top of 0.5.0;
`.cursor/plans/plan-rerender.md`) is not yet a build of record (that plan's
Task P.2). This section applies from that build on.

**Nothing at rest changes shape, and nothing new is kept** (that plan's Schema
/ Data Changes and D6). 0.5.1 adds no persisted field, no schema version, no
setting and no file in the data folder; a comparison writes no audit row, no
Past-sessions change and no log text, and the audit row's `app_version` reads
`0.5.1`. Everything 0.5.1 writes, 0.5.0 reads. So the only step before
installing 0.5.0 again is the pilot's own rule: finish or discard every
recording first (a comparison running at that moment is stopped by closing
the window, which waits for it). Then reload the extension in
`chrome://extensions` (the 0.5.0 installer puts back its own extension) and
fully restart Chrome. The model pack is unchanged.

**The one leftover an older build does not remove.** A Re-run copies the kept
recording into a temporary folder `scribe-rerun-<random>` in this Windows
user's temp folder (`%TEMP%`), encrypted under a key held only in memory, and
tries to remove it when the job ends; a folder that teardown could not remove,
or that a crash or power cut left behind, is removed by a later start of 0.5.1
(a start that cannot remove it counts it in the log and leaves it for the
next). An older build never looks for these folders.
What one holds is ciphertext whose key never touched the disk, so nothing can
open it; delete any `scribe-rerun-*` folder in `%TEMP%` by hand after the
rollback if one is there.

**What an older build shows differently.** The opened Past-sessions entry has
no "Try another style" group: the saved note shows only in the style it was
saved in, and a kept recording cannot be run again in the app (the
developer-build replay tool, which prints numbers only, is unchanged).

Rolling back further also applies each older section below, in turn.

## Rolling back below 0.5.0

0.5.0 (the Past-sessions backup build: Back up..., Open a backup..., Restore
and Set aside sessions that cannot be opened... on the Past sessions page;
`.cursor/plans/plan-past-sessions-backup.md`) was built on a branch from 0.4.2
and was merged on top of 0.4.3 on 2026-11-28. It is a build of record at
`aef738e` since 2026-11-29 (that plan's H5; the table above). This section
applies from that build on.

**Nothing at rest changes shape** (that plan's Schema / Data Changes and
D13). The audit row stays schema v3 and every store keeps the shape 0.4.3 and
0.4.2 read; the audit row's `app_version` reads `0.5.0`. What 0.5.0 adds, and
what an older build does with it:

- `config\backup.json` (the last backup's date and folder): ignored.
- A backup file (`ClinikoScribe-backup-<date>[-n].csbk`, on the drive the
  practitioner chose, outside the data folder): an older build has no reader
  for it. Keep it; only 0.5.0 or later can open it.
- A session that Restore added: an ordinary Past-sessions entry (this login's
  key, the same files), read as any entry.
- A set-aside folder (`past_sessions.unreadable-<stamp>-<8 hex>\`, beside the
  archive): an older build opens nothing beside the archive (only its start-up
  walk marks those folders not content-indexed, as 0.5.0's does, opening no
  file), so the sessions in it stay set aside and unread, as on 0.5.0.
- An audit row that Restore wrote: read as before.

Kept recordings are deleted exactly as before (0.5.0 never backs one up, and
never backs up or sets aside a session that still holds one), so no rollback
step concerns them. So the only step before installing the older build again
is the pilot's own rule: finish or discard every recording first. Then reload
the extension in `chrome://extensions` (the older installer puts back its own
extension) and fully restart Chrome. The model pack is unchanged.

**What an older build shows differently.** (1) The Past sessions page has no
Backup group (no Back up..., Open a backup... or Set aside) and no reminder
line about the last backup. (2) Its deletion messages ("Its notes and
transcript cannot be recovered", "its key was destroyed") and its retention
warning ("makes no backup of its own") describe Past sessions on this computer
only: a backup made on 0.5.0 may still hold a session deleted afterwards, and
the downtime procedure's rule for older backups still governs those files.

Rolling back further also applies each older section below, in turn.

## Rolling back below 0.4.2

0.4.2 (the stronger-voice build: the guided six-part voice enrolment, and the
recovery mark — once the practitioner's voice has matched at the unchanged
pass mark, a segment scoring from 0.35 up to 0.50 is labelled theirs too; on
top of 0.4.0) was built of record on 2026-11-24 (the stronger-voice plan's
Task P.1; the table above). This section applies from that build on. 0.4.1 is not skipped by
mistake: it stays reserved for the UI refresh's Phase 6
(`.cursor/plans/plan-ui-refresh.md`).

**Nothing at rest changes shape** (that plan's Schema / Data Changes). 0.4.2
adds no persisted field, no schema version, no setting and no file in the data
folder. A profile recorded by the guided enrolment is an ordinary one-vector
`voice.enc` (schema 1), which 0.4.0 reads and uses; a profile recorded by 0.4.0
works on 0.4.2 until the practitioner records again. A transcript made on
0.4.2 carries the same three attribution fields with the same meaning (with a
direct match, the similarity is the mean of the direct matches; with none, it
is the mean of the cluster the unchanged fallback confirmed, as on 0.4.0); only
more of its segments may carry the practitioner's label. `encounter.enc`, `note.enc`, `generated.enc`,
`saved-provenance.enc`, `write.enc`, the audit row and every Past-sessions
entry keep the shape 0.4.0 reads; the audit row's `app_version` reads `0.4.2`.
So the only step before installing 0.4.0 again is the pilot's own rule:
finish or discard every recording first. Then reload the extension in
`chrome://extensions` (the 0.4.0 installer puts back its own extension) and
fully restart Chrome. The model pack is unchanged.

**If the guided profile itself is the suspected fault, rolling back is not
enough.** 0.4.0 keeps using the profile the guided enrolment saved. Record a
new profile on 0.4.0 (Settings → Practitioner, "Re-record my voice": its own
30-second read-aloud replaces the stored one; no second copy is kept), and
repeat the mock consultation before any scoring (the stronger-voice plan's
Config / Environment / Deployment Impact and Task P.3).

**What an older build shows differently.** (1) 0.4.0's Practitioner tab
records one 30-second read-aloud, with no parts, no redo and no strength
line. (2) Where the practitioner's voice matched directly, 0.4.0 labels only
the segments at or above 0.50 as theirs (with no direct match, both builds use
the same fallback: two clusters, the one scoring higher labelled theirs), so a
transcript it makes, or makes again, can label fewer lines as theirs than
0.4.2 would on the same recording; a transcript made on 0.4.2 opens on 0.4.0
with its labels as stored. (3) The Review screen's note that a line was not
learned reads 0.4.0's wording ("this line is not attributed to you - only
your own lines are learned"), though 0.4.0's learners test the same speaker
label.

## Rolling back below 0.4.0

0.4.0 (the UI refresh: the navigation rail, the header strip, the Review
screen and the light and dark theme, on top of 0.3.7) was built of record on
2026-11-18 (the ui-refresh plan's H5; the table above). This section applies
from that build on.

**Nothing at rest changes shape** (that plan's D9 and D10). 0.4.0 adds no
persisted field, no schema version, no setting and no file in the data
folder: `encounter.enc`, `note.enc`, `generated.enc`, `saved-provenance.enc`,
`write.enc`, the audit row and every Past-sessions entry keep the shape 0.3.7
reads; the audit row's `app_version` reads `0.4.0`. The theme follows
Windows' setting and stores nothing; the taskbar identity is declared by the
running app and by the installer's Start-menu shortcut, never in the data
folder. So the only step before installing 0.3.7 again is the pilot's own
rule: finish or discard every recording first. Then reload the extension in
`chrome://extensions` (the 0.3.7 installer puts back its own extension) and
fully restart Chrome. The model pack is unchanged.

**What an older build shows differently.** (1) 0.3.7 shows its tabs (Session,
Transcript, Note, Recovery, Past sessions and the four settings tabs) in place
of the rail, the Settings gear and the Review screen, in the default Windows
look with no dark scheme. (2) The Chrome side panel's hotkey line names the
Session tab again. (3) A Clinic Scribe taskbar pin made under 0.4.0 no longer
joins 0.3.7's running window, and one made under 0.3.7 does not join 0.4.0's:
unpin it and pin it again from the Start menu after each change.

## Rolling back below 0.3.7

0.3.7 (the answers-follow-question build: a patient's uncued answer placed
with the confirmed clinician's question, and the answer to a left-out question
flagged) was built of record on 2026-11-17 (that plan's Task F.3; the table
above) and installed on this computer on 2026-11-17 (that plan's P.3). This section applies from
that build on.

**Nothing at rest changes shape, and there is no data step** (that plan's D3).
0.3.7 adds no persisted field, no schema version, no setting and no file in
the data folder: a joined answer is an ordinary quoted transcript line, with
the same assertion kind and id shape as any line the app placed, the note's
provider name is unchanged, and the reply flag is worked out on screen and
never stored. `encounter.enc`, `note.enc`, `generated.enc`,
`saved-provenance.enc`, `write.enc`, the audit row and every Past-sessions
entry keep the shape 0.3.6 reads; the audit row's `app_version` reads
`0.3.7`. So no recording needs finishing first for 0.3.7's sake, and the model
pack is unchanged (no model was added).

**What an older build shows differently.** (1) A note generated on 0.3.7 that
holds a joined answer opens on 0.3.6 with that line as an ordinary quoted
line, kept; a note 0.3.6 generates, or generates again, leaves such an answer
out, as before. (2) 0.3.6 flags no answer: its count line and its "A line you
said is not in the note" hint read 0.3.6's wording, without the answer
clause. (3) The validation harness at 0.3.6 has no reply credit, so its
reports read as before the metric amendment of 2026-11-17
(`docs/testing/validation-harness.md`).

## Rolling back below 0.3.6

0.3.6 (the note-content-design build: the prose styles' clinical register and
the section suggestions) was built of record on 2026-11-10, before validation
run 9 (that plan's Task H5; the table above), and installed on this computer
by 2026-11-14 (that plan's P.3). This section applies from that build on.

**Nothing at rest changes shape** (that plan's D3 and D12). 0.3.6 adds no
persisted field, no schema version, no key in `practitioner_settings.json`
and no file in the data folder: `encounter.enc`, `note.enc` with its prose
renderings, `generated.enc`, `saved-provenance.enc`, `write.enc`, the audit
row and every Past-sessions entry keep the shape 0.3.5 reads. The clinical
lexicon (`clinical_equivalents.json`) is package data inside the install
folder, never in the data folder, so it goes with the build. The audit row's
`prompt_version` reads `narrative-v7` where 0.3.5 wrote `narrative-v2`; 0.3.5
reads any such version token. So no recording needs finishing first for
0.3.6's sake, and the model pack is unchanged (no model was added).

**What an older build shows differently.** (1) A note saved under a prose
style on 0.3.6 binds each section's prose to its lines AND to whether the
section holds a line someone other than the confirmed clinician said (the
speaker frame's flag, folded into the section's digest). 0.3.5 does not know
that second part, so for each section of such a note that holds another
voice's line it finds the prose stale and shows that section as Clean
clinical — its confirmed lines, unchanged — in Past sessions and in "Copy
saved note"; a section holding only the clinician's own lines shows its prose
as saved, shorthand included. Nothing is lost: the confirmed lines are the
note. The same happens the other way after an upgrade: a note saved in a
prose style on 0.3.5 shows such a section as Clean clinical on 0.3.6. (2)
0.3.5 makes no section suggestions: a left-out line is flagged as before, and
the tick reads "Show flagged lines only". (3) A note 0.3.5 generates, or
renders again, uses its own prompt and its own Check 5, with no shorthand and
no "Pt reports" frame.

## Rolling back below 0.3.5

0.3.5 (the validation-run7 build) was built of record on 2026-10-28, after
validation run 7 (validation-run7 plan H5; the table above), and installed on
this computer on 2026-11-04 (that plan's P.2). It is the first build
to carry 0.3.4's changes, so going back from it to 0.3.3 is a rollback below
0.3.4 too: **"Rolling back below 0.3.4" (below) applies from this build on**,
and below 0.3.3 the rules after it as well.

0.3.5 itself adds nothing new on disk. It writes the same review warning 0.3.4
introduced, "A line you said is not in the note", with the same fields — only
less often: once per line you said that the recogniser split into pieces,
each but the last ending mid-sentence, where 0.3.4 wrote one per piece
(validation-run7 plan D1).
So an older build reads those notes exactly as "Rolling back below 0.3.4"
says: 0.3.3 shows each warning as "A review warning from a newer version of the
app" and keeps its place in the transcript (it reads the code it does not
know as `unknown_review_warning`, which the validation-run6 plan's Task 1.3
pins — that pin is the rollback control, so no two-version install is
smoked). A note the older build generates again is checked by its own rules.

**The closing and greeting lists go back too.** 0.3.5's lists are longer (30
closings and 26 greetings, from 14 and 12; the dated commit of 2026-10-26,
validation-run7 plan D2). On 0.3.3 a note generated, or generated again, may
include lines after a next patient's arrival that 0.3.5 would hold back,
wherever the goodbye or the greeting is one only 0.3.5's lists know, and where
both lists find a next patient the older ones may stop the note at a different
line (the threat model's NEXT PATIENT residues (a) and (c)) — check the end
of every transcript, as the clinician review guide says — and the live
warning that a new consultation may have started fires on fewer pairs again.
A note already saved keeps the warnings it was saved with.

Nothing else changes, so no recording needs finishing first for 0.3.5's sake.

## Rolling back below 0.3.4

0.3.4 has no build of record: after validation run 6 did not meet its gate,
the practitioner chose on 2026-10-25 to wait for 0.3.5 (validation-run6 plan
H5 and P.2), so 0.3.3 stayed installed. Its changes ship first in 0.3.5 (built
of record 2026-10-28, installed on this computer 2026-11-04), and this section
applies from that build on.

From 0.3.4 (the validation-run6 build) one thing can be new: **a saved note
can carry a new kind of review warning**, "A line you said is not in the
note" — one per whole line you said that the note left out. 0.3.3 (and 0.3.2)
show each as "A review warning from a newer version of the app" (below), all
of them in that one row with their count, and keep each warning's place in the
transcript; that build's "Acknowledge all review warnings" clears the row. So
on the older build such a line no longer needs its own Acknowledge — the
separate click is lost — but no warning is dropped (validation-run6 plan
Task 1.3 pins it). A note the older build generates, or generates again, is
checked by its own rules: no such warning, and a line joined mid-sentence to a
hedged one is not marked `[check: unsure]`.

Nothing else changes on disk (the `[next patient?]` mark is on screen only), so
no recording needs finishing first for 0.3.4's sake. Below 0.3.3, the rules
that follow apply as well.

## Rolling back below 0.3.3

From 0.3.3 (the validation-pass build) two things can be new:

- **A saved note can carry two new kinds of review warning**: "The note
  stops where a new patient may have arrived" and "A quoted line says the
  speaker was unsure". 0.3.2 shows each as "A review warning from a newer
  version of the app" (below), which its "Acknowledge all review warnings"
  clears, and the saved note's lines show no `[check: unsure]` mark there.
  Below 0.3.2 such a note is refused, as "Rolling back below 0.3.2" says.
- **A recording you removed lines from** ("Remove lines N-end from this
  recording..." on the Transcript tab): its transcript is an ordinary, shorter
  transcript — the removal adds nothing an older build cannot read (a word
  marked possibly not speech is still refused below 0.3.2, as "Rolling back
  below 0.3.2" says). But its folder also holds the marker that
  stops its audio from being kept, and a build older than 0.3.3 does not know
  it: if the patient consented to the recording being kept for development, a
  Complete on the older build KEEPS its audio in the Past-sessions entry — the
  removed lines' speech included.

**The rule: before installing any build older than 0.3.3, finish (Complete)
or Discard every recording you removed lines from** — none may be left on the
Recovery tab or in the Unreviewed list. Nothing enforces this
(validation-pass plan D11; threat model, "Kept recordings", residue (20)). A
Past-sessions entry already written kept no audio and is unaffected. Below
0.3.2, the rules that follow apply as well.

## Rolling back below 0.3.2

From 0.3.2 (the invented-text guard build) two stored shapes can be new, and a
build older than 0.3.2 (0.3.1 or earlier) refuses to read a file holding
either:

- **A transcript holding a word marked "possibly not speech"** (a transcript
  with no such word is byte-identical to 0.3.1's and reads unchanged).
- **A saved note holding a line mark**: a quoted line with a number, or with
  a word marked "possibly not speech", carries a review warning of a kind
  older builds do not know. Most notes quote a number, so **most notes saved
  on 0.3.2 carry one**; a note with neither reads unchanged.

The note as first generated, which Past sessions also keeps, is not one of
them: it is kept as the text the review showed, so an older build reads it —
`[check: …]` marks and all — whenever the entry's transcript and saved note
are readable to it.

A build older than 0.3.2 does this with them:

- **An Unreviewed recording**: "Open for review" refuses it — "its transcript
  could not be read" for such a transcript, or, for such a saved note, "its
  saved note could not be verified against the transcript … discard the session
  or contact support". **Do not discard it**: reinstall 0.3.2 and it opens as
  before. The usual 24-hour expiry still applies to it, so reinstall the same
  day.
- **A Past-sessions entry with such a transcript or saved note**: its row
  still lists the date and name, but the whole entry cannot be opened — the
  tab says it "cannot be read on this Windows account" (the Windows account is
  not the cause) and shows no transcript, no saved or generated note and no
  Copy saved note. **Delete now still works on
  it: do not press it** — reinstall 0.3.2 and the entry reads as before. On
  0.3.0 or 0.3.1, a kept recording in such an entry can still be deleted
  (Delete recording) or exported: neither reads the transcript or the notes
  (below 0.3.0, "Rolling back below 0.3.0" applies).
- **The kept-recordings replay tool** reports such an entry as an error
  (`[error] <session id>: …`) and goes on to the next.
- **A recording that crashed before it had a transcript** is transcribed by the
  older build in its own shape, with no guard.

**The rule: before installing any build older than 0.3.2, finish (Complete)
or Discard every recording** — nothing on the Recovery tab and nothing in the
Unreviewed list. Nothing enforces this (invented-text guard plan D9). Entries
already in Past sessions cannot be made readable to the older build; leave
them, and reinstall 0.3.2 or later to read them. Below 0.3.0, the rules that
follow apply as well.

0.3.2 also reads a NEWER build's notes: a review warning of a kind it does not
know is shown as "A review warning from a newer version of the app" and is
acknowledged like any other review group, so a later rollback to 0.3.2 can
open them. A warning of an unknown kind that would block saving is still
refused.

## Rolling back below 0.3.0

From 0.3.0 (the development-recordings build) a recording the patient
consented in writing to keep for developing the program keeps its audio,
encrypted, in its Past-sessions entry (`audio.enc` beside `audio-key.enc`),
and the encounter record and the audit row are schema v3. A build older than
0.3.0 (0.2.0) reads 0.3.0's data as follows:

- **A kept recording's Past-sessions entry**: 0.2.0 opens its transcript and
  notes as usual and simply does not show the recording (it ignores the two
  files). Its **Delete now**, and its retention expiry, still destroy the
  recording too, because the recording's key is wrapped under the entry's key.
  A kept recording therefore cannot be deleted ALONE on 0.2.0 — a patient's
  withdrawal needs Delete recording, so install 0.3.0 or later again to honour
  it the same day. Never use Delete now for a withdrawal: it is only for a
  recording made in error, and it would also delete the transcript and notes,
  which are kept as health information.
- **An unfinished recording started on 0.3.0** (its `encounter.enc` is v3):
  0.2.0 cannot read the record, so it opens the session through Recovery as
  UNLINKED and SHADOW, and refuses it from the Unreviewed list
  (`consent_unavailable`). A 0.2.0 Complete keeps no audio.
- **The audit record**: a v3 row is NEWER to 0.2.0 — kept byte for byte, its
  updates fail (counted on the Past sessions tab) and it is OMITTED from 0.2.0's
  CSV, so a 0.2.0 Complete of a 0.3.0-started session is not recorded in that
  row. And EVERY row 0.3.0 has updated is v3, not only the rows of
  0.3.0-started sessions: an update re-writes the row it read, upgraded — a
  write, a Discard, a Complete, Delete now, an expiry or the start-up repair of a
  0.2.0-started session — so 0.2.0 also omits those rows from its CSV and fails
  its own later updates of them.
- **The files 0.2.0 ignores**: `config\development.json` (the "Keep recordings
  for development" setting), and the export ledger `past_sessions\exports.enc`
  with its key `past_sessions\exports-key.dpapi` — so 0.2.0 never resolves an
  export that was interrupted (a `<session id>.wav.part` file, the recording
  unencrypted, left in the folder it was being exported to).

**The rule: before installing any build older than 0.3.0, take TWO steps.**

1. **Finish (Complete) or Discard every recording** — nothing on the Recovery
   tab and nothing in the Unreviewed list.
2. **Start 0.3.0 once more and let it open** — its start-up removes any
   interrupted export's partial file without comment, and names on the Past
   sessions tab any it could not remove (delete that one by hand) — **then close
   it.** Then, **always** — whatever the tab said, and also when 0.3.0 cannot
   run — look in every folder you have ever exported a recording to (attach
   any external drive you exported to first) for a `<session id>.wav.part`
   file, delete it by hand, then empty the Recycle Bin. The start-up cannot
   find every one: a partial file on a drive that was unplugged at an earlier
   start, or listed in a record of exports that was later started again, is
   forgotten by the app but still on that drive.

Finishing the recordings alone does not satisfy the rule. Nothing enforces it
(development-recordings plan D14; threat model, "Kept recordings"). Below
0.2.0, the rule that follows applies as well. Installing 0.3.0 or later again
reads everything as before, the kept recordings included.

## Rolling back below 0.2.0

From 0.2.0 (the pilot build) the app records each recording's mode — normal or
shadow — in its encounter record, its audit row and its Past-sessions label, as
schema v2. A build older than 0.2.0 cannot read those v2 files as they are
meant: it treats an unfinished recording's encounter record as unavailable, so
a SHADOW recording awaiting recovery opens as an unlinked recording whose note
CAN be copied, and it cannot open an Unreviewed recording made on 0.2.0; it
lists a 0.2.0 Past-sessions entry as unreadable, and keeps 0.2.0 audit rows
untouched without updating them.

**The rule: before installing any build older than 0.2.0, finish (Complete) or
Discard every recording** — nothing on the Recovery tab and nothing in the
Unreviewed list. Nothing enforces this (pilot plan Accepted Assumptions; threat
model, "The pilot"). Installing 0.2.0 or later again reads everything as before.
