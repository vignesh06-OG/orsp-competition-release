"""ORSP event contracts — Phase 1 engineering scaffold.

Bench / engineering use only. Not for patient care.
"""

from .forbidden import (
    FORBIDDEN_FIELD_NAMES,
    FORBIDDEN_SUBSTRINGS_IN_VALUES,
    find_forbidden_fields,
    assert_no_forbidden_fields,
)
from .schemas import (
    DEVICE_EVENT_SCHEMA,
    FUS_EVIDENCE_SCHEMA,
    validate_device_event,
    validate_fus_evidence,
)
from .builder import build_device_event, build_envelope

__all__ = [
    "FORBIDDEN_FIELD_NAMES",
    "FORBIDDEN_SUBSTRINGS_IN_VALUES",
    "find_forbidden_fields",
    "assert_no_forbidden_fields",
    "DEVICE_EVENT_SCHEMA",
    "FUS_EVIDENCE_SCHEMA",
    "validate_device_event",
    "validate_fus_evidence",
    "build_device_event",
    "build_envelope",
]

__version__ = "0.1.0"
