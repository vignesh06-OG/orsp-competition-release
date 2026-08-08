from orsp_safety.state_machine import Advisory, CaseSafetyState, SafetyError


def test_emergency_keeps_p0_suppresses_soft():
    s = CaseSafetyState("c")
    s.start_live()
    s.raise_p0(Advisory("p0", "P0", "h", False))
    s.raise_soft(Advisory("soft", "ADVISORY", "s", True))
    s.enter_emergency()
    ids = {a.id for a in s.visible_advisories()}
    assert "p0" in ids
    assert "soft" not in ids
    s.clear_emergency()
    assert s.reentry_warnings
    s.assert_fail_open()


def test_never_physical_lockout():
    s = CaseSafetyState("c2")
    s.start_live()
    s.raise_soft(Advisory("c", "CRITICAL", "x", True))
    assert s.physical_lockout is False
