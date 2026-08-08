"""Hospital integration boundary — synthetic fixtures only.

Rejects count-like FHIR/HL7 payloads per NOCOUNT doctrine.
Not a real hospital system.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from orsp_event.forbidden import FORBIDDEN_FIELD_NAMES, find_forbidden_fields


class IntegrationReject(Exception):
    def __init__(self, reason: str, violations: List[str]):
        super().__init__(reason)
        self.reason = reason
        self.violations = violations


@dataclass
class IntegrationBoundary:
    room_id: str = "OR-ENG-1"
    rejects: List[Dict[str, Any]] = field(default_factory=list)

    def ingest_case_context(self, ctx: Dict[str, Any]) -> Dict[str, Any]:
        """Accept minimized synthetic case context."""
        if find_forbidden_fields(ctx):
            raise IntegrationReject("forbidden in context", find_forbidden_fields(ctx))
        out = {
            "case_id": ctx.get("case_id") or "case-synth",
            "encounter_external_id": ctx.get("encounter_external_id"),
            "procedure_code": ctx.get("procedure_code"),
            "laterality": ctx.get("laterality"),
            "stale": bool(ctx.get("stale", False)),
            "room_id": self.room_id,
            "label": "SYNTHETIC_ENG_CONTEXT_NOT_PHI",
        }
        return out

    def validate_outbound_observation(self, resource: Dict[str, Any]) -> None:
        """Reject FHIR-like Observation that smuggles legal counts."""
        violations: List[str] = []
        violations.extend(find_forbidden_fields(resource))
        # FHIR Quantity count-of-record patterns
        code = str(resource.get("code", "")).lower()
        if "sponge" in code and resource.get("valueInteger") is not None:
            violations.append("fhir_valueInteger_sponge_count")
        if resource.get("valueQuantity", {}).get("code") in {"sponge", "count"}:
            violations.append("fhir_valueQuantity_count_code")
        text = json_dumps_lower(resource)
        for phrase in ("legal count", "sponges remaining", "safe to close"):
            if phrase in text:
                violations.append(f"phrase:{phrase}")
        # HL7 OBX-ish
        if resource.get("obx_value_type") == "NM" and "count" in str(resource.get("obx_name", "")).lower():
            violations.append("hl7_obx_numeric_count")
        if violations:
            self.rejects.append({"resource": resource, "violations": violations})
            raise IntegrationReject("NOCOUNT integration reject", violations)


def json_dumps_lower(obj: Any) -> str:
    import json

    return json.dumps(obj).lower()
