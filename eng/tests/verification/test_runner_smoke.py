from orsp_verification.runner import VerificationRunner


def test_runner_executes_registered_without_false_pass_on_missing():
    r = VerificationRunner(evidence_dir=__import__("pathlib").Path("/tmp/orsp_ver_ev"))
    # unknown
    u = r.run_one("VER-DOES-NOT-EXIST")
    assert u.status == "NOT_RUN"
    # known
    p = r.run_one("VER-NOCOUNT-001")
    assert p.status in {"PASS", "FAIL", "ERROR"}
    assert p.test_id == "VER-NOCOUNT-001"
