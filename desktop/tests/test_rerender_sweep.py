"""Rerender plan Task 1.4 (D8, D9): the log tripwire drops any rendering of
a ``RerenderResult``, and the start-up sweep removes only the orphaned
re-run folders directly under the temporary root.

Synthetic folders and text only.
"""

from __future__ import annotations

import dataclasses
import logging
import os
import shutil
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from scribe_desktop import logging_setup, rerender
from scribe_desktop.logging_setup import PayloadTripwireFilter
from scribe_desktop.rerender import RERUN_DIR_PREFIX, RerenderResult, sweep_orphaned_rerun_folders

TEXT = "Synthetic re-rendered note text"


def _result() -> RerenderResult:
    return RerenderResult(
        rerender_text=TEXT,
        style="clean",
        prose_outcome="not_prose",
        sections=1,
        clean_sections=1,
        failed=0,
        errored=0,
        too_long=0,
        unavailable_code=None,
        seconds=0.1,
    )


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.lines.append(record.getMessage())


@pytest.fixture
def captured() -> Iterator[tuple[logging.Logger, _ListHandler]]:
    logger = logging.getLogger("test-rerender-sweep")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = _ListHandler()
    handler.addFilter(PayloadTripwireFilter())
    logger.addHandler(handler)
    try:
        yield logger, handler
    finally:
        logger.removeHandler(handler)


class TestTripwire:
    @pytest.mark.parametrize(
        "rendering",
        [repr, str, lambda r: str(dataclasses.asdict(r)), lambda r: repr(dataclasses.asdict(r))],
    )
    def test_a_rendered_result_is_dropped(
        self,
        rendering: Callable[[RerenderResult], str],
        captured: tuple[logging.Logger, _ListHandler],
    ) -> None:
        logger, handler = captured
        before = logging_setup.dropped_record_count()
        logger.info("%s", rendering(_result()))
        assert handler.lines == []
        assert logging_setup.dropped_record_count() == before + 1

    def test_the_signature_is_registered_in_every_form(self) -> None:
        signatures = logging_setup._PAYLOAD_SIGNATURES
        assert {'"rerender_text"', "'rerender_text'", "rerender_text="} <= set(signatures)

    def test_no_log_event_key_renders_as_the_signature(self) -> None:
        assert not any("rerender_text" in key for key in logging_setup.ALLOWED_KEYS)


def _make(root: Path) -> Path:
    outside = root / "outside"
    outside.mkdir()
    (outside / "keep.txt").write_text("synthetic")
    sweep_root = root / "temp"
    sweep_root.mkdir()
    full = sweep_root / f"{RERUN_DIR_PREFIX}full"
    (full / ("b" * 32)).mkdir(parents=True)
    (full / ("b" * 32) / "audio.enc").write_bytes(b"\x01" * 64)
    (sweep_root / f"{RERUN_DIR_PREFIX}empty").mkdir()
    (sweep_root / "other-dir").mkdir()
    (sweep_root / "other-dir" / f"{RERUN_DIR_PREFIX}nested").mkdir()
    (sweep_root / f"{RERUN_DIR_PREFIX}file").write_text("synthetic")
    return sweep_root


class TestSweep:
    def test_only_rerun_directories_directly_under_the_root_go(
        self, tmp_path: Path, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured
        root = _make(tmp_path)
        assert sweep_orphaned_rerun_folders(root, logger=logger) == (2, 0)
        assert sorted(p.name for p in root.iterdir()) == ["other-dir", f"{RERUN_DIR_PREFIX}file"]
        assert (root / "other-dir" / f"{RERUN_DIR_PREFIX}nested").is_dir()
        assert handler.lines == ["rerun_sweep count=2"]

    def test_a_link_is_never_followed_or_removed(
        self, tmp_path: Path, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured
        root = _make(tmp_path)
        link = root / f"{RERUN_DIR_PREFIX}x"
        try:
            os.symlink(tmp_path / "outside", link, target_is_directory=True)
        except (OSError, NotImplementedError):
            pytest.skip("this computer cannot create a directory symlink")
        assert sweep_orphaned_rerun_folders(root, logger=logger) == (2, 0)
        assert link.is_symlink()
        assert (tmp_path / "outside" / "keep.txt").read_text() == "synthetic"
        assert handler.lines == ["rerun_sweep count=2"]

    def test_a_folder_that_cannot_be_removed_is_counted_and_logged(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        captured: tuple[logging.Logger, _ListHandler],
    ) -> None:
        logger, handler = captured
        root = _make(tmp_path)
        original = shutil.rmtree

        def refuse_full(path: str | os.PathLike[str], *args: object, **kwargs: object) -> None:
            if Path(path).name == f"{RERUN_DIR_PREFIX}full":
                raise PermissionError("synthetic lock")
            original(path)

        monkeypatch.setattr(rerender.shutil, "rmtree", refuse_full)
        assert sweep_orphaned_rerun_folders(root, logger=logger) == (1, 1)
        assert (root / f"{RERUN_DIR_PREFIX}full").is_dir()
        assert handler.lines == ["rerun_sweep count=1", "rerun_sweep_failed count=1"]

    def test_an_empty_or_missing_root_removes_nothing(
        self, tmp_path: Path, captured: tuple[logging.Logger, _ListHandler]
    ) -> None:
        logger, handler = captured
        assert sweep_orphaned_rerun_folders(tmp_path, logger=logger) == (0, 0)
        assert sweep_orphaned_rerun_folders(tmp_path / "missing", logger=logger) == (0, 0)
        assert handler.lines == ["rerun_sweep count=0", "rerun_sweep count=0"]

    def test_the_sweep_logs_through_the_real_log_event(self, tmp_path: Path) -> None:
        records: list[str] = []

        class Handler(logging.Handler):
            def emit(self, record: logging.LogRecord) -> None:
                records.append(record.getMessage())

        logger = logging.getLogger("test-rerender-sweep-real")
        logger.propagate = False
        logger.setLevel(logging.INFO)
        handler = Handler()
        logger.addHandler(handler)
        try:
            sweep_orphaned_rerun_folders(_make(tmp_path), logger=logger)
        finally:
            logger.removeHandler(handler)
        assert records == ["rerun_sweep count=2"]
