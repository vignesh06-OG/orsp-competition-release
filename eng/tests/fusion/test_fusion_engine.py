"""Fusion engine tests — OBS only, deterministic policy."""

from __future__ import annotations

from orsp_event.forbidden import find_forbidden_fields
from orsp_fusion.engine import FusionEngine
from orsp_simulator.emitter import emit_scenario
from orsp_simulator.lab import lab_emit
from orsp_simulator.scenarios import get_scenario


def test_fusion_never_imports_world_or_gt_modules():
    import orsp_fusion.engine as eng

    src = open(eng.__file__, encoding="utf-8").read()
    assert "orsp_simulator.world" not in src
    assert "from orsp_simulator" not in src
    assert "import orsp_simulator" not in src
    assert "WorldState" not in src
    assert "gt_log" not in src


def test_nominal_multimodal_not_single_channel():
    events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    f0 = fus[0]
    assert f0["class"] == "FUS_DISPOSAL_PASSAGE"
    assert len(f0["contributors"]) >= 2
    assert f0["confidence_band"] != "INVALID"
    assert find_forbidden_fields(f0) == []
    assert f0.get("eng_bench_label")


def test_ir_only_not_high():
    events, _ = emit_scenario(get_scenario("scn_ir_only"))
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    assert fus[0]["confidence_band"] != "HIGH"
    assert fus[0]["conflict_state"] in {
        "SINGLE_CHANNEL_ONLY",
        "UNRESOLVED",
        "NONE",
    }


def test_rfid_unavailable_still_fuses():
    events, _, _ = lab_emit("rfid_unavailable")
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    assert all(
        c["payload_type"] != "OBS_RFID_TAG"
        for f in fus
        for c in f["contributors"]
    )


def test_sync_lost_caps_kappa():
    events, _, _ = lab_emit("sync_lost")
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    for f in fus:
        assert f["sync_class"] == "LOST"
        assert f["confidence_kappa"] == 0.0 or f["confidence_band"] == "INVALID"


def test_bypass_no_high_throat_fus():
    events, gt, _ = lab_emit("bypass")
    assert any(g["act_type"] == "GT_BYPASS_DISPOSE" for g in gt)
    assert not any(e["payload_type"] == "OBS_IR_PASSAGE" for e in events)
    fus = FusionEngine().fuse_obs_stream(events)
    assert all(f.get("confidence_band") != "HIGH" for f in fus)


def test_gt_records_stripped_if_mixed():
    events, gt = emit_scenario(get_scenario("scn03_nominal_disposal"))
    mixed = list(events) + gt  # type: ignore
    fus = FusionEngine().fuse_obs_stream(mixed)
    assert fus
    # ensure engine did not crash on GT dicts
