"""Re-render and Re-run on the Past sessions page, Qt-free (rerender plan D1,
D2, D9).

Two on-screen-only comparisons for a completed Past-sessions entry:

- ``rerender_saved`` — the SAVED note in any of the four writing styles. The
  note is restyled in memory (``_restyled``: promoted to the current schema,
  its stored renderings and old ``style_fallback`` warnings dropped), a prose
  style runs the injected prose stage and Check 5 per section, and the result
  is ``render_note``'s on-screen text followed, for a prose style, by the
  "Shown as Clean clinical: …" list of the sections that fell back.
- ``rerun_kept`` — a KEPT recording through today's pipeline: the archive's
  chunks are copied one at a time into a temporary store whose key exists in
  memory only (``_rerun_transcript``), transcribed by the batch path
  (``transcription.transcribe_session``) with today's speech model and the
  enrolled voice, composed from the live note config with every proposal
  accepted as first shown (``note.accept_all_as_shown``) and the first
  detected prefill, then styled exactly as ``rerender_saved`` styles.

Nothing is kept: no file outside the temporary store, no audit row, no change
to the entry, no clipboard write, no Cliniko call. The temporary store is torn
down on every exit, its key destroyed (and checked) before the folder's removal
is attempted; a folder that teardown could not remove, or one a crash left
behind, is ciphertext under a key that never touched the disk, and
``sweep_orphaned_rerun_folders`` tries to remove it at each later start (one it
cannot remove is counted and left for the next). ``RerenderResult.rerender_text``
is the only free-text field anywhere here and is a log tripwire signature
(``logging_setup``); every log line is ``log_event`` with closed values.

The worker boundary is ``run_job``: whatever a job raises becomes a closed
``JobAborted`` / ``JobFailed`` value with no message text and no exception
object, so the page never shows or logs an exception's text. Every model-bearing
piece is injected (``RerunInputs``, the prose stage), so the tests use fakes.
The app never imports the measurement modules (``validation``,
``speaker_eval``, ``replay_kept``): the custody pattern below is COPIED from
``speaker_eval.transcribe_in_temporary_store``, never imported.
"""

from __future__ import annotations

import functools
import logging
import os
import secrets
import shutil
import tempfile
import threading
import time
import traceback
from collections.abc import Callable, Generator, Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING, Final, Literal, Protocol

from scribe_desktop.logging_setup import exception_type_name, log_event
from scribe_desktop.note import (
    NOTE_SCHEMA_VERSION,
    SECTION_TITLES,
    GeneratedNote,
    NoteStyle,
    accept_all_as_shown,
    attach_style_renderings,
    bound_rendering,
    compose_draft,
    finalise_note,
    first_detected_prefill_id,
    render_note,
    usable_rendering,
)
from scribe_desktop.secure_storage import SessionCrypto
from scribe_desktop.session_store import AUDIO_FILENAME, SessionChunkStore
from scribe_desktop.speech import SpeechProvider, TranscribedWord
from scribe_desktop.transcription import TranscriptDocument, transcribe_session

if TYPE_CHECKING:
    from scribe_desktop.note import NoteModelProvider
    from scribe_desktop.note_config import LearnedRuleEntry, NoteConfig
    from scribe_desktop.past_sessions import PastSessionStore
    from scribe_desktop.practitioner_profile import PractitionerProfile
    from scribe_desktop.speaker_embedding import SpeakerEmbedder
    from scribe_desktop.ui.models import ProseStage, StyleUnavailableCode

# The temporary store's folder name prefix — the start-up sweep removes only
# folders whose name starts with it (D9).
RERUN_DIR_PREFIX: Final = "scribe-rerun-"
# A ``finding_speech`` progress step on the first VAD frame and every this
# many frames after it (512 samples = 32 ms each, so about every 16 s of audio).
VAD_REPORT_FRAMES: Final = 500

_PROSE_STYLES: Final[frozenset[str]] = frozenset({"own_voice", "narrative"})

ProgressStage = Literal["copying", "finding_speech", "transcribing", "composing", "styling"]
ProseOutcome = Literal["not_prose", "rendered", "partial", "unavailable"]
# Why attribution cannot run for a re-run (D2 step 0), decided by
# ``ui.models.build_rerun_inputs`` from the Transcript screen's readiness probe.
AttributionCause = Literal[
    "no_profile", "profile_reenrol", "profile_unusable", "model_absent", "load_failed"
]
# THE stage vocabulary (D1): failures, aborts and log lines use these names
# only — ``start``, ``no_attribution``, the five progress stages,
# ``no_clinician`` and ``teardown``.
JobStage = Literal[
    "start",
    "no_attribution",
    "copying",
    "finding_speech",
    "transcribing",
    "composing",
    "styling",
    "no_clinician",
    "teardown",
]


@dataclass(frozen=True)
class RerenderProgress:
    """One progress step. ``total`` is None wherever no honest denominator
    exists (the archive's chunks are unsized and ``transcribe_session``
    packs its windows internally), so the page shows counts or stage text,
    never a percentage; ``done`` never decreases within a stage."""

    stage: ProgressStage
    done: int
    total: int | None


@dataclass(frozen=True)
class RerenderResult:
    """A finished comparison. ``rerender_text`` is the ONLY free-text field
    (display text, a log tripwire signature); every other field is a closed
    value or a count. ``sections`` is the note's populated sections and
    ``clean_sections`` those shown as their clean lines; ``failed``,
    ``errored`` (inclusive) and ``too_long`` (a subset of ``errored``) are the
    prose stage's own counts; ``unavailable_code`` is set when the stage
    rendered nothing."""

    rerender_text: str
    style: NoteStyle
    prose_outcome: ProseOutcome
    sections: int
    clean_sections: int
    failed: int
    errored: int
    too_long: int
    unavailable_code: StyleUnavailableCode | None
    seconds: float


class RerenderAborted(Exception):
    """The job saw its abort Event and stopped; it returns no result."""

    def __init__(self, stage: JobStage) -> None:
        super().__init__(stage)
        self.stage: JobStage = stage


class RerenderFailed(Exception):
    """The job stopped at ``stage``. ``error_code`` is ``refused`` for a
    refusal the job makes itself and an exception's type name otherwise;
    ``cause`` is the attribution cause of a ``no_attribution`` refusal. It
    carries no message text."""

    def __init__(
        self,
        stage: JobStage,
        error_code: str = "refused",
        cause: AttributionCause | None = None,
    ) -> None:
        super().__init__(stage, error_code)
        self.stage: JobStage = stage
        self.error_code = error_code
        self.cause: AttributionCause | None = cause


@dataclass(frozen=True)
class JobAborted:
    """``run_job``'s closed value for an aborted job."""

    stage: JobStage


@dataclass(frozen=True)
class JobFailed:
    """``run_job``'s closed value for a failed job: the stage, the error code
    (``refused`` or an exception's type name) and the attribution cause —
    never a message, never an exception object."""

    stage: JobStage
    error_code: str
    cause: AttributionCause | None


Report = Callable[[RerenderProgress], None]


class VadOwner(Protocol):
    """The VAD backend a re-run uses (``speech.SileroVad``): a frame's speech
    probability and the reset between streams."""

    def frame_probability(self, frame: bytes) -> float: ...

    def reset(self) -> None: ...


@dataclass(frozen=True)
class RerunInputs:
    """Everything one re-run needs from the live configuration, built once
    per job on the worker by ``ui.models.build_rerun_inputs`` (D2). It holds
    the speech provider's FACTORY, never a built provider, so the speech
    model lives only inside the transcription step."""

    speech_provider_factory: Callable[[], SpeechProvider]
    vad_owner: VadOwner
    model_name: str
    speaker_embedder: SpeakerEmbedder | None
    enrolled_profile: PractitionerProfile | None = field(repr=False)
    attribution_cause: AttributionCause | None
    config: NoteConfig = field(repr=False)
    note_provider: NoteModelProvider = field(repr=False)
    learned_rules: Mapping[str, LearnedRuleEntry] = field(repr=False)


# ---------------------------------------------------------------------------
# The worker boundary (D1, rounds 3–4 PR-MED-017, PR-MED-025).
# ---------------------------------------------------------------------------


class _StageTracker:
    """One job's last stage, owned by ONE ``run_job`` call (or one direct
    job call): ``report`` records the stage and forwards the step; ``enter``
    records a stage without a step (a model build, a window in flight)."""

    def __init__(self, forward: Report, stage: JobStage = "start") -> None:
        self._forward = forward
        self.stage: JobStage = stage

    def enter(self, stage: JobStage) -> None:
        self.stage = stage

    def report(self, progress: RerenderProgress) -> None:
        self.stage = progress.stage
        self._forward(progress)


def run_job(
    job: Callable[[Report], RerenderResult],
    forward: Report,
    *,
    logger: logging.Logger | None = None,
) -> RerenderResult | JobAborted | JobFailed:
    """THE worker body (D1): runs ``job`` with a fresh tracker's ``report``
    as its progress callable and turns whatever it raises into a closed
    value — ``JobAborted(stage)`` for ``RerenderAborted``,
    ``JobFailed(stage, error_code, cause)`` for ``RerenderFailed``, and for
    any other ``Exception`` ``JobFailed(<the tracker's last stage>, <its type
    name>, None)`` after its traceback's frames are cleared. Never raises an
    ``Exception``; logs ``rerender_aborted`` / ``rerun_failed`` with closed
    values only."""
    tracker = _StageTracker(forward)
    outcome: RerenderResult | JobAborted | JobFailed
    try:
        outcome = job(tracker.report)
    except RerenderAborted as exc:
        outcome = JobAborted(exc.stage)
    except RerenderFailed as exc:
        outcome = JobFailed(exc.stage, exc.error_code, exc.cause)
    except Exception as exc:  # noqa: BLE001 - a closed value, never exception text
        if exc.__traceback__ is not None:
            traceback.clear_frames(exc.__traceback__)
        outcome = JobFailed(tracker.stage, exception_type_name(type(exc)), None)
    if isinstance(outcome, JobAborted):
        _log(logger, "rerender_aborted", detail_code=outcome.stage)
    elif isinstance(outcome, JobFailed):
        _log(logger, "rerun_failed", detail_code=outcome.stage, error_code=outcome.error_code)
    return outcome


def _log(logger: logging.Logger | None, event: str, **fields: str | int) -> None:
    """One closed log line; a logging error never replaces the job's result."""
    if logger is None:
        return
    try:
        log_event(logger, event, **fields)
    except Exception:  # noqa: BLE001 - logging must never change the outcome
        pass


def _check(abort: threading.Event, stage: JobStage) -> None:
    if abort.is_set():
        raise RerenderAborted(stage)


# ---------------------------------------------------------------------------
# Re-render (D1).
# ---------------------------------------------------------------------------


def _restyled(note: GeneratedNote, style: NoteStyle) -> GeneratedNote:
    """The note under ``style``, in memory only (D1, round 1 PR-MED-002): a
    schema-v1 note is promoted to the current schema (a v1 note may not carry
    a non-verbatim style), its stored renderings are dropped (they carry no
    style, so Own voice prose would otherwise show under Narrative) and so is
    every ``style_fallback`` warning (an old fallback never describes this
    comparison). Every other warning and every assertion's provenance are
    kept; the result is rebuilt through the strict validators."""
    kept = tuple(w for w in note.note_warnings if w.note_warning_code != "style_fallback")
    updated = note.model_copy(
        update={
            "schema_version": NOTE_SCHEMA_VERSION,
            "style": style,
            "style_renderings": (),
            "note_warnings": kept,
        }
    )
    return GeneratedNote.model_validate_json(updated.to_bytes())


def _fallback_list(note: GeneratedNote) -> str | None:
    """The comparison-only line naming each populated section shown as its
    clean lines in a prose style (D4, round 3 PR-MED-019) — "did not pass the
    check" for a ``failed`` rendering, "could not be written" for a section
    with none — or None when every populated section passed."""
    entries: list[str] = []
    for section in note.note_sections:
        if not section.note_assertions or usable_rendering(note, section) is not None:
            continue
        rendering = bound_rendering(note, section)
        reason = (
            "did not pass the check"
            if rendering is not None and rendering.verdict == "failed"
            else "could not be written"
        )
        entries.append(f"{SECTION_TITLES[section.section_key]} ({reason})")
    if not entries:
        return None
    return "Shown as Clean clinical: " + "; ".join(entries)


def _styled_result(
    note: GeneratedNote,
    style: NoteStyle,
    *,
    prose_stage: ProseStage | None,
    abort: threading.Event,
    progress: Report,
    started: float,
) -> RerenderResult:
    """D1's styling from ``note``, shared by both jobs. ``abort`` is checked
    before the step is reported, after the restyle (before any prose stage)
    and after the stage, and once more after the final rendering — so
    neither job returns a result or logs its done line once a check has seen
    it (codex round 7 PR-MED-701). An abort set after that last check cannot
    be seen here; the page's job slot drops whatever an aborted job returns
    (plan D1, D5; codex round 8 PR-MED-801)."""
    _check(abort, "styling")
    progress(RerenderProgress("styling", 0, None))
    restyled = _restyled(note, style)
    _check(abort, "styling")
    failed = errored = too_long = 0
    unavailable_code: StyleUnavailableCode | None = None
    unavailable = False
    if style in _PROSE_STYLES:
        if prose_stage is None:
            raise RerenderFailed("styling")
        result = prose_stage(restyled, abort=abort.is_set)
        _check(abort, "styling")
        restyled = attach_style_renderings(restyled, result.renderings)
        failed, errored, too_long = result.failed, result.errored, result.too_long
        unavailable = result.reason is not None or result.reason_code is not None
        unavailable_code = result.reason_code
    populated = [section for section in restyled.note_sections if section.note_assertions]
    clean_sections = sum(1 for s in populated if usable_rendering(restyled, s) is None)
    outcome: ProseOutcome
    if style not in _PROSE_STYLES:
        outcome = "not_prose"
    elif unavailable:
        outcome = "unavailable"
    elif clean_sections == 0:
        outcome = "rendered"
    else:
        outcome = "partial"
    text = render_note(restyled, style, check_marks=True)
    if style in _PROSE_STYLES:
        fallback = _fallback_list(restyled)
        if fallback is not None:
            text = f"{text}\n\n{fallback}"
    _check(abort, "styling")
    return RerenderResult(
        rerender_text=text,
        style=style,
        prose_outcome=outcome,
        sections=len(populated),
        clean_sections=clean_sections,
        failed=failed,
        errored=errored,
        too_long=too_long,
        unavailable_code=unavailable_code,
        seconds=time.monotonic() - started,
    )


def rerender_saved(
    note: GeneratedNote,
    style: NoteStyle,
    *,
    prose_stage: ProseStage | None,
    abort: threading.Event,
    progress: Report,
    logger: logging.Logger | None = None,
) -> RerenderResult:
    """The saved ``note`` re-rendered in ``style`` (D1). ``prose_stage`` is
    ``ui.models.build_prose_stage(style)`` — None for the two deterministic
    styles. Raises ``RerenderAborted`` when ``abort`` is set at any point up
    to the final rendering — before, during or after the stage, in every
    style (no result once a check has seen the abort; the page's slot drops
    anything an aborted job returns later). The archive is never touched; logs
    ``rerender_done`` with closed values only."""
    started = time.monotonic()
    result = _styled_result(
        note, style, prose_stage=prose_stage, abort=abort, progress=progress, started=started
    )
    _log(
        logger,
        "rerender_done",
        detail_code=result.style,
        state=result.prose_outcome,
        duration_ms=int(result.seconds * 1000),
        count=result.clean_sections,
    )
    return result


# ---------------------------------------------------------------------------
# Re-run (D2).
# ---------------------------------------------------------------------------


class _AbortingProvider:
    """The speech provider for one re-run: checks ``abort`` before each
    window and reports one ``transcribing`` step per window done."""

    def __init__(
        self, inner: SpeechProvider, abort: threading.Event, tracker: _StageTracker
    ) -> None:
        self._inner = inner
        self._abort = abort
        self._tracker = tracker
        self._windows = 0

    @property
    def model_name(self) -> str:
        return str(getattr(self._inner, "model_name", type(self._inner).__name__))

    def transcribe_segment(self, pcm: bytes, sample_rate: int) -> list[TranscribedWord]:
        _check(self._abort, "transcribing")
        self._tracker.enter("transcribing")
        words = self._inner.transcribe_segment(pcm, sample_rate)
        self._windows += 1
        self._tracker.report(RerenderProgress("transcribing", self._windows, None))
        return words


class _AbortingVad:
    """The VAD for one re-run: ``frame_probability`` checks ``abort`` on every
    frame and reports a ``finding_speech`` step on the first frame and every
    ``VAD_REPORT_FRAMES`` after it; ``reset`` delegates, so passing the BOUND
    ``frame_probability`` keeps ``speech.segment_pcm``'s reset-before-and-after
    contract (it finds ``reset`` through ``__self__``)."""

    def __init__(
        self, inner: VadOwner, abort: threading.Event, tracker: _StageTracker
    ) -> None:
        self._inner = inner
        self._abort = abort
        self._tracker = tracker
        self._frames = 0

    def frame_probability(self, frame: bytes) -> float:
        _check(self._abort, "finding_speech")
        self._frames += 1
        if (self._frames - 1) % VAD_REPORT_FRAMES == 0:
            self._tracker.report(RerenderProgress("finding_speech", self._frames, None))
        return self._inner.frame_probability(frame)

    def reset(self) -> None:
        self._inner.reset()


def _remove_tree(path: Path) -> None:
    """Remove ``path`` recursively, raising whatever the OS reports;
    ``FileNotFoundError`` alone is "nothing there"."""
    try:
        shutil.rmtree(path)
    except FileNotFoundError:
        pass


def _folder_gone(path: Path) -> bool:
    """Fail closed: gone only on a positive ``FileNotFoundError``."""
    try:
        os.stat(path)
    except FileNotFoundError:
        return True
    except OSError:
        return False
    return False


def _run_legs(legs: list[tuple[str, Callable[[], object]]], failures: list[str]) -> None:
    """Run every teardown leg in order; a later leg runs whatever an earlier
    one raised (each is reached through a ``finally``). A leg's ``Exception``
    is recorded by type name; a ``BaseException`` propagates only after the
    remaining legs ran."""
    if not legs:
        return
    (_name, leg), rest = legs[0], legs[1:]
    try:
        try:
            leg()
        except Exception as exc:  # noqa: BLE001 - recorded by type name
            failures.append(exception_type_name(type(exc)))
    finally:
        _run_legs(rest, failures)


def _destroy_key(crypto: SessionCrypto) -> None:
    crypto.destroy()
    if not crypto.destroyed:
        raise RuntimeError("the temporary key was not destroyed")


def _transcribe_store(
    session_dir: Path,
    crypto: SessionCrypto,
    inputs: RerunInputs,
    abort: threading.Event,
    tracker: _StageTracker,
) -> TranscriptDocument:
    """Step 2: the speech model is built HERE and held only in this frame,
    so it is released when this returns or raises, before any styling."""
    _check(abort, "transcribing")
    tracker.enter("transcribing")
    provider = inputs.speech_provider_factory()
    _check(abort, "transcribing")
    vad = _AbortingVad(inputs.vad_owner, abort, tracker)
    return transcribe_session(
        session_dir,
        crypto,
        _AbortingProvider(provider, abort, tracker),
        vad.frame_probability,
        model_name=inputs.model_name,
        speaker_embedder=inputs.speaker_embedder,
        enrolled_profile=inputs.enrolled_profile,
    )


def _rerun_transcript(
    chunks: Generator[bytes, None, None],
    inputs: RerunInputs,
    *,
    abort: threading.Event,
    progress: Report,
    temp_root: Path | None = None,
    logger: logging.Logger | None = None,
) -> TranscriptDocument:
    """Steps 1–2 of D2, the seam Task 3.1's premise measures: ``chunks`` (its
    ownership taken — it is closed on every exit) copied one at a time into a
    temporary store under a key held in memory only, then transcribed. It
    returns the transcript and nothing else, and never logs it.

    Teardown, in a ``finally`` on every exit and in this order: (a) the
    source closed (the archive's reader destroys both archive keys when
    closed); (b) the destination store closed; (c) the temporary key
    destroyed and checked; (d) the folder removed and probed gone. A failing
    leg never skips a later one and never replaces the job's own result or
    failure; a folder that remains is logged as ``rerun_failed`` with
    ``detail_code=teardown`` and left for the start-up sweep. A failure is
    re-raised as ``RerenderFailed(stage, <type name>)`` after its traceback's
    frames are cleared (the suspended readers' file handles close with them);
    an abort is re-raised as it is."""
    tracker = _StageTracker(progress, "copying")
    crypto = SessionCrypto()
    folder: Path | None = None
    store: SessionChunkStore | None = None
    failure: tuple[JobStage, str] | None = None
    try:
        try:
            folder = Path(tempfile.mkdtemp(prefix=RERUN_DIR_PREFIX, dir=temp_root))
            session_id = secrets.token_hex(16)
            session_dir = folder / session_id
            session_dir.mkdir()
            store = SessionChunkStore.create(
                session_dir / AUDIO_FILENAME, crypto, session_id, require_key=False
            )
            copied = 0
            for chunk in chunks:
                _check(abort, "copying")
                tracker.report(RerenderProgress("copying", copied, None))
                store.append_chunk(chunk)
                del chunk
                copied += 1
            _check(abort, "copying")
            store.finish()
            return _transcribe_store(session_dir, crypto, inputs, abort, tracker)
        except RerenderAborted as exc:
            if exc.__traceback__ is not None:
                traceback.clear_frames(exc.__traceback__)
            raise
        except Exception as exc:  # noqa: BLE001 - re-raised as a closed failure below
            if exc.__traceback__ is not None:
                traceback.clear_frames(exc.__traceback__)
            failure = (tracker.stage, exception_type_name(type(exc)))
    finally:
        _teardown(chunks, store, crypto, folder, logger)
    # Raised OUTSIDE the handler, so the failure holds no reference to the
    # original exception (whose message may carry text).
    stage, code = failure if failure is not None else (tracker.stage, "unknown")
    raise RerenderFailed(stage, code)


def _teardown(
    chunks: Generator[bytes, None, None],
    store: SessionChunkStore | None,
    crypto: SessionCrypto,
    folder: Path | None,
    logger: logging.Logger | None,
) -> None:
    failures: list[str] = []
    legs: list[tuple[str, Callable[[], object]]] = [("source", chunks.close)]
    if store is not None:
        legs.append(("store", store.close))
    legs.append(("key", functools.partial(_destroy_key, crypto)))
    if folder is not None:
        legs.append(("folder", functools.partial(_remove_tree, folder)))
    _run_legs(legs, failures)
    if folder is not None and not _folder_gone(folder):
        failures.append("folder_remains")
    if failures:
        _log(logger, "rerun_failed", detail_code="teardown", error_code=failures[0])


def rerun_kept(
    store: PastSessionStore,
    session_id: str,
    style: NoteStyle,
    *,
    inputs: RerunInputs,
    prose_stage: ProseStage | None,
    abort: threading.Event,
    progress: Report,
    temp_root: Path | None = None,
    now: Callable[[], datetime] | None = None,
    logger: logging.Logger | None = None,
) -> RerenderResult:
    """The kept recording of ``session_id`` re-run through today's pipeline
    and rendered in ``style`` (D2). Refused before the archive is read when
    attribution cannot run (``no_attribution``, with the inputs' cause);
    ``no_clinician`` when the transcript names no enrolled speaker. The one
    in-app reader of a kept recording (decision 0.A; ``test_shadow_exits``
    counts it). Logs ``rerun_done`` with closed values only."""
    started = time.monotonic()
    if inputs.speaker_embedder is None or inputs.enrolled_profile is None:
        raise RerenderFailed("no_attribution", "refused", inputs.attribution_cause)
    document = _rerun_transcript(
        store.read_recording(session_id),
        inputs,
        abort=abort,
        progress=progress,
        temp_root=temp_root,
        logger=logger,
    )
    _check(abort, "composing")
    clinician = document.enrolled_speaker
    if clinician is None:
        raise RerenderFailed("no_clinician")
    progress(RerenderProgress("composing", 0, None))
    stamp = now() if now is not None else datetime.now(UTC)
    note: GeneratedNote | None = None
    failure_code = "unknown"
    try:
        draft = compose_draft(
            document,
            inputs.config,
            inputs.note_provider,
            None,
            clinician_speaker=clinician,
            prefill_id=first_detected_prefill_id(document, inputs.config),
            learned_rules=inputs.learned_rules,
            decided_at=stamp,
        )
        note = finalise_note(
            draft, accept_all_as_shown(draft, stamp), document, inputs.config, created_at=stamp
        )
    except Exception as exc:  # noqa: BLE001 - a closed failure, never exception text
        if exc.__traceback__ is not None:
            traceback.clear_frames(exc.__traceback__)
        failure_code = exception_type_name(type(exc))
    if note is None:
        # Outside the handler: the failure holds no reference to the exception.
        raise RerenderFailed("composing", failure_code)
    del document
    result = _styled_result(
        note, style, prose_stage=prose_stage, abort=abort, progress=progress, started=started
    )
    _log(
        logger,
        "rerun_done",
        detail_code=result.style,
        state=result.prose_outcome,
        duration_ms=int(result.seconds * 1000),
        count=result.sections,
    )
    return result


# ---------------------------------------------------------------------------
# The start-up sweep (D9).
# ---------------------------------------------------------------------------


def sweep_orphaned_rerun_folders(
    temp_root: Path, *, logger: logging.Logger | None = None
) -> tuple[int, int]:
    """Remove the re-run folders a crash, or a teardown that could not remove
    its folder, left in ``temp_root`` (D9): only
    directories DIRECTLY under it whose name starts with ``RERUN_DIR_PREFIX``
    — no link or junction is followed or removed, and a path resolving
    outside the root is skipped. Their key never touched the disk, so they
    are unreadable ciphertext. Returns ``(removed, failed)``; logs
    ``rerun_sweep`` with the removed count and, only when one could not be
    removed, ``rerun_sweep_failed`` with the failed count."""
    removed = failed = 0
    try:
        root = temp_root.resolve()
        entries = list(os.scandir(temp_root))
    except OSError:
        entries = []
        root = temp_root
    for entry in entries:
        if not entry.name.startswith(RERUN_DIR_PREFIX):
            continue
        try:
            if entry.is_symlink() or entry.is_junction():
                continue
            if not entry.is_dir(follow_symlinks=False):
                continue
            path = Path(entry.path)
            if path.resolve().parent != root:
                continue
        except OSError:
            failed += 1
            continue
        try:
            shutil.rmtree(path)
        except OSError:
            failed += 1
            continue
        if _folder_gone(path):
            removed += 1
        else:
            failed += 1
    _log(logger, "rerun_sweep", count=removed)
    if failed:
        _log(logger, "rerun_sweep_failed", count=failed)
    return removed, failed


__all__ = [
    "RERUN_DIR_PREFIX",
    "VAD_REPORT_FRAMES",
    "AttributionCause",
    "JobAborted",
    "JobFailed",
    "JobStage",
    "ProgressStage",
    "ProseOutcome",
    "RerenderAborted",
    "RerenderFailed",
    "RerenderProgress",
    "RerenderResult",
    "RerunInputs",
    "VadOwner",
    "rerender_saved",
    "rerun_kept",
    "run_job",
    "sweep_orphaned_rerun_folders",
]
