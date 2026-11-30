"""``app.main`` gives the recording's backend to the controller and the level
meter's to the window (capture-overflow plan D1/D4; the review's MED finding
that nothing pinned which backend goes where), and sweeps the orphaned re-run
folders once, after the single-instance guard (rerender plan D9)."""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Any

import pytest

from conftest import InertWarmup
from scribe_desktop.past_sessions import ExportRecovery


class _StopMain(Exception):
    pass


class _InertAudit:
    """Never the real audit root: prunes and records nothing."""

    def __init__(self, **kwargs: Any) -> None:
        pass

    def prune(self) -> int:
        return 0

    def record_deletion(self, *args: Any, **kwargs: Any) -> bool:
        return True

    def record_past_session(self, *args: Any, **kwargs: Any) -> bool:
        return True


class _InertPastSessions:
    """Never the real archive root: cleans, removes and commits nothing."""

    def __init__(self, **kwargs: Any) -> None:
        pass

    def recover_exports(self) -> ExportRecovery:
        return ExportRecovery()

    def clean_staging(self) -> int:
        return 0

    def remove_pending_entry(self, session_id: str) -> bool:
        return True

    def reconcile_pending(self, sessions_root: Path) -> list[str]:
        return []

    def entry_label(self, session_id: str) -> Any:
        return None

    def kept_entries(self) -> list[Any]:
        return []

    def deleted_recordings(self) -> list[Any]:
        return []

    def tidy_dead_recordings(self, *, cleared: frozenset[str] | None = None) -> int:
        return 0


class TestTheCaptureBackends:
    def test_the_recording_backend_goes_to_the_controller_and_the_meter_to_the_window(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication

        from scribe_desktop import app as app_module

        logger = logging.getLogger("test-app-capture-wiring")
        built: list[tuple[dict[str, Any], object]] = []

        def backend(**kwargs: Any) -> object:
            sentinel = object()
            built.append((kwargs, sentinel))
            return sentinel

        received: dict[str, Any] = {}

        class FakeController:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                received["controller"] = (args, kwargs)

            def custody_protected_ids(self) -> frozenset[str]:
                return frozenset()

            def set_clinic_user_resolver(self, resolver: Any) -> None:
                pass

        class FakeWindow:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                received["window"] = (args, kwargs)

            def clinic_user_id(self, clinic_id: str) -> str | None:
                return None

            def reconstruct_reminders(self) -> None:
                raise _StopMain()

        for name, value in {
            "setup_logging": lambda name: logger,
            # Never this process's hooks or the real Windows layer.
            "install_exception_hooks": lambda logger: lambda: None,
            "Win32WindowsLayer": lambda: None,
            "startup_exclusions": lambda *args, **kwargs: (),
            "apply_offline_env": lambda: None,
            "assert_offline_env": lambda: None,
            "QApplication": lambda argv: QApplication.instance() or QApplication(argv),
            "acquire_instance_exclusion": lambda name=None, lock_path=None: (
                app_module.InstanceExclusion("acquired")
            ),
            "SoundDeviceBackend": backend,
            # (The D9 start-up sweep is inert here: conftest's
            # ``_no_real_rerun_sweep``.)
            "ImportWarmup": InertWarmup,  # no warm-up thread
            "AuditLog": _InertAudit,
            "PastSessionStore": _InertPastSessions,
            "SessionController": FakeController,
            "default_sessions_root": lambda: tmp_path / "sessions",
            "sweep_sessions": lambda *args, **kwargs: [],
            "MainWindow": FakeWindow,
        }.items():
            monkeypatch.setattr(app_module, name, value)
        with pytest.raises(_StopMain):
            app_module.main()
        assert len(built) == 2
        recording = [sentinel for kwargs, sentinel in built if kwargs == {"logger": logger}]
        meter = [sentinel for kwargs, sentinel in built if kwargs == {"input_latency": None}]
        assert len(recording) == 1 and len(meter) == 1
        controller_args, _controller_kwargs = received["controller"]
        window_args, _window_kwargs = received["window"]
        assert controller_args[0] is recording[0]
        assert window_args[1] is meter[0]


class TestTheRerunSweep:
    """Rerender plan D9 (Task 2.3): the re-run folders a crash left are swept
    ONCE at start-up, after the single-instance guard and before the import
    warm-up, in the temp folder ``rerun_kept`` uses (``tempfile``'s), through
    the app's logger; a refused second instance never sweeps. The REAL sweep
    runs, on a temp folder under ``tmp_path`` (``app``'s ``tempfile`` is
    replaced, so this computer's temp folder is never read; leg rrx2b)."""

    def _main(
        self,
        monkeypatch: pytest.MonkeyPatch,
        tmp_path: Path,
        order: list[Any],
        *,
        state: str = "acquired",
    ) -> int:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from types import SimpleNamespace

        from PySide6.QtWidgets import QApplication

        from scribe_desktop import app as app_module
        from scribe_desktop import rerender

        logger = logging.getLogger("test-app-rerun-sweep")
        temp_root = tmp_path / "temp"
        temp_root.mkdir()
        (temp_root / f"{rerender.RERUN_DIR_PREFIX}orphan").mkdir()
        (temp_root / "other").mkdir()
        self.temp_root = temp_root

        def guard(name: Any = None, lock_path: Any = None) -> Any:
            order.append("guard")
            return app_module.InstanceExclusion(state)

        def sweep(root: Path, *, logger: Any = None) -> tuple[int, int]:
            order.append(("sweep", root, logger))
            return rerender.sweep_orphaned_rerun_folders(root, logger=logger)

        class Warmup(InertWarmup):
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                order.append("warmup")

        def backend(**kwargs: Any) -> object:
            raise _StopMain()  # nothing after the warm-up is under test

        for name, value in {
            "setup_logging": lambda name: logger,
            "install_exception_hooks": lambda logger: lambda: None,
            "apply_offline_env": lambda: None,
            "assert_offline_env": lambda: None,
            "QApplication": lambda argv: QApplication.instance() or QApplication(argv),
            "acquire_instance_exclusion": guard,
            "_show_already_running_warning": lambda: None,
            "_show_cannot_start_warning": lambda: None,
            "sweep_orphaned_rerun_folders": sweep,
            "ImportWarmup": Warmup,
            "SoundDeviceBackend": backend,
            "default_sessions_root": lambda: tmp_path / "sessions",
            "tempfile": SimpleNamespace(gettempdir=lambda: str(temp_root)),
        }.items():
            monkeypatch.setattr(app_module, name, value)
        self.logger = logger
        try:
            return app_module.main()
        except _StopMain:
            return -1

    def _left(self) -> list[str]:
        return sorted(path.name for path in self.temp_root.iterdir())

    def test_after_the_guard_and_before_the_warm_up(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        order: list[Any] = []
        assert self._main(monkeypatch, tmp_path, order) == -1
        assert order == ["guard", ("sweep", self.temp_root, self.logger), "warmup"]
        assert self._left() == ["other"]  # the real sweep removed the orphan only

    @pytest.mark.parametrize("state", ["already_running", "unavailable"])
    def test_a_refused_instance_never_sweeps(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, state: str
    ) -> None:
        order: list[Any] = []
        code = self._main(monkeypatch, tmp_path, order, state=state)
        assert code in (0, 1)
        assert order == ["guard"]
        assert self._left() == ["other", "scribe-rerun-orphan"]
