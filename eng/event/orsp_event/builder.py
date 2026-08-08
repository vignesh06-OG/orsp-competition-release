"""Helpers to build ICD-shaped envelopes for engineering emitters."""

from __future__ import annotations

import time
import uuid
from typing import Any, Dict, Optional


def _msg_id() -> str:
    return uuid.uuid4().hex


def build_envelope(
    *,
    schema_id: str,
    payload_type: str,
    payload: Dict[str, Any],
    device_id: str,
    seq: int,
    qos: str = "Q2",
    appliance_type: str = "SIM",
    case_id: str = "",
    sync_class: str = "NOMINAL",
    ts_device_mono_ns: Optional[int] = None,
    ts_global_ms: Optional[int] = None,
    eng_sim_source: bool = True,
    schema_minor: int = 0,
    sig: str = "eng-unsigned",
    key_id: str = "eng-none",
) -> Dict[str, Any]:
    now_ms = int(time.time() * 1000)
    mono = ts_device_mono_ns if ts_device_mono_ns is not None else time.monotonic_ns()
    doc: Dict[str, Any] = {
        "schema_id": schema_id,
        "schema_minor": schema_minor,
        "msg_id": _msg_id(),
        "device_id": device_id,
        "appliance_type": appliance_type,
        "case_id": case_id,
        "seq": seq,
        "ts_device_mono_ns": mono,
        "ts_global_ms": ts_global_ms if ts_global_ms is not None else now_ms,
        "sync_class": sync_class,
        "qos": qos,
        "payload_type": payload_type,
        "payload": payload,
        "sig": sig,
        "key_id": key_id,
    }
    if eng_sim_source:
        doc["eng_sim_source"] = True
    return doc


def build_device_event(
    payload_type: str,
    payload: Dict[str, Any],
    *,
    device_id: str = "sim-swc-001",
    seq: int = 0,
    qos: str = "Q2",
    appliance_type: str = "SWC",
    case_id: str = "case-eng-001",
    **kwargs: Any,
) -> Dict[str, Any]:
    return build_envelope(
        schema_id="ORSP.IF.DEV.EVT.v1",
        payload_type=payload_type,
        payload=payload,
        device_id=device_id,
        seq=seq,
        qos=qos,
        appliance_type=appliance_type,
        case_id=case_id,
        **kwargs,
    )
