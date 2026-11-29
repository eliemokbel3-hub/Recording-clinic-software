"""Rerender plan Task 1.1 (D3): the re-run's two product twins of
measurement code, each pinned EQUAL to its measurement twin.

The app never imports ``validation`` (development-recordings D11), so the
re-run gets its own ``note.accept_all_as_shown`` and
``note.first_detected_prefill_id``; these tests, which may import both, hold
them equal to ``validation.confirm_all`` and
``validation.first_detected_prefill`` on every synthetic script in
``validation/scripts/`` (each loaded with ``load_script`` and turned into its
document with ``reference_document``, the route ``test_validation_scripts``
uses), with one fixed ``now``. The scripts are invented consultations.
"""

from __future__ import annotations

import functools
from datetime import UTC, datetime
from pathlib import Path
from typing import NamedTuple

import pytest

from scribe_desktop.note import (
    NoteDraft,
    accept_all_as_shown,
    compose_draft,
    content_tokens,
    finalise_note,
    first_detected_prefill_id,
)
from scribe_desktop.note_config import (
    AutofillRule,
    NoteConfig,
    PrefillSeedAssertion,
    PrefillTemplate,
    load_note_config,
)
from scribe_desktop.speaker_eval import CLINICIAN_LABEL
from scribe_desktop.transcription import TranscriptDocument
from scribe_desktop.ui.models import extractive_provider_from_config
from scribe_desktop.ui.note_review import prefilled_ids
from scribe_desktop.validation import (
    confirm_all,
    first_detected_prefill,
    load_script,
    reference_document,
)

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = REPO / "validation" / "scripts"
CONFIG = REPO / "validation" / "config"
NOW = datetime(2026, 11, 30, 9, 0, tzinfo=UTC)


class _Case(NamedTuple):
    encounter_id: str
    document: TranscriptDocument
    draft: NoteDraft


@functools.cache
def _config() -> NoteConfig:
    return load_note_config(CONFIG)


@functools.cache
def _cases() -> tuple[_Case, ...]:
    config = _config()
    cases: list[_Case] = []
    for path in sorted(SCRIPTS.glob("*.json")):
        script = load_script(path)
        document = reference_document(script)
        draft = compose_draft(
            document,
            config,
            extractive_provider_from_config(config),
            None,
            clinician_speaker=CLINICIAN_LABEL,
            prefill_id=first_detected_prefill(document, config),
            learned_rules=None,
            decided_at=NOW,
        )
        cases.append(_Case(script.encounter_id, document, draft))
    return tuple(cases)


def test_the_fifty_synthetic_scripts_are_read() -> None:
    assert len(_cases()) == 50


def test_accept_all_as_shown_equals_confirm_all_on_every_script() -> None:
    for case in _cases():
        assert accept_all_as_shown(case.draft, NOW) == confirm_all(case.draft, NOW), (
            case.encounter_id
        )


def test_the_first_detected_prefill_equals_the_harness_on_every_script() -> None:
    config = _config()
    for case in _cases():
        assert first_detected_prefill_id(case.document, config) == first_detected_prefill(
            case.document, config
        ), case.encounter_id


# What the 50 exercise (legs rrx1b, rrx1d): ``validation/config`` holds three
# hand-authored autofill rules, each of ONE entry, and no prefill templates,
# and ``note_fill.config_decisions`` pre-fills every hand-authored rule — so
# on the 50 every proposal arrives PRE-FILLED, no draft is guaranteed more
# than one proposal (none had two in the leg rrx1c run), and no prefill is
# ever detected. The branches they never reach are exercised below on
# synthetic variations whose shape is fixed by construction, never by the
# scripts' counts, pinned against the same measurement twins.


def test_on_the_scripts_every_proposal_arrives_pre_filled() -> None:
    proposals = [
        (case, proposal) for case in _cases() for proposal in case.draft.note_proposals
    ]
    assert proposals
    assert all(p.proposal_id in prefilled_ids(case.draft) for case, p in proposals)


def test_on_the_scripts_no_prefill_is_detected() -> None:
    config = _config()
    assert all(first_detected_prefill_id(case.document, config) is None for case in _cases())


SYNTHETIC_EXPANSION: tuple[str, ...] = ("Advice given to rest.", "Ice pack use explained.")


@functools.cache
def _autofill_variation() -> tuple[NoteConfig, tuple[_Case, ...]]:
    """The validation config plus ONE synthetic two-entry autofill rule whose
    trigger is the first content word of the first script's transcript (a
    single word, so it cannot share the existing rules' two- and three-word
    triggers), and every script composed under it. By construction the first
    script's draft holds at least the rule's two proposals."""
    config = _config()
    first = _cases()[0]
    keywords = [
        k
        for k in (
            _keyword([word.word_text for word in segment.transcript_words])
            for segment in first.document.transcript_segments
        )
        if k is not None
    ]
    rule = AutofillRule(
        rule_id="rr-synthetic",
        section_key="treatment_performed",
        trigger_phrase=keywords[0],
        expansion=SYNTHETIC_EXPANSION,
    )
    synthetic = NoteConfig(
        template_profiles=config.template_profiles,
        autofill_rules=(*config.autofill_rules, rule),
        prefill_templates=config.prefill_templates,
        section_cues=config.section_cues,
    )
    cases: list[_Case] = []
    for case in _cases():
        draft = compose_draft(
            case.document,
            synthetic,
            extractive_provider_from_config(synthetic),
            None,
            clinician_speaker=CLINICIAN_LABEL,
            prefill_id=first_detected_prefill(case.document, synthetic),
            learned_rules=None,
            decided_at=NOW,
        )
        cases.append(_Case(case.encounter_id, case.document, draft))
    return synthetic, tuple(cases)


def _with_proposals() -> list[_Case]:
    """Every synthetic-variation draft with at least one proposal — never
    empty: the first script's draft holds the synthetic rule's two."""
    _config_unused, cases = _autofill_variation()
    found = [case for case in cases if case.draft.note_proposals]
    assert found, "no draft holds a proposal"
    return found


def test_the_variation_fires_the_synthetic_rule_on_the_first_script() -> None:
    _synthetic, cases = _autofill_variation()
    first = cases[0].draft
    texts = [p.note_excerpt for p in first.note_proposals if p.rule_id == "rr-synthetic"]
    assert texts == list(SYNTHETIC_EXPANSION)
    assert len(first.config_decisions) >= 2
    # Before any drop every proposal is pre-filled, as on the 50.
    assert all(p.proposal_id in prefilled_ids(first) for p in first.note_proposals)


def _kept_every_other(cases: list[_Case]) -> list[NoteDraft]:
    """Each draft keeping only the config decisions at ODD positions of the
    POOLED decision list of all drafts, in order — so with at least two
    decisions in the pool (the first draft alone holds two) some decision is
    kept and some dropped, whatever any one script's count."""
    pooled = [(index, d) for index, case in enumerate(cases) for d in case.draft.config_decisions]
    kept: dict[int, list[object]] = {index: [] for index in range(len(cases))}
    for position, (index, decision) in enumerate(pooled):
        if position % 2 == 1:
            kept[index].append(decision)
    return [
        case.draft.model_copy(update={"config_decisions": tuple(kept[index])})
        for index, case in enumerate(cases)
    ]


@pytest.mark.parametrize("drop", ["all", "every_other"])
def test_a_proposal_the_config_did_not_decide_is_confirmed_as_the_harness_does(
    drop: str,
) -> None:
    cases = _with_proposals()
    if drop == "all":
        drafts = [c.draft.model_copy(update={"config_decisions": ()}) for c in cases]
    else:
        drafts = _kept_every_other(cases)
    undecided_total = prefilled_total = 0
    for case, draft in zip(cases, drafts, strict=True):
        undecided = {p.proposal_id for p in draft.note_proposals} - prefilled_ids(draft)
        undecided_total += len(undecided)
        prefilled_total += len(prefilled_ids(draft))
        resolutions = accept_all_as_shown(draft, NOW)
        assert resolutions == confirm_all(draft, NOW), case.encounter_id
        for resolution in resolutions:
            if resolution.proposal_id in undecided:
                assert resolution.confirmation.decided_by == "clinician"
                assert resolution.confirmation.note_confirmation == "confirmed"
            else:
                assert resolution.confirmation.decided_by == "config"
    assert undecided_total > 0
    if drop == "every_other":
        assert prefilled_total > 0


def test_the_undecided_resolutions_finalise() -> None:
    synthetic, cases = _autofill_variation()
    first = cases[0]
    # The first draft holds at least two decisions (asserted above), so
    # dropping every other one leaves at least one kept and one undecided.
    draft = first.draft.model_copy(
        update={"config_decisions": first.draft.config_decisions[1::2]}
    )
    undecided = {p.proposal_id for p in draft.note_proposals} - prefilled_ids(draft)
    assert undecided and prefilled_ids(draft)
    note = finalise_note(
        draft, accept_all_as_shown(draft, NOW), first.document, synthetic, created_at=NOW
    )
    placed = {a.assertion_id for s in note.note_sections for a in s.note_assertions}
    assert {p.proposal_id for p in draft.note_proposals} <= placed


def _keyword(segment_words: list[str]) -> str | None:
    tokens = content_tokens(" ".join(segment_words))
    return tokens[0] if tokens else None


def _prefill_config() -> tuple[NoteConfig, _Case]:
    """The validation config plus two synthetic region templates whose
    keywords are words of the first script's transcript — the earlier one
    listed SECOND, so detection order (not config order) is exercised."""
    config = _config()
    case = _cases()[0]
    words = [
        [word.word_text for word in segment.transcript_words]
        for segment in case.document.transcript_segments
    ]
    keywords = [k for k in (_keyword(w) for w in words) if k is not None]
    early, late = keywords[0], keywords[-1]
    templates = [
        PrefillTemplate(
            prefill_id="region-late",
            display_name="Region late",
            region_keywords=(late,),
            seed_assertions=(
                PrefillSeedAssertion(
                    section_key="objective_examination", seed_text="Knee inspected."
                ),
            ),
        )
    ]
    if early != late:
        templates.append(
            PrefillTemplate(
                prefill_id="region-early",
                display_name="Region early",
                region_keywords=(early,),
                seed_assertions=(
                    PrefillSeedAssertion(
                        section_key="objective_examination", seed_text="Hip inspected."
                    ),
                ),
            )
        )
    synthetic = NoteConfig(
        template_profiles=config.template_profiles,
        autofill_rules=config.autofill_rules,
        prefill_templates=tuple(templates),
        section_cues=config.section_cues,
    )
    return synthetic, case


def test_a_detected_prefill_equals_the_harness_under_a_synthetic_config() -> None:
    config, first = _prefill_config()
    ids = [first_detected_prefill_id(case.document, config) for case in _cases()]
    assert ids == [first_detected_prefill(case.document, config) for case in _cases()]
    assert ids[0] is not None
    draft = compose_draft(
        first.document,
        config,
        extractive_provider_from_config(config),
        None,
        clinician_speaker=CLINICIAN_LABEL,
        prefill_id=ids[0],
        learned_rules=None,
        decided_at=NOW,
    )
    assert any(p.provenance == "prefill" for p in draft.note_proposals)
    assert accept_all_as_shown(draft, NOW) == confirm_all(draft, NOW)


def test_a_draft_with_no_proposals_gives_an_empty_list() -> None:
    case = _cases()[0]
    empty = case.draft.model_copy(update={"note_proposals": (), "config_decisions": ()})
    assert accept_all_as_shown(empty, NOW) == []
    assert confirm_all(empty, NOW) == []
