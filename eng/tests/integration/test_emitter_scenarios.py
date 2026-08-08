"""Integration: simulator emits schema-valid ICD events; GT stays separate."""

from __future__ import annotations

import json
from pathlib import Path

from orsp_event.forbidden import find_forbidden_fields
from orsp_event.schemas import validate_device_event
from orsp_simulator.emitter import emit_scenario, run_emit
from orsp_simulator.scenarios import get_scenario


def test_scn03_emits_valid_events():
    scn = get_scenario("scn03_nominal_disposal")
    events, gt = emit_scenario(scn)
    assert len(events) >= 4
    assert len(gt) == 1
    assert gt[0]["label"] == "ENGINEERING_GROUND_TRUTH_NOT_CLINICAL_COUNT"
    for evt in events:
        ok, errs = validate_device_event(evt)
        assert ok, errs
        assert find_forbidden_fields(evt) == []
        assert evt.get("eng_sim_source") is True


def test_scn04_rapid_count_of_events_not_a_legal_field(tmp_path: Path):
    summary = run_emit(
        "scn04_rapid_disposals",
        tmp_path / "events.jsonl",
        tmp_path / "gt.jsonl",
    )
    assert summary["n_gt_acts"] == 30
    # Read events — none may contain legal count fields
    lines = (tmp_path / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == summary["n_events"]
    for line in lines:
        doc = json.loads(line)
        assert find_forbidden_fields(doc) == []
        ok, errs = validate_device_event(doc)
        assert ok, errs

    gt_lines = (tmp_path / "gt.jsonl").read_text(encoding="utf-8").strip().splitlines()
    assert len(gt_lines) == 30
    # GT file is eng-only; still must not use forbidden clinical authority field names
    for line in gt_lines:
        doc = json.loads(line)
        assert "legal_count" not in doc
        assert doc.get("label", "").startswith("ENGINEERING_")


def test_ir_only_scenario_valid():
    events, gt = emit_scenario(get_scenario("scn_ir_only"))
    assert len(events) == 1
    assert events[0]["payload_type"] == "OBS_IR_PASSAGE"
    assert gt[0]["act_type"] == "GT_FALSE_OR_NOISE"
