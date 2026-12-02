"""Complaint-and-plan plan Tasks 0.2 and 0.7 (D6): the talk sets.

Two sets of invented synthetic consultations, mostly small talk while
treating, each with hand labels in its ``targets.toml``:

- the tuning set ``validation/talk/``, ``tk-01`` to ``tk-12`` (Task 0.2);
- the check set ``validation/talk-check/``, ``tc-01`` to ``tc-08``, written
  blind, from the frozen ``SPEC.md`` alone, and read once by the frozen candidate
  (Task 0.7). It is SPENT: copied here byte for byte after that one read, and
  never used to choose or change a candidate (Constraint 3).

These tests implement every rule under ``SPEC.md``'s "Machine-checked rules"
by its code (M-FILES … M-NOGATE), for each set with its own counts, as
``cp_lib.validate_set`` does (Task 0.5); the rules a machine cannot check
(merged lines, the pattern-breakers, the register) are the author's checklist
in ``SPEC.md``.

The scripts are read only through the harness's parser (``load_script``),
never byte for byte, so their line endings do not matter. A cue phrase is
found in a line as the router finds it: both reduced to content tokens
(``note.content_tokens``) and matched as a contiguous run
(``note._contains_phrase``). Failures name codes, sets, ids, indices and
counts only, never line text.
"""

from __future__ import annotations

import json
import tomllib
from dataclasses import dataclass
from functools import cache
from importlib import resources
from pathlib import Path
from typing import Any, Final

import pytest

from fixtures.heldout_transcripts import HELD_OUT_SETS, SCRIPT_CASE_PREFIXES
from scribe_desktop.note import _contains_phrase, content_tokens
from scribe_desktop.validation import EncounterScript, load_script

REPO = Path(__file__).resolve().parents[2]
RULES_DIR: Final = REPO / "validation" / "rules"


@dataclass(frozen=True)
class TalkSet:
    """One talk set: its folder name, its id prefix, its size and its visit
    counts (``SPEC.md``'s M-FILES and M-VISITS)."""

    name: str
    prefix: str
    size: int
    visits: tuple[tuple[str, int], ...]

    @property
    def folder(self) -> Path:
        return REPO / "validation" / self.name

    @property
    def ids(self) -> tuple[str, ...]:
        return tuple(f"{self.prefix}{n:02d}" for n in range(1, self.size + 1))


TUNING: Final = TalkSet("talk", "tk-", 12, (("follow_up", 8), ("initial", 4)))
CHECK: Final = TalkSet("talk-check", "tc-", 8, (("follow_up", 5), ("initial", 3)))
SETS: Final[tuple[TalkSet, ...]] = (TUNING, CHECK)

SET_PARAMS: Final = [pytest.param(talk_set, id=talk_set.name) for talk_set in SETS]
SCRIPT_PARAMS: Final = [
    pytest.param(talk_set, encounter_id, id=f"{talk_set.name}-{encounter_id}")
    for talk_set in SETS
    for encounter_id in talk_set.ids
]

CLINICIAN: Final = "clinician"
PATIENT: Final = "patient"
PARTNER: Final = "partner"

LISTS: Final[tuple[str, ...]] = (
    "complaint",
    "plan",
    "chat",
    "stay_out",
    "clinician_as_patient",
    "patient_as_clinician",
)
EXCLUSIVE: Final[tuple[str, ...]] = ("complaint", "plan", "chat", "stay_out")

ALLOWED_AXES: Final = frozenset({"small_talk", "negation", "laterality", "numbers"})
SLOTS: Final[dict[str, int]] = {CLINICIAN: 0, PATIENT: 2, PARTNER: 1}
PARTNER_SCRIPTS: Final = 2
STAY_OUT_SCRIPTS: Final = 2
STAY_OUT_BEFORE: Final = 40
MIN_LINES: Final = 120
MAX_LINES: Final = 200
MIN_CHAT_SHARE: Final = 0.40
MIN_WRONG_SHARE: Final = 0.05
MAX_WRONG_SHARE: Final = 0.10
MIN_CUE_CHAT: Final = 3


def _script(talk_set: TalkSet, encounter_id: str) -> EncounterScript:
    return load_script(talk_set.folder / f"{encounter_id}.json")


@cache
def _targets(talk_set: TalkSet) -> dict[str, Any]:
    with (talk_set.folder / "targets.toml").open("rb") as handle:
        return tomllib.load(handle)


def _labels(talk_set: TalkSet, encounter_id: str) -> dict[str, list[int]]:
    table = _targets(talk_set)[encounter_id]
    return {name: list(table[name]) for name in LISTS}


@cache
def _shipped_cues() -> tuple[tuple[str, ...], ...]:
    text = (
        resources.files("scribe_desktop")
        .joinpath("config_defaults", "section_cues.json")
        .read_text(encoding="utf-8")
    )
    sections = json.loads(text)["section_cues"]
    phrases = {
        content_tokens(phrase) for cues in sections.values() for phrase in cues
    }
    return tuple(sorted(phrase for phrase in phrases if phrase))


def _single_word_cues() -> tuple[tuple[str, ...], ...]:
    return tuple(phrase for phrase in _shipped_cues() if len(phrase) == 1)


def _holds_any(text: str, phrases: tuple[tuple[str, ...], ...]) -> bool:
    tokens = content_tokens(text)
    return any(_contains_phrase(tokens, phrase) for phrase in phrases)


class TestTheSets:
    def test_the_two_sets_have_distinct_names_prefixes_and_ids(self) -> None:
        assert len({talk_set.name for talk_set in SETS}) == len(SETS)
        assert len({talk_set.prefix for talk_set in SETS}) == len(SETS)
        ids = [encounter_id for talk_set in SETS for encounter_id in talk_set.ids]
        assert len(set(ids)) == len(ids) == 20

    def test_the_check_set_carries_the_frozen_spec_unchanged(self) -> None:
        # Task 0.7: the blind author's folder held a byte copy of the frozen
        # SPEC.md, copied here byte for byte.
        assert (CHECK.folder / "SPEC.md").read_bytes() == (
            TUNING.folder / "SPEC.md"
        ).read_bytes()


class TestTheShippedCues:
    def test_the_cue_file_is_read_and_has_the_single_word_cues(self) -> None:
        # The copy in SPEC.md names these; a change to the shipped file is a
        # SPEC change too.
        assert {phrase[0] for phrase in _single_word_cues()} == {
            "sore", "hurts", "started", "began", "bladder", "bowel", "fever",
            "saddle", "palpation", "manipulation", "stretch", "consent",
            "referral", "imaging", "scan", "avoid", "precaution",
            "contraindicated",
        }


class TestTheFolder:
    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_files_the_folder_holds_exactly_the_set(self, talk_set: TalkSet) -> None:
        names = sorted(path.name for path in talk_set.folder.iterdir())
        expected = sorted(
            [*(f"{i}.json" for i in talk_set.ids), "SPEC.md", "targets.toml"]
        )
        assert names == expected, f"M-FILES {talk_set.name}"
        # Every entry is a regular file, never a folder or a link of an
        # expected name (the SPEC's "and nothing else"; codex round 13).
        for name in expected:
            path = talk_set.folder / name
            assert path.is_file() and not path.is_symlink(), (
                f"M-FILES {talk_set.name} {name}"
            )

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_load_and_m_id_each_script_parses_under_its_own_id(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        assert isinstance(script, EncounterScript), f"M-LOAD {encounter_id}"
        assert script.encounter_id == encounter_id, f"M-ID {encounter_id}"


class TestTheScripts:
    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_visits_the_sets_follow_ups_and_initial_visits(
        self, talk_set: TalkSet
    ) -> None:
        counts: dict[str, int] = {}
        for encounter_id in talk_set.ids:
            visit = _script(talk_set, encounter_id).appointment_type
            counts[visit] = counts.get(visit, 0) + 1
        assert counts == dict(talk_set.visits), f"M-VISITS {talk_set.name} {counts}"

    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_roles_two_scripts_add_a_partner(self, talk_set: TalkSet) -> None:
        with_partner = []
        for encounter_id in talk_set.ids:
            roles = {line.role for line in _script(talk_set, encounter_id).lines}
            assert roles in (
                {CLINICIAN, PATIENT},
                {CLINICIAN, PATIENT, PARTNER},
            ), f"M-ROLES {encounter_id} {sorted(roles)}"
            if PARTNER in roles:
                with_partner.append(encounter_id)
        assert len(with_partner) == PARTNER_SCRIPTS, f"M-ROLES {with_partner}"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_slots_the_fixed_voice_slots(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        assert script.conditions is not None, f"M-COND {encounter_id}"
        roles = {line.role for line in script.lines}
        expected = {role: slot for role, slot in SLOTS.items() if role in roles}
        assert script.conditions.voice_slots == expected, f"M-SLOTS {encounter_id}"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_axes_only_the_four_allowed(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        axes = set(_script(talk_set, encounter_id).axes)
        assert axes <= ALLOWED_AXES, f"M-AXES {encounter_id} {sorted(axes - ALLOWED_AXES)}"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_cond_voice_slots_only_and_no_facts(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        conditions = script.conditions
        assert conditions is not None, f"M-COND {encounter_id}"
        assert conditions.rate == 0, f"M-COND {encounter_id} rate"
        assert conditions.snr_db is None, f"M-COND {encounter_id} snr_db"
        assert conditions.overlap_seconds == 0, f"M-COND {encounter_id} overlap_seconds"
        assert conditions.overlap_lines == (), f"M-COND {encounter_id} overlap_lines"
        assert script.facts == (), f"M-COND {encounter_id} facts"
        assert script.expected_warnings == (), f"M-COND {encounter_id} expected_warnings"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_length_120_to_200_lines(self, talk_set: TalkSet, encounter_id: str) -> None:
        count = len(_script(talk_set, encounter_id).lines)
        assert MIN_LINES <= count <= MAX_LINES, f"M-LENGTH {encounter_id} {count}"


class TestTheTargets:
    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_targets_one_table_per_script_and_no_other(self, talk_set: TalkSet) -> None:
        assert sorted(_targets(talk_set)) == sorted(talk_set.ids), (
            f"M-TARGETS {talk_set.name} tables"
        )

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_targets_six_lists_of_in_range_unique_indices(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        table = _targets(talk_set)[encounter_id]
        assert sorted(table) == sorted(LISTS), f"M-TARGETS {encounter_id} lists"
        count = len(_script(talk_set, encounter_id).lines)
        for name in LISTS:
            values = table[name]
            assert isinstance(values, list), f"M-TARGETS {encounter_id} {name}"
            for value in values:
                assert type(value) is int, f"M-TARGETS {encounter_id} {name}"
                assert 0 <= value < count, f"M-TARGETS {encounter_id} {name} {value}"
            assert len(set(values)) == len(values), f"M-TARGETS {encounter_id} {name} repeat"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_disjoint_no_line_under_two_of_the_four(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        labels = _labels(talk_set, encounter_id)
        seen: dict[int, str] = {}
        for name in EXCLUSIVE:
            for index in labels[name]:
                assert index not in seen, (
                    f"M-DISJOINT {encounter_id} {index} {seen.get(index)} {name}"
                )
                seen[index] = name

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_clinical_a_complaint_and_a_plan_line(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        labels = _labels(talk_set, encounter_id)
        assert labels["complaint"], f"M-CLINICAL {encounter_id} complaint"
        assert labels["plan"], f"M-CLINICAL {encounter_id} plan"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_chat_at_least_forty_percent(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        count = len(_script(talk_set, encounter_id).lines)
        chat = len(_labels(talk_set, encounter_id)["chat"])
        assert chat >= MIN_CHAT_SHARE * count, f"M-CHAT {encounter_id} {chat}/{count}"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_wrong_both_directions_and_the_share(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        labels = _labels(talk_set, encounter_id)
        as_patient = labels["clinician_as_patient"]
        as_clinician = labels["patient_as_clinician"]
        assert as_patient, f"M-WRONG {encounter_id} clinician_as_patient empty"
        assert as_clinician, f"M-WRONG {encounter_id} patient_as_clinician empty"
        for index in as_patient:
            assert script.lines[index].role == PATIENT, f"M-WRONG {encounter_id} {index}"
        for index in as_clinician:
            assert script.lines[index].role == CLINICIAN, f"M-WRONG {encounter_id} {index}"
        count = len(script.lines)
        wrong = len(set(as_patient) | set(as_clinician))
        assert MIN_WRONG_SHARE * count <= wrong <= MAX_WRONG_SHARE * count, (
            f"M-WRONG {encounter_id} {wrong}/{count}"
        )

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_cuechat_three_chat_lines_hold_a_single_word_cue(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        cues = _single_word_cues()
        holding = [
            index
            for index in _labels(talk_set, encounter_id)["chat"]
            if _holds_any(script.lines[index].text, cues)
        ]
        assert len(holding) >= MIN_CUE_CHAT, f"M-CUECHAT {encounter_id} {holding}"

    @pytest.mark.parametrize(("talk_set", "encounter_id"), SCRIPT_PARAMS)
    def test_m_question_no_clinician_question_holds_a_cue(
        self, talk_set: TalkSet, encounter_id: str
    ) -> None:
        script = _script(talk_set, encounter_id)
        labels = _labels(talk_set, encounter_id)
        patient_lines = set(labels["patient_as_clinician"])
        clinician_lines = {
            index
            for index, line in enumerate(script.lines)
            if line.role == CLINICIAN and index not in patient_lines
        } | set(labels["clinician_as_patient"])
        cues = _shipped_cues()
        offending = sorted(
            index
            for index in clinician_lines
            if script.lines[index].text.rstrip().endswith("?")
            and _holds_any(script.lines[index].text, cues)
        )
        assert offending == [], f"M-QUESTION {encounter_id} {offending}"

    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_stayout_two_scripts_one_line_each_in_the_first_forty(
        self, talk_set: TalkSet
    ) -> None:
        with_line = []
        for encounter_id in talk_set.ids:
            stay_out = _labels(talk_set, encounter_id)["stay_out"]
            if stay_out:
                with_line.append(encounter_id)
                assert len(stay_out) == 1, f"M-STAYOUT {encounter_id} {len(stay_out)}"
                assert stay_out[0] < STAY_OUT_BEFORE, f"M-STAYOUT {encounter_id} {stay_out[0]}"
        assert len(with_line) == STAY_OUT_SCRIPTS, f"M-STAYOUT {talk_set.name} {with_line}"


class TestNeverAGate:
    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_nogate_no_held_out_row_names_the_folder_or_its_prefix(
        self, talk_set: TalkSet
    ) -> None:
        assert talk_set.name not in {held_out.name for held_out in HELD_OUT_SETS}, (
            f"M-NOGATE {talk_set.name}"
        )
        assert talk_set.prefix not in SCRIPT_CASE_PREFIXES, f"M-NOGATE {talk_set.name}"
        # The SPEC names the folder against both registries (codex round 13).
        assert talk_set.name not in SCRIPT_CASE_PREFIXES, f"M-NOGATE {talk_set.name}"

    @pytest.mark.parametrize("talk_set", SET_PARAMS)
    def test_m_nogate_no_rule_file_names_the_folder_or_a_script(
        self, talk_set: TalkSet
    ) -> None:
        rule_files = sorted(RULES_DIR.glob("*.json"))
        assert rule_files
        for path in rule_files:
            text = path.read_text(encoding="utf-8")
            assert talk_set.name not in text, f"M-NOGATE {talk_set.name} {path.name}"
            assert f'"{talk_set.prefix}' not in text, f"M-NOGATE {talk_set.name} {path.name}"
