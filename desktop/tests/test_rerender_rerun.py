"""Rerender plan Task 1.3 (D2): ``rerender.rerun_kept``, its temporary store,
the aborting provider and VAD, ``RerunInputs`` and
``ui.models.build_rerun_inputs``.

Everything model-bearing is a fake: a stand-in for
``PastSessionStore.read_recording`` (a generator of synthetic PCM that records
how it ended), a speech-provider factory over ``MockSpeechProvider``, an
amplitude VAD owner with a reset counter, an embedder that scores every
segment as the enrolled voice, and a temporary root under pytest's
``tmp_path``. Pinned here: the custody of the temporary store (memory-only
key, teardown order and completeness on every exit), every abort point, the
progress steps, the attribution gate and its causes, the composition policy
and the speech model's release before styling.

No clinical audio anywhere: the PCM is tones and silence.
"""

from __future__ import annotations

import gc
import logging
import math
import struct
import threading
import typing
import weakref
from collections.abc import Callable, Generator, Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from scribe_desktop import rerender
from scribe_desktop.benchmark import apply_offline_env
from scribe_desktop.note import PREFILLED_MARK, GeneratedNote, NoteStyle
from scribe_desktop.note_config import (
    AutofillRule,
    LearnedRuleEntry,
    NoteConfig,
    PrefillSeedAssertion,
    PrefillTemplate,
    load_note_config,
)
from scribe_desktop.past_sessions import PastSessionStore
from scribe_desktop.practitioner_profile import ConsentRecord, PractitionerProfile
from scribe_desktop.rerender import (
    RERUN_DIR_PREFIX,
    JobAborted,
    JobFailed,
    RerenderAborted,
    RerenderFailed,
    RerenderProgress,
    RerenderResult,
    RerunInputs,
    rerun_kept,
    run_job,
)
from scribe_desktop.secure_storage import SessionCrypto
from scribe_desktop.session_store import KEY_FILENAME, SessionChunkStore, StoreWriteError
from scribe_desktop.speaker_embedding import MOCK_MODEL_ID, MockSpeakerEmbedder
from scribe_desktop.speech import (
    BYTES_PER_SAMPLE,
    SAMPLE_RATE,
    MockSpeechProvider,
    TranscribedWord,
)
from scribe_desktop.transcription import SPEAKER_1, TranscriptDocument
from scribe_desktop.ui import models
from scribe_desktop.ui.models import AttributionReadiness, StyleStageResult

REPO = Path(__file__).resolve().parents[2]
CONFIG = REPO / "validation" / "config"
CHUNK = 32_000  # 1 s of PCM16 at 16 kHz
NOW = datetime(2026, 11, 30, 9, 0, tzinfo=UTC)
SESSION_ID = "a" * 32

_PERIOD = struct.pack("<32h", *(int(16000 * math.sin(2 * math.pi * i / 32)) for i in range(32)))


@pytest.fixture(autouse=True)
def _offline_env() -> None:
    apply_offline_env()


def tone(seconds: float) -> bytes:
    return _PERIOD * int(seconds * SAMPLE_RATE / 32)


def silence(seconds: float) -> bytes:
    return b"\0" * (int(seconds * SAMPLE_RATE) * BYTES_PER_SAMPLE)


# Two segments in ONE window; three segments in THREE windows (gaps above the
# 3 s window-breaking gap).
ONE_WINDOW = silence(1) + tone(1.5) + silence(1) + tone(1.5) + silence(1)
THREE_WINDOWS = (
    silence(1) + tone(1.5) + silence(5) + tone(1.5) + silence(5) + tone(1.5) + silence(1)
)
LONG_SILENCE = silence(60)


def _chunks(pcm: bytes) -> Generator[bytes, None, None]:
    """Task 3.1's shape: a generator function yielding 1-second chunks."""
    for offset in range(0, len(pcm), CHUNK):
        yield pcm[offset : offset + CHUNK]


class Source:
    """The archive's reader stand-in: a REAL generator over ``pcm`` that
    records whether ``close()`` reached it and whether it ran out."""

    def __init__(self, pcm: bytes, *, on_chunk: Callable[[int], None] | None = None) -> None:
        self._pcm = pcm
        self._on_chunk = on_chunk
        self.close_called = False
        self.finished = False
        self.started = False

    def generator(self) -> Generator[bytes, None, None]:
        self.started = True
        try:
            for index, offset in enumerate(range(0, len(self._pcm), CHUNK)):
                if self._on_chunk is not None:
                    self._on_chunk(index)
                yield self._pcm[offset : offset + CHUNK]
            self.finished = True
        except GeneratorExit:
            self.close_called = True
            raise

    @property
    def ended(self) -> bool:
        return self.close_called or self.finished


class FakeArchive:
    """``PastSessionStore`` for ``rerun_kept``: ``read_recording`` only."""

    def __init__(self, source: Source) -> None:
        self.source = source
        self.reads: list[str] = []

    def read_recording(self, session_id: str) -> Generator[bytes, None, None]:
        self.reads.append(session_id)
        return self.source.generator()


class FakeVad:
    """An amplitude VAD owner with a reset counter and a per-frame hook."""

    def __init__(self, on_frame: Callable[[int], None] | None = None) -> None:
        self.resets = 0
        self.frames = 0
        self._on_frame = on_frame

    def frame_probability(self, frame: bytes) -> float:
        self.frames += 1
        if self._on_frame is not None:
            self._on_frame(self.frames)
        samples = struct.unpack(f"<{len(frame) // 2}h", frame)
        return 0.95 if max(abs(s) for s in samples) > 1000 else 0.02

    def reset(self) -> None:
        self.resets += 1


class FakeProvider:
    """``MockSpeechProvider`` words, a call counter and a per-call hook."""

    model_name = "fake-whisper"

    def __init__(self, on_call: Callable[[int], None] | None = None) -> None:
        self._inner = MockSpeechProvider()
        self._on_call = on_call
        self.calls = 0

    def transcribe_segment(self, pcm: bytes, sample_rate: int) -> list[TranscribedWord]:
        self.calls += 1
        if self._on_call is not None:
            self._on_call(self.calls)
        return self._inner.transcribe_segment(pcm, sample_rate)


class ProviderFactory:
    """Builds a fresh ``FakeProvider`` per call and keeps only a WEAK
    reference to it, so a test can see the speech model released."""

    def __init__(
        self,
        on_call: Callable[[int], None] | None = None,
        on_build: Callable[[], None] | None = None,
    ) -> None:
        self._on_call = on_call
        self._on_build = on_build
        self.refs: list[weakref.ref[FakeProvider]] = []
        # Counted here, not on the provider, so the count outlives it.
        self.calls = 0

    def _count(self, call: int) -> None:
        self.calls += 1
        if self._on_call is not None:
            self._on_call(call)

    def __call__(self) -> FakeProvider:
        provider = FakeProvider(self._count)
        self.refs.append(weakref.ref(provider))
        if self._on_build is not None:
            self._on_build()
        return provider


class EnrolledVoice(MockSpeakerEmbedder):
    """Every segment embeds as the enrolled vector, so every segment matches
    and the transcript names an enrolled speaker."""

    def embed(self, pcm16: bytes) -> Any:
        import numpy as np

        self.embedded_lengths.append(len(pcm16))
        return np.asarray((1.0, 0.0, 0.0, 0.0), dtype=np.float32)


def _profile() -> PractitionerProfile:
    return PractitionerProfile(
        model_id=MOCK_MODEL_ID,
        model_sha256="",
        embedding=(1.0, 0.0, 0.0, 0.0),
        embedding_dim=4,
        created_at=NOW,
        enrolment_speech_seconds=30.0,
        device_name="test",
        consent=ConsentRecord(
            accepted_at=NOW, consent_text_version="consent-v1", learning_opt_in=False
        ),
    )


_CONFIG: NoteConfig | None = None


def _config() -> NoteConfig:
    global _CONFIG
    if _CONFIG is None:
        _CONFIG = load_note_config(CONFIG)
    return _CONFIG


SYNTHETIC_PREFILL_ID = "rr-region"
SYNTHETIC_SEED = "Knee inspected."


def _prefill_config() -> NoteConfig:
    """The validation config plus ONE synthetic region template (codex round
    7 PR-LOW-701), so a chosen prefill has a seed that can reach the note."""
    config = _config()
    template = PrefillTemplate(
        prefill_id=SYNTHETIC_PREFILL_ID,
        display_name="Region synthetic",
        region_keywords=("knee",),
        seed_assertions=(
            PrefillSeedAssertion(section_key="objective_examination", seed_text=SYNTHETIC_SEED),
        ),
    )
    return NoteConfig(
        template_profiles=config.template_profiles,
        autofill_rules=config.autofill_rules,
        prefill_templates=(template,),
        section_cues=config.section_cues,
    )


SYNTHETIC_LEARNED_ID = "learned-rr-synthetic"
SYNTHETIC_EXPANSION = "Ice pack use explained."


def _learned_config() -> NoteConfig:
    """The validation config plus ONE synthetic LEARNED rule (codex round 8
    PR-LOW-801; ``learned-`` is the one prefix that marks a learned rule).
    Its trigger is ``mock0``, the first word of every window the fake
    provider transcribes, so the rule fires on every re-run here."""
    config = _config()
    rule = AutofillRule(
        rule_id=SYNTHETIC_LEARNED_ID,
        section_key="treatment_performed",
        trigger_phrase="mock0",
        expansion=(SYNTHETIC_EXPANSION,),
    )
    return NoteConfig(
        template_profiles=config.template_profiles,
        autofill_rules=(*config.autofill_rules, rule),
        prefill_templates=config.prefill_templates,
        section_cues=config.section_cues,
    )


def _auto_confirmed() -> dict[str, LearnedRuleEntry]:
    """A non-empty synthetic sidecar mapping: the learned rule above has
    earned auto-confirmation, so its line arrives PRE-FILLED (and carries
    the pre-filled mark); with no record it only proposes."""
    return {
        SYNTHETIC_LEARNED_ID: LearnedRuleEntry(
            learned_at=NOW, confirmations=3, auto_confirmed=True
        )
    }


def _inputs(
    *,
    factory: Callable[[], Any] | None = None,
    vad: Any = None,
    attributed: bool = True,
    cause: rerender.AttributionCause | None = None,
    config: NoteConfig | None = None,
    learned: dict[str, LearnedRuleEntry] | None = None,
) -> RerunInputs:
    config = config if config is not None else _config()
    return RerunInputs(
        speech_provider_factory=factory if factory is not None else ProviderFactory(),
        vad_owner=vad if vad is not None else FakeVad(),
        model_name="fake-whisper",
        speaker_embedder=EnrolledVoice() if attributed else None,
        enrolled_profile=_profile() if attributed else None,
        attribution_cause=cause,
        config=config,
        note_provider=models.extractive_provider_from_config(config),
        learned_rules=learned if learned is not None else {},
    )


class FakeStage:
    """A prose stage that renders nothing; records the provider weak refs'
    state at the moment it runs."""

    def __init__(self, refs: list[weakref.ref[FakeProvider]] | None = None) -> None:
        self._refs = refs
        self.alive_at_call: list[bool] = []
        self.calls = 0

    def __call__(
        self, note: GeneratedNote, /, *, abort: Callable[[], bool] | None = None
    ) -> StyleStageResult:
        self.calls += 1
        if self._refs is not None:
            gc.collect()
            self.alive_at_call.extend(ref() is not None for ref in self._refs)
        return StyleStageResult("narrative", "x", (), 0, 0, 0, 0.0)


def _rerun(
    archive: FakeArchive,
    inputs: RerunInputs,
    tmp_path: Path,
    *,
    style: NoteStyle = "clean",
    stage: Any = None,
    abort: threading.Event | None = None,
    progress: Callable[[RerenderProgress], None] | None = None,
    logger: logging.Logger | None = None,
) -> RerenderResult:
    return rerun_kept(
        typing.cast(PastSessionStore, archive),
        SESSION_ID,
        style,
        inputs=inputs,
        prose_stage=stage,
        abort=abort if abort is not None else threading.Event(),
        progress=progress if progress is not None else (lambda _p: None),
        temp_root=tmp_path,
        now=lambda: NOW,
        logger=logger,
    )


def _transcript(
    chunks: Iterator[bytes],
    inputs: RerunInputs,
    tmp_path: Path,
    *,
    abort: threading.Event | None = None,
    progress: Callable[[RerenderProgress], None] | None = None,
    logger: logging.Logger | None = None,
) -> TranscriptDocument:
    return rerender._rerun_transcript(
        typing.cast(Generator[bytes, None, None], chunks),
        inputs,
        abort=abort if abort is not None else threading.Event(),
        progress=progress if progress is not None else (lambda _p: None),
        temp_root=tmp_path,
        logger=logger,
    )


def _rerun_folders(root: Path) -> list[Path]:
    return [p for p in root.iterdir() if p.name.startswith(RERUN_DIR_PREFIX)]


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.lines.append(record.getMessage())


@pytest.fixture
def captured() -> Iterator[tuple[logging.Logger, _ListHandler]]:
    logger = logging.getLogger("test-rerender-rerun")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = _ListHandler()
    logger.addHandler(handler)
    try:
        yield logger, handler
    finally:
        logger.removeHandler(handler)


class _Spies:
    """Records every ``SessionCrypto`` and ``SessionChunkStore`` the module
    creates (kept referenced by the test), and the order of key destruction
    against the first folder removal."""

    def __init__(self, monkeypatch: pytest.MonkeyPatch) -> None:
        self.cryptos: list[SessionCrypto] = []
        self.stores: list[SessionChunkStore] = []
        self.destroyed_at_removal: list[bool] = []
        spies = self

        class RecordingCrypto(SessionCrypto):
            def __init__(self) -> None:
                super().__init__()
                spies.cryptos.append(self)

        class RecordingStore(SessionChunkStore):
            @classmethod
            def create(cls, *args: Any, **kwargs: Any) -> SessionChunkStore:
                store = super().create(*args, **kwargs)
                spies.stores.append(store)
                return store

        original_remove = rerender._remove_tree

        def remove(path: Path) -> None:
            spies.destroyed_at_removal.append(all(c.destroyed for c in spies.cryptos))
            original_remove(path)

        monkeypatch.setattr(rerender, "SessionCrypto", RecordingCrypto)
        monkeypatch.setattr(rerender, "SessionChunkStore", RecordingStore)
        monkeypatch.setattr(rerender, "_remove_tree", remove)


# ---------------------------------------------------------------------------
# Custody of the temporary store (rounds 1–2 PR-MED-006, PR-MED-010).
# ---------------------------------------------------------------------------


class TestTemporaryStore:
    def test_the_folder_exists_during_transcription_without_a_key_file(
        self, tmp_path: Path
    ) -> None:
        seen: list[tuple[int, bool]] = []

        def look(_call: int) -> None:
            folders = _rerun_folders(tmp_path)
            keys = [p for folder in folders for p in folder.rglob(KEY_FILENAME)]
            seen.append((len(folders), bool(keys)))

        _transcript(_chunks(ONE_WINDOW), _inputs(factory=ProviderFactory(look)), tmp_path)
        assert seen == [(1, False)]
        assert _rerun_folders(tmp_path) == []

    def test_success_closes_everything_and_destroys_the_key_first(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        spies = _Spies(monkeypatch)
        source = Source(ONE_WINDOW)
        document = _transcript(source.generator(), _inputs(), tmp_path)
        assert document.transcript_segments
        assert source.ended
        assert all(store._stream is None for store in spies.stores)
        assert [c.destroyed for c in spies.cryptos] == [True]
        assert spies.destroyed_at_removal == [True]
        assert _rerun_folders(tmp_path) == []

    def test_an_append_failure_closes_the_source_and_reports_copying(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        spies = _Spies(monkeypatch)
        original = SessionChunkStore.append_chunk

        def failing(self: SessionChunkStore, data: bytes) -> int:
            if self.next_index >= 2:
                raise StoreWriteError("synthetic disk full")
            return original(self, data)

        monkeypatch.setattr(SessionChunkStore, "append_chunk", failing)
        source = Source(ONE_WINDOW)
        with pytest.raises(RerenderFailed) as caught:
            _transcript(source.generator(), _inputs(), tmp_path)
        assert (caught.value.stage, caught.value.error_code) == ("copying", "StoreWriteError")
        assert "synthetic" not in repr(caught.value)
        assert caught.value.__context__ is None
        assert source.close_called
        assert all(store._stream is None for store in spies.stores)
        assert spies.destroyed_at_removal == [True]
        assert _rerun_folders(tmp_path) == []

    def test_an_abort_mid_copy_closes_the_source(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        spies = _Spies(monkeypatch)
        abort = threading.Event()
        factory = ProviderFactory()
        source = Source(ONE_WINDOW, on_chunk=lambda i: abort.set() if i == 2 else None)
        with pytest.raises(RerenderAborted) as caught:
            _transcript(source.generator(), _inputs(factory=factory), tmp_path, abort=abort)
        assert caught.value.stage == "copying"
        assert source.close_called
        assert factory.refs == []
        assert spies.destroyed_at_removal == [True]
        assert _rerun_folders(tmp_path) == []

    def test_a_failing_teardown_leg_runs_the_later_legs_and_keeps_the_failure(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, captured: Any
    ) -> None:
        logger, handler = captured
        spies = _Spies(monkeypatch)

        class Unclosable:
            """A source whose ``close`` fails (an iterator, so not a generator)."""

            def __init__(self) -> None:
                self._chunks = iter(list(_chunks(ONE_WINDOW)))

            def __iter__(self) -> Unclosable:
                return self

            def __next__(self) -> bytes:
                return next(self._chunks)

            def close(self) -> None:
                raise RuntimeError("synthetic close failure")

        def fail(_call: int) -> None:
            raise ValueError("synthetic window failure")

        inputs = _inputs(factory=ProviderFactory(fail))
        with pytest.raises(RerenderFailed) as caught:
            _transcript(Unclosable(), inputs, tmp_path, logger=logger)
        assert (caught.value.stage, caught.value.error_code) == ("transcribing", "ValueError")
        assert [c.destroyed for c in spies.cryptos] == [True]
        assert spies.destroyed_at_removal == [True]
        assert _rerun_folders(tmp_path) == []
        assert handler.lines == ["rerun_failed detail_code=teardown error_code=RuntimeError"]

    @pytest.mark.parametrize("outcome", ["success", "abort", "append_failure"])
    def test_a_folder_that_cannot_be_removed_is_logged_and_never_raised(
        self,
        outcome: str,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        captured: Any,
    ) -> None:
        logger, handler = captured
        spies = _Spies(monkeypatch)

        def refuse(path: Path) -> None:
            spies.destroyed_at_removal.append(all(c.destroyed for c in spies.cryptos))
            raise PermissionError("synthetic lock")

        monkeypatch.setattr(rerender, "_remove_tree", refuse)
        abort = threading.Event()
        source = Source(
            ONE_WINDOW, on_chunk=(lambda i: abort.set() if i == 1 else None)
        ) if outcome == "abort" else Source(ONE_WINDOW)
        if outcome == "append_failure":
            def failing(self: SessionChunkStore, data: bytes) -> int:
                raise StoreWriteError("synthetic")

            monkeypatch.setattr(SessionChunkStore, "append_chunk", failing)
        if outcome == "success":
            assert _transcript(source.generator(), _inputs(), tmp_path, logger=logger)
        elif outcome == "abort":
            with pytest.raises(RerenderAborted):
                _transcript(source.generator(), _inputs(), tmp_path, abort=abort, logger=logger)
        else:
            with pytest.raises(RerenderFailed) as caught:
                _transcript(source.generator(), _inputs(), tmp_path, logger=logger)
            assert caught.value.stage == "copying"
        assert spies.destroyed_at_removal == [True]
        assert [c.destroyed for c in spies.cryptos] == [True]
        assert handler.lines == ["rerun_failed detail_code=teardown error_code=PermissionError"]
        assert len(_rerun_folders(tmp_path)) == 1

    @pytest.mark.parametrize("stage", ["finding_speech", "transcribing", "build"])
    def test_the_folder_is_gone_after_each_failure_stage(
        self, stage: str, tmp_path: Path
    ) -> None:
        def boom(*_args: Any) -> None:
            raise ValueError("synthetic")

        if stage == "finding_speech":
            inputs = _inputs(vad=FakeVad(on_frame=boom))
        elif stage == "transcribing":
            inputs = _inputs(factory=ProviderFactory(on_call=boom))
        else:
            inputs = _inputs(factory=ProviderFactory(on_build=boom))
        with pytest.raises(RerenderFailed) as caught:
            _transcript(_chunks(ONE_WINDOW), inputs, tmp_path)
        assert caught.value.stage == ("transcribing" if stage == "build" else stage)
        assert _rerun_folders(tmp_path) == []

    def test_the_seam_takes_a_generator_and_closes_it(self, tmp_path: Path) -> None:
        source = Source(ONE_WINDOW)
        _transcript(source.generator(), _inputs(), tmp_path)
        assert source.finished
        hints = typing.get_type_hints(rerender._rerun_transcript)
        assert hints["chunks"] == Generator[bytes, None, None]

    def test_the_archive_reader_is_annotated_as_a_generator(self) -> None:
        for method in (PastSessionStore.read_recording, PastSessionStore._recording_chunks):
            assert typing.get_type_hints(method)["return"] == Generator[bytes, None, None]


# ---------------------------------------------------------------------------
# Abort points and the VAD contract (rounds 1–2 PR-MED-005, PR-MED-011).
# ---------------------------------------------------------------------------


class TestAbortPoints:
    def test_abort_during_the_vad_pass_over_a_long_silence(self, tmp_path: Path) -> None:
        abort = threading.Event()
        factory = ProviderFactory()
        vad = FakeVad(on_frame=lambda n: abort.set() if n == 100 else None)
        with pytest.raises(RerenderAborted) as caught:
            _transcript(
                _chunks(LONG_SILENCE), _inputs(factory=factory, vad=vad), tmp_path, abort=abort
            )
        assert caught.value.stage == "finding_speech"
        assert vad.frames == 100
        assert factory.calls == 0
        assert _rerun_folders(tmp_path) == []

    def test_abort_right_after_the_speech_model_build(self, tmp_path: Path) -> None:
        abort = threading.Event()
        factory = ProviderFactory(on_build=abort.set)
        vad = FakeVad()
        with pytest.raises(RerenderAborted):
            _transcript(
                _chunks(ONE_WINDOW), _inputs(factory=factory, vad=vad), tmp_path, abort=abort
            )
        assert factory.calls == 0
        assert vad.frames == 0
        assert _rerun_folders(tmp_path) == []

    def test_abort_between_windows_transcribes_no_further_window(self, tmp_path: Path) -> None:
        abort = threading.Event()
        factory = ProviderFactory(on_call=lambda n: abort.set() if n == 1 else None)
        with pytest.raises(RerenderAborted) as caught:
            _transcript(_chunks(THREE_WINDOWS), _inputs(factory=factory), tmp_path, abort=abort)
        assert caught.value.stage == "transcribing"
        assert factory.calls == 1
        assert _rerun_folders(tmp_path) == []

    def test_abort_in_the_final_window_composes_nothing(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        composed: list[object] = []
        monkeypatch.setattr(rerender, "compose_draft", lambda *a, **k: composed.append(a))
        abort = threading.Event()
        factory = ProviderFactory(on_call=lambda n: abort.set() if n == 3 else None)
        with pytest.raises(RerenderAborted) as caught:
            _rerun(
                FakeArchive(Source(THREE_WINDOWS)), _inputs(factory=factory), tmp_path, abort=abort
            )
        assert caught.value.stage == "composing"
        assert factory.calls == 3
        assert composed == []
        assert _rerun_folders(tmp_path) == []

    def test_the_vad_is_reset_before_and_after_as_without_the_wrapper(
        self, tmp_path: Path
    ) -> None:
        wrapped = FakeVad()
        _transcript(_chunks(ONE_WINDOW), _inputs(vad=wrapped), tmp_path)
        bare = FakeVad()
        crypto = SessionCrypto()
        session_dir = tmp_path / "bare" / SESSION_ID
        session_dir.mkdir(parents=True)
        store = SessionChunkStore.create(
            session_dir / "audio.enc", crypto, SESSION_ID, require_key=False
        )
        for chunk in _chunks(ONE_WINDOW):
            store.append_chunk(chunk)
        store.finish()
        rerender.transcribe_session(
            session_dir, crypto, MockSpeechProvider(), bare.frame_probability
        )
        crypto.destroy()
        assert wrapped.resets == bare.resets == 2
        assert wrapped.frames == bare.frames


# ---------------------------------------------------------------------------
# Progress (round 3 PR-MED-021).
# ---------------------------------------------------------------------------


class TestProgress:
    def test_the_steps_in_order_with_no_denominator(self, tmp_path: Path) -> None:
        seen: list[RerenderProgress] = []
        factory = ProviderFactory()
        _rerun(
            FakeArchive(Source(THREE_WINDOWS)),
            _inputs(factory=factory),
            tmp_path,
            style="narrative",
            stage=FakeStage(),
            progress=seen.append,
        )
        order: list[str] = []
        for step in seen:
            if not order or order[-1] != step.stage:
                order.append(step.stage)
        assert order == ["copying", "finding_speech", "transcribing", "composing", "styling"]
        assert sum(1 for s in seen if s.stage == "transcribing") == 3
        for stage in ("copying", "finding_speech", "transcribing"):
            steps = [s for s in seen if s.stage == stage]
            assert all(s.total is None for s in steps)
            done = [s.done for s in steps]
            assert done == sorted(done)


# ---------------------------------------------------------------------------
# The gates and the composition (rounds 3–4 PR-MED-018, PR-MED-023, PR-MED-024).
# ---------------------------------------------------------------------------


class TestGatesAndComposition:
    @pytest.mark.parametrize(
        "cause",
        ["no_profile", "profile_reenrol", "profile_unusable", "model_absent", "load_failed"],
    )
    def test_no_attribution_is_refused_before_the_archive_is_read(
        self, cause: rerender.AttributionCause, tmp_path: Path
    ) -> None:
        archive = FakeArchive(Source(ONE_WINDOW))
        inputs = _inputs(attributed=False, cause=cause)
        with pytest.raises(RerenderFailed) as caught:
            _rerun(archive, inputs, tmp_path)
        assert (caught.value.stage, caught.value.error_code, caught.value.cause) == (
            "no_attribution",
            "refused",
            cause,
        )
        assert archive.reads == []
        assert not archive.source.started
        value = run_job(
            lambda report: _rerun(archive, inputs, tmp_path, progress=report), lambda _p: None
        )
        assert value == JobFailed("no_attribution", "refused", cause)

    def test_no_enrolled_speaker_composes_nothing(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        composed: list[object] = []
        monkeypatch.setattr(rerender, "compose_draft", lambda *a, **k: composed.append(a))
        with pytest.raises(RerenderFailed) as caught:
            _rerun(FakeArchive(Source(LONG_SILENCE[: CHUNK * 5])), _inputs(), tmp_path)
        assert (caught.value.stage, caught.value.error_code) == ("no_clinician", "refused")
        assert composed == []
        assert _rerun_folders(tmp_path) == []

    def test_the_speech_model_is_released_before_the_prose_stage(self, tmp_path: Path) -> None:
        factory = ProviderFactory()
        stage = FakeStage(factory.refs)
        result = _rerun(
            FakeArchive(Source(ONE_WINDOW)),
            _inputs(factory=factory),
            tmp_path,
            style="narrative",
            stage=stage,
        )
        assert stage.calls == 1
        assert stage.alive_at_call == [False]
        assert result.style == "narrative"

    def test_the_composer_gets_accept_all_and_the_first_prefill_with_one_now(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: dict[str, list[Any]] = {}

        def spy(name: str) -> Callable[..., Any]:
            original = getattr(rerender, name)

            def wrapper(*args: Any, **kwargs: Any) -> Any:
                value = original(*args, **kwargs)
                calls.setdefault(name, []).append((args, kwargs, value))
                return value

            return wrapper

        for name in ("compose_draft", "finalise_note", "accept_all_as_shown"):
            monkeypatch.setattr(rerender, name, spy(name))
        monkeypatch.setattr(
            rerender, "first_detected_prefill_id", lambda _d, _c: SYNTHETIC_PREFILL_ID
        )
        result = _rerun(
            FakeArchive(Source(ONE_WINDOW)), _inputs(config=_prefill_config()), tmp_path
        )
        (c_args, c_kwargs, draft), = calls["compose_draft"]
        (a_args, _a_kwargs, resolutions), = calls["accept_all_as_shown"]
        (f_args, f_kwargs, _note), = calls["finalise_note"]
        assert c_args[3] is None  # the template profile
        assert c_kwargs["prefill_id"] == SYNTHETIC_PREFILL_ID
        assert c_kwargs["decided_at"] == NOW
        assert c_kwargs["clinician_speaker"] == SPEAKER_1
        assert a_args == (draft, NOW)
        assert f_args[0] is draft and f_args[1] is resolutions
        assert f_kwargs["created_at"] == NOW
        assert result.prose_outcome == "not_prose"

    def test_the_first_detected_prefill_reaches_the_composer_and_the_result(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Codex round 7 PR-LOW-701: a NON-None prefill, so a product that
        # called the chooser but dropped its answer before composing fails.
        seen: list[Any] = []
        composed: list[Any] = []
        original_compose = rerender.compose_draft

        def chooser(document: TranscriptDocument, config: NoteConfig) -> str:
            seen.append((document, config))
            return SYNTHETIC_PREFILL_ID

        def compose(*args: Any, **kwargs: Any) -> Any:
            composed.append(kwargs["prefill_id"])
            return original_compose(*args, **kwargs)

        monkeypatch.setattr(rerender, "first_detected_prefill_id", chooser)
        monkeypatch.setattr(rerender, "compose_draft", compose)
        inputs = _inputs(config=_prefill_config())
        result = _rerun(FakeArchive(Source(ONE_WINDOW)), inputs, tmp_path)
        assert len(seen) == 1 and seen[0][1] is inputs.config
        assert composed == [SYNTHETIC_PREFILL_ID]
        assert SYNTHETIC_SEED in result.rerender_text

    def test_without_a_detected_prefill_the_seed_is_absent(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The control for the test above: the same config, no prefill chosen.
        # ``compose_draft`` would select a single DETECTED region by itself,
        # but the mock transcript's words are ``mock0``, ``mock1``, … so the
        # template's "knee" is never detected.
        monkeypatch.setattr(rerender, "first_detected_prefill_id", lambda _d, _c: None)
        result = _rerun(
            FakeArchive(Source(ONE_WINDOW)), _inputs(config=_prefill_config()), tmp_path
        )
        assert SYNTHETIC_SEED not in result.rerender_text

    def test_the_learned_rules_reach_the_composer_with_their_effect(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Codex round 8 PR-LOW-801: a NON-empty mapping, so a product that
        # dropped ``inputs.learned_rules`` before composing fails — the
        # auto-confirmed learned line arrives pre-filled and is marked so.
        given: list[Any] = []
        original_compose = rerender.compose_draft

        def compose(*args: Any, **kwargs: Any) -> Any:
            given.append(kwargs["learned_rules"])
            return original_compose(*args, **kwargs)

        monkeypatch.setattr(rerender, "compose_draft", compose)
        learned = _auto_confirmed()
        inputs = _inputs(config=_learned_config(), learned=learned)
        result = _rerun(FakeArchive(Source(ONE_WINDOW)), inputs, tmp_path)
        assert len(given) == 1 and given[0] is inputs.learned_rules
        assert dict(given[0]) == learned
        assert f"{SYNTHETIC_EXPANSION}  [{PREFILLED_MARK}]" in result.rerender_text

    def test_without_a_learned_record_the_learned_line_only_proposes(
        self, tmp_path: Path
    ) -> None:
        # The control: the same config, no sidecar record — the line is
        # accepted as first shown (by the clinician), so it carries no
        # pre-filled mark.
        result = _rerun(
            FakeArchive(Source(ONE_WINDOW)), _inputs(config=_learned_config()), tmp_path
        )
        assert SYNTHETIC_EXPANSION in result.rerender_text
        assert f"{SYNTHETIC_EXPANSION}  [{PREFILLED_MARK}]" not in result.rerender_text

    def test_abort_during_the_final_rendering_returns_no_result(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, captured: Any
    ) -> None:
        # Codex round 7 PR-MED-701, through the re-run: no result and no
        # ``rerun_done`` once the abort is set during the last step.
        logger, handler = captured
        abort = threading.Event()
        original = rerender.render_note

        def render(*args: Any, **kwargs: Any) -> str:
            text = original(*args, **kwargs)
            abort.set()
            return text

        monkeypatch.setattr(rerender, "render_note", render)
        with pytest.raises(RerenderAborted) as caught:
            _rerun(
                FakeArchive(Source(ONE_WINDOW)),
                _inputs(),
                tmp_path,
                abort=abort,
                logger=logger,
            )
        assert caught.value.stage == "styling"
        assert handler.lines == []
        assert _rerun_folders(tmp_path) == []

    def test_the_done_line(self, tmp_path: Path, captured: Any) -> None:
        logger, handler = captured
        _rerun(FakeArchive(Source(ONE_WINDOW)), _inputs(), tmp_path, logger=logger)
        assert len(handler.lines) == 1
        assert handler.lines[0].startswith("rerun_done count=")
        assert "detail_code=clean" in handler.lines[0]
        assert "state=not_prose" in handler.lines[0]


# ---------------------------------------------------------------------------
# ``build_rerun_inputs`` and the attribution causes.
# ---------------------------------------------------------------------------


class _Loaders:
    """Spies on every loader ``build_rerun_inputs`` may use."""

    def __init__(
        self,
        monkeypatch: pytest.MonkeyPatch,
        *,
        readiness: AttributionReadiness | None = None,
        attribution: models.AttributionInputs = (None, None),
        during: dict[str, Callable[[], None]] | None = None,
        learned: dict[str, LearnedRuleEntry] | None = None,
    ) -> None:
        self.calls: list[str] = []
        self.whisper: list[str] = []
        hooks = during or {}
        config = _config()

        def record(name: str, value: Any) -> Callable[..., Any]:
            def loader(*_args: Any, **_kwargs: Any) -> Any:
                self.calls.append(name)
                if name in hooks:
                    hooks[name]()
                return value

            return loader

        ready = readiness or AttributionReadiness(profile_present=False, profile=None, reason=None)
        monkeypatch.setattr(models, "load_note_config", record("load_note_config", config))
        monkeypatch.setattr(
            models,
            "learned_rule_states",
            record("learned_rule_states", (learned if learned is not None else {}, ())),
        )
        provider = models.extractive_provider_from_config(config)
        monkeypatch.setattr(
            models,
            "extractive_provider_from_config",
            record("extractive_provider_from_config", provider),
        )
        monkeypatch.setattr(models, "resolve_whisper_model", record("resolve_whisper_model", "m"))
        monkeypatch.setattr(models, "SileroVad", record("SileroVad", FakeVad()))
        monkeypatch.setattr(models, "attribution_readiness", record("attribution_readiness", ready))
        monkeypatch.setattr(models, "attribution_inputs", record("attribution_inputs", attribution))

        def whisper(*, model_name: str) -> Any:
            self.whisper.append(model_name)
            return FakeProvider()

        monkeypatch.setattr(models, "WhisperSpeechProvider", whisper)


class TestBuildRerunInputs:
    def test_it_uses_exactly_the_shared_loaders_and_holds_a_factory(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        loaders = _Loaders(monkeypatch, attribution=(EnrolledVoice(), _profile()))
        inputs = models.build_rerun_inputs(None, abort=threading.Event())
        assert loaders.calls == [
            "load_note_config",
            "learned_rule_states",
            "extractive_provider_from_config",
            "resolve_whisper_model",
            "SileroVad",
            "attribution_readiness",
            "attribution_inputs",
        ]
        assert loaders.whisper == []
        assert inputs.model_name == "m"
        assert inputs.attribution_cause is None
        inputs.speech_provider_factory()
        assert loaders.whisper == ["m"]

    def test_the_loaded_learned_rules_are_the_inputs_rules(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Codex round 8 PR-LOW-801: a non-empty loaded mapping survives
        # ``build_rerun_inputs`` unchanged (an empty one could not tell).
        learned = _auto_confirmed()
        _Loaders(monkeypatch, attribution=(EnrolledVoice(), _profile()), learned=learned)
        inputs = models.build_rerun_inputs(None, abort=threading.Event())
        assert inputs.learned_rules is learned

    def test_abort_during_the_vad_load_never_builds_the_embedder(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        abort = threading.Event()
        loaders = _Loaders(monkeypatch, during={"SileroVad": abort.set})
        with pytest.raises(RerenderAborted):
            models.build_rerun_inputs(None, abort=abort)
        assert "attribution_inputs" not in loaders.calls

    def test_abort_before_the_config_loads_loads_nothing(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        abort = threading.Event()
        abort.set()
        loaders = _Loaders(monkeypatch)
        with pytest.raises(RerenderAborted):
            models.build_rerun_inputs(None, abort=abort)
        assert loaders.calls == []

    def test_abort_during_the_embedder_build_copies_nothing(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        abort = threading.Event()
        loaders = _Loaders(
            monkeypatch,
            attribution=(EnrolledVoice(), _profile()),
            during={"attribution_inputs": abort.set},
        )
        archive = FakeArchive(Source(ONE_WINDOW))

        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            inputs = models.build_rerun_inputs(None, abort=abort)
            return _rerun(archive, inputs, tmp_path, abort=abort, progress=report)

        assert run_job(job, lambda _p: None) == JobAborted("start")
        assert archive.reads == []
        assert loaders.whisper == []

    @pytest.mark.parametrize(
        ("readiness", "cause"),
        [
            (AttributionReadiness(False, None, None), "no_profile"),
            (AttributionReadiness(True, None, models.PROFILE_REENROL_REASON), "profile_reenrol"),
            (
                AttributionReadiness(
                    True, None, models.PROFILE_UNUSABLE_REASON.format(reason="blob")
                ),
                "profile_unusable",
            ),
            (
                AttributionReadiness(True, None, models.speaker_model_missing_reason()),
                "model_absent",
            ),
            (AttributionReadiness(True, None, None), "load_failed"),
        ],
    )
    def test_each_readiness_case_reaches_the_job_failure_as_its_cause(
        self,
        readiness: AttributionReadiness,
        cause: rerender.AttributionCause,
        monkeypatch: pytest.MonkeyPatch,
        tmp_path: Path,
    ) -> None:
        loaders = _Loaders(monkeypatch, readiness=readiness)
        archive = FakeArchive(Source(ONE_WINDOW))
        abort = threading.Event()

        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            inputs = models.build_rerun_inputs(None, abort=abort)
            return _rerun(archive, inputs, tmp_path, abort=abort, progress=report)

        assert run_job(job, lambda _p: None) == JobFailed("no_attribution", "refused", cause)
        assert loaders.calls.count("attribution_readiness") == 1
        assert archive.reads == []

    def test_a_present_pair_has_no_cause(self) -> None:
        readiness = AttributionReadiness(True, _profile(), None)
        assert models.rerun_attribution_cause(readiness, (EnrolledVoice(), _profile())) is None
