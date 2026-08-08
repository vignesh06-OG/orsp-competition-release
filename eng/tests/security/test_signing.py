from orsp_event.builder import build_device_event
from orsp_security.signing import EventSigner, SignatureError, verify_device_event_sig


def test_sign_verify():
    s = EventSigner(b"0123456789abcdef0123456789abcdef")
    e = build_device_event("OBS_IR_PASSAGE", {"direction": "IN", "dt_beams_ms": 1, "beam_quality": "OK"})
    signed = s.sign(e)
    assert s.verify(signed)
    verify_device_event_sig(signed, s)


def test_spoof_rejected():
    s = EventSigner(b"0123456789abcdef0123456789abcdef")
    e = build_device_event("OBS_IR_PASSAGE", {"direction": "IN", "dt_beams_ms": 1, "beam_quality": "OK"})
    e["sig"] = "spoof-bad"
    try:
        verify_device_event_sig(e, s)
        assert False
    except SignatureError:
        pass
