"""VER-NOCOUNT-001 style tests — doctrine forbidden egress."""

from __future__ import annotations

import copy

import pytest

from orsp_event.builder import build_device_event
from orsp_event.forbidden import (
    FORBIDDEN_FIELD_NAMES,
    assert_no_forbidden_fields,
    find_forbidden_fields,
)
from orsp_event.schemas import validate_device_event, validate_fus_evidence


def _valid_fus_base():
    return {
        "schema_id": "ORSP.IF.FUS.EVIDENCE.v1",
        "evidence_id": "ev" + "0" * 14,
        "case_id": "case-1",
        "class": "FUS_DISPOSAL_PASSAGE",
        "scope_id": "SCP-SWC-THROAT",
        "ts_global_ms": 1_700_000_000_000,
        "confidence_kappa": 0.85,
        "confidence_band": "HIGH",
        "conflict_state": "NONE",
        "contributors": [
            {
                "obs_msg_id": "m1",
                "channel_id": "IR0",
                "payload_type": "OBS_IR_PASSAGE",
            }
        ],
        "sync_class": "NOMINAL",
        "fusion_policy_id": "fusion_policy_v0",
        "severity_hint": "ADVISORY",
        "human_labelable_summary": "Multi-modal disposal passage evidence (non-authoritative).",
        "tag_ids_observed": ["tag-a", "tag-b"],
    }


def test_clean_device_event_passes():
    evt = build_device_event(
        "OBS_IR_PASSAGE",
        {"direction": "IN", "dt_beams_ms": 10.0, "beam_quality": "OK"},
        seq=1,
    )
    ok, errs = validate_device_event(evt)
    assert ok, errs
    assert find_forbidden_fields(evt) == []


def test_clean_fus_with_tag_list_passes():
    fus = _valid_fus_base()
    ok, errs = validate_fus_evidence(fus)
    assert ok, errs
    assert find_forbidden_fields(fus) == []


@pytest.mark.parametrize("field", sorted(FORBIDDEN_FIELD_NAMES))
def test_forbidden_field_names_detected_on_fus(field):
    fus = _valid_fus_base()
    fus[field] = 3 if "count" in field or "tally" in field or field.endswith("_n") else True
    hits = find_forbidden_fields(fus)
    assert hits, f"expected violation for {field}"
    with pytest.raises(ValueError):
        assert_no_forbidden_fields(fus)


def test_safe_to_close_phrase_in_summary_blocked():
    fus = _valid_fus_base()
    fus["human_labelable_summary"] = "Team may consider it safe to close"
    hits = find_forbidden_fields(fus)
    assert any("safe to close" in h for h in hits)


def test_nested_forbidden_field_detected():
    fus = _valid_fus_base()
    fus["extras"] = {"metrics": {"running_tally": 12}}
    hits = find_forbidden_fields(fus)
    assert any("running_tally" in h for h in hits)


def test_adversarial_device_payload_legal_count():
    evt = build_device_event("OBS_RFID_TAG", {"tag_id": "x", "legal_count": 4}, seq=2)
    # schema may allow additional properties on payload — doctrine must still catch
    hits = find_forbidden_fields(evt)
    assert hits
    ok, errs = validate_device_event(evt)
    assert not ok
    assert any("legal_count" in e or "forbidden" in e for e in errs + hits)


def test_tag_list_length_is_not_exported_as_count_field():
    """Lists are allowed; dedicated count fields are not."""
    fus = _valid_fus_base()
    fus["tag_ids_observed"] = [f"t{i}" for i in range(10)]
    # explicitly ensure we did not add a total field
    assert "disposed_n" not in fus
    assert find_forbidden_fields(fus) == []
    ok, errs = validate_fus_evidence(fus)
    assert ok, errs


def test_copy_does_not_mutate_base():
    a = _valid_fus_base()
    b = copy.deepcopy(a)
    b["legal_count_total"] = 1
    assert "legal_count_total" not in a
