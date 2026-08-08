"""Engineering-grade HMAC event signing (not production HSM).

Uses hashlib HMAC-SHA256. Key material is bench-only.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any, Dict, Optional


class SignatureError(Exception):
    pass


def _canonical_payload(evt: Dict[str, Any]) -> bytes:
    body = {k: v for k, v in evt.items() if k not in {"sig", "key_id"}}
    return json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")


class EventSigner:
    def __init__(self, key: bytes, key_id: str = "eng-hmac-v1"):
        if len(key) < 16:
            raise ValueError("key too short for eng signer")
        self.key = key
        self.key_id = key_id

    def sign(self, evt: Dict[str, Any]) -> Dict[str, Any]:
        out = dict(evt)
        out["key_id"] = self.key_id
        mac = hmac.new(self.key, _canonical_payload(out), hashlib.sha256).hexdigest()
        out["sig"] = f"hmac-sha256:{mac}"
        return out

    def verify(self, evt: Dict[str, Any]) -> bool:
        sig = evt.get("sig") or ""
        if not sig.startswith("hmac-sha256:"):
            return False
        expect = hmac.new(
            self.key, _canonical_payload(dict(evt)), hashlib.sha256
        ).hexdigest()
        got = sig.split(":", 1)[1]
        return hmac.compare_digest(expect, got)


def verify_device_event_sig(evt: Dict[str, Any], signer: EventSigner) -> None:
    if evt.get("sig") in {None, "", "eng-unsigned", "spoof-bad"}:
        raise SignatureError("unsigned or spoof signature")
    if not signer.verify(evt):
        raise SignatureError("bad hmac")
