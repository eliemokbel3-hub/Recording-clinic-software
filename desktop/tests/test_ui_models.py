"""Step 10: GUI-free view-logic tests (ui.models) — no Qt required."""

from __future__ import annotations

import dataclasses
import inspect
import json
import re
import sys
import time
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from fixtures.joined_runs import (
    CLINICIAN,
    SPLIT_CASES,
    SplitCase,
    clinician_line_anchors_v034,
    every_small_tail,
    flagged_v034,
    quoted_note,
    split_document,
)
from scribe_desktop import install_layout
from scribe_desktop.language_model import LanguageModelError, MockLanguageModel
from scribe_desktop.note import (
    CANONICAL_SECTION_KEYS,
    CLINICIAN_OWNED_SECTIONS,
    ConfirmationDecision,
    ExtractiveNoteProvider,
    GeneratedSection,
    NoteAssertion,
    NoteModelProvider,
    NoteRequest,
    NoteSpan,
    NoteUtterance,
    admissible_sections,
    compose_draft,
    digest_bytes,
    manual_assertion_id,
    reconstruct_span_text,
    text_digest,
    whole_utterance_assertion,
)
from scribe_desktop.note_config import (
    SECTION_CUES_FILENAME,
    AutofillRule,
    NoteConfig,
    load_note_config,
)
from scribe_desktop.note_suggest import SuggestionInput, SuggestionStageResult
from scribe_desktop.secure_storage import SessionCrypto
from scribe_desktop.session import SessionState
from scribe_desktop.session_store import (
    AUDIO_FILENAME,
    ENCOUNTER_FILENAME,
    KEY_FILENAME,
    NOTE_FILENAME,
    TRANSCRIPT_FILENAME,
    SessionChunkStore,
)
from scribe_desktop.speech import SAMPLE_RATE
from scribe_desktop.transcription import (
    SPEAKER_1,
    SPEAKER_2,
    TranscriptDocument,
    TranscriptSegment,
    TranscriptWord,
    write_transcript,
)
from scribe_desktop.ui import models

windows_only = pytest.mark.skipif(sys.platform != "win32", reason="DPAPI is Windows-only")


def _word(text: str, *, uncertain: bool = False) -> TranscriptWord:
    return TranscriptWord(
        word_text=text,
        start_seconds=0.0,
        end_seconds=0.5,
        probability=0.9,
        uncertain=uncertain,
    )


def _document(segments: tuple[TranscriptSegment, ...]) -> TranscriptDocument:
    return TranscriptDocument(
        session_id=uuid.uuid4().hex,
        created_at=datetime.now(UTC),
        model_name="small",
        sample_rate=16_000,
        transcript_segments=segments,
    )


class TestControlsForState:
    def test_idle_offers_only_start(self) -> None:
        controls = models.controls_for_state(SessionState.IDLE)
        assert controls == models.ControlSet(start=True)

    def test_recording_offers_pause_finish_discard(self) -> None:
        controls = models.controls_for_state(SessionState.RECORDING)
        assert controls == models.ControlSet(pause=True, finish=True, discard=True)

    def test_paused_offers_resume_finish_discard(self) -> None:
        controls = models.controls_for_state(SessionState.PAUSED)
        assert controls == models.ControlSet(resume=True, finish=True, discard=True)

    def test_processing_disables_all_and_queued_offers_only_the_next_start(self) -> None:
        # PROCESSING: a transcribe run owns the session (PR-HIGH-006);
        # QUEUED: Complete/Discard live on the transcript view, and Start for
        # the next patient retires this session to the Unreviewed section
        # (Cliniko workflow safeguards plan D6, Task 5.3).
        assert models.controls_for_state(SessionState.PROCESSING) == models.ControlSet()
        assert models.controls_for_state(SessionState.QUEUED) == models.ControlSet(start=True)

    def test_failed_offers_only_discard(self) -> None:
        assert models.controls_for_state(SessionState.FAILED) == models.ControlSet(discard=True)

    def test_terminal_states_offer_start(self) -> None:
        for state in (SessionState.WRITTEN, SessionState.DISCARDED, SessionState.EXPIRED):
            assert models.controls_for_state(state) == models.ControlSet(start=True)

    def test_every_state_has_an_entry(self) -> None:
        for state in SessionState:
            models.controls_for_state(state)  # KeyError would fail the test


class TestFormatTranscript:
    def test_speaker_labels_and_uncertainty_marks_visible(self) -> None:
        document = _document(
            (
                TranscriptSegment(
                    start_seconds=0.0,
                    end_seconds=61.0,
                    speaker="speaker_1",
                    transcript_words=(
                        _word("Hello"),
                        _word("Margaret", uncertain=True),
                    ),
                ),
                TranscriptSegment(
                    start_seconds=62.0,
                    end_seconds=65.0,
                    speaker="speaker_2",
                    transcript_words=(_word("Yes"),),
                ),
            )
        )
        text = models.format_transcript_text(document)
        lines = text.splitlines()
        assert lines[0] == "[00:00-01:01] speaker_1: Hello [Margaret?]"
        assert lines[1] == "[01:02-01:05] speaker_2: Yes"

    def test_empty_document_renders_placeholder(self) -> None:
        assert models.format_transcript_text(_document(())) == "(no speech detected)"

    def test_format_live_segments_matches_the_document_rendering_minus_speakers(
        self,
    ) -> None:
        """Note-learning plan Task 1.4: the live view shares the span and
        [word?] rendering with the final document (one private helper each)
        and differs ONLY by dropping the speaker label."""
        segments = (
            TranscriptSegment(
                start_seconds=0.0,
                end_seconds=61.0,
                speaker="speaker_1",
                transcript_words=(
                    _word("Hello"),
                    _word("Margaret", uncertain=True),
                ),
            ),
            TranscriptSegment(
                start_seconds=62.0,
                end_seconds=65.0,
                speaker="speaker_1",
                transcript_words=(_word("Yes"),),
            ),
        )
        document_lines = models.format_transcript_text(_document(segments)).splitlines()
        live_lines = models.format_live_segments(segments)
        assert live_lines == [line.replace(" speaker_1:", "") for line in document_lines]
        assert live_lines[0] == "[00:00-01:01] Hello [Margaret?]"
        # The shared helpers left the document rendering byte-identical.
        assert models.format_transcript_text(_document(())) == "(no speech detected)"

    def test_timestamp_formatting(self) -> None:
        assert models.format_timestamp(0.0) == "00:00"
        assert models.format_timestamp(59.9) == "00:59"
        assert models.format_timestamp(600.0) == "10:00"
        assert models.format_timestamp(-1.0) == "00:00"


def _suspect(text: str, *, uncertain: bool = False) -> TranscriptWord:
    return _word(text, uncertain=uncertain).model_copy(update={"suspect": True})


class TestSuspectPrefix:
    """Invented-text guard D4 (Task 2.1): a segment holding a ``suspect`` word
    is quoted with ``[possibly not speech]`` in front of its words at every
    quoting site; its words are all still shown."""

    def _segments(self) -> tuple[TranscriptSegment, ...]:
        return (
            TranscriptSegment(
                start_seconds=0.0,
                end_seconds=3.0,
                speaker=SPEAKER_1,
                transcript_words=(_word("Hello"), _word("there")),
            ),
            TranscriptSegment(
                start_seconds=4.0,
                end_seconds=5.0,
                speaker=SPEAKER_2,
                transcript_words=(
                    _suspect("Pain"),
                    _suspect("four", uncertain=True),
                    _suspect("out"),
                    _suspect("of"),
                    _suspect("ten."),
                ),
            ),
        )

    def test_the_mark_and_the_prefix(self) -> None:
        plain, suspect = self._segments()
        assert models.SUSPECT_SEGMENT_MARK == "[possibly not speech]"
        assert models.suspect_prefix(plain) == ""
        assert models.suspect_prefix(suspect) == "[possibly not speech] "
        # ONE suspect word is enough.
        one = suspect.model_copy(
            update={"transcript_words": (_word("Pain"), _suspect("four"))}
        )
        assert models.suspect_prefix(one) == "[possibly not speech] "

    def test_the_final_view_prefixes_the_suspect_segment_only(self) -> None:
        lines = models.format_transcript_text(_document(self._segments())).splitlines()
        assert lines == [
            "[00:00-00:03] speaker_1: Hello there",
            "[00:04-00:05] speaker_2: [possibly not speech] Pain [four?] out of ten.",
        ]

    def test_the_live_view_prefixes_the_suspect_segment_only(self) -> None:
        assert models.format_live_segments(self._segments()) == [
            "[00:00-00:03] Hello there",
            "[00:04-00:05] [possibly not speech] Pain [four?] out of ten.",
        ]

    def test_the_chooser_label_keeps_its_number_and_speaker_first(self) -> None:
        document = _document(self._segments())
        choices = models.eligible_utterances(document, clinician_speaker=SPEAKER_1, in_note=())
        assert [choice.label for choice in choices] == [
            "1. speaker_1: Hello there",
            "2. speaker_2: [possibly not speech] Pain four out of ten.",
        ]
        flagged = models.eligible_utterances(
            document, clinician_speaker=SPEAKER_1, in_note=(), flagged={1}
        )
        assert flagged[1].label == (
            "2. [flagged] speaker_2: [possibly not speech] Pain four out of ten."
        )
        # The `startswith` pins hold.
        assert flagged[1].label.startswith(f"2. {models.FLAGGED_LINE_MARK}speaker_2: ")
        assert choices[1].label.startswith("2. speaker_2: ")

    def test_the_role_quotation_prefixes_the_suspect_quote(self) -> None:
        quotes = models.speaker_quotations(_document(self._segments()))
        assert quotes == {
            SPEAKER_1: "Hello there",
            SPEAKER_2: "[possibly not speech] Pain four out of ten.",
        }
        # The 90-character cut applies to the words; the prefix is never cut.
        long_words = tuple(_suspect("word") for _ in range(40))
        long = self._segments()[1].model_copy(update={"transcript_words": long_words})
        quote = models.speaker_quotations(_document((long,)))[SPEAKER_2]
        assert quote.startswith("[possibly not speech] word word")
        assert quote.endswith("...")
        assert len(quote) == len("[possibly not speech] ") + 90 + len("...") - 1


def _make_session_dir(root: Path, *, finished: bool, with_audio: bool = True) -> str:
    session_id = uuid.uuid4().hex
    directory = root / session_id
    directory.mkdir(parents=True)
    (directory / KEY_FILENAME).write_bytes(b"\x01" * 64)  # fake wrapped key blob
    if with_audio:
        crypto = SessionCrypto()
        store = SessionChunkStore.create(directory / AUDIO_FILENAME, crypto, session_id)
        store.append_chunk(b"\x00\x01" * 800)
        if finished:
            store.finish()
        store.close()
        crypto.destroy()
    return session_id


class TestListRecoverableSessions:
    def test_missing_root_returns_empty(self, tmp_path: Path) -> None:
        assert models.list_recoverable_sessions(tmp_path / "nope") == []

    def test_lists_sessions_with_custody_and_flags_unfinished(self, tmp_path: Path) -> None:
        finished_id = _make_session_dir(tmp_path, finished=True)
        crashed_id = _make_session_dir(tmp_path, finished=False)
        infos = {i.session_id: i for i in models.list_recoverable_sessions(tmp_path)}
        assert set(infos) == {finished_id, crashed_id}
        assert infos[finished_id].store_finished is True
        assert infos[crashed_id].store_finished is False
        assert infos[finished_id].has_audio and infos[crashed_id].has_audio
        assert infos[finished_id].created_at is not None

    def test_active_session_excluded(self, tmp_path: Path) -> None:
        session_id = _make_session_dir(tmp_path, finished=False)
        assert models.list_recoverable_sessions(tmp_path, frozenset({session_id})) == []

    def test_orphan_and_dead_custody_and_foreign_dirs_skipped(self, tmp_path: Path) -> None:
        orphan = tmp_path / uuid.uuid4().hex
        orphan.mkdir()
        dead = tmp_path / uuid.uuid4().hex
        dead.mkdir()
        (dead / KEY_FILENAME).write_bytes(b"")  # zero-length: cryptographically dead
        truncated = tmp_path / uuid.uuid4().hex
        truncated.mkdir()
        # Round 42 LOW-004: a TRUNCATED blob (< 16 bytes) is the same
        # deadness class as zero-length — custody unwrap and the sweep
        # already treat it as dead; the listing must agree (a listed entry
        # would only offer a Resume that fails with KeyCustodyError).
        (truncated / KEY_FILENAME).write_bytes(b"\x01" * 8)
        (tmp_path / "not-a-session").mkdir()
        assert models.list_recoverable_sessions(tmp_path) == []

    def test_expired_session_not_listed(self, tmp_path: Path) -> None:
        """PR round 18 (PR8): the 24 h cap applies to the LISTING too —
        never offer recovery of a session past its window."""
        import os
        import time

        session_id = _make_session_dir(tmp_path, finished=False)
        old = time.time() - 25 * 3600
        os.utime(tmp_path / session_id / KEY_FILENAME, (old, old))
        assert models.list_recoverable_sessions(tmp_path) == []

    def test_fresh_session_still_listed_with_old_looking_ids(self, tmp_path: Path) -> None:
        session_id = _make_session_dir(tmp_path, finished=True)
        infos = models.list_recoverable_sessions(tmp_path)
        assert [i.session_id for i in infos] == [session_id]

    def test_keyed_dir_without_audio_listed_without_store_flags(self, tmp_path: Path) -> None:
        session_id = _make_session_dir(tmp_path, finished=False, with_audio=False)
        (info,) = models.list_recoverable_sessions(tmp_path)
        assert info.session_id == session_id
        assert info.has_audio is False
        assert info.store_finished is False
        assert info.created_at is None

    def test_marginally_future_key_mtime_still_listed(self, tmp_path: Path) -> None:
        """With no store header the 24 h cap has only the key mtime to trust,
        and Windows' coarse clock can put that a few ms ahead of a later
        time.time(). This test used to pass or fail by luck on Python 3.12
        (it read as "future = untrusted" and the session vanished from the
        recovery listing); CLOCK_SKEW_TOLERANCE makes it deterministic."""
        import os
        import time

        session_id = _make_session_dir(tmp_path, finished=False, with_audio=False)
        skewed = time.time() + 0.05  # ~3x the 15.6 ms Windows clock tick
        os.utime(tmp_path / session_id / KEY_FILENAME, (skewed, skewed))
        assert [i.session_id for i in models.list_recoverable_sessions(tmp_path)] == [
            session_id
        ]

    def test_wildly_future_key_mtime_still_fails_closed(self, tmp_path: Path) -> None:
        """Beyond the tolerance a future stamp means a broken or tampered
        clock — the listing must keep failing closed."""
        import os
        import time

        session_id = _make_session_dir(tmp_path, finished=False, with_audio=False)
        future = time.time() + 7 * 86400
        os.utime(tmp_path / session_id / KEY_FILENAME, (future, future))
        assert models.list_recoverable_sessions(tmp_path) == []

    def test_transcript_note_and_encounter_flags_come_from_stat(self, tmp_path: Path) -> None:
        """Cliniko safeguards Task 3.4 / D6: presence only, never content."""
        bare = _make_session_dir(tmp_path, finished=True)
        full = _make_session_dir(tmp_path, finished=True)
        for name in (TRANSCRIPT_FILENAME, NOTE_FILENAME, ENCOUNTER_FILENAME):
            (tmp_path / full / name).write_bytes(b"not decryptable - never read")
        infos = {i.session_id: i for i in models.list_recoverable_sessions(tmp_path)}
        assert (
            infos[bare].has_transcript,
            infos[bare].has_note,
            infos[bare].has_encounter,
        ) == (False, False, False)
        assert (
            infos[full].has_transcript,
            infos[full].has_note,
            infos[full].has_encounter,
        ) == (True, True, True)


class TestEncounterNeverDecryptedOutsideCheckout:
    """Critical Constraint 7 (Task 3.4 spy test): the recovery listing and
    the sweep never decrypt ``encounter.enc`` — nor anything else."""

    def _spy(self, monkeypatch: pytest.MonkeyPatch) -> list[str]:
        import scribe_desktop.encounter as encounter_mod
        import scribe_desktop.session_store as store_mod

        calls: list[str] = []

        def spy(name: str) -> Any:
            def record(*_args: Any, **_kwargs: Any) -> Any:
                calls.append(name)
                raise AssertionError(f"{name} called outside a checkout")

            return record

        monkeypatch.setattr(store_mod, "read_encounter", spy("read_encounter"))
        monkeypatch.setattr(encounter_mod, "read_encounter", spy("encounter.read_encounter"))
        monkeypatch.setattr(
            encounter_mod, "read_encounter_record", spy("read_encounter_record")
        )
        monkeypatch.setattr(SessionCrypto, "decrypt", spy("SessionCrypto.decrypt"))
        monkeypatch.setattr(store_mod, "unwrap_key_from_file", spy("unwrap_key_from_file"))
        return calls

    def _linked_session(self, tmp_path: Path) -> str:
        from scribe_desktop.encounter import EncounterRecord, unlinked_consent
        from scribe_desktop.session_store import write_encounter

        session_id = _make_session_dir(tmp_path, finished=True)
        crypto = SessionCrypto()
        record = EncounterRecord(consent=unlinked_consent())
        write_encounter(tmp_path / session_id, crypto, session_id, record.to_bytes())
        crypto.destroy()
        return session_id

    def test_the_listing_never_decrypts(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        session_id = self._linked_session(tmp_path)
        calls = self._spy(monkeypatch)
        for _ in range(3):  # the periodic refresh lists again and again
            (info,) = models.list_recoverable_sessions(tmp_path)
            assert info.session_id == session_id and info.has_encounter
        assert calls == []

    def test_the_sweep_never_decrypts(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.session_store import sweep_sessions

        self._linked_session(tmp_path)
        calls = self._spy(monkeypatch)
        results = sweep_sessions(tmp_path)
        assert [r.action for r in results] == ["kept"]
        results = sweep_sessions(tmp_path, now=time.time() + 25 * 3600)
        assert [r.action for r in results] == ["expired"]  # destroyed, still undecrypted
        assert calls == []


def _fake_whisper_snapshot(name: str) -> None:
    """A minimally complete CT2 snapshot dir under the test's models root
    (the conftest's empty folder, installation plan Task H.6)."""
    target = install_layout.models_root() / "whisper" / name
    target.mkdir(parents=True, exist_ok=True)
    for filename in ("model.bin", "config.json", "vocabulary.txt"):
        (target / filename).write_bytes(b"x")


class TestModelReport:
    def test_report_lines_name_the_default_model(self, tmp_path: Path) -> None:
        from scribe_desktop.transcription import DEFAULT_WHISPER_MODEL

        # Installation plan round 13 LOW-009 (C6/C8): never this computer's
        # models folder — the conftest's empty one (Task H.6).
        lines = models.model_report_lines(profile_root=tmp_path)
        assert len(lines) == 4
        assert lines[0].startswith(f"Whisper model ({DEFAULT_WHISPER_MODEL}):")
        assert lines[1].startswith("VAD model (silero):")
        assert lines[2].startswith("Speaker model (")
        assert lines[3] == models.PROFILE_NOT_ENROLLED_LINE
        for line in lines[:2]:
            assert ("ready" in line) or ("setup-models" in line)
        # The speaker line claims presence only (PR-LOW-029); the profile
        # line names the Practitioner tab, not a setup script.
        assert ("installed" in lines[2]) or ("setup-models" in lines[2])

    def test_models_ready_matches_resolved_availability(self) -> None:
        from scribe_desktop.speech import vad_model_available
        from scribe_desktop.transcription import (
            DEFAULT_WHISPER_MODEL,
            resolve_whisper_model,
            whisper_model_available,
        )

        # Installation plan round 13 LOW-009 (C6/C8): the conftest's models
        # folder (Task H.6), empty and then complete — never this computer's.
        def expected() -> bool:
            return vad_model_available() and whisper_model_available(resolve_whisper_model())

        assert models.models_ready() is expected() is False
        vad_dir = install_layout.models_root() / "silero-vad"
        vad_dir.mkdir(parents=True)
        (vad_dir / "silero_vad.onnx").write_bytes(b"onnx")
        _fake_whisper_snapshot(DEFAULT_WHISPER_MODEL)
        assert models.models_ready() is expected() is True

    def test_vad_availability_is_a_file_presence_check(self, tmp_path: Path) -> None:
        # Smoke round 21: silero presence regression alongside the whisper
        # layout checks (test_benchmark.TestSnapshotCompleteness).
        from scribe_desktop.speech import vad_model_available

        assert not vad_model_available(tmp_path / "silero_vad.onnx")
        model = tmp_path / "silero_vad.onnx"
        model.write_bytes(b"onnx")
        assert vad_model_available(model)

    def test_whisper_availability_accepts_vocabulary_layout(self) -> None:
        # Smoke round 21: the UI report uses the SAME checker as the
        # benchmark/provider — a vocabulary.txt (Systran CT2) layout with no
        # tokenizer.json must report ready. Exercises the DEFAULT model dir.
        from scribe_desktop.transcription import (
            DEFAULT_WHISPER_MODEL,
            whisper_model_available,
        )

        assert not whisper_model_available()
        _fake_whisper_snapshot(DEFAULT_WHISPER_MODEL)
        assert whisper_model_available()

    # ------------------------------------------------------------------
    # Step 13 fallback policy: medium default, small visible fallback.
    # ------------------------------------------------------------------

    def test_report_ready_when_default_model_present(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.transcription import DEFAULT_WHISPER_MODEL

        monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))  # the default profile root
        _fake_whisper_snapshot(DEFAULT_WHISPER_MODEL)
        line = models.model_report_lines()[0]
        assert line == f"Whisper model ({DEFAULT_WHISPER_MODEL}): ready"

    def test_report_names_fallback_when_only_fallback_present(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The clinician must SEE the quality degradation, never discover it.
        from scribe_desktop.transcription import (
            DEFAULT_WHISPER_MODEL,
            FALLBACK_WHISPER_MODEL,
        )

        monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))  # the default profile root
        _fake_whisper_snapshot(FALLBACK_WHISPER_MODEL)
        line = models.model_report_lines()[0]
        assert f"Whisper model ({DEFAULT_WHISPER_MODEL}):" in line
        assert f"using fallback {FALLBACK_WHISPER_MODEL}" in line
        assert "setup-models" in line  # remedy for getting the default back

    def test_report_missing_when_no_model_present(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))  # the default profile root
        line = models.model_report_lines()[0]
        assert "MISSING - run scripts/setup-models.py" in line
        assert "fallback" not in line

    def test_models_ready_accepts_fallback_only_cache(self) -> None:
        from scribe_desktop.transcription import FALLBACK_WHISPER_MODEL

        vad_dir = install_layout.models_root() / "silero-vad"
        vad_dir.mkdir(parents=True)
        (vad_dir / "silero_vad.onnx").write_bytes(b"onnx")
        assert not models.models_ready()  # no whisper model at all
        _fake_whisper_snapshot(FALLBACK_WHISPER_MODEL)
        assert models.models_ready()  # fallback-only cache is usable


class TestUnfinishedWarningText:
    def test_binding_warning_wording(self) -> None:
        # Step-10 binding note: the exact user-facing caution must mention
        # the unclean finish and the possibly-missing tail.
        assert "did not finish cleanly" in models.UNFINISHED_STORE_WARNING
        assert "tail may be missing" in models.UNFINISHED_STORE_WARNING


@pytest.mark.parametrize("factory_name", ["build_transcriber", "build_recovery_runner"])
def test_pipeline_factories_are_lazy(factory_name: str) -> None:
    """Factories must not touch the ML stack at construction time — models
    load inside the returned callable (worker thread)."""
    factory = getattr(models, factory_name)
    runner = factory()  # must not raise even with no models cached
    assert callable(runner)


# ---------------------------------------------------------------------------
# Voice attribution readiness and the pipeline factories (practitioner-profile
# plan Phase 2, D2 / D3 / D16).
# ---------------------------------------------------------------------------


def _profile(model_id: str, model_sha256: str = "", dim: int = 4) -> Any:
    from datetime import UTC, datetime

    from scribe_desktop.practitioner_profile import ConsentRecord, PractitionerProfile

    now = datetime.now(UTC)
    return PractitionerProfile(
        model_id=model_id,
        model_sha256=model_sha256,
        embedding=tuple([1.0] + [0.0] * (dim - 1)),
        embedding_dim=dim,
        created_at=now,
        enrolment_speech_seconds=30.0,
        device_name="test",
        consent=ConsentRecord(
            accepted_at=now, consent_text_version="consent-v1", learning_opt_in=False
        ),
    )


class TestAttributionReadiness:
    def test_no_profile_means_nothing_to_report_and_no_model_probe(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            models, "speaker_embedder_available", lambda *a, **k: pytest.fail("not probed")
        )
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness == models.AttributionReadiness(
            profile_present=False, profile=None, reason=None
        )

    def test_presence_is_the_loaders_verdict_not_the_first_run_stat(self) -> None:
        """Peer round 19 PR-HIGH-005: the readiness probe never consults the
        D10 stat (``profile_present``), whose zero-byte / stat-refused
        answers would read an unusable profile as never enrolled."""
        assert "profile_present" not in models.__dict__

    def test_model_missing_with_a_usable_profile_names_the_remedy(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.speaker_embedding import shipped_embedder_identity

        usable = _profile(*shipped_embedder_identity())
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: False)
        monkeypatch.setattr(models, "load_profile", lambda **k: usable)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.profile_present and readiness.profile is None
        assert readiness.reason == models.speaker_model_missing_reason()
        assert "setup-models" in models.speaker_model_missing_reason()

    @pytest.mark.parametrize("reason", ["blob", "authentication"])
    def test_an_existing_unusable_blob_is_present_not_never_enrolled(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reason: str
    ) -> None:
        """PR-HIGH-005: a zero-length or unreadable ``voice.enc`` — states the
        loader reports as unusable — must carry a reason line, whatever a
        size-based stat would have said (and whether or not the model is
        installed: the profile is read first)."""
        from scribe_desktop.practitioner_profile import ProfileUnusableError

        (tmp_path / "voice.enc").write_bytes(b"")  # zero bytes: the D10 stat says "absent"
        monkeypatch.setattr(
            models, "speaker_embedder_available", lambda *a, **k: pytest.fail("not probed")
        )

        def load(**kwargs: Any) -> Any:
            raise ProfileUnusableError(reason, "detail never shown")  # type: ignore[arg-type]

        monkeypatch.setattr(models, "load_profile", load)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.profile_present is True
        assert readiness.profile is None
        assert readiness.reason == models.PROFILE_UNUSABLE_REASON.format(reason=reason)

    @windows_only
    def test_a_real_zero_byte_blob_reads_as_unusable_through_the_real_loader(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """The same case end to end: an empty ``voice.enc`` with no key beside
        it is ``key``-unusable to the real loader, so the probe names it."""
        (tmp_path / "voice.enc").write_bytes(b"")
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.profile_present is True
        assert readiness.reason == models.PROFILE_UNUSABLE_REASON.format(reason="key")

    def test_a_profile_from_another_model_needs_re_enrolment(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.practitioner_profile import ProfileUnusableError

        (tmp_path / "voice.enc").write_bytes(b"sealed")
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)

        def load(**kwargs: Any) -> Any:
            raise ProfileUnusableError("model", "different embedder")

        monkeypatch.setattr(models, "load_profile", load)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.profile is None
        assert readiness.reason == models.PROFILE_REENROL_REASON

    @pytest.mark.parametrize("reason", ["key", "blob", "authentication", "malformed"])
    def test_an_unusable_profile_names_only_its_structural_reason(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reason: str
    ) -> None:
        from scribe_desktop.practitioner_profile import ProfileUnusableError

        (tmp_path / "voice.enc").write_bytes(b"sealed")
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)

        def load(**kwargs: Any) -> Any:
            raise ProfileUnusableError(reason, "detail never shown")  # type: ignore[arg-type]

        monkeypatch.setattr(models, "load_profile", load)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.reason == models.PROFILE_UNUSABLE_REASON.format(reason=reason)
        assert "detail never shown" not in readiness.reason

    def test_a_usable_profile_is_loaded_against_the_shipped_identity(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.speaker_embedding import shipped_embedder_identity

        (tmp_path / "voice.enc").write_bytes(b"sealed")
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)
        model_id, model_sha256 = shipped_embedder_identity()
        profile = _profile(model_id, model_sha256)
        asked: list[dict[str, Any]] = []

        def load(**kwargs: Any) -> Any:
            asked.append(kwargs)
            return profile

        monkeypatch.setattr(models, "load_profile", load)
        monkeypatch.setattr(
            models, "build_speaker_embedder", lambda *a, **k: pytest.fail("no model on GUI path")
        )
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness == models.AttributionReadiness(
            profile_present=True, profile=profile, reason=None
        )
        assert asked == [{"root": tmp_path, "model_id": model_id, "model_sha256": model_sha256}]

    def test_the_loaders_none_is_the_only_confirmed_absence(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            models, "speaker_embedder_available", lambda *a, **k: pytest.fail("not probed")
        )
        monkeypatch.setattr(models, "load_profile", lambda **k: None)
        readiness = models.attribution_readiness(profile_root=tmp_path)
        assert readiness.profile_present is False and readiness.reason is None


class TestPractitionerReportLines:
    """The two D2 report lines the Practitioner tab and the microphone
    screen's panel share (Task 3.2), plus the ratified consent text."""

    def test_speaker_model_line_names_the_remedy(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.speaker_embedding import shipped_embedder_identity

        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: False)
        missing = models.speaker_model_report_line()
        assert "MISSING" in missing
        assert "--only speaker-embedding" in missing
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)
        installed = models.speaker_model_report_line()
        # PR-LOW-029: a stat proves presence, not loadability.
        assert installed.endswith("installed - verified when it loads")
        assert "ready" not in installed
        assert shipped_embedder_identity()[0] in installed
        assert models.speaker_model_report_line("spectral").endswith("ready (built in)")

    def test_profile_line_not_enrolled(self, tmp_path: Path) -> None:
        line = models.voice_profile_report_line(profile_root=tmp_path)
        assert line == models.PROFILE_NOT_ENROLLED_LINE
        assert "Practitioner tab" in line

    @windows_only
    def test_profile_line_enrolled(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.practitioner_profile import ConsentRecord, save_profile
        from scribe_desktop.speaker_embedding import shipped_embedder_identity

        model_id, model_sha256 = shipped_embedder_identity()
        profile = _profile(model_id, model_sha256)  # `_profile` records consent-v1
        save_profile(profile, root=tmp_path)
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)
        # Task 5.0: a readable record carrying an OLDER consent text still
        # attributes; the line says so and points at the Practitioner tab.
        assert models.voice_profile_report_line(profile_root=tmp_path) == (
            f"Voice profile: enrolled {profile.created_at:%Y-%m-%d} (model {model_id})"
            " - consent text updated, confirm it on the Practitioner tab"
        )
        current = profile.model_copy(
            update={
                "consent": ConsentRecord(
                    accepted_at=profile.consent.accepted_at,
                    consent_text_version=models.CONSENT_TEXT_VERSION,
                    learning_opt_in=False,
                )
            }
        )
        save_profile(current, root=tmp_path)
        assert models.voice_profile_report_line(profile_root=tmp_path) == (
            f"Voice profile: enrolled {profile.created_at:%Y-%m-%d} (model {model_id})"
        )
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: False)
        assert (
            models.voice_profile_report_line(profile_root=tmp_path)
            == models.speaker_model_missing_reason()
        )

    @windows_only
    def test_profile_line_made_by_another_model(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.practitioner_profile import save_profile

        save_profile(_profile("other-model"), root=tmp_path)
        monkeypatch.setattr(models, "speaker_embedder_available", lambda *a, **k: True)
        assert (
            models.voice_profile_report_line(profile_root=tmp_path)
            == models.PROFILE_REENROL_REASON
        )

    def test_consent_text_is_versioned(self) -> None:
        from scribe_desktop.practitioner_profile import ConsentRecord

        assert models.CONSENT_TEXT_VERSION == "consent-v3"
        assert models.CONSENT_TEXT_V3.endswith("Version consent-v3.")
        # v1 and v2 stay as HISTORY for the records that still carry them
        # (Task 5.0; note-learning plan D12), each with its OWN literal
        # version string — never the mutable constant.
        assert models.CONSENT_TEXT_V1.endswith("Version consent-v1.")
        assert models.CONSENT_TEXT_V2.endswith("Version consent-v2.")
        # The version string the current text carries is the one a profile records.
        ConsentRecord(
            accepted_at=datetime.now(UTC),
            consent_text_version=models.CONSENT_TEXT_VERSION,
            learning_opt_in=False,
        )
        # The v3 promises by data class (D12), verbatim: the fingerprint; the
        # learned phrases and rules with BOTH filters named honestly; the
        # learned style and its reviewed exemplars; Save as ratification.
        for promise in (
            "never a recording",
            "plain text",
            "lines you add or move",
            "wording you type over a note line",
            "Only your own lines are ever used",
            "the shape of words, not their meaning",
            "a name, a number, a date or a medication name",
            "refused only for numbers, dates and medication names",
            "up to 30 example sentences",
            "passes the same check unchanged",
            "read, never copied",
            "saving the note confirms them",
            "nothing leaves it",
            "any phrase or rule, or the learned style",
        ):
            assert promise in models.CONSENT_TEXT_V3
        # The v2 promises this plan withdrew are NOT in v3 (D12: rewritten,
        # not appended) — v3 must not promise what typed shorthand and the
        # style store no longer keep true.
        assert "Nothing else about any patient is stored" not in models.CONSENT_TEXT_V3
        assert "refuses phrases containing names" not in models.CONSENT_TEXT_V3
        assert models.LEARNING_OPT_IN_LABEL == (
            "Also learn my phrasing and shorthand from lines I add, move or edit during "
            "review (saved when I save the note)"
        )

    def test_consent_is_current_reads_either_stores_record(self) -> None:
        """Note-learning plan D9: the style store carries its OWN consent
        record, so `consent_is_current` takes a profile OR a bare record; an
        older version — v1 or v2 — is readable but not current on either."""
        from scribe_desktop.practitioner_profile import ConsentRecord

        current = ConsentRecord(
            accepted_at=datetime.now(UTC),
            consent_text_version=models.CONSENT_TEXT_VERSION,
            learning_opt_in=True,
        )
        assert models.consent_is_current(current) is True
        for older in ("consent-v1", "consent-v2"):
            record = ConsentRecord(
                accepted_at=datetime.now(UTC), consent_text_version=older, learning_opt_in=True
            )
            assert models.consent_is_current(record) is False
            # A v2 profile — every record saved before this plan — reads but re-asks.
            assert (
                models.consent_is_current(_profile("m").model_copy(update={"consent": record}))
                is False
            )

    def test_the_current_consent_text_is_the_ratified_text_verbatim(self) -> None:
        """Round 54 SEC-001: "a changed text is a new version" has no
        structural enforcement — a record's `consent_text_version` is a string
        compared with `CONSENT_TEXT_VERSION`, so an edit to the current text
        that kept the version string would count every existing record as
        consent to words the practitioner never saw. This pin holds the
        current text (v3, note-learning plan Phase 0 / D12) verbatim beside
        the version, and v2 (ratified 2026-09-16) verbatim as history: to
        change the text, ratify a v4, add `CONSENT_TEXT_V4`, bump
        `CONSENT_TEXT_VERSION` and pin the new text here — never edit v3."""
        ratified_v3 = (
            "This app can learn your voice, your phrasing and your note style to improve "
            "your notes. Everything it learns is stored on this computer only, and nothing "
            "leaves it. If you agree, it stores: (1) A numeric fingerprint of your voice "
            "(never a recording), encrypted. (2) If you also turn on learning: short "
            "phrases from lines you add or move while reviewing a note, and shorthand rules "
            "made from wording you type over a note line, both saved automatically when "
            "you save the note and kept as plain text in your own config files until you "
            "delete them. Only your own lines are ever used — never a patient's. The app "
            "checks the shape of words, not their meaning: a phrase or rule trigger taken "
            "from what you said is refused if it looks like it contains a name, a number, "
            "a date or a medication name; wording you type yourself is refused only for "
            "numbers, dates and medication names, so keeping patient names out of your own "
            "shorthand is up to you. (3) If you choose to teach the app your note style "
            "from past notes you upload: what it derives from them — your section order "
            "and headings, your shorthand, a few measures of how you write, and up to 30 "
            "example sentences, each kept only when it passes the same check unchanged and "
            "is shown to you first — stored encrypted until you delete it. The notes you "
            "upload are read, never copied, and are deleted only if you say so. Lines the "
            "app pre-fills from your own rules are marked in the note, and saving the note "
            "confirms them. Everything learned is shown on this tab so you can delete any "
            "of it — your voice, any phrase or rule, or the learned style — at any time. "
            "Version consent-v3."
        )
        assert models.CONSENT_TEXT_V3 == ratified_v3
        assert models.CONSENT_TEXT_VERSION == "consent-v3"
        # The version a record stores is the one the shipped text ends with.
        assert models.CONSENT_TEXT_V3.endswith(f"Version {models.CONSENT_TEXT_VERSION}.")
        ratified_v2 = (
            "This app can learn your voice and your phrasing to improve your notes. If you "
            "agree, it stores on this computer: a numeric fingerprint of your voice (never a "
            "recording), encrypted; and, if you also turn on phrase learning, short phrases "
            "taken from lines you add or move while reviewing a note, saved automatically "
            "when you save the note and kept as plain text in your own config file until you "
            "delete them. Only your own lines are ever used — never a patient's. The app "
            "cannot tell whether a phrase names a patient, so it refuses phrases containing "
            "names, numbers, dates or medication names, and shows you everything it has "
            "learned on this tab so you can delete any of it. Nothing else about any patient "
            "is stored beyond their session, and nothing leaves this computer. You can "
            "re-record your voice, delete it, or delete any learned phrase at any time from "
            "this tab. Version consent-v2."
        )
        assert models.CONSENT_TEXT_V2 == ratified_v2
        # History carries its own literal, never the current version.
        assert models.CONSENT_TEXT_V2.endswith("Version consent-v2.")
        assert models.CONSENT_TEXT_V2 != models.CONSENT_TEXT_V3


class TestAttributionInputs:
    def _ready(self, profile: Any) -> Any:
        return lambda **k: models.AttributionReadiness(
            profile_present=profile is not None, profile=profile, reason=None
        )

    def test_no_usable_profile_builds_nothing(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(models, "attribution_readiness", self._ready(None))
        monkeypatch.setattr(
            models, "build_speaker_embedder", lambda *a, **k: pytest.fail("must not build")
        )
        assert models.attribution_inputs() == (None, None)

    def test_a_model_that_refuses_to_load_falls_back_visibly_later(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.speaker_embedding import MOCK_MODEL_ID, SpeakerModelError

        monkeypatch.setattr(models, "attribution_readiness", self._ready(_profile(MOCK_MODEL_ID)))

        def build(*a: Any, **k: Any) -> Any:
            raise SpeakerModelError("not the pinned model")

        monkeypatch.setattr(models, "build_speaker_embedder", build)
        assert models.attribution_inputs() == (None, None)

    def test_the_built_embedder_identity_is_rechecked(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.speaker_embedding import MOCK_MODEL_ID, MockSpeakerEmbedder

        embedder = MockSpeakerEmbedder(embedding_dim=4)
        monkeypatch.setattr(models, "build_speaker_embedder", lambda *a, **k: embedder)
        profile = _profile(MOCK_MODEL_ID)
        monkeypatch.setattr(models, "attribution_readiness", self._ready(profile))
        assert models.attribution_inputs() == (embedder, profile)
        mismatched = (
            _profile("other-model-v1"),
            _profile(MOCK_MODEL_ID, "a" * 64),
            _profile(MOCK_MODEL_ID, dim=5),
        )
        for wrong in mismatched:
            monkeypatch.setattr(models, "attribution_readiness", self._ready(wrong))
            assert models.attribution_inputs() == (None, None)


class _InertVad:
    def frame_probability(self, frame: bytes) -> float:
        return 0.0


class _InertProvider:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


@pytest.mark.parametrize("with_inputs", [True, False])
@pytest.mark.parametrize("factory_name", ["build_transcriber", "build_recovery_runner"])
def test_both_pipeline_factories_pass_the_attribution_inputs(
    factory_name: str, with_inputs: bool, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D3: BOTH entry points hand the embedder and the profile to the
    pipeline — or ``None`` for both on the D2 fallback — resolved inside the
    worker call, never at construction."""
    from scribe_desktop.speaker_embedding import MOCK_MODEL_ID, MockSpeakerEmbedder

    embedder = MockSpeakerEmbedder(embedding_dim=4)
    profile = _profile(MOCK_MODEL_ID)
    inputs = (embedder, profile) if with_inputs else (None, None)
    resolved: list[int] = []
    seen: list[dict[str, Any]] = []

    def attribution() -> Any:
        resolved.append(1)
        return inputs

    def record(*args: Any, **kwargs: Any) -> Any:
        seen.append(kwargs)
        return object()

    monkeypatch.setattr(models, "SileroVad", _InertVad)
    monkeypatch.setattr(models, "WhisperSpeechProvider", _InertProvider)
    monkeypatch.setattr(models, "resolve_whisper_model", lambda *a, **k: "small")
    monkeypatch.setattr(models, "transcribe_session", record)
    monkeypatch.setattr(models, "recover_session_transcription", record)
    factory = getattr(models, factory_name)
    runner = factory(attribution=attribution)
    assert resolved == []  # resolved at call time, in the worker
    if factory_name == "build_transcriber":
        runner(tmp_path, SessionCrypto())
    else:
        runner(tmp_path)
    assert resolved == [1]
    assert len(seen) == 1
    assert seen[0]["speaker_embedder"] is inputs[0]
    assert seen[0]["enrolled_profile"] is inputs[1]
    assert seen[0]["model_name"] == "small"


# ---------------------------------------------------------------------------
# Practitioner-profile plan Task 4.3 — the generator's provider is built FROM
# the resolved config, so the cue file routes what reaches the note.
# ---------------------------------------------------------------------------

CUE_UTTERANCE = "Your home exercise is the wall slide"


def _cue_document(text: str, speaker: str) -> TranscriptDocument:
    words = text.split()
    transcript_words = tuple(
        TranscriptWord(
            word_text=word,
            start_seconds=index * 0.3,
            end_seconds=index * 0.3 + 0.2,
            probability=0.9,
            uncertain=False,
        )
        for index, word in enumerate(words)
    )
    segment = TranscriptSegment(
        start_seconds=0.0,
        end_seconds=len(words) * 0.3,
        speaker=speaker,
        transcript_words=transcript_words,
    )
    return TranscriptDocument(
        session_id="d" * 32,
        created_at=datetime(2026, 9, 16, 12, 0, tzinfo=UTC),
        model_name="mock",
        sample_rate=SAMPLE_RATE,
        transcript_segments=(segment,),
    )


def _write_cue_file(root: Path, cues: dict[str, list[str]]) -> None:
    root.mkdir(parents=True, exist_ok=True)
    (root / SECTION_CUES_FILENAME).write_text(
        json.dumps({"schema_version": 1, "section_cues": cues}), encoding="utf-8"
    )


def _generate(
    tmp_path: Path, config_root: Path, **factory_overrides: Any
) -> models.NoteGenerationResult:
    session_dir = tmp_path / "session"
    session_dir.mkdir(exist_ok=True)
    crypto = SessionCrypto()
    write_transcript(session_dir, crypto, _cue_document(CUE_UTTERANCE, SPEAKER_2))
    generator = models.build_note_generator(
        clinician_speaker=SPEAKER_2,
        template_profile_id="template-a",
        config_root=config_root,
        **factory_overrides,
    )
    return generator(session_dir, crypto)


def _section_keys(result: models.NoteGenerationResult) -> list[str]:
    return [section.section_key for section in result.draft.note_sections]


class TestProviderFromConfig:
    def test_the_shipped_cues_route_through_the_generator(self, tmp_path: Path) -> None:
        result = _generate(tmp_path, tmp_path / "config")
        assert _section_keys(result) == ["advice_home_exercise"]
        assert result.draft.note_sections[0].note_assertions[0].text == CUE_UTTERANCE

    def test_a_user_file_that_drops_the_cue_leaves_the_shipped_fallback(
        self, tmp_path: Path
    ) -> None:
        # Layered routing (note-routing-omissions plan D1): a user file no
        # longer switches a shipped cue off — an utterance its own cues do
        # not route still takes the shipped cue's section. The digest binds
        # the own layer only, so it still differs.
        shipped = _generate(tmp_path, tmp_path / "config")
        root = tmp_path / "user-config"
        _write_cue_file(root, {"presenting_complaint": ["came in because"]})
        result = _generate(tmp_path, root)
        assert _section_keys(result) == ["advice_home_exercise"]
        assert result.draft.note_sections[0].note_assertions[0].text == CUE_UTTERANCE
        assert result.config.config_digest() != shipped.config.config_digest()

    def test_a_user_file_that_adds_a_cue_reroutes_the_utterance(self, tmp_path: Path) -> None:
        root = tmp_path / "user-config"
        _write_cue_file(root, {"treatment_performed": ["wall slide"]})
        result = _generate(tmp_path, root)
        assert _section_keys(result) == ["treatment_performed"]
        assert result.draft.note_sections[0].note_assertions[0].text == CUE_UTTERANCE

    def test_the_factory_receives_the_resolved_config(self, tmp_path: Path) -> None:
        received: list[NoteConfig] = []

        def factory(config: NoteConfig) -> NoteModelProvider:
            received.append(config)
            return ExtractiveNoteProvider(cues=config.normalised_cues())

        result = _generate(tmp_path, tmp_path / "config", provider_factory=factory)
        assert len(received) == 1
        assert received[0] is result.config
        assert received[0].config_digest() == result.config.config_digest()

    def test_the_default_factory_is_the_extractive_provider_from_the_config(
        self, tmp_path: Path
    ) -> None:
        provider = models._extractive_provider_from_config(
            models.load_note_config(tmp_path / "config")
        )
        assert isinstance(provider, ExtractiveNoteProvider)
        assert provider.provider_name == "extractive-v1"


# ---------------------------------------------------------------------------
# Phrase-learning status (practitioner-profile plan Phase 5, D9 as amended +
# Task 5.0's consent-version check).
# ---------------------------------------------------------------------------


def _consent(version: str, *, learning_opt_in: bool) -> Any:
    from scribe_desktop.practitioner_profile import ConsentRecord

    return ConsentRecord(
        accepted_at=datetime.now(UTC),
        consent_text_version=version,
        learning_opt_in=learning_opt_in,
    )


def _current_consent_profile(*, learning_opt_in: bool) -> Any:
    """A readable profile whose consent record carries the CURRENT text."""
    return _profile("mock-speaker-embedder-v1").model_copy(
        update={
            "consent": _consent(models.CONSENT_TEXT_VERSION, learning_opt_in=learning_opt_in)
        }
    )


class TestLearningStatus:
    """Learning is on ONLY for a readable profile carrying the CURRENT consent
    version with the opt-in ticked; every other state names its own hint."""

    def test_no_profile_is_off_and_points_at_the_practitioner_tab(
        self, tmp_path: Path
    ) -> None:
        status = models.learning_status(profile_root=tmp_path)
        assert status == models.LearningStatus(False, models.LEARNING_NO_PROFILE_HINT)
        assert "Practitioner tab" in models.LEARNING_NO_PROFILE_HINT

    def test_an_unusable_profile_names_only_its_structural_reason(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from scribe_desktop.practitioner_profile import ProfileUnusableError

        def load(**kwargs: Any) -> Any:
            raise ProfileUnusableError("key", "detail never shown")

        monkeypatch.setattr(models, "load_profile", load)
        status = models.learning_status(profile_root=tmp_path)
        assert status == models.LearningStatus(
            False, models.LEARNING_UNUSABLE_HINT.format(reason="key")
        )
        assert "detail never shown" not in (status.reason or "")

    def test_a_stale_consent_record_turns_learning_off(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        stale = _profile("mock-speaker-embedder-v1")  # consent-v1
        assert models.consent_is_current(stale) is False
        monkeypatch.setattr(models, "load_profile", lambda **k: stale)
        assert models.learning_status(profile_root=tmp_path) == models.LearningStatus(
            False, models.LEARNING_STALE_CONSENT_HINT
        )

    def test_a_current_record_without_the_opt_in_is_off(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        opted_out = _current_consent_profile(learning_opt_in=False)
        assert models.consent_is_current(opted_out) is True
        monkeypatch.setattr(models, "load_profile", lambda **k: opted_out)
        assert models.learning_status(profile_root=tmp_path) == models.LearningStatus(
            False, models.LEARNING_OPTED_OUT_HINT
        )

    def test_a_current_record_with_the_opt_in_is_on_with_no_hint(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        opted_in = _current_consent_profile(learning_opt_in=True)
        monkeypatch.setattr(models, "load_profile", lambda **k: opted_in)
        assert models.learning_status(profile_root=tmp_path) == models.LearningStatus(
            True, None
        )

    def test_the_status_never_probes_or_loads_the_speaker_model(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Learning needs CONSENT, not the speaker model: a stale-model profile
        still records what was agreed, so no model stat and no model load."""
        monkeypatch.setattr(
            models, "speaker_embedder_available", lambda *a, **k: pytest.fail("not probed")
        )
        monkeypatch.setattr(
            models, "build_speaker_embedder", lambda *a, **k: pytest.fail("not loaded")
        )
        monkeypatch.setattr(
            models, "load_profile", lambda **k: _current_consent_profile(learning_opt_in=True)
        )
        assert models.learning_status(profile_root=tmp_path).enabled is True


# ---------------------------------------------------------------------------
# Review-edit view models (practitioner-profile plan Phase 5, D14 — Tasks 5.1
# and 5.1b): the working draft, the utterance chooser, the line editor.
# ---------------------------------------------------------------------------

_REVIEW_TURNS: tuple[tuple[str, str], ...] = (
    ("My left knee is sore when I walk", SPEAKER_1),  # 0: routed (patient)
    ("On examination the range of motion is limited", SPEAKER_2),  # 1: routed (clinician)
    ("I walked to the shop this morning", SPEAKER_1),  # 2: unrouted patient line
    ("Do you feel pain here?", SPEAKER_2),  # 3: unrouted clinician QUESTION
    ("The knee felt steady on the stairs", SPEAKER_2),  # 4: unrouted clinician statement
    ("", SPEAKER_1),  # 5: no words at all
)


def _review_words(text: str) -> tuple[TranscriptWord, ...]:
    return tuple(
        TranscriptWord(
            word_text=token,
            start_seconds=index * 0.3,
            end_seconds=index * 0.3 + 0.25,
            probability=0.9,
            uncertain=False,
        )
        for index, token in enumerate(text.split())
    )


def _review_document() -> TranscriptDocument:
    return TranscriptDocument(
        session_id="f" * 32,
        created_at=datetime(2026, 9, 16, 12, 0, tzinfo=UTC),
        model_name="mock",
        sample_rate=SAMPLE_RATE,
        transcript_segments=tuple(
            TranscriptSegment(
                start_seconds=float(index * 10),
                end_seconds=float(index * 10 + 5),
                speaker=speaker,
                transcript_words=_review_words(text),
            )
            for index, (text, speaker) in enumerate(_REVIEW_TURNS)
        ),
    )


def _review_draft(tmp_path: Path) -> tuple[Any, TranscriptDocument]:
    """A draft over `_REVIEW_TURNS` routed by the SHIPPED cues (the config the
    loader resolves with no user files present), plus ONE autofill rule so the
    draft carries a proposal the working draft must carry unchanged."""
    document = _review_document()
    shipped = load_note_config(tmp_path / "config")
    config = NoteConfig(
        template_profiles=shipped.template_profiles,
        autofill_rules=(
            AutofillRule(
                rule_id="rule-rom",
                section_key="objective_examination",
                trigger_phrase="range of motion",
                expansion=("Range of motion documented.",),
            ),
        ),
        prefill_templates=shipped.prefill_templates,
        section_cues=shipped.section_cues,
    )
    draft = compose_draft(
        document,
        config,
        ExtractiveNoteProvider(cues=config.normalised_cues()),
        "template-a",
        clinician_speaker=SPEAKER_2,
    )
    assert draft.note_proposals, "the autofill rule must have fired"
    return draft, document


def _manual_line(document: TranscriptDocument, index: int, key: Any) -> Any:
    """One whole utterance as the Note tab's manual addition (`m<segment>`)."""
    segment = document.transcript_segments[index]
    assertion = whole_utterance_assertion(
        manual_assertion_id(index),
        key,
        segment_index=index,
        speaker=segment.speaker,
        words=segment.transcript_words,
    )
    assert assertion is not None
    return assertion


class TestReviewEditModels:
    def test_a_removed_line_is_filtered_and_its_emptied_section_dropped(
        self, tmp_path: Path
    ) -> None:
        draft, _document = _review_draft(tmp_path)
        routed = {
            assertion.assertion_id: section.section_key
            for section in draft.note_sections
            for assertion in section.note_assertions
        }
        assert "x0001" in routed, "the shipped cues must route the examination line"
        working = models.working_draft(draft, removed={"x0001"}, additions=())
        assert routed["x0001"] not in [s.section_key for s in working.note_sections]
        assert all(
            assertion.assertion_id != "x0001"
            for section in working.note_sections
            for assertion in section.note_assertions
        )

    def test_an_addition_lands_after_the_providers_lines_in_canonical_order(
        self, tmp_path: Path
    ) -> None:
        draft, document = _review_draft(tmp_path)
        assert [a.assertion_id for a in draft.note_sections[0].note_assertions] == ["x0000"]
        same_section = _manual_line(document, 2, "presenting_complaint")
        later_section = _manual_line(document, 4, "assessment")
        working = models.working_draft(
            draft, removed=(), additions=(later_section, same_section)
        )
        section = next(
            s for s in working.note_sections if s.section_key == "presenting_complaint"
        )
        assert [a.assertion_id for a in section.note_assertions] == ["x0000", "m0002"]
        keys = [s.section_key for s in working.note_sections]
        assert keys == sorted(keys, key=CANONICAL_SECTION_KEYS.index)
        # The proposals and the digests travel unchanged: the resolution
        # evidence and the check targets keep matching.
        assert working.note_proposals == draft.note_proposals
        assert working.transcript_digest == draft.transcript_digest
        assert working.config_digest == draft.config_digest
        assert working.session_id == draft.session_id
        assert working.template_profile_id == draft.template_profile_id
        assert working.provider_name == draft.provider_name
        assert working.clinician_speaker == draft.clinician_speaker

    def test_a_duplicate_assertion_id_is_refused_by_the_draft_itself(
        self, tmp_path: Path
    ) -> None:
        draft, document = _review_draft(tmp_path)
        segment = document.transcript_segments[2]
        clash = whole_utterance_assertion(
            "x0000",  # the provider's own id for segment 0
            "presenting_complaint",
            segment_index=2,
            speaker=segment.speaker,
            words=segment.transcript_words,
        )
        assert clash is not None
        with pytest.raises(ValidationError, match="duplicate assertion_id"):
            models.working_draft(draft, removed=(), additions=(clash,))

    def test_the_chooser_skips_the_note_and_the_textless_and_labels_each_line(
        self, tmp_path: Path
    ) -> None:
        _draft, document = _review_draft(tmp_path)
        choices = models.eligible_utterances(
            document, clinician_speaker=SPEAKER_2, in_note={0, 1}
        )
        assert [choice.segment_index for choice in choices] == [2, 3, 4]
        for choice in choices:
            segment = document.transcript_segments[choice.segment_index]
            assert choice.label.startswith(f"{choice.segment_index + 1}. {segment.speaker}: ")
            assert choice.allowed_sections == admissible_sections(
                CANONICAL_SECTION_KEYS,
                speaker=segment.speaker,
                clinician_speaker=SPEAKER_2,
                text=reconstruct_span_text(segment.transcript_words),
            )

    def test_the_ownership_rule_shapes_the_sections_each_line_may_enter(
        self, tmp_path: Path
    ) -> None:
        _draft, document = _review_draft(tmp_path)
        by_index = {
            choice.segment_index: choice
            for choice in models.eligible_utterances(
                document, clinician_speaker=SPEAKER_2, in_note=()
            )
        }
        patient = by_index[2].allowed_sections
        assert not set(patient) & CLINICIAN_OWNED_SECTIONS
        assert len(patient) == len(CANONICAL_SECTION_KEYS) - len(CLINICIAN_OWNED_SECTIONS)
        # The confirmed clinician's STATEMENT may enter all 17 sections...
        assert by_index[4].allowed_sections == CANONICAL_SECTION_KEYS
        # ...their QUESTION may not enter a clinician-owned one.
        assert not set(by_index[3].allowed_sections) & CLINICIAN_OWNED_SECTIONS

    def test_editable_lines_carry_their_edit_state(self, tmp_path: Path) -> None:
        draft, document = _review_draft(tmp_path)
        routed = models.editable_lines(draft, document, removed=set(), additions={})
        assert routed
        assert {line.state for line in routed} == {"routed"}
        for line in routed:
            assert line.label.startswith(f"{models.section_title(line.section_key)} - ")
            assert line.section_key not in line.allowed_sections  # a Move needs elsewhere
            assert line.moved_to is None

        removed = models.editable_lines(draft, document, removed={"x0001"}, additions={})
        subtracted = next(line for line in removed if line.assertion_id == "x0001")
        assert subtracted.state == "removed"
        assert subtracted.moved_to is None

        moved_leg = _manual_line(document, 1, "assessment")
        moved = models.editable_lines(
            draft, document, removed={"x0001"}, additions={moved_leg.assertion_id: moved_leg}
        )
        rows = [line for line in moved if line.segment_index == 1]
        assert len(rows) == 1  # the manual leg is NOT a second row
        assert rows[0].assertion_id == "x0001"
        assert rows[0].state == "moved"
        assert rows[0].moved_to == "assessment"

        added_leg = _manual_line(document, 2, "presenting_complaint")
        added = models.editable_lines(
            draft, document, removed=set(), additions={added_leg.assertion_id: added_leg}
        )
        row = next(line for line in added if line.assertion_id == "m0002")
        assert row.state == "added"
        assert row.moved_to is None
        assert row.label.startswith(f"{models.section_title('presenting_complaint')} - ")

    def test_the_omission_copy_names_a_line_the_clinician_removed(self) -> None:
        """Task 5.1b: a REMOVED line raises `high_risk_omission` too, so the
        acknowledgement copy must name that case."""
        copy = models.WARNING_COPY["high_risk_omission"]
        assert "a line you removed" in copy.clear_hint
        assert copy.blocks is None  # review, never a block (D14)

    def test_the_omission_copy_names_every_flagged_class_and_the_filter(self) -> None:
        """Note-routing-omissions D4 (Task 2.3): Check 4 flags any speaker's
        sides, negations and doses, so the title names the classes and no
        speaker, and the hint names the chooser's filter."""
        copy = models.WARNING_COPY["high_risk_omission"]
        assert copy.title == (
            "A side, negation, number, dose, name or medication someone said is not in the note"
        )
        assert "clinician" not in copy.title
        # Note-content-design D6 (Task C.4): the filter's widened name.
        assert "tick 'Show flagged or suggested lines only' to find them" in copy.clear_hint
        assert f"'{models.FLAGGED_FILTER_LABEL}'" in copy.clear_hint
        assert copy.clear_hint.endswith("then acknowledge.")

    def test_the_clinician_line_copy(self) -> None:
        """Validation-run6 plan D1 (Task 1.2): the second code's own copy —
        a review, never a block, naming the filter and the add path."""
        copy = models.WARNING_COPY["clinician_line_omitted"]
        assert copy.title == "A line you said is not in the note"
        assert copy.blocks is None
        assert copy.clear_hint == (
            # Answers-follow-question Task 1.2: the bracket is the executor's
            # draft until D.4.
            "Check the transcript beside the note, tick 'Show flagged or suggested lines only' "
            "to find it (if it was a question, its answer is flagged too), add it with Add line "
            "to section if it belongs, then acknowledge."
        )
        assert models.SEPARATELY_ACKNOWLEDGED_NAMES["clinician_line_omitted"] == (
            "a line you said that is not in the note (check its flagged lines)"
        )

    # --- the flagged lines (note-routing-omissions D4, Task 2.2) ------------

    def test_the_chooser_marks_a_flagged_line_and_keeps_transcript_order(
        self, tmp_path: Path
    ) -> None:
        _draft, document = _review_draft(tmp_path)
        plain = models.eligible_utterances(document, clinician_speaker=SPEAKER_2, in_note={0, 1})
        marked = models.eligible_utterances(
            document, clinician_speaker=SPEAKER_2, in_note={0, 1}, flagged={0, 3}
        )
        # Order and entries unchanged; segment 0 is in the note, so no entry.
        assert [c.segment_index for c in marked] == [c.segment_index for c in plain] == [2, 3, 4]
        for before, after in zip(plain, marked, strict=True):
            segment = document.transcript_segments[after.segment_index]
            number = f"{after.segment_index + 1}. "
            assert after.allowed_sections == before.allowed_sections
            if after.segment_index == 3:
                # Round 11 SMOKE-MED-001: the mark sits at the FRONT, after the
                # number, so neither the closed box's end cut nor the open
                # list's middle elision can hide it.
                assert after.flagged is True
                assert after.label.startswith(
                    f"{number}{models.FLAGGED_LINE_MARK}{segment.speaker}: "
                )
                assert after.label == number + models.FLAGGED_LINE_MARK + (
                    before.label.removeprefix(number)
                )
            else:
                assert after.flagged is False
                assert after.label.startswith(f"{number}{segment.speaker}: ")
                assert after.label == before.label
                assert models.FLAGGED_LINE_MARK not in after.label
        assert models.FLAGGED_LINE_MARK == "[flagged] "

    def test_a_line_editor_row_is_marked_where_the_chooser_cannot_offer_it(
        self, tmp_path: Path
    ) -> None:
        """PR-MED-001: a flagged segment the note still holds a row for —
        routed (partly covered), replaced by a typed line, or added — is
        marked on that row; a REMOVED row is not (the chooser offers it)."""
        draft, document = _review_draft(tmp_path)
        routed = models.editable_lines(draft, document, removed=set(), additions={}, flagged={1})
        row = next(line for line in routed if line.assertion_id == "x0001")
        assert row.flagged is True
        assert row.label.startswith(
            f"{models.FLAGGED_LINE_MARK}{models.section_title(row.section_key)} - "
        )
        assert all(not line.flagged for line in routed if line.segment_index != 1)
        assert all(
            not line.label.startswith(models.FLAGGED_LINE_MARK)
            for line in routed
            if line.segment_index != 1
        )

        removed = models.editable_lines(
            draft, document, removed={"x0001"}, additions={}, flagged={1}
        )
        gone = next(line for line in removed if line.assertion_id == "x0001")
        assert gone.state == "removed"
        assert gone.flagged is False
        assert models.FLAGGED_LINE_MARK not in gone.label

        typed_over = models.editable_lines(
            draft,
            document,
            removed={"x0001"},
            additions={},
            replaced={"x0001": "t0001"},
            flagged={1},
        )
        replaced_row = next(line for line in typed_over if line.assertion_id == "x0001")
        assert replaced_row.state == "replaced"
        assert replaced_row.flagged is True
        assert replaced_row.label.startswith(models.FLAGGED_LINE_MARK)

        added_leg = _manual_line(document, 2, "presenting_complaint")
        added = models.editable_lines(
            draft,
            document,
            removed=set(),
            additions={added_leg.assertion_id: added_leg},
            flagged={2},
        )
        added_row = next(line for line in added if line.assertion_id == "m0002")
        assert added_row.flagged is True
        assert added_row.label.startswith(models.FLAGGED_LINE_MARK)
        # No flagged set: the rows are exactly today's.
        assert models.editable_lines(draft, document, removed=set(), additions={}) == (
            models.editable_lines(draft, document, removed=set(), additions={}, flagged=())
        )

    def test_a_row_carries_its_check_marks_at_the_front_after_flagged(
        self, tmp_path: Path
    ) -> None:
        """Invented-text guard D5 (Task 2.6): a row whose line is in the note
        carries ``[check: <kind>] `` at the FRONT of its label, after
        ``[flagged] ``; a removed or replaced row carries none (Check 1 raises
        no code on a line that is not in the note)."""
        turns = (
            ("My left knee is sore after 3 weeks", SPEAKER_1),
            ("On examination the range of motion is limited", SPEAKER_2),
            # Unrouted, with a number: the added-row positive control.
            ("I walked to the shop 2 times this morning", SPEAKER_1),
        )
        plain = _document(
            tuple(
                TranscriptSegment(
                    start_seconds=float(index * 10),
                    end_seconds=float(index * 10 + 5),
                    speaker=speaker,
                    transcript_words=_review_words(text),
                )
                for index, (text, speaker) in enumerate(turns)
            )
        )
        exam = plain.transcript_segments[1]
        document = plain.model_copy(
            update={
                "transcript_segments": (
                    plain.transcript_segments[0],
                    exam.model_copy(
                        update={
                            "transcript_words": tuple(
                                w.model_copy(update={"suspect": True})
                                for w in exam.transcript_words
                            )
                        }
                    ),
                    plain.transcript_segments[2],
                )
            }
        )
        config = load_note_config(tmp_path / "config")
        draft = compose_draft(
            document,
            config,
            ExtractiveNoteProvider(cues=config.normalised_cues()),
            "template-a",
            clinician_speaker=SPEAKER_2,
        )
        rows = {
            row.segment_index: row
            for row in models.editable_lines(draft, document, removed=set(), additions={})
        }
        assert set(rows) == {0, 1}, "the shipped cues must route both lines"
        number, suspect = rows[0], rows[1]
        assert number.marks == ("number",)
        assert number.label == "[check: number] " + (
            f"{models.section_title(number.section_key)} - My left knee is sore after 3 weeks"
        )
        assert suspect.marks == ("possibly not speech",)
        assert suspect.label.startswith(
            f"[check: possibly not speech] {models.section_title(suspect.section_key)} - "
        )
        # Flagged first, then the check mark.
        flagged = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed=set(), additions={}, flagged={0}
            )
        }
        title = models.section_title(number.section_key)
        assert flagged[0].label.startswith(f"[flagged] [check: number] {title} - ")
        both = models.row_label(
            "Section - text", flagged=True, marks=("number", "possibly not speech")
        )
        assert both == "[flagged] [check: number] [check: possibly not speech] Section - text"
        assert models.row_label("Section - text", flagged=False, marks=()) == "Section - text"
        # Removed: not in the note, so no mark; replaced likewise.
        removed = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed={number.assertion_id}, additions={}
            )
        }
        assert removed[0].state == "removed" and removed[0].marks == ()
        assert not removed[0].label.startswith("[check:")
        replaced = {
            row.segment_index: row
            for row in models.editable_lines(
                draft,
                document,
                removed={number.assertion_id},
                additions={},
                replaced={number.assertion_id: "t0001"},
            )
        }
        assert replaced[0].state == "replaced" and replaced[0].marks == ()
        # Moved: the line is in the note as its manual leg — marked.
        leg = _manual_line(document, 0, "history_presenting_complaint")
        moved = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed={number.assertion_id}, additions={leg.assertion_id: leg}
            )
        }
        assert moved[0].state == "moved" and moved[0].marks == ("number",)
        # Added: a manual line of an unrouted segment is judged by its own words.
        added_leg = _manual_line(document, 2, "presenting_complaint")
        added = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed=set(), additions={added_leg.assertion_id: added_leg}
            )
        }
        assert added[2].state == "added" and added[2].marks == ("number",)
        assert added[2].label.startswith("[check: number] ")
        # Review round 5 LOW-002: a line whose words do not rebuild its text
        # draws no mark from Check 1 (its error blocks), so neither does its row.
        mismatched = added_leg.model_copy(
            update={
                "note_span": added_leg.note_span.model_copy(
                    update={"span_text": "I walked to the shop 3 times"}
                )
            }
        )
        unmatched = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed=set(), additions={mismatched.assertion_id: mismatched}
            )
        }
        assert unmatched[2].state == "added" and unmatched[2].marks == ()

    def test_a_row_carries_the_unsure_mark_exactly_where_check_1_does(
        self, tmp_path: Path
    ) -> None:
        """Validation-pass plan D7 (Task 3.1): the editor reads the draft's
        confirmed clinician into ``line_marks``, so a hedged line someone else
        said is marked ``[check: unsure]`` at the front of its row and the
        clinician's own hedged line is not — the same lines Check 1 marks."""
        from scribe_desktop.note import GeneratedNote, transcript_digest
        from scribe_desktop.note_check import reconstruction_warnings

        turns = (
            ("I think my left knee is sore", SPEAKER_1),
            ("On examination the knee is probably stable", SPEAKER_2),
            # Unrouted, with a hedge: the added-row positive control.
            ("Maybe I walked to the shop this morning", SPEAKER_1),
        )
        document = _document(
            tuple(
                TranscriptSegment(
                    start_seconds=float(index * 10),
                    end_seconds=float(index * 10 + 5),
                    speaker=speaker,
                    transcript_words=_review_words(text),
                )
                for index, (text, speaker) in enumerate(turns)
            )
        )
        config = load_note_config(tmp_path / "config")
        draft = compose_draft(
            document,
            config,
            ExtractiveNoteProvider(cues=config.normalised_cues()),
            "template-a",
            clinician_speaker=SPEAKER_2,
        )
        rows = {
            row.segment_index: row
            for row in models.editable_lines(draft, document, removed=set(), additions={})
        }
        assert set(rows) == {0, 1}, "the shipped cues must route both lines"
        assert rows[0].marks == ("unsure",)
        assert rows[0].label.startswith(
            f"[check: unsure] {models.section_title(rows[0].section_key)} - "
        )
        assert rows[1].marks == ()  # the clinician's own hedge
        # The same lines Check 1 marks over the same sections and clinician.
        digest = transcript_digest(document)
        note = GeneratedNote(
            session_id=draft.session_id,
            created_at=datetime(2026, 10, 13, tzinfo=UTC),
            template_profile_id=draft.template_profile_id,
            provider_name="extractive-v1",
            clinician_speaker=draft.clinician_speaker,
            transcript_digest=digest,
            config_digest=digest,
            note_sections=draft.note_sections,
        )
        checked = {
            warning.assertion_id
            for warning in reconstruction_warnings(note, document)
            if warning.note_warning_code == "hedged_source"
        }
        assert checked == {row.assertion_id for row in rows.values() if "unsure" in row.marks}
        # An added row of the patient's unrouted hedged line is judged the same.
        added_leg = _manual_line(document, 2, "presenting_complaint")
        added = {
            row.segment_index: row
            for row in models.editable_lines(
                draft, document, removed=set(), additions={added_leg.assertion_id: added_leg}
            )
        }
        assert added[2].state == "added" and added[2].marks == ("unsure",)
        # With no confirmed clinician nobody is the clinician: both rows marked.
        unconfirmed = draft.model_copy(update={"clinician_speaker": None})
        assert {
            row.segment_index: row.marks
            for row in models.editable_lines(unconfirmed, document, removed=set(), additions={})
        } == {0: ("unsure",), 1: ("unsure",)}

    def test_the_hedge_scope_marks_the_same_rows_as_check_1(self, tmp_path: Path) -> None:
        """Validation-run6 plan D5: a row whose segment is joined mid-sentence
        to a same-speaker hedge carries ``[check: unsure]`` exactly where
        Check 1 emits ``hedged_source`` — one rule (``note.quoted_line_marks``)
        for both. Every line is in the note (routed, or added by hand)."""
        from scribe_desktop.note import (
            SECTION_INDEX,
            GeneratedNote,
            GeneratedSection,
            transcript_digest,
        )
        from scribe_desktop.note_check import reconstruction_warnings

        turns = (
            ("It started on the Monday,", SPEAKER_1),  # joined to the next line's hedge
            ("I think.", SPEAKER_1),  # its own hedge
            ("It eased by the Friday.", SPEAKER_1),  # after a full stop: not joined
            ("The knee is stable,", SPEAKER_2),  # the clinician's: never marked
            ("probably.", SPEAKER_2),
        )
        document = _document(
            tuple(
                TranscriptSegment(
                    start_seconds=float(index * 10),
                    end_seconds=float(index * 10 + 5),
                    speaker=speaker,
                    transcript_words=_review_words(text),
                )
                for index, (text, speaker) in enumerate(turns)
            )
        )
        config = load_note_config(tmp_path / "config")
        draft = compose_draft(
            document,
            config,
            ExtractiveNoteProvider(cues=config.normalised_cues()),
            "template-a",
            clinician_speaker=SPEAKER_2,
        )
        routed = [
            assertion for section in draft.note_sections for assertion in section.note_assertions
        ]
        in_note = {
            assertion.note_span.source_coords.segment_index
            for assertion in routed
            if assertion.note_span.source_coords is not None
        }
        additions = {
            line.assertion_id: line
            for line in (
                _manual_line(document, index, "presenting_complaint")
                for index in range(len(turns))
                if index not in in_note
            )
        }
        grouped: dict[Any, list[Any]] = {}
        for assertion in (*routed, *additions.values()):
            grouped.setdefault(assertion.section_key, []).append(assertion)
        digest = transcript_digest(document)

        def marked(clinician: str | None) -> tuple[set[int], set[str], set[str]]:
            rows = models.editable_lines(
                draft.model_copy(update={"clinician_speaker": clinician}),
                document,
                removed=set(),
                additions=additions,
            )
            assert {row.segment_index for row in rows} == set(range(len(turns)))
            note = GeneratedNote(
                session_id=draft.session_id,
                created_at=datetime(2026, 10, 24, tzinfo=UTC),
                template_profile_id=draft.template_profile_id,
                provider_name="extractive-v1",
                clinician_speaker=clinician,
                transcript_digest=digest,
                config_digest=digest,
                note_sections=tuple(
                    GeneratedSection(section_key=key, note_assertions=tuple(grouped[key]))
                    for key in sorted(grouped, key=lambda key: SECTION_INDEX[key])
                ),
            )
            checked = {
                warning.assertion_id
                for warning in reconstruction_warnings(note, document)
                if warning.note_warning_code == "hedged_source"
            }
            unsure = [row for row in rows if "unsure" in row.marks]
            return (
                {row.segment_index for row in unsure},
                {row.assertion_id for row in unsure},
                checked,
            )

        segments, rows_marked, checked = marked(SPEAKER_2)
        assert segments == {0, 1}
        assert rows_marked == checked
        # With no confirmed clinician the clinician's joined pair is marked too.
        segments, rows_marked, checked = marked(None)
        assert segments == {0, 1, 3, 4}
        assert rows_marked == checked

    def test_the_omission_anchors_are_read_only_from_the_omission_warnings(self) -> None:
        """Every anchor of either Check 4 code — what 0.3.4's
        ``flagged_segments(warnings)`` returned, and where 0.3.5's starts
        (validation-run7 plan D1)."""
        from scribe_desktop.note import NoteWarning, SourceCoords

        warnings = (
            NoteWarning(
                note_warning_code="high_risk_omission",
                severity="review",
                source_coords=SourceCoords(4, 0, 2),
            ),
            NoteWarning(
                note_warning_code="laterality_mismatch",
                severity="review",
                source_coords=SourceCoords(1, 0, 0),
            ),
            NoteWarning(
                note_warning_code="high_risk_omission",
                severity="review",
                source_coords=SourceCoords(6, 3, 3),
            ),
            # Validation-run6 plan D1 (Task 1.2): Check 4's second code flags
            # its line too.
            NoteWarning(
                note_warning_code="clinician_line_omitted",
                severity="review",
                source_coords=SourceCoords(8, 0, 5),
            ),
            NoteWarning(
                note_warning_code="possible_next_patient",
                severity="review",
                source_coords=SourceCoords(9, 0, 1),
            ),
        )
        assert models.omission_anchors(warnings) == frozenset({4, 6, 8})
        assert models.omission_anchors(()) == frozenset()
        assert models.OMISSION_CODES == frozenset({"high_risk_omission", "clinician_line_omitted"})

    @pytest.mark.parametrize("case", SPLIT_CASES, ids=lambda case: case.name)
    def test_every_piece_of_a_flagged_joined_run_is_marked(self, case: SplitCase) -> None:
        """Validation-run7 plan D1 (Task 1.2): the ``[flagged]`` lines over
        the fixture matrix, as each cell's data says."""
        assert models.flagged_segments(case.note(), case.document()) == case.flagged

    @pytest.mark.parametrize("case", SPLIT_CASES, ids=lambda case: case.name)
    def test_no_line_0_3_4_flagged_loses_its_mark(self, case: SplitCase) -> None:
        """C4 (load-bearing), both rules on the same note: every line 0.3.4's
        chooser marked — the oracle's (``fixtures.joined_runs.flagged_v034``)
        — is still marked; the count line counts the same rows wherever
        0.3.4 and 0.3.5 agree, and never fewer."""
        note, document = case.note(), case.document()
        before = flagged_v034(note, document)
        after = models.flagged_segments(note, document)
        assert before <= after
        # Only the suspect-first-piece cell adds a line (its first piece
        # anchors the run; 0.3.4 anchored the second): D1 marks a run whole.
        assert (after - before) == (frozenset({0}) if case.name == "suspect-first-piece" else set())

    def test_no_line_0_3_4_flagged_loses_its_mark_over_every_small_tail(self) -> None:
        """C4 holds by construction (review round 14 LOW-001), pinned here
        over every three-piece tail (``fixtures.joined_runs.every_small_tail``,
        1,728 notes from the real checker). The argument: a
        ``high_risk_omission`` anchor is unchanged and ``omission_anchors``
        keeps every one; a segment 0.3.4 anchored per segment (clinician,
        wholly uncovered, a non-suspect content word, before the boundary)
        lies in a joined run whose pieces are all wholly uncovered and the
        same speaker's — so that run either holds a ``high_risk_omission``
        piece, whose anchor ``flagged_runs`` expands, or draws ONE
        ``clinician_line_omitted`` on its first piece, which it expands; the
        checker's runs and the chooser's are the same maximal runs, and Check
        6's warning is the checker's boundary. So no 0.3.4 mark is lost, and
        the run's code never draws more warnings than 0.3.4's per-segment one."""
        failures = [
            name
            for name, document, note in every_small_tail()
            if not flagged_v034(note, document) <= models.flagged_segments(note, document)
            or sum(w.note_warning_code == "clinician_line_omitted" for w in note.note_warnings)
            > len(clinician_line_anchors_v034(note, document))
        ]
        assert failures == []
        # The space reaches what the claim is about: a boundary, and a run
        # wider than its anchors.
        assert any(
            models.next_patient_segment(note.note_warnings) is not None
            for _name, _document, note in every_small_tail()
        )
        assert any(
            models.flagged_runs(note, document) - models.omission_anchors(note.note_warnings)
            for _name, document, note in every_small_tail()
        )

    def test_the_flagged_runs_are_the_anchors_runs_before_the_cut(self) -> None:
        """``flagged_runs`` — THE rule the harness's credit reads (C5) —
        expands only clinician-spoken, wholly uncovered anchors before the
        cut; a patient's anchor, a partly covered one and one at or past the
        cut stay out of it (peer round 1 PR-MED-001: they keep their own
        marks through ``omission_anchors``)."""
        expected = {
            "comma-split": {1, 2, 3},
            "high-risk-piece": {0, 1, 2},
            "suspect-first-piece": {0, 1},
            "boundary-truncates": {2, 3},
            "tail-anchors": {2},
            "patient-split": set(),
            "no-confirmed-clinician": set(),
        }
        for case in SPLIT_CASES:
            if case.name in expected:
                got = models.flagged_runs(case.note(), case.document())
                assert got == expected[case.name], case.name
        (tail,) = [case for case in SPLIT_CASES if case.name == "tail-anchors"]
        note = tail.note()
        assert models.next_patient_segment(note.note_warnings) == 3
        # The clinician's high_risk_omission anchors AT (3) and PAST (4) the
        # cut: marked, never expanded.
        assert models.omission_anchors(note.note_warnings) == frozenset({2, 3, 4})
        assert models.flagged_segments(note, tail.document()) == frozenset({2, 3, 4})

    @pytest.mark.parametrize("anchor", [-1, -5, 2, 7])
    def test_an_anchor_outside_the_transcript_keeps_its_own_mark_and_adds_no_run(
        self, anchor: int
    ) -> None:
        """Review round 15 PR-LOW-001: a warning's coordinates are not
        validated, so a stored note could anchor a negative index or one past
        the segment count. Such an anchor adds no run and raises nothing (a
        negative one would otherwise index from the end and reach
        ``joined_run``'s ``ValueError``, or an ``IndexError``); the chooser
        returns it as its own mark, as 0.3.4 did. Both ways: the same note
        anchored INSIDE, on segment 1, expands the comma-joined run 0-1."""
        from scribe_desktop.note import NoteWarning, SourceCoords

        document = split_document(("keep walking,", CLINICIAN), ("every morning.", CLINICIAN))

        def anchored(index: int) -> Any:
            warning = NoteWarning(
                note_warning_code="high_risk_omission",
                severity="review",
                source_coords=SourceCoords(index, 0, 0),
            )
            return quoted_note(document, (), warnings=(warning,))

        outside = anchored(anchor)
        assert models.flagged_runs(outside, document) == frozenset()
        assert models.flagged_segments(outside, document) == frozenset({anchor})
        inside = anchored(1)
        assert models.flagged_runs(inside, document) == frozenset({0, 1})
        assert models.flagged_segments(inside, document) == frozenset({0, 1})

    def test_the_count_line_counts_left_out_lines_with_every_piece(self) -> None:
        """The count line's text is unchanged: it counts the flagged ROWS,
        every piece of a split line among them, as 0.3.4 did."""
        (case,) = [c for c in SPLIT_CASES if c.name == "comma-split"]
        flagged = models.flagged_segments(case.note(), case.document())
        assert models.flagged_count_line(flagged, flagged).startswith(
            "3 flagged lines are not in the note"
        )

    def test_the_count_line_counts_and_names_the_lines_the_chooser_cannot_offer(
        self,
    ) -> None:
        """Validation-run6 plan Task 1.2: the wording covers both omission
        codes — a line the clinician said, or a flagged word anyone said —
        and, since answers-follow-question Task 1.2, the reply to a question
        the clinician asked (the executor's draft until D.4)."""
        classes = (
            "(a line you said, an answer to a question you asked, or a side, negation, "
            "number, dose, name or medication someone said)."
        )
        assert models.flagged_count_line((), ()) == ""
        assert models.flagged_count_line({4}, {4, 5}) == (
            f"1 flagged line is not in the note {classes}"
        )
        assert models.flagged_count_line({4, 6}, {4, 6}) == (
            f"2 flagged lines are not in the note {classes}"
        )
        # Segment 6 (line 7) is not offered: named by its transcript line number.
        assert models.flagged_count_line({4, 6}, {4}) == (
            f"2 flagged lines are not in the note {classes} "
            "Line 7 is replaced or partly in the note - see its row below."
        )
        assert models.flagged_count_line({11, 4, 6}, {4}) == (
            f"3 flagged lines are not in the note {classes} "
            "Lines 7, 12 are replaced or partly in the note - see their rows below."
        )

    def test_acknowledge_all_never_clears_the_omission_warning(self) -> None:
        """Note-routing-omissions D4: "Acknowledge all" clears every open
        review code but the omission warning, which only its own row clears."""

        def group(code: str) -> models.WarningGroup:
            return models.WarningGroup(code, "review", 1, code, None, "hint", ())

        summary = models.WarningSummary(
            review=(group("clinician_asserted"), group("high_risk_omission"), group("mapping_drop"))
        )
        # Invented-text guard D5: the two per-line codes joined the set;
        # validation-pass plan D5 (Task 1.3): Check 6 joined it; validation-run6
        # plan D1 (Task 1.2): Check 4's second code joined it.
        assert models.SEPARATELY_ACKNOWLEDGED_CODES == frozenset(
            {
                "high_risk_omission",
                "clinician_line_omitted",
                "number_source",
                "suspect_source",
                "possible_next_patient",
            }
        )
        assert models.acknowledge_all_codes(summary, ()) == ("clinician_asserted", "mapping_drop")
        assert models.acknowledge_all_codes(summary, {"mapping_drop"}) == ("clinician_asserted",)
        # Nothing left for the button: only the omission is open.
        assert models.acknowledge_all_codes(summary, {"clinician_asserted", "mapping_drop"}) == ()
        assert models.acknowledge_all_codes(models.WarningSummary(), ()) == ()

    def test_acknowledge_all_never_clears_the_line_mark_codes(self) -> None:
        """Invented-text guard D5 (Task 2.5): a mixed set clears every other
        review code; with only the per-line codes open the button has nothing
        to do; the unknown-version code (Task 2.8) is NOT sticky."""

        def group(code: str) -> models.WarningGroup:
            return models.WarningGroup(code, "review", 1, code, None, "hint", ())

        mixed = models.WarningSummary(
            review=(
                group("number_source"),
                group("clinician_asserted"),
                group("suspect_source"),
                group("unknown_review_warning"),
            )
        )
        assert models.acknowledge_all_codes(mixed, ()) == (
            "clinician_asserted",
            "unknown_review_warning",
        )
        only_marks = models.WarningSummary(
            review=(group("number_source"), group("suspect_source"))
        )
        assert models.acknowledge_all_codes(only_marks, ()) == ()
        assert "unknown_review_warning" not in models.SEPARATELY_ACKNOWLEDGED_CODES

    def test_acknowledge_all_clears_the_unsure_mark(self) -> None:
        """Validation-pass plan D7: ``hedged_source`` marks its lines like the
        guard's two codes but is NOT separately acknowledged — "Acknowledge
        all" clears it, and its copy names the mark it puts on a line."""
        from scribe_desktop.note import NoteWarning

        assert "hedged_source" not in models.SEPARATELY_ACKNOWLEDGED_CODES
        summary = models.summarise_warnings(
            (
                NoteWarning(note_warning_code="number_source", severity="review"),
                NoteWarning(note_warning_code="hedged_source", severity="review"),
                NoteWarning(note_warning_code="hedged_source", severity="review"),
            )
        )
        assert [(group.code, group.count) for group in summary.review] == [
            ("number_source", 1),
            ("hedged_source", 2),
        ]
        assert models.acknowledge_all_codes(summary, ()) == ("hedged_source",)
        copy = models.WARNING_COPY["hedged_source"]
        assert copy.title == "A quoted line says the speaker was unsure"
        assert copy.blocks is None  # review, never a block
        assert copy.clear_hint == (
            "Check each line marked [check: unsure] against the transcript beside the note, "
            "then acknowledge."
        )
        assert "unsure" not in models.ACKNOWLEDGE_ALL_TOOLTIP

    def test_complete_names_an_open_line_mark_group(self) -> None:
        """Task 2.5: the per-line groups count where Complete reads them —
        after "Acknowledge all" an open per-line group keeps Complete refused
        with the acknowledgement reason, and its own Acknowledge releases it.
        (``complete_block_reason`` is generic by design: it names the open
        KIND of block, never one code — review round 5 LOW-003.)"""
        from scribe_desktop.note import NoteWarning

        summary = models.summarise_warnings(
            (
                NoteWarning(note_warning_code="clinician_asserted", severity="review"),
                NoteWarning(note_warning_code="number_source", severity="review"),
            )
        )
        acknowledged = set(models.acknowledge_all_codes(summary, ()))
        assert acknowledged == {"clinician_asserted"}

        def state(acked: set[str]) -> models.NoteReviewState:
            open_groups = sum(1 for group in summary.review if group.code not in acked)
            return models.NoteReviewState(
                has_note=True, note_saved=True, unacknowledged_reviews=open_groups
            )

        assert models.complete_block_reason(state(acknowledged)) == (
            "Acknowledge the note review warnings before completing."
        )
        assert models.complete_block_reason(state(acknowledged | {"number_source"})) is None


class TestPossibleNextPatient:
    """Validation-pass plan D5 / D6 (Tasks 1.3 and 1.4): Check 6's copy, its
    acknowledgement and the chooser's front mark."""

    @staticmethod
    def _warning(segment_index: int) -> Any:
        from scribe_desktop.note import NoteWarning, SourceCoords

        return NoteWarning(
            note_warning_code="possible_next_patient",
            severity="review",
            source_coords=SourceCoords(segment_index, 0, 0),
        )

    def test_the_copy(self) -> None:
        copy = models.WARNING_COPY["possible_next_patient"]
        assert copy.title == "The note stops where a new patient may have arrived"
        assert copy.blocks is None  # review, never a block
        # Validation-pass Task 4.1: the hint names "Remove lines" now that it
        # exists (D5), and the way there — on the Review screen since the UI
        # refresh plan's Task 4.1.
        assert copy.clear_hint == (
            "Later lines were left out - add back any that belong with Add line to section, "
            "then acknowledge. If they are another patient's, use Cancel review and "
            "regenerate, then remove them from the recording on the Review screen."
        )

    def test_the_acknowledge_all_tooltip_names_every_separately_acknowledged_code(
        self,
    ) -> None:
        """Peer round 14 PR-LOW-001: the tooltip lists exactly the codes the
        button skips, from the one source both read — a fifth code changes
        the exact text pinned here, and a code without words cannot exist."""
        names = models.SEPARATELY_ACKNOWLEDGED_NAMES
        assert frozenset(names) == models.SEPARATELY_ACKNOWLEDGED_CODES
        assert all(name in models.ACKNOWLEDGE_ALL_TOOLTIP for name in names.values())
        assert models.ACKNOWLEDGE_ALL_TOOLTIP == (
            "Acknowledges every review warning except those that each need their own "
            "Acknowledge: something said that is not in the note (check its flagged lines), "
            "a line you said that is not in the note (check its flagged lines), "
            "a quoted line with a number (check each line marked [check: number]), "
            "a quoted line that may not be speech (check each line marked "
            "[check: possibly not speech]) and a note that stops where a new patient may "
            "have arrived (check the lines marked [next patient?])."
        )
        # Validation-run6 plan D3: the name quotes the chooser's mark itself.
        assert models.NEXT_PATIENT_LINE_MARK.strip() in names["possible_next_patient"]

    def test_acknowledge_all_leaves_it_and_its_own_acknowledge_clears_it(self) -> None:
        from scribe_desktop.note import NoteWarning

        summary = models.summarise_warnings(
            (
                NoteWarning(note_warning_code="clinician_asserted", severity="review"),
                self._warning(5),
            )
        )
        acknowledged = set(models.acknowledge_all_codes(summary, ()))
        assert acknowledged == {"clinician_asserted"}

        def state(acked: set[str]) -> models.NoteReviewState:
            open_groups = sum(1 for group in summary.review if group.code not in acked)
            return models.NoteReviewState(
                has_note=True, note_saved=True, unacknowledged_reviews=open_groups
            )

        assert models.complete_block_reason(state(acknowledged)) == (
            "Acknowledge the note review warnings before completing."
        )
        assert models.complete_block_reason(state(acknowledged | {"possible_next_patient"})) is None

    def test_the_chooser_reads_the_boundary_from_check_6(self) -> None:
        from scribe_desktop.note import NoteWarning, SourceCoords

        assert models.next_patient_segment(()) is None
        omission = NoteWarning(
            note_warning_code="high_risk_omission",
            severity="review",
            source_coords=SourceCoords(2, 0, 0),
        )
        assert models.next_patient_segment((omission,)) is None
        assert models.next_patient_segment((omission, self._warning(4))) == 4

    def test_the_front_mark_order(self) -> None:
        """The practitioner's front-mark decision (2026-10-13): ``N.``, then
        ``[flagged]``, then ``[next patient?]`` (short since the validation-run6
        plan's D3), then the speaker, then the guard's ``[possibly not speech]``
        before the words — and a line before the boundary carries no new mark."""
        document = _boundary_document()
        choices = {
            choice.segment_index: choice
            for choice in models.eligible_utterances(
                document,
                clinician_speaker=SPEAKER_2,
                in_note={0},
                flagged={1, 3, 4},
                boundary=3,
            )
        }
        assert models.NEXT_PATIENT_LINE_MARK == "[next patient?] "
        assert choices[1].label == "2. [flagged] speaker_2: See you next week."
        assert choices[2].label == "3. speaker_1: Hello, come in."
        assert choices[3].label == "4. [flagged] [next patient?] speaker_1: My left hip is sore."
        assert choices[4].label == (
            "5. [flagged] [next patient?] speaker_1: [possibly not speech] Left knee two."
        )
        assert choices[3].flagged is True
        # Not flagged, after the boundary: the mark alone after the number.
        unflagged = models.eligible_utterances(
            document, clinician_speaker=SPEAKER_2, in_note={0}, boundary=3
        )
        assert unflagged[2].label == "4. [next patient?] speaker_1: My left hip is sore."
        # Validation-run6 plan D3: both front marks sit before the speaker, and
        # the 60-character cut applies to the words alone — a long line keeps
        # all its marks whole.
        words = " ".join(["walking"] * 20)
        segments = list(document.transcript_segments)
        segments[3] = segments[3].model_copy(update={"transcript_words": _review_words(words)})
        long_document = document.model_copy(update={"transcript_segments": tuple(segments)})
        [long_choice] = [
            c
            for c in models.eligible_utterances(
                long_document, clinician_speaker=SPEAKER_2, in_note={0}, flagged={3}, boundary=3
            )
            if c.segment_index == 3
        ]
        assert long_choice.label == (
            "4. [flagged] [next patient?] speaker_1: " + words[:60].rstrip() + "..."
        )
        # No boundary: today's labels, unchanged.
        plain = models.eligible_utterances(document, clinician_speaker=SPEAKER_2, in_note={0})
        assert [c.label for c in plain] == [
            "2. speaker_2: See you next week.",
            "3. speaker_1: Hello, come in.",
            "4. speaker_1: My left hip is sore.",
            "5. speaker_1: [possibly not speech] Left knee two.",
        ]


def _boundary_document() -> TranscriptDocument:
    """Five invented lines; the last is marked suspect by the guard."""
    turns = (
        ("My right knee is sore.", SPEAKER_1, False),
        ("See you next week.", SPEAKER_2, False),
        ("Hello, come in.", SPEAKER_1, False),
        ("My left hip is sore.", SPEAKER_1, False),
        ("Left knee two.", SPEAKER_1, True),
    )
    return TranscriptDocument(
        session_id="f" * 32,
        created_at=datetime(2026, 10, 13, 12, 0, tzinfo=UTC),
        model_name="mock",
        sample_rate=SAMPLE_RATE,
        transcript_segments=tuple(
            TranscriptSegment(
                start_seconds=float(index * 10),
                end_seconds=float(index * 10 + 5),
                speaker=speaker,
                transcript_words=tuple(
                    word.model_copy(update={"suspect": suspect})
                    for word in _review_words(text)
                ),
            )
            for index, (text, speaker, suspect) in enumerate(turns)
        ),
    )


class TestUnmarkedSelection:
    """Invented-text guard decision 0.5 (review round 5 MED-001): the note
    panel's selection is copied from the mark-free rendering."""

    _BARE = "Plan\nReview in two weeks\nIce pack advised  [pre-filled by your config]"
    _CLEAN = (
        "Plan\nReview in two weeks  [check: number]\nIce pack advised  [pre-filled by your config]"
    )
    _VERBATIM_BARE = "Plan:\n  - Review in two weeks  [from transcript]"
    _VERBATIM = "Plan:\n  - Review in two weeks  [check: number - from transcript]"

    def test_the_whole_selection_is_the_mark_free_rendering(self) -> None:
        for shown, bare in ((self._CLEAN, self._BARE), (self._VERBATIM, self._VERBATIM_BARE)):
            assert models.unmarked_selection(shown, bare, 0, len(shown)) == bare

    def test_a_part_keeps_the_text_around_a_mark_and_drops_the_mark(self) -> None:
        start = self._CLEAN.index("Review")
        end = self._CLEAN.index("\nIce")
        assert models.unmarked_selection(self._CLEAN, self._BARE, start, end) == (
            "Review in two weeks"
        )
        start = self._VERBATIM.index("two")
        assert models.unmarked_selection(
            self._VERBATIM, self._VERBATIM_BARE, start, len(self._VERBATIM)
        ) == "two weeks  [from transcript]"

    def test_a_selection_inside_a_mark_is_empty(self) -> None:
        start = self._CLEAN.index("check: number")
        end = start + len("check: number")
        assert models.unmarked_selection(self._CLEAN, self._BARE, start, end) == ""

    def test_no_mark_is_the_selection_as_shown(self) -> None:
        assert models.unmarked_selection(self._BARE, self._BARE, 5, 11) == self._BARE[5:11]

    def test_the_bare_text_is_read_as_qt_shows_it(self) -> None:
        """A no-break space (and a line or paragraph separator) reads as
        Qt's ``toPlainText`` shows it, so such a note still copies."""
        shown = "Plan\nReview in two weeks"
        marked = "Plan\nReview in two weeks  [check: number]"
        for bare in (
            "Plan\nReview in" + chr(0x00A0) + "two weeks",  # a no-break space
            "Plan" + chr(0x2029) + "Review in two weeks",  # a paragraph separator
            "Plan" + chr(0x2028) + "Review in two weeks",  # a line separator
            "Plan\r\nReview in two weeks",  # review round 6 LOW-001
            "Plan\rReview in two weeks",
        ):
            assert models.unmarked_selection(shown, bare, 0, len(shown)) == shown, repr(bare)
            assert models.unmarked_selection(marked, bare, 0, len(marked)) == shown, repr(bare)

    def test_the_walk_finds_an_embedding_wherever_one_exists(self) -> None:
        """Review round 6 LOW-003: a mark that repeats a character of the
        text after it still aligns — the walk never fails where an embedding
        exists — and the prose marks line, inserted as a whole line, drops."""
        shown = "Plan\nA line\n[includes 1 line check: number]\n\nNext"
        bare = "Plan\nA line\n\nNext"
        assert models.unmarked_selection(shown, bare, 0, len(shown)) == bare
        shown = "x  [check: number]  [check: possibly not speech]\ny"
        assert models.unmarked_selection(shown, "x\ny", 0, len(shown)) == "x\ny"

    def test_a_panel_showing_something_else_places_nothing(self) -> None:
        """Not insertions only (a word the bare text has and the panel does
        not): None, so the caller places nothing — fail closed."""
        assert models.unmarked_selection("Plan\nReview soon", self._BARE, 0, 10) is None

    def test_qt_positions_are_utf16_code_units(self) -> None:
        text = "a\U0001f600b"  # one character outside the BMP: two UTF-16 units
        assert models.utf16_to_index(text, 0) == 0
        assert models.utf16_to_index(text, 1) == 1
        assert models.utf16_to_index(text, 3) == 2
        assert models.utf16_to_index(text, 4) == 3
        assert models.utf16_to_index("plain", 3) == 3
        assert models.utf16_to_index("plain", 99) == len("plain")


class TestClipboardFormats:
    """Cliniko workflow safeguards plan Task 8.2: the formats a copied note
    carries to keep it out of Windows clipboard history and cloud sync."""

    def test_the_name_to_payload_map_is_pinned(self) -> None:
        zero = b"\x00\x00\x00\x00"
        assert models.clipboard_mime_formats() == {
            "ExcludeClipboardContentFromMonitorProcessing": zero,
            "CanIncludeInClipboardHistory": zero,
            "CanUploadToCloudClipboard": zero,
        }

    def test_the_payloads_are_little_endian_dword_zero(self) -> None:
        for payload in models.clipboard_mime_formats().values():
            assert len(payload) == 4 and int.from_bytes(payload, "little") == 0

    def test_each_call_returns_a_fresh_map(self) -> None:
        first = models.clipboard_mime_formats()
        first.clear()
        assert len(models.clipboard_mime_formats()) == 3

    def test_the_qt_windows_mime_type(self) -> None:
        assert (
            models.windows_clipboard_mime_type("CanUploadToCloudClipboard")
            == 'application/x-qt-windows-mime;value="CanUploadToCloudClipboard"'
        )


# ---------------------------------------------------------------------------
# Writing styles (note-learning plan D7; Phase 3 Task 3.1): which of the four
# styles may be chosen and why not, the fallback line for a style the app
# cannot honour yet, and the saved setting. The availability seams
# (`model_available`, `style_present`) are always passed: these tests never
# stat the default learned-style store.
# ---------------------------------------------------------------------------


class TestStyleOptions:
    @staticmethod
    def _options(*, model: bool, present: bool) -> dict[str, models.StyleOption]:
        return {
            option.style: option
            for option in models.style_options(
                model_available=lambda: model, style_present=lambda root: present
            )
        }

    def test_the_options_are_the_four_styles_in_order_with_their_labels(self) -> None:
        options = models.style_options(
            model_available=lambda: False, style_present=lambda root: False
        )
        assert tuple(option.style for option in options) == models.NOTE_STYLES
        assert tuple(option.label for option in options) == tuple(
            models.STYLE_LABELS[style] for style in models.NOTE_STYLES
        )

    def test_no_model_and_no_learned_style_disables_both_prose_styles(self) -> None:
        options = self._options(model=False, present=False)
        assert tuple(options[style].enabled for style in models.NOTE_STYLES) == (
            True,
            True,
            False,
            False,
        )
        assert options["verbatim"].reason is None
        assert options["clean"].reason is None
        own_voice = options["own_voice"].reason or ""
        assert models.language_model_absent_reason() in own_voice
        assert models.STYLE_PROFILE_EMPTY_REASON in own_voice
        narrative = options["narrative"].reason or ""
        assert models.language_model_absent_reason() in narrative
        assert models.STYLE_PROFILE_EMPTY_REASON not in narrative

    def test_a_learned_style_without_the_model_leaves_only_the_model_clause(self) -> None:
        options = self._options(model=False, present=True)
        assert tuple(options[style].enabled for style in models.NOTE_STYLES) == (
            True,
            True,
            False,
            False,
        )
        own_voice = options["own_voice"].reason or ""
        assert models.language_model_absent_reason() in own_voice
        assert models.STYLE_PROFILE_EMPTY_REASON not in own_voice

    def test_the_model_without_a_learned_style_disables_own_voice_alone(self) -> None:
        options = self._options(model=True, present=False)
        assert tuple(options[style].enabled for style in models.NOTE_STYLES) == (
            True,
            True,
            False,
            True,
        )
        assert options["own_voice"].reason == (
            f"{models.STYLE_LABELS['own_voice']} {models.STYLE_PROFILE_EMPTY_REASON}."
        )
        assert options["narrative"].reason is None

    def test_with_both_every_style_is_available_and_no_reason_is_shown(self) -> None:
        options = self._options(model=True, present=True)
        assert all(options[style].enabled for style in models.NOTE_STYLES)
        assert all(options[style].reason is None for style in models.NOTE_STYLES)

    def test_only_a_prose_style_has_a_fallback_line(self) -> None:
        assert models.style_fallback_line("verbatim") is None
        assert models.style_fallback_line("clean") is None
        for style in ("own_voice", "narrative"):
            line = models.style_fallback_line(style) or ""
            assert models.STYLE_LABELS[style] in line
            assert models.language_model_absent_reason() in line

    def test_the_fallback_line_names_the_reasons_it_is_given(self) -> None:
        # Phase H round 24 MED-005.
        line = models.style_fallback_line("own_voice", ("needs x", "needs y"))
        assert line is not None
        assert "needs x; needs y" in line
        assert line.endswith("- this note is shown as Clean clinical.")
        assert models.style_fallback_line("clean", ("needs x",)) is None

    def test_style_options_carry_their_bare_reasons(self) -> None:
        options = self._options(model=False, present=False)
        assert options["own_voice"].reasons == (
            models.language_model_absent_reason(),
            models.STYLE_PROFILE_EMPTY_REASON,
        )
        assert options["narrative"].reasons == (models.language_model_absent_reason(),)
        assert options["clean"].reasons == ()

    def test_the_saved_style_round_trips_and_an_unreadable_file_names_itself(
        self, tmp_path: Path
    ) -> None:
        from scribe_desktop.note_config import (
            DEFAULT_NOTE_STYLE,
            PRACTITIONER_SETTINGS_FILENAME,
        )

        assert models.read_note_style(tmp_path) == models.NoteStyleChoice(
            DEFAULT_NOTE_STYLE, None
        )

        path = models.save_note_style("narrative", config_root=tmp_path)
        assert path.exists()
        assert models.read_note_style(tmp_path) == models.NoteStyleChoice("narrative", None)

        (tmp_path / PRACTITIONER_SETTINGS_FILENAME).write_text("{not json", encoding="utf-8")
        choice = models.read_note_style(tmp_path)
        assert choice.style == DEFAULT_NOTE_STYLE
        assert (choice.reason or "").startswith("Writing style setting unreadable")

    def test_the_first_run_banner_asks_for_a_style_only_while_none_is_learned(self) -> None:
        assert models.first_run_banner_text(style_present=True) == models.FIRST_RUN_BANNER
        assert models.first_run_banner_text(style_present=False) == (
            f"{models.FIRST_RUN_BANNER}\n{models.FIRST_RUN_STYLE_LINE}"
        )

    def test_the_language_model_is_available_only_with_runtime_and_file(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Task 4.4: a stat of the pinned file AND an importable runtime —
        never a load, never a decrypt (the Practitioner tab's poll asks it)."""
        from scribe_desktop import language_model as lm

        monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
        monkeypatch.setattr(models, "language_runtime_importable", lambda: True)
        assert models.language_model_available() is False  # no file
        path = lm.default_language_model_path()
        path.parent.mkdir(parents=True)
        path.write_bytes(b"not verified here")
        assert models.language_model_available() is True
        monkeypatch.setattr(models, "language_runtime_importable", lambda: False)
        assert models.language_model_available() is False  # no runtime


class TestChromeView:
    """Cliniko workflow safeguards plan Task 4.5: the Session screen's
    Chrome lines and the refusal wording."""

    def test_no_bridge_shows_nothing(self) -> None:
        assert models.chrome_view_text(models.ChromeView()) == ""

    @pytest.mark.parametrize(
        "link, first",
        [
            ("waiting", models.CHROME_WAITING_LINE),
            ("connected", models.CHROME_CONNECTED_LINE),
            ("unavailable", models.CHROME_UNAVAILABLE_LINE),
        ],
    )
    def test_the_link_line_leads_and_hands_free_follows(self, link: str, first: str) -> None:
        lines = models.chrome_view_text(models.ChromeView(link=link)).split("\n")
        assert lines == [
            first,
            "Pause hotkey: not set up.",
            'Spoken pause: say "scribe pause" while recording to pause.',
        ]

    @pytest.mark.parametrize(
        "hotkey, line",
        [
            ("not_set_up", "Pause hotkey: not set up."),
            ("on", "Pause hotkey: Ctrl+Shift+F9 pauses the recording and resumes it."),
            (
                "failed",
                "Pause hotkey unavailable - Windows would not reserve Ctrl+Shift+F9 (another "
                "program may be using it). Use Pause and Resume here or in Chrome's side panel.",
            ),
            ("unknown", "Pause hotkey: not set up."),
        ],
    )
    def test_the_hotkey_line_follows_its_status(self, hotkey: str, line: str) -> None:
        """Task 7.1 (D7): the real status replaces Phase 4's "not set up"."""
        view = models.ChromeView(link="connected", hotkey=hotkey, hotkey_chord="Ctrl+Shift+F9")
        assert models.chrome_view_text(view).split("\n")[1] == line

    @pytest.mark.parametrize(
        "spoken, line",
        [
            ("idle", models.SPOKEN_PAUSE_LINES["idle"]),
            ("on", models.SPOKEN_PAUSE_LINES["on"]),
            ("unavailable", models.CHROME_SPOKEN_PAUSE_UNAVAILABLE_LINE),
        ],
    )
    def test_the_spoken_pause_line_follows_its_state(self, spoken: str, line: str) -> None:
        view = models.ChromeView(link="connected", spoken_pause=spoken)
        assert models.chrome_view_text(view).split("\n")[2] == line
        assert "{" not in line

    def test_the_new_consultation_warning_has_its_own_line(self) -> None:
        """Task 7.3 (D8): a warning line; it says nothing was paused."""
        view = models.ChromeView(link="connected", new_consultation=True)
        lines = models.chrome_view_text(view).split("\n")
        assert lines[-1] == models.NEW_CONSULTATION_WARNING_LINE
        assert "nothing has been paused" in models.NEW_CONSULTATION_WARNING_LINE
        assert models.NEW_CONSULTATION_WARNING_LINE not in models.chrome_view_text(
            models.ChromeView(link="connected")
        )

    def test_a_linked_live_session_names_patient_and_clinic(self) -> None:
        text = models.chrome_view_text(
            models.ChromeView(link="connected", patient="Jan Citizen", clinic="Northside")
        )
        assert "Recording for Jan Citizen - Northside." in text
        unverified = models.chrome_view_text(
            models.ChromeView(link="connected", clinic="Northside")
        )
        assert "Recording for a patient (name not verified) - Northside." in unverified

    @pytest.mark.parametrize(
        "phase, line",
        [
            ("recording", "Recording for Jan Citizen - Northside."),
            ("paused", "Recording for Jan Citizen - Northside."),
            ("finishing", "Finishing Jan Citizen - Northside..."),
            ("queued", "Ready for review: Jan Citizen - Northside."),
        ],
    )
    def test_the_live_line_follows_the_phase(self, phase: str, line: str) -> None:
        view = models.ChromeView(
            link="connected", patient="Jan Citizen", clinic="Northside", phase=phase
        )
        assert line in models.chrome_view_text(view).split("\n")

    def test_the_block_has_its_own_line(self) -> None:
        view = models.ChromeView(link="connected", clinic="Northside", blocked=True)
        assert models.BLOCK_DESKTOP_LINE in models.chrome_view_text(view).split("\n")

    def test_pause_cues_cover_every_reason_and_name_nobody(self) -> None:
        from scribe_desktop.context_rules import PauseReason

        assert set(models.PAUSE_CUES) == {reason.value for reason in PauseReason}
        linked = models.pause_cue_text("note_changed", linked=True)
        assert linked == models.PAUSE_CUES["note_changed"] + models.PAUSE_CUE_LINKED_TAIL
        unlinked = models.pause_cue_text("suspend", linked=False)
        assert unlinked == models.PAUSE_CUES["suspend"] + models.PAUSE_CUE_UNLINKED_TAIL
        assert "pipe_down" in models.CHROME_REFUSALS

    def test_recheck_spoken_pause_and_refusal_lines(self) -> None:
        from scribe_desktop.encounter import NoteRefusal

        text = models.chrome_view_text(
            models.ChromeView(
                link="connected",
                clinic="Northside",
                recheck="refused",
                recheck_reason=NoteRefusal.NOTE_NOT_FOUND,
                spoken_pause="unavailable",
                refusal="Open the patient's treatment note in Cliniko first.",
            )
        )
        lines = text.split("\n")
        assert lines[2].startswith("Cliniko did not verify the note after Chrome reconnected: ")
        assert "{reason}" not in text
        assert models.CHROME_SPOKEN_PAUSE_UNAVAILABLE_LINE in lines
        assert models.SPOKEN_PAUSE_LINES["idle"] not in lines
        assert lines[-1] == (
            "Refused from Chrome: Open the patient's treatment note in Cliniko first."
        )

    def test_every_recheck_line_formats(self) -> None:
        for key in models.CHROME_RECHECK_LINES:
            text = models.chrome_view_text(
                models.ChromeView(link="connected", clinic="Northside", recheck=key)
            )
            assert "{" not in text

    def test_refusal_codes_fit_the_protocol_and_cover_start_refusals(self) -> None:
        import re

        from scribe_desktop.encounter import NoteRefusal, StartRefusal
        from scribe_desktop.protocol import LIMITS, REASON_PATTERN

        assert {r.value for r in StartRefusal} <= set(models.CHROME_REFUSALS)
        for code in models.CHROME_REFUSALS:
            assert re.fullmatch(REASON_PATTERN, code)
            for note_refusal in (None, *NoteRefusal):
                message = models.chrome_refusal_message(code, note_refusal)
                assert "{" not in message and "\n" not in message
                assert len(message) <= LIMITS["max_message_chars"]
        assert models.chrome_refusal_message("no-such-code") == models.CHROME_REFUSALS["failed"]


class TestHeaderAndRailCue:
    """UI refresh plan Task 3.4 (D4, C8): the window header's Chrome text is
    built from the view's own fields — the link line, then the live line only
    with a clinic — and the rail's cue comes from the session state alone."""

    def test_no_bridge_shows_nothing(self) -> None:
        assert models.header_link_text(models.ChromeView()) == ""
        assert models.header_link_text(models.ChromeView(), live=False) == ""

    @pytest.mark.parametrize(
        "link, line",
        [
            ("waiting", models.CHROME_WAITING_LINE),
            ("connected", models.CHROME_CONNECTED_LINE),
            ("unavailable", models.CHROME_UNAVAILABLE_LINE),
            ("unknown", models.CHROME_WAITING_LINE),
        ],
    )
    def test_without_a_clinic_only_the_link_line(self, link: str, line: str) -> None:
        """The hotkey, recheck, block, warning and refusal lines the Record
        page shows never reach the header."""
        from scribe_desktop.encounter import NoteRefusal

        view = models.ChromeView(
            link=link,
            hotkey="not_set_up",
            recheck="refused",
            recheck_reason=NoteRefusal.NOTE_NOT_FOUND,
            refusal="Open the patient's treatment note in Cliniko first.",
            spoken_pause="unavailable",
            new_consultation=True,
            blocked=True,
            system_pause_failed=("suspend", "lock"),
        )
        assert models.header_link_text(view) == line
        assert models.header_link_text(view, live=False) == line
        assert len(models.chrome_view_text(view).split("\n")) > 1  # the Record page's own

    @pytest.mark.parametrize(
        "phase, live_line",
        [
            ("recording", "Recording for Jan Citizen - Northside."),
            ("paused", "Recording for Jan Citizen - Northside."),
            ("finishing", "Finishing Jan Citizen - Northside..."),
            ("queued", "Ready for review: Jan Citizen - Northside."),
        ],
    )
    def test_with_a_clinic_two_lines(self, phase: str, live_line: str) -> None:
        view = models.ChromeView(
            link="connected",
            patient="Jan Citizen",
            clinic="Northside",
            phase=phase,
            hotkey="not_set_up",
            refusal="Open the patient's treatment note in Cliniko first.",
            blocked=True,
        )
        assert models.header_link_text(view).split("\n") == [
            models.CHROME_CONNECTED_LINE,
            live_line,
        ]
        # The same live line as the Record page's own lines.
        assert live_line in models.chrome_view_text(view).split("\n")

    def test_an_unverified_patient_is_never_named(self) -> None:
        view = models.ChromeView(link="connected", clinic="Northside")
        assert models.header_link_text(view).split("\n")[1] == (
            "Recording for a patient (name not verified) - Northside."
        )

    def test_withheld_the_live_line_goes(self) -> None:
        view = models.ChromeView(link="connected", patient="Jan Citizen", clinic="Northside")
        withheld = models.header_link_text(view, live=False)
        assert withheld == models.CHROME_CONNECTED_LINE
        assert "Jan Citizen" not in withheld and "Northside" not in withheld

    @pytest.mark.parametrize("state", list(SessionState))
    def test_the_rail_cue_for_every_state(self, state: SessionState) -> None:
        expected = {SessionState.RECORDING: "REC", SessionState.PAUSED: "PAUSED"}.get(state, "")
        assert models.rail_cue_text(state) == expected


# --- the section suggestions (note-content-design plan Task C.3; D6, D9; C8, C10) ---


def _suggestion_document(turns: tuple[tuple[str, str], ...]) -> TranscriptDocument:
    """Invented lines, one segment per ``(speaker, text)``."""
    return TranscriptDocument(
        session_id="f" * 32,
        created_at=datetime(2026, 11, 9, 12, 0, tzinfo=UTC),
        model_name="mock",
        sample_rate=SAMPLE_RATE,
        transcript_segments=tuple(
            TranscriptSegment(
                start_seconds=float(index * 10),
                end_seconds=float(index * 10 + 5),
                speaker=speaker,
                transcript_words=_review_words(text),
            )
            for index, (speaker, text) in enumerate(turns)
        ),
    )


def _document_request(document: TranscriptDocument, clinician: str | None) -> NoteRequest:
    """A raw request over ``document``'s segments (fixture construction is
    legal in tests; segment index = position)."""
    return NoteRequest(
        session_id=document.session_id,
        template_profile_id="clinic-a",
        clinician_speaker=clinician,
        transcript_digest=digest_bytes(b"ui-suggest-transcript"),
        config_digest=digest_bytes(b"ui-suggest-config"),
        transcript_utterances=tuple(
            NoteUtterance(
                segment_index=index,
                speaker=segment.speaker,
                start_seconds=segment.start_seconds,
                end_seconds=segment.end_seconds,
                transcript_words=segment.transcript_words,
            )
            for index, segment in enumerate(document.transcript_segments)
        ),
    )


def _answer_every_asked(key: str) -> Any:
    """A responder answering every asked number of a window with ``key``."""

    def respond(_system: str, user_text: str) -> str:
        numbers = re.findall(r"^(\d+)\? ", user_text, flags=re.MULTILINE)
        return "\n".join(f"{number} {key}" for number in numbers)

    return respond


def _suggestion_result(
    *, reason: Any = "completed", not_assessed: int = 0
) -> SuggestionStageResult:
    return SuggestionStageResult(
        model_id="mock-language-model",
        prompt_version="suggest-v1",
        suggestions=(),
        windows_run=1,
        windows_failed=0,
        lines_asked=3,
        lines_not_assessed=not_assessed,
        lines_withheld=0,
        seconds=0.0,
        reason=reason,
    )


class TestPlacedSegments:
    """Note-content-design follow-up S.1 (review round 18 SIMP-005): ONE
    placed-context map for the Note tab's suggestion job and the harness."""

    def test_the_map_is_every_quoted_transcript_line_by_its_section(
        self, tmp_path: Path
    ) -> None:
        draft, _document = _review_draft(tmp_path)
        expected = {
            assertion.note_span.source_coords.segment_index: section.section_key
            for section in reversed(draft.note_sections)
            for assertion in section.note_assertions
            if assertion.provenance == "transcript"
            and assertion.note_span.source_coords is not None
        }
        placed = models.placed_segments(draft.note_sections)
        assert placed, "the review draft must quote transcript lines"
        assert placed == expected

    def test_the_first_section_wins_a_line_quoted_twice(self, tmp_path: Path) -> None:
        _draft, document = _review_draft(tmp_path)
        sections = (
            GeneratedSection(
                section_key="assessment", note_assertions=(_manual_line(document, 0, "assessment"),)
            ),
            GeneratedSection(
                section_key="diagnosis", note_assertions=(_manual_line(document, 0, "diagnosis"),)
            ),
        )
        assert models.placed_segments(sections) == {0: "assessment"}

    def test_a_typed_line_places_nothing(self, tmp_path: Path) -> None:
        draft, document = _review_draft(tmp_path)
        wording = "Typed by the clinician"
        typed = NoteAssertion(
            assertion_id="t0001",
            section_key="management_plan",
            note_span=NoteSpan(span_text=wording, provenance="clinician"),
            shown_text_digest=text_digest(wording),
            config_digest=draft.config_digest,
            confirmation=ConfirmationDecision(
                proposal_id="t0001",
                note_confirmation="confirmed",
                decided_at=datetime(2026, 11, 14, 9, 0, tzinfo=UTC),
            ),
        )
        sections = (
            GeneratedSection(section_key="management_plan", note_assertions=(typed,)),
            GeneratedSection(
                section_key="assessment", note_assertions=(_manual_line(document, 1, "assessment"),)
            ),
        )
        assert typed.note_span.source_coords is None
        assert models.placed_segments(sections) == {1: "assessment"}

    def test_no_sections_place_nothing(self) -> None:
        assert models.placed_segments(()) == {}


class TestSuggestedSections:
    """Note-content-design D6 (Task C.3): a model suggestion is a mark and a
    pre-selected section on the existing chooser, accepted only through
    ``eligible_utterances``' own ownership rule; D9's status strings."""

    def _choices(self, document: TranscriptDocument, **kwargs: Any) -> dict[int, Any]:
        kwargs.setdefault("clinician_speaker", SPEAKER_2)
        kwargs.setdefault("in_note", set())
        return {
            choice.segment_index: choice
            for choice in models.eligible_utterances(document, **kwargs)
        }

    def test_no_suggestion_by_default(self) -> None:
        choice = models.UtteranceChoice(0, "1. speaker_1: x", ("presenting_complaint",))
        assert choice.suggested is None
        document = _boundary_document()
        plain = models.eligible_utterances(document, clinician_speaker=SPEAKER_2, in_note={0})
        empty = models.eligible_utterances(
            document, clinician_speaker=SPEAKER_2, in_note={0}, suggested={}
        )
        assert plain == empty
        assert all(c.suggested is None and "[suggested:" not in c.label for c in plain)

    def test_the_front_mark_order(self) -> None:
        """``N.``, ``[flagged]``, ``[next patient?]``, then ``[suggested: …]``,
        then the speaker, then the guard's prefix before the words."""
        assert models.SUGGESTED_LINE_MARK == "[suggested: {title}] "
        document = _boundary_document()
        choices = self._choices(
            document,
            in_note={0},
            flagged={1},
            suggested={
                1: "follow_up_review",
                2: "presenting_complaint",
                4: "objective_examination",
            },
        )
        assert choices[1].label == (
            "2. [flagged] [suggested: Follow-up and review] speaker_2: See you next week."
        )
        assert choices[1].suggested == "follow_up_review"
        assert choices[2].label == "3. [suggested: Presenting complaint] speaker_1: Hello, come in."
        assert choices[3].label == "4. speaker_1: My left hip is sore."
        assert choices[3].suggested is None
        assert choices[4].label == (
            "5. [suggested: Objective examination] speaker_1: [possibly not speech] Left knee two."
        )
        # The 60-character cut applies to the words alone: every mark stays whole.
        words = " ".join(["walking"] * 20)
        segments = list(document.transcript_segments)
        segments[2] = segments[2].model_copy(update={"transcript_words": _review_words(words)})
        long_document = document.model_copy(update={"transcript_segments": tuple(segments)})
        long_choices = self._choices(
            long_document, in_note={0}, flagged={2}, suggested={2: "presenting_complaint"}
        )
        assert long_choices[2].label == (
            "3. [flagged] [suggested: Presenting complaint] speaker_1: "
            + words[:60].rstrip()
            + "..."
        )

    def test_every_mark_is_ascii_and_names_its_title(self) -> None:
        for key in CANONICAL_SECTION_KEYS:
            mark = models.suggested_line_mark(key)
            assert mark.isascii() and "{" not in mark
            assert mark == f"[suggested: {models.SECTION_TITLES[key]}] "

    def test_a_past_boundary_line_is_marked_never_suggested_never_asked(self) -> None:
        document = _boundary_document()
        every = dict.fromkeys(range(5), "presenting_complaint")
        choices = self._choices(document, in_note={0}, flagged={3}, boundary=3, suggested=every)
        assert choices[2].label == "3. [suggested: Presenting complaint] speaker_1: Hello, come in."
        assert choices[3].label == "4. [flagged] [next patient?] speaker_1: My left hip is sore."
        assert choices[4].label == (
            "5. [next patient?] speaker_1: [possibly not speech] Left knee two."
        )
        assert choices[3].suggested is None and choices[4].suggested is None
        # Never asked: the input stops at the boundary, so the stage cannot
        # suggest for a later line.
        suggestion_input = SuggestionInput.from_request(
            _document_request(document, SPEAKER_2),
            in_note={0: "presenting_complaint"},
            clinician_speaker=SPEAKER_2,
            boundary=3,
        )
        assert [line.segment_index for line in suggestion_input.asked_lines] == [0, 1, 2]
        assert [line.segment_index for line in suggestion_input.asked_lines if line.asked] == [1, 2]
        model = MockLanguageModel(responder=_answer_every_asked("presenting_complaint"))
        stage = models.build_suggestion_stage(
            model_factory=lambda: model, cache=None, available=lambda: True
        )
        outcome = stage(suggestion_input)
        assert outcome.result is not None
        assert dict(outcome.result.suggestions) == {
            1: "presenting_complaint",
            2: "presenting_complaint",
        }
        prompts = [user for _system, user, _tokens in model.calls]
        assert all("Left knee" not in user and "left hip" not in user for user in prompts)

    def test_an_owned_key_for_another_speakers_line_is_refused(self) -> None:
        document = _boundary_document()
        for key in sorted(CLINICIAN_OWNED_SECTIONS):
            choices = self._choices(document, suggested={0: key, 1: key})
            # Segment 0 is the patient's; segment 1 is the clinician's statement.
            assert key not in choices[0].allowed_sections
            assert choices[0].suggested is None
            assert "[suggested:" not in choices[0].label
            assert choices[1].suggested == key
            # With no confirmed clinician an owned key is refused on every line.
            unconfirmed = self._choices(
                document, clinician_speaker=None, suggested={0: key, 1: key}
            )
            assert unconfirmed[0].suggested is None and unconfirmed[1].suggested is None

    def test_an_owned_key_for_a_question_is_refused(self) -> None:
        document = _suggestion_document(
            ((SPEAKER_2, "How long has it been sore?"), (SPEAKER_2, "It is a strain."))
        )
        for key in sorted(CLINICIAN_OWNED_SECTIONS):
            choices = self._choices(document, suggested={0: key, 1: key})
            assert choices[0].suggested is None
            assert "[suggested:" not in choices[0].label
            assert choices[1].suggested == key
        accepted = self._choices(document, suggested={0: "history_presenting_complaint"})
        assert accepted[0].suggested == "history_presenting_complaint"

    def test_a_line_in_the_note_gets_no_choice(self) -> None:
        document = _boundary_document()
        choices = self._choices(document, in_note={2}, suggested={2: "presenting_complaint"})
        assert 2 not in choices
        assert all("[suggested:" not in choice.label for choice in choices.values())

    def test_an_unknown_key_is_refused(self) -> None:
        document = _boundary_document()
        unknown: dict[int, Any] = {2: "not_a_section", 3: ""}
        choices = self._choices(document, suggested=unknown)
        assert choices[2].suggested is None and choices[3].suggested is None
        assert all("[suggested:" not in choice.label for choice in choices.values())

    def test_the_count_line_carries_the_suggestion_clause(self) -> None:
        flagged_text = models.flagged_count_line({4}, {4})
        assert flagged_text == (
            "1 flagged line is not in the note (a line you said, an answer to a question you "
            "asked, or a side, negation, number, dose, name or medication someone said)."
        )
        assert models.flagged_count_line({4}, {4}, suggested={4, 5}, not_assessed=3) == (
            flagged_text + " 2 lines have a suggested section (3 not assessed)."
        )
        assert models.flagged_count_line((), (), suggested={5}) == (
            "1 line has a suggested section."
        )
        assert models.flagged_count_line((), (), not_assessed=2) == (
            "0 lines have a suggested section (2 not assessed)."
        )
        assert models.flagged_count_line((), ()) == ""
        assert models.suggestion_count_clause(3, 0) == "3 lines have a suggested section."

    def test_the_status_lines(self) -> None:
        assert models.suggestion_in_flight_line(1) == "Suggesting sections for 1 left-out line..."
        assert models.suggestion_in_flight_line(3) == (
            "Suggesting sections for 3 left-out lines..."
        )
        assert models.SUGGESTION_NOTHING_LINE == "Nothing to suggest."
        assert models.SUGGESTION_NONE_LINE == "No suggestions."
        absent = models.suggestion_model_absent_line()
        assert absent == f"Suggested sections {models.language_model_absent_reason()}."
        # D8 as amended 2026-11-09 (review round 19 Q1 (b)): the two new stops.
        assert models.SUGGESTION_SAVED_LINE == (
            "Suggested sections: stopped because the note was saved."
        )
        assert models.SUGGESTION_DELETE_LINE == (
            "Suggested sections: stopped because the note is being deleted."
        )
        for line in (
            models.SUGGESTION_NOTHING_LINE,
            models.SUGGESTION_NONE_LINE,
            models.suggestion_in_flight_line(2),
            models.SUGGESTION_LOAD_FAILED_LINE.format(reason="x"),
            absent,
            models.SUGGESTION_STOPPED_LINE,
            models.SUGGESTION_SAVED_LINE,
            models.SUGGESTION_DELETE_LINE,
        ):
            assert line.isascii() and "{" not in line and "\n" not in line

    def test_the_stage_line_after_a_job(self) -> None:
        line = models.suggestion_stage_line
        no_job = models.SuggestionStageOutcome(None, "Suggested sections: reason.")
        assert line(no_job, accepted=0) == "Suggested sections: reason."
        assert line(models.SuggestionStageOutcome(None), accepted=0) == "No suggestions."
        nothing = models.SuggestionStageOutcome(_suggestion_result(reason="nothing_to_suggest"))
        assert line(nothing, accepted=0) == "Nothing to suggest."
        done = models.SuggestionStageOutcome(_suggestion_result())
        assert line(done, accepted=0) == "No suggestions."
        assert line(done, accepted=2) == "2 lines have a suggested section."
        capped = models.SuggestionStageOutcome(
            _suggestion_result(reason="cap_reached", not_assessed=4)
        )
        assert line(capped, accepted=0) == "No suggestions (4 not assessed)."
        assert line(capped, accepted=1) == "1 line has a suggested section (4 not assessed)."


class TestSuggestionStageBuilder:
    """Task C.3 (C10): ``build_suggestion_stage`` under injected seams — the
    model present, absent, and its load failed — mirroring the prose stage."""

    def _input(self) -> SuggestionInput:
        document = _boundary_document()
        return SuggestionInput.from_request(
            _document_request(document, SPEAKER_2),
            in_note={0: "presenting_complaint"},
            clinician_speaker=SPEAKER_2,
            boundary=3,
        )

    def test_it_mirrors_the_prose_stages_seams(self) -> None:
        suggest = inspect.signature(models.build_suggestion_stage).parameters
        prose = inspect.signature(models.build_prose_stage).parameters
        for name in ("model_factory", "cache", "available"):
            assert suggest[name].default is prose[name].default
        assert suggest["cache"].default is models._LANGUAGE_MODEL_CACHE

    def test_nothing_asked_loads_nothing_and_asks_nothing(self) -> None:
        calls: list[str] = []

        def available() -> bool:
            calls.append("available")
            return True

        def factory() -> MockLanguageModel:
            calls.append("factory")
            return MockLanguageModel()

        stage = models.build_suggestion_stage(
            model_factory=factory, cache=None, available=available
        )
        document = _boundary_document()
        suggestion_input = SuggestionInput.from_request(
            _document_request(document, SPEAKER_2),
            in_note=dict.fromkeys(range(5), "presenting_complaint"),
            clinician_speaker=SPEAKER_2,
        )
        assert suggestion_input.lines_asked == 0
        assert stage(suggestion_input) == models.SuggestionStageOutcome(
            None, models.SUGGESTION_NOTHING_LINE
        )
        assert stage(SuggestionInput(())).reason == models.SUGGESTION_NOTHING_LINE
        assert calls == []

    def test_the_model_present(self) -> None:
        model = MockLanguageModel(responder=_answer_every_asked("presenting_complaint"))
        stage = models.build_suggestion_stage(
            model_factory=lambda: model, cache=None, available=lambda: True
        )
        yields: list[None] = []
        outcome = stage(self._input(), yield_to=lambda: yields.append(None))
        assert outcome.reason is None
        result = outcome.result
        assert result is not None
        assert result.model_id == "mock-language-model"
        assert result.reason == "completed"
        assert (result.windows_run, result.lines_asked, result.lines_not_assessed) == (1, 2, 0)
        assert result.suggestions == ((1, "presenting_complaint"), (2, "presenting_complaint"))
        assert len(model.calls) == 1 and yields == [None]
        # The tab re-filters through the chooser; its count feeds the line.
        choices = models.eligible_utterances(
            _boundary_document(),
            clinician_speaker=SPEAKER_2,
            in_note={0},
            boundary=3,
            suggested=dict(result.suggestions),
        )
        accepted = sum(1 for choice in choices if choice.suggested is not None)
        assert accepted == 2
        assert models.suggestion_stage_line(outcome, accepted=accepted) == (
            "2 lines have a suggested section."
        )

    def test_an_abort_stops_before_any_call(self) -> None:
        model = MockLanguageModel(responder=_answer_every_asked("presenting_complaint"))
        stage = models.build_suggestion_stage(
            model_factory=lambda: model, cache=None, available=lambda: True
        )
        outcome = stage(self._input(), abort=lambda: True)
        assert outcome.result is not None
        assert outcome.result.reason == "aborted"
        assert outcome.result.suggestions == ()
        assert model.calls == []

    def test_the_model_absent_is_asked_every_job_and_never_remembered(self) -> None:
        cache = models._LanguageModelCache()
        built: list[MockLanguageModel] = []
        present = False

        def factory() -> MockLanguageModel:
            model = MockLanguageModel(responder=_answer_every_asked("presenting_complaint"))
            built.append(model)
            return model

        stage = models.build_suggestion_stage(
            model_factory=factory, cache=cache, available=lambda: present
        )
        outcome = stage(self._input())
        assert outcome == models.SuggestionStageOutcome(None, models.suggestion_model_absent_line())
        assert built == []
        assert cache._failure is None and cache._model is None
        present = True
        later = stage(self._input())
        assert later.result is not None and later.reason is None
        assert len(built) == 1

    def test_a_failed_load_is_named_and_remembered(self) -> None:
        cache = models._LanguageModelCache()
        loads: list[None] = []

        def factory() -> MockLanguageModel:
            loads.append(None)
            raise LanguageModelError("the model file did not verify")

        stage = models.build_suggestion_stage(
            model_factory=factory, cache=cache, available=lambda: True
        )
        # As the prose stage (`test_ui_prose_stage.py`'s absent-model test): the
        # job whose load failed names the load's own reason; the cache then
        # remembers it with the restart advice, and every later job names that
        # without loading again.
        first = stage(self._input())
        assert first == models.SuggestionStageOutcome(
            None,
            "Suggested sections: the language model could not be loaded "
            "(the model file did not verify).",
        )
        second = stage(self._input())
        assert second == models.SuggestionStageOutcome(
            None,
            models.SUGGESTION_LOAD_FAILED_LINE.format(
                reason="the model file did not verify; restart the app after fixing this"
            ),
        )
        assert len(loads) == 1
        assert stage(self._input()) == second and len(loads) == 1
        # With no cache (tests) the load is tried again and the raw reason named.
        uncached = models.build_suggestion_stage(
            model_factory=factory, cache=None, available=lambda: True
        )
        assert uncached(self._input()).reason == models.SUGGESTION_LOAD_FAILED_LINE.format(
            reason="the model file did not verify"
        )
        assert len(loads) == 2

    def test_one_resident_model_over_two_jobs(self) -> None:
        cache = models._LanguageModelCache()
        built: list[MockLanguageModel] = []

        def factory() -> MockLanguageModel:
            model = MockLanguageModel(responder=_answer_every_asked("presenting_complaint"))
            built.append(model)
            return model

        stage = models.build_suggestion_stage(
            model_factory=factory, cache=cache, available=lambda: True
        )
        assert stage(self._input()).result is not None
        assert stage(self._input()).result is not None
        assert len(built) == 1 and len(built[0].calls) == 2

    def test_the_style_stage_result_is_untouched(self) -> None:
        assert [field.name for field in dataclasses.fields(models.StyleStageResult)] == [
            "style",
            "note_digest",
            "renderings",
            "passed",
            "failed",
            "errored",
            "seconds",
            "reason",
            "too_long",
            "reason_code",  # rerender plan Task 1.2 (D1): a trailing default field
        ]
