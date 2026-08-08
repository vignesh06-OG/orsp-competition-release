from orsp_hal import build_sim_bundle
from orsp_hal.sim_drivers import SimContext


def test_sim_bundle_labeled():
    b = build_sim_bundle(SimContext(tags_present=["a"], ir_break=True, mass_delta_g=10))
    inv = b.rfid.inventory(0)
    assert inv and inv[0].source_class == "SIMULATED"
    assert b.ir.sample_passage(0) is not None
