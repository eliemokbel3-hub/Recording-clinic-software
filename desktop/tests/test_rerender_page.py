"""Rerender plan Phase 2 (Tasks 2.1-2.2; D4, D5, D6): "Try another style" on
the Past sessions page — the group and its microcopy, the page-owned job slot
and its refusals, and the window's wiring (the gate, Start's abort, the
deferred close, the held sweeps).

Fakes only: an archive with fake key seams under the test's own folder
(``backup_fakes``), the comparison's worker injected (a deferred runner run
on the GUI thread) or the page's real ``TaskThread`` with an Event-gated job
— never a sleep — the job functions replaced by fakes where the real ones
are not the subject, no real model, dialog or Windows clipboard. Synthetic
content only."""

from __future__ import annotations

import ast
import logging
import os
import threading
import uuid
from collections.abc import Callable, Iterator
from datetime import UTC
from pathlib import Path
from typing import Any

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import backup_fakes as fakes  # noqa: E402
from scribe_desktop import rerender  # noqa: E402
from scribe_desktop.encounter import linked_consent  # noqa: E402
from scribe_desktop.past_sessions import AUDIO_KEY_FILENAME, KeepLabel  # noqa: E402
from scribe_desktop.session import SessionState  # noqa: E402
from scribe_desktop.session_store import AUDIO_FILENAME  # noqa: E402
from scribe_desktop.ui import models  # noqa: E402
from scribe_desktop.ui import past_sessions as page_module  # noqa: E402
from scribe_desktop.ui import past_sessions_view as view  # noqa: E402
from scribe_desktop.ui.past_sessions import ArchiveRun, PastSessionsScreen  # noqa: E402
from test_backup_ui import dispose  # noqa: E402
from test_ui_screens import FakeController, _linked_context, _main_window  # noqa: E402

STOPPED = "Stopped. Nothing was kept."
STOP_FIRST = "Stop the comparison first"
SECRET = "synthetic-secret-exception-text"
SHADOW = KeepLabel("Jane Citizen", "linked", "0123456789abcdef", shadow=True)


@pytest.fixture(scope="module")
def qapp() -> Iterator[Any]:
    from PySide6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    yield app


# ---------------------------------------------------------------------------
# Seams.
# ---------------------------------------------------------------------------


class Runner:
    """The comparison worker seam, deferred: keeps each ``(work, done)``
    until ``run`` — which runs the work HERE, on the GUI thread, and hands
    its value to ``done`` — so a test can act between admission and the
    worker's return."""

    def __init__(self) -> None:
        self.pending: list[tuple[Callable[[], object], Callable[[object], None]]] = []

    def __call__(self, work: Callable[[], object], done: Callable[[object], None]) -> None:
        self.pending.append((work, done))

    def run(self) -> None:
        work, done = self.pending.pop(0)
        done(work())


class Jobs:
    """The two job functions, replaced: each records its call, runs
    ``script`` (given the job's ``progress``) and then gives ``value`` — a
    result, or an exception it raises."""

    def __init__(self) -> None:
        self.value: object = _result()
        self.calls: list[dict[str, Any]] = []
        self.script: Callable[[rerender.Report], None] | None = None

    def rerender(self, note: Any, style: Any, **kwargs: Any) -> Any:
        self.calls.append({"kind": "rerender", "note": note, "style": style, **kwargs})
        return self._give(kwargs["progress"])

    def rerun(self, store: Any, session_id: str, style: Any, **kwargs: Any) -> Any:
        self.calls.append(
            {"kind": "rerun", "store": store, "session_id": session_id, "style": style, **kwargs}
        )
        return self._give(kwargs["progress"])

    def _give(self, progress: rerender.Report) -> Any:
        if self.script is not None:
            self.script(progress)
        if isinstance(self.value, BaseException):
            raise self.value
        return self.value


class ListHandler(logging.Handler):
    """Every log line's text; ``block`` names an event whose line waits on
    ``gate`` once it is reached (``entered`` set) — the job held in its
    done-line log call, past its last abort check (codex round 8
    PR-MED-801). The Events are named so that no ``logging.Handler``
    method is shadowed (``release`` is its lock's: leg rrx2b)."""

    def __init__(self, block: str | None = None) -> None:
        super().__init__()
        self.messages: list[str] = []
        self.block = block
        self.entered = threading.Event()
        self.gate = threading.Event()

    def emit(self, record: logging.LogRecord) -> None:
        message = record.getMessage()
        self.messages.append(message)
        if self.block is not None and message.startswith(self.block):
            self.entered.set()
            self.gate.wait(10)


# Every logger a test made, and its handler: detached, closed and forgotten
# when the test ends (``_loggers_detached``), so none reaches logging's
# shutdown at interpreter exit.
_LOGGERS: list[tuple[logging.Logger, ListHandler]] = []


def _logger(handler: ListHandler) -> logging.Logger:
    logger = logging.getLogger(f"test-rerender-page-{uuid.uuid4().hex}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    logger.addHandler(handler)
    _LOGGERS.append((logger, handler))
    return logger


@pytest.fixture(autouse=True)
def _loggers_detached() -> Iterator[None]:
    yield
    while _LOGGERS:
        logger, handler = _LOGGERS.pop()
        handler.gate.set()  # nothing may still wait on it
        logger.removeHandler(handler)
        handler.close()
        logging.Logger.manager.loggerDict.pop(logger.name, None)


def _result(
    style: Any = "clean",
    *,
    outcome: Any = "not_prose",
    text: str = "Synthetic: the knee was reviewed.",
    sections: int = 4,
    clean: int = 0,
    failed: int = 0,
    errored: int = 0,
    too_long: int = 0,
    code: Any = None,
    seconds: float = 2.0,
) -> rerender.RerenderResult:
    return rerender.RerenderResult(
        rerender_text=text,
        style=style,
        prose_outcome=outcome,
        sections=sections,
        clean_sections=clean,
        failed=failed,
        errored=errored,
        too_long=too_long,
        unavailable_code=code,
        seconds=seconds,
    )


def _all_styles() -> tuple[models.StyleOption, ...]:
    return models.style_options(model_available=lambda: True, style_present=lambda _root: True)


def _no_model() -> tuple[models.StyleOption, ...]:
    return models.style_options(model_available=lambda: False, style_present=lambda _root: False)


def _fake_inputs(_abort: threading.Event) -> Any:
    return object()  # the fake ``rerun_kept`` never reads it


def _publish(store: Any, *, note: bool = True, shadow: bool = False, kept: bool = False) -> str:
    entry = fakes.source(note=note)
    store.write_entry(entry, SHADOW if shadow else fakes.LINKED)
    assert store.commit(entry.session_id)
    if kept:
        folder = store.root / entry.session_id
        (folder / AUDIO_FILENAME).write_bytes(b"synthetic ciphertext")
        (folder / AUDIO_KEY_FILENAME).write_bytes(b"\x01" * 60)
    return entry.session_id


def _select(screen: Any, session_id: str, *, refresh: bool = True) -> None:
    from PySide6.QtCore import Qt

    if refresh:
        screen.refresh()
    screen.entry_list.clearSelection()
    for row in range(screen.entry_list.count()):
        item = screen.entry_list.item(row)
        if item.data(Qt.ItemDataRole.UserRole) == session_id:
            item.setSelected(True)
            break
    assert screen._open_entry is not None


def _choose(screen: Any, style: str) -> None:
    screen.style_combo.setCurrentIndex(models.NOTE_STYLES.index(style))


def _drain(qapp: Any, screen: Any) -> None:
    """Deliver the ended worker's queued signals (its thread has already
    been joined — nothing here waits on time)."""
    for _ in range(200):
        qapp.processEvents()
        if not screen.comparison_busy:
            return
    pytest.fail("the comparison's worker never reported")


class World:
    """An archive under the test's folder and the page over it."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.store = fakes.archive(root)
        self.runner = Runner()
        self.screen: Any = None

    def build(
        self,
        *,
        runner: Any = "deferred",
        options: Any = _all_styles,
        rerun_inputs: Any = _fake_inputs,
        prose: Any = None,
        logger: logging.Logger | None = None,
        gate: Callable[[], str | None] | None = None,
    ) -> Any:
        screen = PastSessionsScreen(
            self.store,
            config_root=self.root / "config",
            clock=lambda: fakes.NOW,
            local_zone=UTC,
            confirm=lambda text, _action: pytest.fail(f"a confirmation: {text}"),
            choose_csv_path=lambda: pytest.fail("a CSV save dialog"),
            choose_wav_path=lambda _sid: pytest.fail("a WAV save dialog"),
            ask_passphrase=lambda _twice: pytest.fail("a passphrase dialog"),
            choose_backup_path=lambda _start, _name: pytest.fail("a backup save dialog"),
            choose_backup_file=lambda _start: pytest.fail("an open dialog"),
            run_hop=lambda _work, _done: pytest.fail("a backup worker"),
            run_comparison=self.runner if runner == "deferred" else runner,
            rerun_inputs=rerun_inputs,
            prose_stage_provider=prose,
            style_options_provider=options,
            logger=logger,
        )
        if gate is not None:
            screen.set_comparison_gate(gate)
        self.screen = screen
        return screen


@pytest.fixture
def world(qapp: Any, tmp_path: Path) -> Iterator[World]:
    made = World(tmp_path)
    yield made
    if made.screen is not None:
        dispose(made.screen)


@pytest.fixture
def jobs(monkeypatch: pytest.MonkeyPatch) -> Jobs:
    made = Jobs()
    monkeypatch.setattr(rerender, "rerender_saved", made.rerender)
    monkeypatch.setattr(rerender, "rerun_kept", made.rerun)
    return made


def _opened(
    world: World,
    *,
    style: str = "clean",
    note: bool = True,
    shadow: bool = False,
    kept: bool = False,
    **kwargs: Any,
) -> tuple[Any, str]:
    sid = _publish(world.store, note=note, shadow=shadow, kept=kept)
    screen = world.build(**kwargs)
    _select(screen, sid)
    _choose(screen, style)
    return screen, sid


# ---------------------------------------------------------------------------
# Task 2.1 — the group (D4).
# ---------------------------------------------------------------------------


class TestTheGroup:
    def test_the_group_shows_only_for_an_opened_entry(self, world: World) -> None:
        screen = world.build()
        screen.refresh()
        assert screen.comparison_box.isHidden()
        assert screen.comparison_box.title() == "Try another style"
        _select(screen, _publish(world.store))
        assert not screen.comparison_box.isHidden()
        assert [screen.rerender_button.text(), screen.rerun_button.text()] == [
            "Re-render",
            "Re-run recording",
        ]
        assert screen.comparison_cancel_button.text() == "Cancel"
        screen.close_entry()
        assert screen.comparison_box.isHidden()

    def test_re_run_is_hidden_without_a_kept_recording(self, world: World) -> None:
        screen, _sid = _opened(world)
        assert screen.rerun_button.isHidden()

    def test_re_run_is_shown_and_enabled_for_a_kept_recording(self, world: World) -> None:
        screen, _sid = _opened(world, kept=True)
        assert not screen.rerun_button.isHidden()
        assert screen.rerun_button.isEnabled()

    def test_re_run_is_disabled_without_an_inputs_builder(self, world: World) -> None:
        screen, _sid = _opened(world, kept=True, rerun_inputs=None)
        assert not screen.rerun_button.isHidden()
        assert not screen.rerun_button.isEnabled()

    def test_re_render_is_disabled_without_a_saved_note(self, world: World) -> None:
        screen, _sid = _opened(world, note=False)
        assert not screen.rerender_button.isEnabled()
        screen.on_rerender()
        assert world.runner.pending == []

    def test_the_four_styles_in_order(self, world: World) -> None:
        screen, _sid = _opened(world)
        labels = [screen.style_combo.itemText(i) for i in range(screen.style_combo.count())]
        assert labels == ["Verbatim", "Clean clinical", "Own voice", "Narrative"]

    def test_disabled_styles_carry_their_reason(self, world: World) -> None:
        from PySide6.QtCore import Qt

        screen, _sid = _opened(world, options=_no_model)
        model = screen.style_combo.model()
        options = _no_model()
        for index, option in enumerate(options):
            item = model.item(index)
            assert item.isEnabled() is option.enabled
            if not option.enabled:
                assert option.reason
                tip = screen.style_combo.itemData(index, Qt.ItemDataRole.ToolTipRole)
                assert tip == option.reason
                assert option.reason in screen.style_reason_label.text()
        assert not screen.style_reason_label.isHidden()

    def test_the_default_options_read_nothing_and_disable_the_prose_styles(
        self, world: World
    ) -> None:
        screen, _sid = _opened(world, options=None)
        model = screen.style_combo.model()
        assert [model.item(i).isEnabled() for i in range(4)] == [True, True, False, False]

    def test_the_selector_is_bounded(self, world: World) -> None:
        from PySide6.QtWidgets import QComboBox

        screen, _sid = _opened(world)
        assert screen.style_combo.sizeAdjustPolicy() == (
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        assert isinstance(screen.style_combo, page_module.NoCopyComboBox)

    def test_the_result_panel_is_display_only(self, world: World, jobs: Jobs) -> None:
        from PySide6.QtCore import Qt
        from PySide6.QtWidgets import QPlainTextEdit

        screen, _sid = _opened(world)
        panel = screen.comparison_view
        assert type(panel) is QPlainTextEdit
        assert panel.isReadOnly()
        assert panel.textInteractionFlags() == Qt.TextInteractionFlag.NoTextInteraction
        assert panel.isHidden()
        screen.on_rerender()
        world.runner.run()
        assert not panel.isHidden()

    def test_the_re_render_header(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_view.toPlainText() == (
            "Re-render in 'Clean clinical'. Not saved and cannot be copied. The saved note "
            "above is unchanged.\n\nSynthetic: the knee was reviewed."
        )

    def test_the_re_run_header(self, world: World, jobs: Jobs) -> None:
        jobs.value = _result("narrative", outcome="rendered")
        screen, _sid = _opened(world, kept=True, style="narrative")
        screen.on_rerun()
        world.runner.run()
        assert screen.comparison_view.toPlainText() == (
            "Re-run in 'Narrative'. Not saved and cannot be copied. Today's transcription and "
            "note, with every proposed line accepted as first shown and no section "
            "suggestions, so your own review may differ.\n\nSynthetic: the knee was reviewed."
        )

    def test_the_header_names_the_results_own_style(self, world: World, jobs: Jobs) -> None:
        jobs.value = _result("verbatim")
        screen, _sid = _opened(world, style="clean")
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_view.toPlainText().startswith("Re-render in 'Verbatim'.")

    def test_a_shadow_entry_ends_with_its_mark(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world, shadow=True)
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_view.toPlainText().endswith(
            "Synthetic: the knee was reviewed.\n\n(shadow recording)"
        )

    def test_nothing_reaches_the_clipboard(
        self, world: World, jobs: Jobs, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from PySide6.QtCore import QEvent, Qt
        from PySide6.QtGui import QGuiApplication, QKeyEvent

        assert QGuiApplication.platformName() == "offscreen"
        monkeypatch.setattr(
            page_module, "_place_note_text", lambda *a, **k: pytest.fail("a placement")
        )
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        clipboard = QGuiApplication.clipboard()
        clipboard.setText("sentinel")
        control = Qt.KeyboardModifier.ControlModifier
        for key in (Qt.Key.Key_A, Qt.Key.Key_C, Qt.Key.Key_Insert):
            screen.comparison_view.keyPressEvent(QKeyEvent(QEvent.Type.KeyPress, key, control))
        assert clipboard.text() == "sentinel"

    def test_the_done_line(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_status_label.text() == "Done in 2.0 s."

    def test_the_partial_line_counts_each_reason(self, world: World, jobs: Jobs) -> None:
        jobs.value = _result(
            "narrative", outcome="partial", sections=5, clean=3, failed=1, errored=2, too_long=1
        )
        screen, _sid = _opened(world, style="narrative")
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_status_label.text() == (
            "Done in 2.0 s. 3 of 5 sections are shown as Clean clinical (1 did not pass the "
            "check, 1 could not be written, 1 too long)."
        )

    def test_the_partial_line_leaves_zero_counts_out(self, world: World, jobs: Jobs) -> None:
        jobs.value = _result("narrative", outcome="partial", sections=5, clean=2, failed=2)
        screen, _sid = _opened(world, style="narrative")
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_status_label.text() == (
            "Done in 2.0 s. 2 of 5 sections are shown as Clean clinical (2 did not pass the "
            "check)."
        )

    @pytest.mark.parametrize(
        ("code", "line"),
        [
            ("model_absent", "the language model is not installed."),
            (
                "load_failed",
                "the language model could not be loaded (the Review screen gives the details).",
            ),
            ("profile_unusable", "your learned style cannot be read; see the Practitioner tab."),
            ("profile_empty", "no learned style yet; add sample notes on the Practitioner tab."),
            (
                "consent_stale",
                "your learned style needs your agreement again on the Practitioner tab.",
            ),
        ],
    )
    def test_each_unavailable_code_shows_its_line(
        self, world: World, jobs: Jobs, code: str, line: str
    ) -> None:
        jobs.value = _result("own_voice", outcome="unavailable", clean=4, code=code)
        screen, _sid = _opened(world, style="own_voice")
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_status_label.text() == (
            f"'Own voice' could not be written: {line} The note is shown as Clean clinical."
        )

    @pytest.mark.parametrize(
        ("cause", "line"),
        [
            (
                "no_profile",
                "Your voice is not enrolled, so no note was composed. Record your voice on "
                "the Practitioner tab, then re-run.",
            ),
            (
                "profile_reenrol",
                "Your voice was enrolled with an older speaker model, so no note was "
                "composed. Record your voice again on the Practitioner tab.",
            ),
            (
                "profile_unusable",
                "Your enrolled voice cannot be read, so no note was composed. See the "
                "Practitioner tab.",
            ),
            ("model_absent", "The speaker model is not installed, so no note was composed."),
            ("load_failed", "The speaker model could not be loaded, so no note was composed."),
        ],
    )
    def test_each_attribution_cause_shows_its_line(
        self, world: World, jobs: Jobs, cause: str, line: str
    ) -> None:
        jobs.value = rerender.RerenderFailed("no_attribution", "refused", cause)
        screen, _sid = _opened(world, kept=True)
        screen.on_rerun()
        world.runner.run()
        assert screen.comparison_status_label.text() == line
        assert screen.comparison_view.isHidden()

    def test_no_clinician_shows_the_line_decided_2026_11_30(
        self, world: World, jobs: Jobs
    ) -> None:
        jobs.value = rerender.RerenderFailed("no_clinician")
        screen, _sid = _opened(world, kept=True)
        screen.on_rerun()
        world.runner.run()
        assert screen.comparison_status_label.text() == (
            "No speech in this recording could be matched to a voice, so no note was composed."
        )

    def test_any_other_failure_names_its_stage_only(self, world: World, jobs: Jobs) -> None:
        jobs.value = ValueError(SECRET)
        screen, _sid = _opened(world, kept=True)

        def script(progress: rerender.Report) -> None:
            progress(rerender.RerenderProgress("transcribing", 1, None))

        jobs.script = script
        screen.on_rerun()
        world.runner.run()
        assert screen.comparison_status_label.text() == (
            "The comparison stopped (transcribing). Nothing was kept."
        )

    def test_own_voice_refused_shows_its_style_options_reason(self, world: World) -> None:
        """A prose style the job could not run (no stage): the selected
        style's own ``style_options`` reason when it is unavailable."""
        screen, _sid = _opened(world)
        screen._style_choices = _no_model()  # Own voice became unavailable meanwhile
        job = screen._comparison.admit("rerender", "own_voice")
        screen._comparison_done(job, rerender.JobFailed("styling", "refused", None))
        reason = screen._style_reason("own_voice")
        assert reason is not None and screen.comparison_status_label.text() == reason

    def test_the_progress_lines_carry_no_percentage(self, world: World, jobs: Jobs) -> None:
        jobs.value = _result("narrative", outcome="rendered")
        screen, _sid = _opened(world, kept=True, style="narrative")
        lines: list[str] = []

        def script(progress: rerender.Report) -> None:
            for stage, done in (
                ("copying", 0),
                ("copying", 1),
                ("finding_speech", 1),
                ("transcribing", 1),
                ("transcribing", 2),
                ("composing", 0),
                ("styling", 0),
            ):
                progress(rerender.RerenderProgress(stage, done, None))  # type: ignore[arg-type]
                lines.append(screen.comparison_status_label.text())

        jobs.script = script
        screen.on_rerun()
        assert screen.comparison_status_label.text() == "Copying the recording…"
        world.runner.run()
        assert lines == [
            "Copying the recording…",
            "Copying the recording…",
            "Finding speech…",
            "Transcribing: 1 parts done",
            "Transcribing: 2 parts done",
            "Composing the note…",
            "Writing style 'Narrative'…",
        ]
        assert not any("%" in line for line in lines)

    def test_a_re_render_keeps_its_own_line_through_styling(
        self, world: World, jobs: Jobs
    ) -> None:
        screen, _sid = _opened(world)
        seen: list[str] = []

        def script(progress: rerender.Report) -> None:
            progress(rerender.RerenderProgress("styling", 0, None))
            seen.append(screen.comparison_status_label.text())

        jobs.script = script
        screen.on_rerender()
        assert screen.comparison_status_label.text() == "Re-rendering in 'Clean clinical'…"
        world.runner.run()
        assert seen == ["Re-rendering in 'Clean clinical'…"]

    def test_changing_the_style_after_a_result_clears_it(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert not screen.comparison_view.isHidden()
        _choose(screen, "verbatim")
        assert screen.comparison_view.isHidden()
        assert screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == ""

    def test_opening_another_entry_clears_the_result(self, world: World, jobs: Jobs) -> None:
        other = _publish(world.store)
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_view.toPlainText() != ""
        _select(screen, other, refresh=False)  # open_entry, not a re-listing
        assert screen._open_entry is not None
        assert screen._open_entry.label.session_id == other
        assert screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == ""

    def test_leaving_the_page_clears_the_result(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        screen.on_left()
        assert screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == ""

    def test_the_jobs_get_the_selected_style_the_stage_and_the_logger(
        self, world: World, jobs: Jobs
    ) -> None:
        stage = object()
        asked: list[str] = []

        def provider(style: str) -> Any:
            asked.append(style)
            return stage

        logger = _logger(ListHandler())
        screen, sid = _opened(world, kept=True, style="narrative", prose=provider, logger=logger)
        screen.on_rerender()
        world.runner.run()
        screen.on_rerun()
        world.runner.run()
        assert asked == ["narrative", "narrative"]
        rerender_call, rerun_call = jobs.calls
        assert rerender_call["note"] is screen._open_entry.saved_note
        assert rerender_call["prose_stage"] is stage and rerender_call["logger"] is logger
        assert rerun_call["session_id"] == sid and rerun_call["store"] is world.store
        assert rerun_call["prose_stage"] is stage and rerun_call["logger"] is logger
        assert rerun_call["style"] == "narrative"


# ---------------------------------------------------------------------------
# Task 2.2 — the slot (D5).
# ---------------------------------------------------------------------------


class TestTheSlot:
    def test_the_worker_body_is_run_job(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        work, _done = world.runner.pending[0]
        assert getattr(work, "func", None) is rerender.run_job

    def test_cancel_aborts_and_the_slot_stays_busy_until_the_worker_returns(
        self, world: World, jobs: Jobs
    ) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        assert screen.is_busy and screen.comparison_cancel_button.isEnabled()
        assert not screen.style_combo.isEnabled() and not screen.rerender_button.isEnabled()
        screen.on_cancel_comparison()
        [orphan] = screen._comparison.orphaned
        assert orphan.abort.is_set()
        assert screen.is_busy and screen.comparison_busy
        assert screen.comparison_status_label.text() == STOPPED
        assert not screen.comparison_cancel_button.isEnabled()
        world.runner.run()  # the orphan's result arrives: dropped unread
        assert not screen.is_busy
        assert screen.comparison_view.isHidden() and screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == STOPPED

    def test_a_second_job_is_refused_while_an_orphan_runs(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        screen.on_cancel_comparison()
        assert not screen.rerender_button.isEnabled()
        screen.on_rerender()
        assert len(world.runner.pending) == 1
        world.runner.run()
        assert screen.rerender_button.isEnabled()
        screen.on_rerender()
        assert len(world.runner.pending) == 1

    def test_a_result_queued_before_an_abort_is_dropped(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        screen.abort_comparison()
        world.runner.run()
        assert screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == STOPPED

    def test_abort_with_nothing_running_clears_a_finished_result(
        self, world: World, jobs: Jobs
    ) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert screen.comparison_view.toPlainText() != ""
        screen.abort_comparison()
        assert screen.comparison_view.isHidden() and screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == ""

    def test_a_progress_step_of_an_orphan_is_dropped(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world, kept=True)
        screen.on_rerun()
        job = screen._comparison.current
        screen.on_cancel_comparison()
        screen._on_comparison_step(job, rerender.RerenderProgress("transcribing", 3, None))
        assert screen.comparison_status_label.text() == STOPPED

    def test_admitting_a_new_job_clears_the_previous_result_first(
        self, world: World, jobs: Jobs
    ) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        world.runner.run()
        assert not screen.comparison_view.isHidden()
        screen.on_rerender()
        assert screen.comparison_view.isHidden() and screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == "Re-rendering in 'Clean clinical'…"
        assert len(world.runner.pending) == 1

    @pytest.mark.parametrize(
        "action",
        [
            "on_delete_clicked",
            "on_delete_recording_clicked",
            "on_export_recording",
            "on_backup",
            "on_open_backup",
            "on_set_aside",
        ],
    )
    def test_each_archive_action_is_refused_while_it_runs(
        self, world: World, jobs: Jobs, action: str
    ) -> None:
        screen, sid = _opened(world, kept=True)
        screen.on_rerender()
        getattr(screen, action)()
        assert screen.message_label.text() == STOP_FIRST
        assert screen._delete_armed is None and screen._recording_delete_armed is None
        assert screen._run is None
        world.runner.run()
        assert (world.store.root / sid).is_dir()

    def test_the_retention_choice_is_refused_while_it_runs(
        self, world: World, jobs: Jobs
    ) -> None:
        screen, _sid = _opened(world)
        shown = screen.retention_combo.currentIndex()
        screen.on_rerender()
        screen.on_retention_chosen((shown + 1) % len(view.RETENTION_OPTIONS))
        assert screen.message_label.text() == STOP_FIRST
        assert screen.retention_combo.currentIndex() == shown

    def test_the_retention_sweep_is_held_while_it_runs(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        screen.on_rerender()
        assert screen.run_retention_sweep() == []
        assert screen._last_sweep is None
        world.runner.run()
        screen.on_cancel_comparison()

    def test_the_window_admission_refuses_with_its_line(self, world: World, jobs: Jobs) -> None:
        line = view.ARCHIVE_LIVE_LINE
        assert line == "Finish or discard the current recording first."
        screen, _sid = _opened(world, gate=lambda: line)
        screen.on_rerender()
        assert world.runner.pending == [] and not screen.is_busy
        assert screen.comparison_status_label.text() == line

    def test_this_pages_own_backup_run_refuses(self, world: World, jobs: Jobs) -> None:
        screen, _sid = _opened(world)
        run = ArchiveRun(bytearray(b"a passphrase of twenty+"))
        screen._run = run
        try:
            screen.on_rerender()
            assert world.runner.pending == []
            assert screen.comparison_status_label.text() == view.ARCHIVE_RUNNING_LINE
        finally:
            screen._run = None
            run.close()

    def test_a_backup_hop_still_ending_refuses(self, world: World, jobs: Jobs) -> None:
        """Review round 10 LOW-001: a backup or restore hop's worker can still
        be ending after its run closed (``_run`` None, the task still in
        ``_hops``); a comparison is refused until it has ended."""
        screen, _sid = _opened(world)
        ending = object()
        screen._hops.append(ending)
        try:
            assert screen._run is None
            screen.on_rerender()
            assert world.runner.pending == [] and not screen.comparison_busy
            assert screen.comparison_status_label.text() == view.ARCHIVE_RUNNING_LINE
        finally:
            screen._hops.remove(ending)
        screen.on_rerender()
        assert len(world.runner.pending) == 1

    def test_a_failure_building_the_work_ends_the_job(self, world: World) -> None:
        """Review round 10 LOW-002: everything after the admission is inside
        the dispatch's guard, so a failure there (here the injected prose
        stage provider) never leaves the slot busy with no worker."""

        def broken(_style: Any) -> Any:
            raise RuntimeError(SECRET)

        handler = ListHandler()
        screen, _sid = _opened(world, prose=broken, logger=_logger(handler))
        screen.on_rerender()
        assert world.runner.pending == []
        assert not screen.comparison_busy and not screen.is_busy
        assert screen.comparison_status_label.text() == (
            "The comparison stopped (start). Nothing was kept."
        )
        assert handler.messages == ["rerun_failed detail_code=start error_code=RuntimeError"]
        assert screen.rerender_button.isEnabled()
        screen.on_delete_clicked()  # an archive action is no longer refused
        assert screen.message_label.text() != STOP_FIRST

    def test_a_dispatch_that_raises_ends_the_job(self, world: World, jobs: Jobs) -> None:
        def refuse(_work: Any, _done: Any) -> None:
            raise RuntimeError(SECRET)

        handler = ListHandler()
        screen, _sid = _opened(world, runner=refuse, logger=_logger(handler))
        screen.on_rerender()
        assert not screen.is_busy
        assert screen.comparison_status_label.text() == (
            "The comparison stopped (start). Nothing was kept."
        )
        assert handler.messages == ["rerun_failed detail_code=start error_code=RuntimeError"]

    def test_the_abort_event_is_set_only_by_the_orphan_step(self) -> None:
        """Codex round 8 PR-MED-801: setting the abort and orphaning are one
        act — the page sets a comparison's abort Event in exactly one place."""
        tree = ast.parse(Path(page_module.__file__).read_text(encoding="utf-8"))
        sites: list[str] = []
        for klass in ast.walk(tree):
            if not isinstance(klass, ast.ClassDef):
                continue
            for function in klass.body:
                if not isinstance(function, ast.FunctionDef):
                    continue
                for node in ast.walk(function):
                    if (
                        isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "set"
                        and "abort" in ast.unparse(node.func.value)
                    ):
                        sites.append(f"{klass.name}.{function.name}")
        assert sites == ["_ComparisonSlot.orphan"]


class TestTheLogLines:
    """Review round 6 LOW-002: the page passes its logger, so D6's lines
    exist."""

    def test_a_re_render_through_the_page_leaves_its_done_line(self, world: World) -> None:
        handler = ListHandler()
        screen, _sid = _opened(world, logger=_logger(handler))
        screen.on_rerender()
        world.runner.run()
        [line] = handler.messages
        assert line.startswith("rerender_done ") and "detail_code=clean" in line

    def test_an_aborted_re_run_through_the_page_leaves_its_line(
        self, world: World, tmp_path: Path
    ) -> None:
        handler = ListHandler()
        screen, _sid = _opened(
            world,
            kept=True,
            logger=_logger(handler),
            rerun_inputs=lambda abort: models.build_rerun_inputs(tmp_path / "cfg", abort=abort),
        )
        screen.on_rerun()
        screen.on_cancel_comparison()
        world.runner.run()  # the inputs refuse at once: the abort is set
        assert handler.messages == ["rerender_aborted detail_code=start"]

    def test_a_worker_failure_text_is_never_shown_or_logged(
        self, world: World, qapp: Any, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Round 3 PR-MED-017: ``TaskThread.failed`` carries exception text;
        the page drops it unread and shows the fixed line."""

        def broken(*_args: Any, **_kwargs: Any) -> Any:
            raise ValueError(SECRET)

        monkeypatch.setattr(rerender, "run_job", broken)
        handler = ListHandler()
        screen, _sid = _opened(world, runner=None, logger=_logger(handler))
        screen.on_rerender()
        [task] = screen._comparison_threads
        assert task.wait(10_000)
        _drain(qapp, screen)
        assert screen.comparison_status_label.text() == (
            "The comparison stopped (unexpected). Nothing was kept."
        )
        assert SECRET not in screen.comparison_status_label.text()
        assert not any(SECRET in message for message in handler.messages)
        assert screen.comparison_view.toPlainText() == ""


# ---------------------------------------------------------------------------
# Codex round 8 PR-MED-801: the slot owns "no result after abort" — the REAL
# worker, the REAL job, held in its done-line log call past its last check.
# ---------------------------------------------------------------------------


class TestPastTheLastCheck:
    @pytest.mark.parametrize("action", ["cancel", "start", "leave"])
    def test_an_abort_past_the_last_check_shows_nothing(
        self, world: World, qapp: Any, action: str
    ) -> None:
        handler = ListHandler(block="rerender_done")
        screen, _sid = _opened(world, runner=None, logger=_logger(handler))
        screen.on_rerender()
        [task] = screen._comparison_threads
        try:
            assert handler.entered.wait(10)  # past every abort check the job makes
            {
                "cancel": screen.on_cancel_comparison,
                "start": screen.abort_comparison,
                "leave": screen.close_entry,
            }[action]()
            # The GUI never waited: the job is still blocked in its log call.
            assert task.isRunning() and not handler.gate.is_set()
            assert screen.comparison_status_label.text() == STOPPED
            assert screen.is_busy and screen.comparison_busy
        finally:
            handler.gate.set()
        assert task.wait(10_000)
        _drain(qapp, screen)
        assert not screen.is_busy
        assert screen.comparison_view.isHidden() and screen.comparison_view.toPlainText() == ""
        assert screen.comparison_status_label.text() == STOPPED
        # Named consequence (D1): the done line was logged for a dropped comparison.
        assert any(message.startswith("rerender_done") for message in handler.messages)

    def test_a_finished_real_job_is_shown_once_its_thread_ended(
        self, world: World, qapp: Any
    ) -> None:
        screen, _sid = _opened(world, runner=None)
        screen.on_rerender()
        [task] = screen._comparison_threads
        assert task.wait(10_000)
        _drain(qapp, screen)
        assert screen._comparison_threads == []
        assert screen.comparison_view.toPlainText().startswith("Re-render in 'Clean clinical'.")
        assert screen.comparison_status_label.text().startswith("Done in ")


# ---------------------------------------------------------------------------
# The window's wiring (D5).
# ---------------------------------------------------------------------------


_windows: list[Any] = []


@pytest.fixture(autouse=True)
def _windows_closed() -> Iterator[None]:
    yield
    for window in _windows:
        controller = window._controller
        if isinstance(controller, FakeController):
            controller.state_value = SessionState.IDLE
        run = window._archive_run
        if run is not None:
            run.close()
        window.close()
        window.deleteLater()
    _windows.clear()


def _window(tmp_path: Path, controller: Any = None, **overrides: Any) -> Any:
    window = _main_window(tmp_path, controller, **overrides)
    _windows.append(window)
    return window


class TestTheWindow:
    def _built(
        self, tmp_path: Path, runner: Any, controller: Any = None
    ) -> tuple[Any, Any, str]:
        window = _window(tmp_path, controller, past_sessions_run_comparison=runner)
        # The window's own fake-keyed archive (``_main_window``): never DPAPI.
        sid = _publish(window.past_sessions_screen._store)
        window.show_page(window.past_sessions_screen)
        _select(window.past_sessions_screen, sid)
        return window, window.past_sessions_screen, sid

    def test_the_page_is_wired_to_the_window(self, qapp: Any, tmp_path: Path) -> None:
        window, page, _sid = self._built(tmp_path, Runner())
        assert page._comparison_gate == window.comparison_refusal
        assert page._rerun_inputs is not None
        model = page.style_combo.model()
        # The window's model-presence seam (False in tests): prose disabled.
        assert [model.item(i).isEnabled() for i in range(4)] == [True, True, False, False]

    def test_the_admission(self, qapp: Any, tmp_path: Path) -> None:
        controller = FakeController()
        window = _window(tmp_path, controller)
        assert window.comparison_refusal() is None
        controller.reserved_ids = frozenset({uuid.uuid4().hex})
        assert window.comparison_refusal() == view.ARCHIVE_LIVE_LINE
        controller.reserved_ids = frozenset()
        run = ArchiveRun(bytearray(b"a passphrase of twenty+"))
        window._archive_run = run
        try:
            assert window.comparison_refusal() == view.ARCHIVE_RUNNING_LINE
        finally:
            window._archive_run = None
            run.close()

    def test_every_start_aborts_first(
        self, qapp: Any, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Both starts reach ``SessionScreen._start``, whose first act is the
        abort — before the guard and whatever the Start then does."""
        window, page, _sid = self._built(tmp_path, Runner())
        order: list[str] = []
        monkeypatch.setattr(page, "abort_comparison", lambda: order.append("abort"))

        def guard() -> str:
            order.append("guard")
            return "Refused for the test."

        window.session_screen.set_start_guard(guard)
        context = _linked_context()
        assert window.session_screen.start_linked(linked_consent(context), context) is False
        window.session_screen.consent_checkbox.setChecked(True)
        window.session_screen.on_start()
        assert order == ["abort", "guard", "abort", "guard"]

    @pytest.mark.parametrize("start", ["chrome", "desktop"])
    def test_a_finished_comparison_is_cleared_by_a_start(
        self, qapp: Any, tmp_path: Path, jobs: Jobs, start: str
    ) -> None:
        runner = Runner()
        window, page, _sid = self._built(tmp_path, runner)
        _choose(page, "clean")
        page.on_rerender()
        runner.run()
        assert not page.comparison_view.isHidden()
        window.session_screen.set_start_guard(lambda: "Refused for the test.")
        if start == "chrome":
            context = _linked_context()
            window.session_screen.start_linked(linked_consent(context), context)
        else:
            window.session_screen.consent_checkbox.setChecked(True)
            window.session_screen.on_start()
        assert page.comparison_view.isHidden() and page.comparison_view.toPlainText() == ""
        assert page.comparison_status_label.text() == ""

    def test_a_result_queued_before_start_is_dropped(
        self, qapp: Any, tmp_path: Path, jobs: Jobs
    ) -> None:
        runner = Runner()
        window, page, _sid = self._built(tmp_path, runner)
        _choose(page, "clean")
        page.on_rerender()
        window.session_screen.set_start_guard(lambda: "Refused for the test.")
        context = _linked_context()
        window.session_screen.start_linked(linked_consent(context), context)
        runner.run()
        assert page.comparison_view.toPlainText() == ""
        assert page.comparison_status_label.text() == STOPPED

    def test_start_never_waits_on_a_blocked_job(
        self, qapp: Any, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        entered, release = threading.Event(), threading.Event()

        def gated(note: Any, style: Any, **kwargs: Any) -> Any:
            entered.set()
            release.wait(10)
            return _result(style)

        monkeypatch.setattr(rerender, "rerender_saved", gated)
        window, page, _sid = self._built(tmp_path, None)
        _choose(page, "clean")
        page.on_rerender()
        [task] = page._comparison_threads
        try:
            assert entered.wait(10)
            window.session_screen.set_start_guard(lambda: "Refused for the test.")
            context = _linked_context()
            window.session_screen.start_linked(linked_consent(context), context)
            # Start returned while the job is still blocked on its Event.
            assert task.isRunning() and not release.is_set()
            assert page.comparison_status_label.text() == STOPPED
        finally:
            release.set()
        assert task.wait(10_000)
        _drain(qapp, page)
        assert page.comparison_view.toPlainText() == ""

    def test_a_close_waits_for_the_comparison_then_closes(
        self, qapp: Any, tmp_path: Path, jobs: Jobs
    ) -> None:
        runner = Runner()
        window, page, _sid = self._built(tmp_path, runner)
        window.show()
        _choose(page, "clean")
        page.on_rerender()
        window.close()
        assert window.isVisible()
        assert window.statusBar().currentMessage() == "Stopping the comparison, then closing…"
        assert window._close_after_comparison
        [orphan] = page._comparison.orphaned
        assert orphan.abort.is_set()
        runner.run()
        assert not window.isVisible()
        assert not window._close_after_comparison

    def test_a_close_deferred_then_met_by_a_recording_is_refused_and_the_flag_cleared(
        self, qapp: Any, tmp_path: Path, jobs: Jobs
    ) -> None:
        runner = Runner()
        controller = FakeController()
        window, page, _sid = self._built(tmp_path, runner, controller)
        window.show()
        _choose(page, "clean")
        page.on_rerender()
        window.close()
        assert window._close_after_comparison
        controller.state_value = SessionState.RECORDING  # a Start meanwhile
        runner.run()
        assert window.isVisible()
        assert not window._close_after_comparison
        assert window.statusBar().currentMessage() == (
            "Recording in progress - Finish or Discard the session before closing."
        )

    def test_the_sweeps_are_held_while_it_runs(
        self, qapp: Any, tmp_path: Path, jobs: Jobs
    ) -> None:
        from scribe_desktop.app import PeriodicSweep

        runner = Runner()
        window, page, _sid = self._built(tmp_path, runner)
        assert not window.sweeps_held
        _choose(page, "clean")
        page.on_rerender()
        assert window.sweeps_held and not window.archive_running
        swept: list[object] = []
        sweep = PeriodicSweep(
            window,
            window._audit,
            swept.append,
            last_prune=0.0,
            last_retention_sweep=0.0,
            monotonic=lambda: 1.0e9,
            archive_running=lambda: window.sweeps_held,
        )
        sweep()
        assert swept == [] and sweep.last_prune == 0.0 and sweep.last_retention_sweep == 0.0
        runner.run()
        assert not window.sweeps_held
