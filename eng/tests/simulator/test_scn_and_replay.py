from orsp_simulator.replay import assert_deterministic, run_replayable
from orsp_simulator.scn_catalog import SCN_CATALOG, list_scn, run_scn


def test_catalog_has_30():
    assert len(SCN_CATALOG) == 30
    assert list_scn()[0] == "SCN-01"
    assert list_scn()[-1] == "SCN-30"


def test_run_scn03():
    ev, gt, meta = run_scn("SCN-03", seed=2)
    assert meta["scenario_id"] == "SCN-03"
    assert isinstance(ev, list)


def test_determinism():
    assert assert_deterministic("SCN-03", 9)
    a = run_replayable("SCN-11", 5)
    b = run_replayable("SCN-11", 5)
    assert a["fus_fingerprint"] == b["fus_fingerprint"]
