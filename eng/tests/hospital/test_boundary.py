import pytest

from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject


def test_reject_count_observation():
    b = IntegrationBoundary()
    with pytest.raises(IntegrationReject):
        b.validate_outbound_observation({"code": "sponge", "valueInteger": 3})


def test_accept_synth_context():
    ctx = IntegrationBoundary().ingest_case_context({"case_id": "x", "laterality": "L"})
    assert ctx["case_id"] == "x"
