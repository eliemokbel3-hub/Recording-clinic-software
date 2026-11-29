"""Rerender plan Task 1.2 (D1, D5, D6): ``rerender.py``'s result types, the
job protocol and ``rerender_saved``.

Pinned here, on synthetic notes and a fake prose stage (the real
``ui.models.ProseStage`` protocol: an abort callable in, a
``StyleStageResult`` out), and once through the REAL ``build_prose_stage``:
- each of the four styles renders from a schema-v2 AND a schema-v1 note;
  stored renderings and old ``style_fallback`` warnings are dropped, every
  other warning and every assertion kept;
- the prose outcome — ``partial`` with its counts, ``unavailable`` with its
  closed code — and the per-section "Shown as Clean clinical: …" list;
- a language-model error's message reaches no field, no ``run_job`` value
  and no log line, and each of the stage's five refusals sets its code;
- the abort before and during the stage, the ``styling`` progress step;
- ``run_job``'s closed values and its per-call tracker;
- every log event goes through the real ``log_event`` with closed keys.

No clinical content anywhere: the notes are invented.
"""

from __future__ import annotations

import dataclasses
import logging
import threading
from collections.abc import Callable, Iterator, Mapping
from datetime import UTC, datetime
from typing import Any, Literal

import pytest

from scribe_desktop import rerender
from scribe_desktop.language_model import LanguageModelError
from scribe_desktop.logging_setup import ALLOWED_KEYS
from scribe_desktop.note import (
    CANONICAL_SECTION_KEYS,
    SECTION_TITLES,
    GeneratedNote,
    GeneratedSection,
    NoteAssertion,
    NoteSectionKey,
    NoteSpan,
    NoteStyle,
    NoteWarning,
    SourceCoords,
    StyleRendering,
    attach_style_renderings,
    digest_bytes,
    note_input_digest,
    render_note,
    section_input_digest,
)
from scribe_desktop.note_config import (
    NoteConfig,
    SectionMapping,
    TemplateProfile,
    TemplateTarget,
)
from scribe_desktop.practitioner_profile import ProfileUnusableError
from scribe_desktop.rerender import (
    JobAborted,
    JobFailed,
    RerenderAborted,
    RerenderFailed,
    RerenderProgress,
    RerenderResult,
    rerender_saved,
    run_job,
)
from scribe_desktop.transcription import SPEAKER_1, SPEAKER_2
from scribe_desktop.ui import models
from scribe_desktop.ui.models import StyleStageResult

SESSION_ID = "e" * 32
NOW = datetime(2026, 11, 30, 9, 0, tzinfo=UTC)
TRANSCRIPT_DIGEST = digest_bytes(b"a synthetic transcript")
MARKER = "SYNTHETIC-MARKER-7731"
STYLES: tuple[NoteStyle, ...] = ("verbatim", "clean", "own_voice", "narrative")
PROSE: tuple[NoteStyle, ...] = ("own_voice", "narrative")

LINES: dict[NoteSectionKey, str] = {
    "presenting_complaint": "the stiffness is worse in the morning",
    "assessment": "range of movement is reduced on turning",
    "treatment_performed": "soft tissue work to the upper back",
}


def _profile() -> TemplateProfile:
    return TemplateProfile(
        template_profile_id="clinic-a",
        display_name="Clinic A",
        template_targets=(
            TemplateTarget(
                target_id="t-main", group="Notes", field_label="Main", target_type="rich_text"
            ),
        ),
        section_mappings=tuple(
            SectionMapping(section_key=key, target_id="t-main")
            for key in CANONICAL_SECTION_KEYS
            if key != "consent"
        ),
        intentionally_unmapped=("consent",),
    )


CONFIG_DIGEST = NoteConfig(
    template_profiles=(_profile(),), autofill_rules=(), prefill_templates=()
).config_digest()


def _sections() -> tuple[GeneratedSection, ...]:
    sections: list[GeneratedSection] = []
    for index, (key, text) in enumerate(LINES.items()):
        sections.append(
            GeneratedSection(
                section_key=key,
                note_assertions=(
                    NoteAssertion(
                        assertion_id=f"q{index}",
                        section_key=key,
                        note_span=NoteSpan(
                            span_text=text,
                            provenance="transcript",
                            source_coords=SourceCoords(index, 0, len(text.split()) - 1),
                        ),
                        speaker=SPEAKER_1 if index % 2 == 0 else SPEAKER_2,
                    ),
                ),
            )
        )
    return tuple(sections)


def _note(
    *,
    schema_version: Literal[1, 2] = 2,
    style: NoteStyle = "verbatim",
    renderings: tuple[StyleRendering, ...] = (),
    warnings: tuple[NoteWarning, ...] = (),
) -> GeneratedNote:
    return GeneratedNote(
        schema_version=schema_version,
        session_id=SESSION_ID,
        created_at=NOW,
        template_profile_id="clinic-a",
        provider_name="extractive-v1",
        clinician_speaker=SPEAKER_1,
        transcript_digest=TRANSCRIPT_DIGEST,
        config_digest=CONFIG_DIGEST,
        note_sections=_sections(),
        note_warnings=warnings,
        style=style,
        style_renderings=renderings,
    )


def _section(note: GeneratedNote, key: NoteSectionKey) -> GeneratedSection:
    return next(s for s in note.note_sections if s.section_key == key)


def _rendering(
    note: GeneratedNote, key: NoteSectionKey, verdict: Literal["passed", "failed"], text: str = ""
) -> StyleRendering:
    return StyleRendering(
        section_key=key,
        prose_text=(text or f"Prose for {key}.") if verdict == "passed" else "",
        input_digest=section_input_digest(_section(note, key), note.clinician_speaker),
        verdict=verdict,
    )


Outcome = Literal["passed", "failed", "error", "too_long"]


class FakeStage:
    """A ``ProseStage``: per section ``passed`` (prose), ``failed`` (Check 5
    refused it), ``error`` or ``too_long`` (no rendering); or a whole-stage
    refusal (``reason`` with ``reason_code``)."""

    def __init__(
        self,
        outcomes: Mapping[NoteSectionKey, Outcome] | None = None,
        *,
        reason: str | None = None,
        reason_code: models.StyleUnavailableCode | None = None,
        during: Callable[[], None] | None = None,
    ) -> None:
        self._outcomes = dict(outcomes or {})
        self._reason = reason
        self._reason_code = reason_code
        self._during = during
        self.notes: list[GeneratedNote] = []
        self.aborts: list[Callable[[], bool] | None] = []

    def __call__(
        self, note: GeneratedNote, /, *, abort: Callable[[], bool] | None = None
    ) -> StyleStageResult:
        self.notes.append(note)
        self.aborts.append(abort)
        if self._during is not None:
            self._during()
        digest = note_input_digest(note)
        if self._reason is not None:
            return StyleStageResult(
                "narrative", digest, (), 0, 0, 0, 0.0, self._reason, reason_code=self._reason_code
            )
        renderings: list[StyleRendering] = []
        passed = failed = errored = too_long = 0
        for section in note.note_sections:
            outcome = self._outcomes.get(section.section_key, "passed")
            if outcome in ("passed", "failed"):
                renderings.append(_rendering(note, section.section_key, outcome))
                passed += outcome == "passed"
                failed += outcome == "failed"
            else:
                errored += 1
                too_long += outcome == "too_long"
        return StyleStageResult(
            "narrative",
            digest,
            tuple(renderings),
            passed,
            failed,
            errored,
            0.5,
            too_long=too_long,
        )


def _saved(
    note: GeneratedNote,
    style: NoteStyle,
    stage: Any = None,
    *,
    abort: threading.Event | None = None,
    progress: Callable[[RerenderProgress], None] | None = None,
    logger: logging.Logger | None = None,
) -> RerenderResult:
    if stage is None and style in PROSE:
        stage = FakeStage()
    return rerender_saved(
        note,
        style,
        prose_stage=stage,
        abort=abort if abort is not None else threading.Event(),
        progress=progress if progress is not None else (lambda _p: None),
        logger=logger,
    )


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.lines.append(record.getMessage())


@pytest.fixture
def captured() -> Iterator[tuple[logging.Logger, _ListHandler]]:
    logger = logging.getLogger("test-rerender")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = _ListHandler()
    logger.addHandler(handler)
    try:
        yield logger, handler
    finally:
        logger.removeHandler(handler)


def _fields(line: str) -> dict[str, str]:
    _event, *parts = line.split(" ")
    return dict(part.split("=", 1) for part in parts)


# ---------------------------------------------------------------------------
# The restyle (round 1 PR-MED-002).
# ---------------------------------------------------------------------------


class TestRestyle:
    @pytest.mark.parametrize("style", STYLES)
    @pytest.mark.parametrize("schema_version", [1, 2])
    def test_every_style_renders_from_a_v1_and_a_v2_note(
        self, style: NoteStyle, schema_version: Literal[1, 2]
    ) -> None:
        note = _note(schema_version=schema_version)
        result = _saved(note, style)
        expected = rerender._restyled(_note(), style)
        if style in PROSE:
            stage = FakeStage()
            expected = attach_style_renderings(expected, stage(expected).renderings)
            assert result.prose_outcome == "rendered"
        else:
            assert result.prose_outcome == "not_prose"
        assert result.style == style
        assert result.rerender_text == render_note(expected, style, check_marks=True)
        assert result.sections == 3

    def test_a_v1_note_is_promoted_in_memory(self) -> None:
        promoted = rerender._restyled(_note(schema_version=1), "narrative")
        assert promoted.schema_version == 2
        assert promoted.style == "narrative"

    def test_stored_renderings_are_never_shown(self) -> None:
        base = _note()
        own = _rendering(base, "assessment", "passed", "OWN VOICE PROSE")
        note = _note(style="own_voice", renderings=(own,))
        stage = FakeStage(dict.fromkeys(LINES, "error"))
        result = _saved(note, "narrative", stage)
        assert "OWN VOICE PROSE" not in result.rerender_text
        assert stage.notes[0].style_renderings == ()
        assert "OWN VOICE PROSE" not in _saved(note, "clean").rerender_text

    @pytest.mark.parametrize("style", ["clean", "verbatim"])
    def test_an_old_fallback_warning_is_dropped_and_others_are_kept(
        self, style: NoteStyle
    ) -> None:
        base = _note()
        failed = _rendering(base, "assessment", "failed")
        other = NoteWarning(
            note_warning_code="low_confidence_source", severity="review", assertion_id="q0"
        )
        fallback = NoteWarning(
            note_warning_code="style_fallback", severity="review", section_key="assessment"
        )
        note = _note(style="narrative", renderings=(failed,), warnings=(other, fallback))
        restyled = rerender._restyled(note, style)
        assert restyled.note_warnings == (other,)
        assert restyled.note_sections == note.note_sections
        assert restyled.style_renderings == ()
        assert restyled.style == style


# ---------------------------------------------------------------------------
# The prose outcome (round 1 PR-MED-003) and the fallback list (round 3
# PR-MED-019).
# ---------------------------------------------------------------------------


class TestProseOutcome:
    def test_a_check_5_failure_is_partial_and_listed(self) -> None:
        stage = FakeStage({"assessment": "failed"})
        result = _saved(_note(), "narrative", stage)
        assert result.prose_outcome == "partial"
        assert (result.failed, result.errored, result.too_long) == (1, 0, 0)
        assert result.clean_sections == 1
        assert LINES["assessment"] in result.rerender_text
        title = SECTION_TITLES["assessment"]
        assert result.rerender_text.endswith(
            f"\n\nShown as Clean clinical: {title} (did not pass the check)"
        )

    def test_a_model_error_and_a_too_long_section_are_counted(self) -> None:
        stage = FakeStage({"assessment": "error", "treatment_performed": "too_long"})
        result = _saved(_note(), "own_voice", stage)
        assert result.prose_outcome == "partial"
        assert (result.failed, result.errored, result.too_long) == (0, 2, 1)
        assert result.clean_sections == 2

    def test_the_list_follows_the_rendered_note_byte_for_byte(self) -> None:
        outcomes: dict[NoteSectionKey, Outcome] = {
            "assessment": "failed",
            "treatment_performed": "error",
        }
        stage = FakeStage(outcomes)
        result = _saved(_note(), "narrative", stage)
        restyled = rerender._restyled(_note(), "narrative")
        bound = attach_style_renderings(restyled, FakeStage(outcomes)(restyled).renderings)
        a, t = SECTION_TITLES["assessment"], SECTION_TITLES["treatment_performed"]
        assert result.rerender_text == (
            render_note(bound, "narrative", check_marks=True)
            + f"\n\nShown as Clean clinical: {a} (did not pass the check); "
            f"{t} (could not be written)"
        )

    @pytest.mark.parametrize("style", STYLES)
    def test_no_list_when_every_section_passed_or_the_style_is_not_prose(
        self, style: NoteStyle
    ) -> None:
        assert "Shown as Clean clinical" not in _saved(_note(), style).rerender_text

    @pytest.mark.parametrize(
        "code",
        ["model_absent", "load_failed", "profile_unusable", "profile_empty", "consent_stale"],
    )
    def test_a_stage_refusal_is_unavailable_with_its_code(
        self, code: models.StyleUnavailableCode
    ) -> None:
        stage = FakeStage(reason="the stage's own line", reason_code=code)
        result = _saved(_note(), "own_voice", stage)
        assert result.prose_outcome == "unavailable"
        assert result.unavailable_code == code
        assert result.clean_sections == 3
        assert "the stage's own line" not in repr(result)

    def test_the_real_renderer_is_called_with_check_marks_and_no_apparatus(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: list[tuple[tuple[Any, ...], dict[str, Any]]] = []

        def spy(*args: Any, **kwargs: Any) -> str:
            calls.append((args, kwargs))
            return render_note(*args, **kwargs)

        monkeypatch.setattr(rerender, "render_note", spy)
        _saved(_note(), "clean")
        assert len(calls) == 1
        args, kwargs = calls[0]
        assert args[1] == "clean"
        assert kwargs == {"check_marks": True}


# ---------------------------------------------------------------------------
# The real stage: no exception text crosses (round 4 PR-MED-022).
# ---------------------------------------------------------------------------


class _Unused:
    model_id = "unused"


class TestRealStage:
    def _stage(self, style: NoteStyle, **overrides: Any) -> models.ProseStage:
        stage = models.build_prose_stage(style, **overrides)
        assert stage is not None
        return stage

    def test_a_load_failure_and_its_remembered_failure_carry_no_text(
        self, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured

        def broken() -> Any:
            raise LanguageModelError(MARKER)

        cache = models._LanguageModelCache()
        stage = self._stage(
            "narrative", model_factory=broken, cache=cache, available=lambda: True
        )
        for _attempt in range(2):  # the first load, then the remembered failure
            raw = stage(_note())
            assert raw.reason is not None and MARKER in raw.reason
            assert raw.reason_code == "load_failed"
            value = run_job(
                lambda report, s=stage: rerender_saved(
                    _note(),
                    "narrative",
                    prose_stage=s,
                    abort=threading.Event(),
                    progress=report,
                    logger=logger,
                ),
                lambda _p: None,
                logger=logger,
            )
            assert isinstance(value, RerenderResult)
            assert value.unavailable_code == "load_failed"
            assert value.prose_outcome == "unavailable"
            assert MARKER not in repr(value)
            assert all(MARKER not in str(v) for v in dataclasses.astuple(value))
        assert handler.lines
        assert all(MARKER not in line for line in handler.lines)

    def test_each_refusal_sets_its_code(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def unusable(**_kw: Any) -> Any:
            raise ProfileUnusableError("blob", "synthetic")

        absent = self._stage("narrative", available=lambda: False)
        assert absent(_note()).reason_code == "model_absent"
        model_factory: Callable[[], Any] = _Unused
        common: dict[str, Any] = {
            "model_factory": model_factory,
            "cache": None,
            "available": lambda: True,
        }
        assert self._stage("own_voice", profile_loader=unusable, **common)(
            _note()
        ).reason_code == "profile_unusable"
        assert self._stage("own_voice", profile_loader=lambda **_kw: None, **common)(
            _note()
        ).reason_code == "profile_empty"
        monkeypatch.setattr(models, "consent_is_current", lambda _p: False)
        assert self._stage("own_voice", profile_loader=lambda **_kw: object(), **common)(
            _note()
        ).reason_code == "consent_stale"

    def test_a_result_without_a_refusal_has_no_code(self) -> None:
        result = StyleStageResult("narrative", "x", (), 0, 0, 0, 0.0)
        assert result.reason_code is None


# ---------------------------------------------------------------------------
# Abort and progress.
# ---------------------------------------------------------------------------


class TestAbort:
    def test_abort_before_the_stage_returns_no_result(self) -> None:
        abort = threading.Event()
        abort.set()
        stage = FakeStage()
        with pytest.raises(RerenderAborted) as caught:
            _saved(_note(), "narrative", stage, abort=abort)
        assert caught.value.stage == "styling"
        assert stage.notes == []

    def test_abort_during_the_stage_returns_no_result(self) -> None:
        abort = threading.Event()
        stage = FakeStage(during=abort.set)
        with pytest.raises(RerenderAborted):
            _saved(_note(), "narrative", stage, abort=abort)
        assert len(stage.notes) == 1

    # Codex round 7 PR-MED-701: every boundary after the opening check, in a
    # deterministic and a prose style — the abort is set by the code at that
    # boundary itself, never by timing.
    @pytest.mark.parametrize("style", ["clean", "verbatim", "narrative"])
    def test_abort_set_by_the_styling_report_returns_no_result(
        self, style: NoteStyle, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured
        abort = threading.Event()
        stage = FakeStage()

        def report(_p: RerenderProgress) -> None:
            abort.set()

        with pytest.raises(RerenderAborted) as caught:
            _saved(_note(), style, stage, abort=abort, progress=report, logger=logger)
        assert caught.value.stage == "styling"
        assert stage.notes == []
        assert handler.lines == []

    @pytest.mark.parametrize("style", ["clean", "narrative"])
    def test_abort_set_during_the_restyle_returns_no_result(
        self,
        style: NoteStyle,
        monkeypatch: pytest.MonkeyPatch,
        captured: tuple[logging.Logger, _ListHandler],
    ) -> None:
        logger, handler = captured
        abort = threading.Event()
        original = rerender._restyled

        def restyled(note: GeneratedNote, chosen: NoteStyle) -> GeneratedNote:
            value = original(note, chosen)
            abort.set()
            return value

        monkeypatch.setattr(rerender, "_restyled", restyled)
        stage = FakeStage()
        with pytest.raises(RerenderAborted):
            _saved(_note(), style, stage, abort=abort, logger=logger)
        assert stage.notes == []
        assert handler.lines == []

    @pytest.mark.parametrize("style", ["clean", "verbatim", "own_voice", "narrative"])
    def test_abort_set_during_the_final_rendering_returns_no_result(
        self,
        style: NoteStyle,
        monkeypatch: pytest.MonkeyPatch,
        captured: tuple[logging.Logger, _ListHandler],
    ) -> None:
        logger, handler = captured
        abort = threading.Event()
        rendered: list[str] = []

        def render(*args: Any, **kwargs: Any) -> str:
            text = render_note(*args, **kwargs)
            rendered.append(text)
            abort.set()
            return text

        monkeypatch.setattr(rerender, "render_note", render)
        with pytest.raises(RerenderAborted) as caught:
            _saved(_note(), style, abort=abort, logger=logger)
        assert caught.value.stage == "styling"
        assert len(rendered) == 1
        assert handler.lines == []

    def test_the_stage_is_given_the_abort_callable(self) -> None:
        abort = threading.Event()
        stage = FakeStage()
        _saved(_note(), "narrative", stage, abort=abort)
        given = stage.aborts[0]
        assert given is not None and given() is False
        abort.set()
        assert given() is True

    @pytest.mark.parametrize("style", STYLES)
    def test_progress_reports_styling(self, style: NoteStyle) -> None:
        seen: list[RerenderProgress] = []
        _saved(_note(), style, progress=seen.append)
        assert [p.stage for p in seen] == ["styling"]
        assert all(p.total is None for p in seen)


# ---------------------------------------------------------------------------
# The worker boundary (rounds 3–4 PR-MED-017, PR-MED-025).
# ---------------------------------------------------------------------------


class TestRunJob:
    def test_an_abort_is_a_closed_value(self) -> None:
        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise RerenderAborted("transcribing")

        assert run_job(job, lambda _p: None) == JobAborted("transcribing")

    def test_a_failure_is_a_closed_value_with_its_cause(self) -> None:
        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise RerenderFailed("no_attribution", "refused", "no_profile")

        assert run_job(job, lambda _p: None) == JobFailed(
            "no_attribution", "refused", "no_profile"
        )

    def test_an_unexpected_error_carries_its_type_and_last_stage_only(self) -> None:
        forwarded: list[RerenderProgress] = []

        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            report(RerenderProgress("copying", 0, None))
            report(RerenderProgress("transcribing", 1, None))
            raise ValueError(MARKER)

        value = run_job(job, forwarded.append)
        assert value == JobFailed("transcribing", "ValueError", None)
        assert MARKER not in repr(value)
        assert [p.stage for p in forwarded] == ["copying", "transcribing"]

    def test_an_error_before_any_report_is_stage_start_and_calls_share_nothing(self) -> None:
        def reports_then_fails(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            report(RerenderProgress("composing", 0, None))
            raise ValueError(MARKER)

        def fails_at_once(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise KeyError(MARKER)

        first = run_job(reports_then_fails, lambda _p: None)
        assert first == JobFailed("composing", "ValueError", None)
        assert run_job(fails_at_once, lambda _p: None) == JobFailed("start", "KeyError", None)

    def test_a_result_passes_through(self) -> None:
        result = _saved(_note(), "clean")
        assert run_job(lambda _report: result, lambda _p: None) is result

    def test_a_raising_forward_is_still_a_closed_value(self) -> None:
        def forward(_p: RerenderProgress) -> None:
            raise RuntimeError(MARKER)

        def job(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            report(RerenderProgress("styling", 0, None))
            raise AssertionError("unreachable")

        value = run_job(job, forward)
        assert value == JobFailed("styling", "RuntimeError", None)


# ---------------------------------------------------------------------------
# The log lines (round 4 PR-MED-026).
# ---------------------------------------------------------------------------


class TestLogLines:
    def test_the_done_line(self, captured: tuple[logging.Logger, _ListHandler]) -> None:
        logger, handler = captured
        _saved(_note(), "narrative", FakeStage({"assessment": "failed"}), logger=logger)
        assert len(handler.lines) == 1
        line = handler.lines[0]
        assert line.startswith("rerender_done ")
        fields = _fields(line)
        assert set(fields) == {"detail_code", "state", "duration_ms", "count"}
        assert fields["detail_code"] == "narrative"
        assert fields["state"] == "partial"
        assert fields["count"] == "1"

    @pytest.mark.parametrize(
        "stage",
        [
            "start",
            "no_attribution",
            "copying",
            "finding_speech",
            "transcribing",
            "composing",
            "styling",
            "no_clinician",
            "teardown",
        ],
    )
    def test_every_failure_and_abort_line(
        self, stage: rerender.JobStage, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured

        def fails(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise RerenderFailed(stage)

        def aborts(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise RerenderAborted(stage)

        run_job(fails, lambda _p: None, logger=logger)
        run_job(aborts, lambda _p: None, logger=logger)
        assert handler.lines == [
            f"rerun_failed detail_code={stage} error_code=refused",
            f"rerender_aborted detail_code={stage}",
        ]

    def test_every_field_is_whitelisted(
        self, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured
        _saved(_note(), "clean", logger=logger)

        def fails(report: Callable[[RerenderProgress], None]) -> RerenderResult:
            raise ValueError(MARKER)

        run_job(fails, lambda _p: None, logger=logger)
        for line in handler.lines:
            assert set(_fields(line)) <= ALLOWED_KEYS
            assert MARKER not in line

    def test_a_logging_error_never_replaces_the_result(self) -> None:
        class Broken(logging.Logger):
            def info(self, *args: Any, **kwargs: Any) -> None:
                raise RuntimeError("log write failed")

        result = _saved(_note(), "clean", logger=Broken("broken"))
        assert result.prose_outcome == "not_prose"
