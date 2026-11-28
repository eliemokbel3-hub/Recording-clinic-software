"""Third-voice plan Task 0.2 (D8): the measurement set ``validation/third-voice/``.

Twenty invented synthetic scripts, ``tv-01`` to ``tv-20``, frozen with the
plan's D4, D5 and D7 by Task 0.2's commit (Critical Constraint 2). These tests
pin the set as D8 and its ``SPEC.md`` describe it: every file parses as the
harness's ``EncounterScript``; the ids and the count; the role sets; the word
and line floors (a word is a whitespace-separated token of a line's text); the
four voice-slot patterns, one of each third role per pattern; the four hiss
scripts; the third role's lines spread through the encounter; and that no rule
file and no ``HELD_OUT_SETS`` row names the folder, since it is a measurement
set and never a gate.

The scripts are read only through the harness's parser (``load_script``), never
byte for byte, so their line endings do not matter (no ``.gitattributes``
entry is needed). Failures name ids, roles and counts only.
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import pytest

from fixtures.heldout_transcripts import HELD_OUT_SETS, SCRIPT_CASE_PREFIXES
from scribe_desktop.speaker_eval import CLINICIAN_LABEL
from scribe_desktop.validation import EncounterScript, load_script

REPO = Path(__file__).resolve().parents[2]
SET_NAME: Final = "third-voice"
SET_DIR: Final = REPO / "validation" / SET_NAME
RULES_DIR: Final = REPO / "validation" / "rules"
PREFIX: Final = "tv-"
PATIENT: Final = "patient"

THIRD_ROLES: Final[tuple[str, ...]] = ("partner", "parent", "carer", "interpreter")
# D8's four slot patterns as (clinician, patient, third), in script order:
# ``tv-01``…``tv-04`` take the first, ``tv-05``…``tv-08`` the second, and so on,
# each pattern's four scripts taking the third roles in ``THIRD_ROLES`` order.
SLOT_PATTERNS: Final[tuple[tuple[int, int, int], ...]] = (
    (0, 2, 1),
    (0, 1, 2),
    (2, 1, 0),
    (1, 0, 2),
)
HISS_IDS: Final = frozenset({"tv-01", "tv-06", "tv-11", "tv-16"})
HISS_SNR_DB: Final = 15.0
# The four long two-role scripts: (clinician slot, patient slot). D8 fixes the
# patient's slots (2, 2, 1, 1); the clinician's are the set's own (SPEC.md).
LONG_SLOTS: Final[dict[str, tuple[int, int]]] = {
    "tv-17": (0, 2),
    "tv-18": (1, 2),
    "tv-19": (0, 1),
    "tv-20": (2, 1),
}

THIRD_MIN_WORDS: Final = 80
THIRD_MIN_LINES: Final = 5
PATIENT_MIN_WORDS: Final = 120
LONG_MIN_WORDS: Final = 1_200

ALL_IDS: Final[tuple[str, ...]] = tuple(f"{PREFIX}{n:02d}" for n in range(1, 21))
THREE_ROLE_IDS: Final[tuple[str, ...]] = ALL_IDS[:16]
LONG_IDS: Final[tuple[str, ...]] = ALL_IDS[16:]


def _third_role(encounter_id: str) -> str:
    return THIRD_ROLES[(int(encounter_id[len(PREFIX) :]) - 1) % len(THIRD_ROLES)]


def _pattern(encounter_id: str) -> tuple[int, int, int]:
    return SLOT_PATTERNS[(int(encounter_id[len(PREFIX) :]) - 1) // len(THIRD_ROLES)]


def _script(encounter_id: str) -> EncounterScript:
    return load_script(SET_DIR / f"{encounter_id}.json")


def _words(script: EncounterScript, role: str) -> int:
    return sum(len(line.text.split()) for line in script.lines if line.role == role)


def _line_indices(script: EncounterScript, role: str) -> list[int]:
    return [index for index, line in enumerate(script.lines) if line.role == role]


class TestTheFolder:
    def test_it_holds_exactly_the_twenty_scripts_and_the_spec(self) -> None:
        names = sorted(path.name for path in SET_DIR.iterdir())
        assert names == sorted([*(f"{i}.json" for i in ALL_IDS), "SPEC.md"])

    @pytest.mark.parametrize("encounter_id", ALL_IDS)
    def test_each_script_parses_as_a_synthetic_encounter(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        assert isinstance(script, EncounterScript)
        assert script.encounter_id == encounter_id
        assert script.conditions is not None
        # The smallest the schema admits beyond lines and conditions (D8).
        assert script.facts == ()
        assert script.expected_warnings == ()
        assert script.conditions.rate == 0
        assert script.conditions.overlap_lines == ()


class TestTheRolesAndSlots:
    def test_the_slot_table_has_one_of_each_third_role_per_pattern(self) -> None:
        for start in range(0, len(THREE_ROLE_IDS), len(THIRD_ROLES)):
            block = THREE_ROLE_IDS[start : start + len(THIRD_ROLES)]
            assert len({_pattern(i) for i in block}) == 1
            assert sorted(_third_role(i) for i in block) == sorted(THIRD_ROLES)
        assert sorted({_pattern(i) for i in THREE_ROLE_IDS}) == sorted(SLOT_PATTERNS)

    @pytest.mark.parametrize("encounter_id", THREE_ROLE_IDS)
    def test_a_three_role_script_has_its_roles_and_slots(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        third = _third_role(encounter_id)
        assert {line.role for line in script.lines} == {CLINICIAN_LABEL, PATIENT, third}
        clinician, patient, third_slot = _pattern(encounter_id)
        assert script.conditions is not None
        assert script.conditions.voice_slots == {
            CLINICIAN_LABEL: clinician,
            PATIENT: patient,
            third: third_slot,
        }

    @pytest.mark.parametrize("encounter_id", LONG_IDS)
    def test_a_long_script_has_two_roles_and_its_slots(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        assert {line.role for line in script.lines} == {CLINICIAN_LABEL, PATIENT}
        clinician, patient = LONG_SLOTS[encounter_id]
        assert script.conditions is not None
        assert script.conditions.voice_slots == {CLINICIAN_LABEL: clinician, PATIENT: patient}

    def test_the_long_scripts_patients_are_on_slots_2_2_1_1(self) -> None:
        assert [LONG_SLOTS[i][1] for i in LONG_IDS] == [2, 2, 1, 1]

    @pytest.mark.parametrize("encounter_id", ALL_IDS)
    def test_only_the_four_hiss_scripts_carry_the_hiss(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        assert script.conditions is not None
        if encounter_id in HISS_IDS:
            assert script.conditions.snr_db == HISS_SNR_DB
            assert "noise" in script.axes
        else:
            assert script.conditions.snr_db is None
            assert "noise" not in script.axes

    def test_one_hiss_script_per_pattern(self) -> None:
        assert sorted(_pattern(i) for i in HISS_IDS) == sorted(SLOT_PATTERNS)
        assert sorted(_third_role(i) for i in HISS_IDS) == sorted(THIRD_ROLES)


class TestTheFloors:
    @pytest.mark.parametrize("encounter_id", THREE_ROLE_IDS)
    def test_the_third_role_and_the_patient_say_enough(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        third = _third_role(encounter_id)
        assert len(_line_indices(script, third)) >= THIRD_MIN_LINES
        assert _words(script, third) >= THIRD_MIN_WORDS
        assert _words(script, PATIENT) >= PATIENT_MIN_WORDS

    @pytest.mark.parametrize("encounter_id", THREE_ROLE_IDS)
    def test_the_third_role_is_spread_through_the_encounter(self, encounter_id: str) -> None:
        script = _script(encounter_id)
        indices = _line_indices(script, _third_role(encounter_id))
        # Never one block: no two of its lines in a row, and at least one
        # line in each half of the encounter.
        assert all(b - a > 1 for a, b in zip(indices, indices[1:], strict=False))
        half = len(script.lines) / 2
        assert indices[0] < half <= indices[-1]

    @pytest.mark.parametrize("encounter_id", LONG_IDS)
    def test_each_role_of_a_long_script_says_at_least_1200_words(
        self, encounter_id: str
    ) -> None:
        script = _script(encounter_id)
        assert _words(script, CLINICIAN_LABEL) >= LONG_MIN_WORDS
        assert _words(script, PATIENT) >= LONG_MIN_WORDS


class TestNeverAGate:
    def test_no_held_out_row_names_the_folder_or_its_prefix(self) -> None:
        assert SET_NAME not in {held_out.name for held_out in HELD_OUT_SETS}
        assert PREFIX not in SCRIPT_CASE_PREFIXES

    def test_no_rule_file_names_the_folder_or_a_script(self) -> None:
        rule_files = sorted(RULES_DIR.glob("*.json"))
        assert rule_files
        for path in rule_files:
            text = path.read_text(encoding="utf-8")
            assert SET_NAME not in text, path.name
            assert f'"{PREFIX}' not in text, path.name
