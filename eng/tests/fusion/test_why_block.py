from orsp_fusion.engine import FusionEngine
from orsp_simulator.emitter import emit_scenario
from orsp_simulator.lab import lab_emit
from orsp_simulator.scenarios import get_scenario


def test_why_block_present_and_deterministic_source():
    events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    why = fus[0].get("why")
    assert why
    assert why.get("source") == "DETERMINISTIC_ENGINE_NOT_LLM"
    assert "policy_id" in why
    assert "narrative_steps" in why
    assert isinstance(why.get("contributors_present"), list)


def test_why_not_high_on_sync_lost():
    events, _, _ = lab_emit("sync_lost")
    fus = FusionEngine().fuse_obs_stream(events)
    assert fus
    why = fus[0]["why"]
    assert fus[0]["confidence_band"] in {"INVALID", "WEAK"}
    assert "sync_lost_kappa_zero" in (why.get("caps_applied") or []) or fus[0]["sync_class"] == "LOST"
