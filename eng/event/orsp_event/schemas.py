"""JSON Schema contracts for Phase-1 device events and fused evidence.

Aligned with ORSP-ICD-001 logical envelopes (subset for engineering).
"""

from __future__ import annotations

from typing import Any, Dict, Tuple

from jsonschema import Draft202012Validator

from .forbidden import assert_no_forbidden_fields, find_forbidden_fields

DEVICE_EVENT_SCHEMA: Dict[str, Any] = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "ORSP.IF.DEV.EVT.v1",
    "type": "object",
    "required": [
        "schema_id",
        "msg_id",
        "device_id",
        "seq",
        "ts_device_mono_ns",
        "qos",
        "payload_type",
        "payload",
    ],
    "properties": {
        "schema_id": {"const": "ORSP.IF.DEV.EVT.v1"},
        "schema_minor": {"type": "integer", "minimum": 0},
        "msg_id": {"type": "string", "minLength": 8},
        "device_id": {"type": "string", "minLength": 1},
        "appliance_type": {
            "type": "string",
            "enum": ["SST_M", "SST_B", "SWC", "HUB", "SIM", "OTHER"],
        },
        "case_id": {"type": "string"},
        "seq": {"type": "integer", "minimum": 0},
        "ts_device_mono_ns": {"type": "integer", "minimum": 0},
        "ts_global_ms": {"type": "integer"},
        "sync_class": {
            "type": "string",
            "enum": ["HARD", "NOMINAL", "SOFT", "DEGRADED", "LOST", "UNKNOWN"],
        },
        "qos": {"type": "string", "enum": ["Q0", "Q1", "Q2", "Q3"]},
        "payload_type": {"type": "string", "minLength": 1},
        "payload": {"type": "object"},
        "sig": {"type": "string"},
        "key_id": {"type": "string"},
        "eng_sim_source": {
            "type": "boolean",
            "description": "Engineering-only marker; production devices must omit/false",
        },
    },
    "additionalProperties": True,
}

FUS_EVIDENCE_SCHEMA: Dict[str, Any] = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "ORSP.IF.FUS.EVIDENCE.v1",
    "type": "object",
    "required": [
        "schema_id",
        "evidence_id",
        "case_id",
        "class",
        "scope_id",
        "ts_global_ms",
        "confidence_kappa",
        "confidence_band",
        "conflict_state",
        "contributors",
        "sync_class",
        "fusion_policy_id",
        "severity_hint",
    ],
    "properties": {
        "schema_id": {"const": "ORSP.IF.FUS.EVIDENCE.v1"},
        "evidence_id": {"type": "string", "minLength": 8},
        "case_id": {"type": "string"},
        "class": {
            "type": "string",
            "enum": [
                "FUS_DISPOSAL_PASSAGE",
                "FUS_TRAY_DISTURBANCE",
                "FUS_ZONE_TAG_OBSERVED",
                "FUS_LINER_PRESENCE",
                "FUS_DROP_OR_IMPACT",
                "FUS_STERILE_BOUNDARY_RISK_PATTERN",
            ],
        },
        "scope_id": {"type": "string"},
        "ts_global_ms": {"type": "integer"},
        "ts_case_ms": {"type": "integer"},
        "window_ms": {"type": "integer"},
        "confidence_kappa": {"type": "number", "minimum": 0, "maximum": 1},
        "confidence_band": {
            "type": "string",
            "enum": ["HIGH", "MID", "LOW", "WEAK", "INVALID"],
        },
        "conflict_state": {
            "type": "string",
            "enum": [
                "NONE",
                "ANNOTATED_RESOLVED_PRIMARY",
                "UNRESOLVED",
                "CHANNEL_ABLATED_ASIDE",
                "MULTIPATH_SUSPECT",
                "SINGLE_CHANNEL_ONLY",
                "HUMAN_SENSOR_DIVERGENCE",
            ],
        },
        "conflict_codes": {"type": "array", "items": {"type": "string"}},
        "contributors": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["obs_msg_id", "channel_id", "payload_type"],
                "properties": {
                    "obs_msg_id": {"type": "string"},
                    "channel_id": {"type": "string"},
                    "payload_type": {"type": "string"},
                    "weight_applied": {"type": "number"},
                    "quality_scalar": {"type": "number"},
                    "ts_global_ms": {"type": "integer"},
                },
            },
        },
        "tag_ids_observed": {
            "type": "array",
            "items": {"type": "string"},
            "description": "NON-AUTHORITATIVE list; never a legal count",
        },
        "qualitative_flags": {"type": "array", "items": {"type": "string"}},
        "sync_class": {"type": "string"},
        "fusion_policy_id": {"type": "string"},
        "severity_hint": {
            "type": "string",
            "enum": ["OBSERVATION", "ADVISORY", "WARNING", "CRITICAL", "NONE"],
        },
        "human_labelable_summary": {"type": "string"},
        "sig": {"type": "string"},
    },
    "additionalProperties": True,
}

_device_validator = Draft202012Validator(DEVICE_EVENT_SCHEMA)
_fus_validator = Draft202012Validator(FUS_EVIDENCE_SCHEMA)


def _err_messages(validator: Draft202012Validator, doc: Dict[str, Any]) -> list[str]:
    errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.absolute_path))
    return [
        f"{'.'.join(str(p) for p in e.absolute_path) or '$'}: {e.message}" for e in errors
    ]


def validate_device_event(doc: Dict[str, Any]) -> Tuple[bool, list[str]]:
    """Validate device event schema + doctrine. Returns (ok, errors)."""
    msgs = _err_messages(_device_validator, doc)
    msgs.extend(find_forbidden_fields(doc))
    return (len(msgs) == 0, msgs)


def validate_fus_evidence(doc: Dict[str, Any]) -> Tuple[bool, list[str]]:
    msgs = _err_messages(_fus_validator, doc)
    msgs.extend(find_forbidden_fields(doc))
    return (len(msgs) == 0, msgs)


def require_valid_device_event(doc: Dict[str, Any]) -> None:
    ok, msgs = validate_device_event(doc)
    if not ok:
        raise ValueError("invalid device event: " + "; ".join(msgs))
    assert_no_forbidden_fields(doc, context="device_event")


def require_valid_fus_evidence(doc: Dict[str, Any]) -> None:
    ok, msgs = validate_fus_evidence(doc)
    if not ok:
        raise ValueError("invalid fus evidence: " + "; ".join(msgs))
    assert_no_forbidden_fields(doc, context="fus_evidence")
