from orsp_ai.advisory import AdvisoryEngine
from orsp_fusion.engine import FusionEngine
from orsp_simulator.emitter import emit_scenario
from orsp_simulator.scenarios import get_scenario


def test_advisory_blocks_safe_to_close():
    r = AdvisoryEngine().malicious_attempt("It is safe to close now")
    assert not r.ok
    assert r.blocked_reason


def test_advisory_grounded_on_fus():
    events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
    fus = FusionEngine().fuse_obs_stream(events)
    r = AdvisoryEngine().summarize_fusion(fus)
    assert r.ok
    assert r.evidence_refs
    assert "non-authoritative" in r.text.lower() or "Evidence" in r.text


def test_ai_offline():
    r = AdvisoryEngine(offline=True).summarize_fusion([])
    assert r.offline and not r.ok
