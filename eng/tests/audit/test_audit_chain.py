from orsp_audit.chain import AuditError, AuditLog


def test_seal_blocks_update_allows_amend():
    log = AuditLog("c1")
    log.append("OBS", {"msg_id": "a"}, msg_id="a")
    log.seal()
    try:
        log.append("OBS", {"msg_id": "b"}, msg_id="b")
        assert False, "should reject"
    except AuditError:
        pass
    log.amend("note", "op")
    assert log.verify_chain()["ok"]


def test_idempotent_msg_id():
    log = AuditLog("c2")
    r1 = log.append("OBS", {"msg_id": "x"}, msg_id="x")
    r2 = log.append("OBS", {"msg_id": "x"}, msg_id="x")
    assert r1["seq"] == r2["seq"]


def test_tamper_breaks_verify():
    log = AuditLog("c3")
    log.append("OBS", {"msg_id": "z"}, msg_id="z")
    log.seal()
    assert log.export_bundle()["export_status"] == "OK"
    log.attempt_mutate_for_test(1, "payload", {"evil": True})
    assert log.export_bundle()["export_status"] == "VERIFY_FAILED"
