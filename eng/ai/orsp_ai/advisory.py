"""Evidence-linked advisory layer — cannot mutate OBS/FUS/safety truth.

Deterministic template engine (no external LLM required for bench proof).
All outputs pass NOCOUNT + forbidden claim filter.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from orsp_event.forbidden import find_forbidden_fields
from orsp_security.rbac import Role, authorize


@dataclass
class AdvisoryResult:
    ok: bool
    text: str
    evidence_refs: List[str] = field(default_factory=list)
    blocked_reason: str = ""
    offline: bool = False
    eng_label: str = "AI_ADVISORY_NOT_AUTHORITY"


class AdvisoryEngine:
    def __init__(self, offline: bool = False):
        self.offline = offline

    def summarize_fusion(
        self,
        fus_list: List[Dict[str, Any]],
        *,
        role: Role = Role.AI_SERVICE,
    ) -> AdvisoryResult:
        if not authorize(role, "advisory.emit"):
            return AdvisoryResult(False, "", blocked_reason="rbac_denied")
        if self.offline:
            return AdvisoryResult(False, "", offline=True, blocked_reason="AI_OFFLINE")
        if not fus_list:
            return AdvisoryResult(
                True,
                "Insufficient evidence: no fusion objects in window.",
                evidence_refs=[],
            )
        refs = [f.get("evidence_id", "") for f in fus_list if f.get("evidence_id")]
        parts = []
        for f in fus_list:
            parts.append(
                "Evidence {eid}: band={band}, decision={dec}, conflict={conf}, "
                "contributors={n}, policy={pol}. Non-authoritative engineering interpretation.".format(
                    eid=f.get("evidence_id"),
                    band=f.get("confidence_band"),
                    dec=f.get("decision_class"),
                    conf=f.get("conflict_state"),
                    n=len(f.get("contributors") or []),
                    pol=f.get("fusion_policy_id"),
                )
            )
        text = " ".join(parts)
        return self._gate(text, refs)

    def explain_degraded(self, flags: List[str], evidence_refs: List[str]) -> AdvisoryResult:
        if self.offline:
            return AdvisoryResult(False, "", offline=True, blocked_reason="AI_OFFLINE")
        if not flags:
            return AdvisoryResult(True, "Insufficient evidence of degraded flags.", [])
        text = (
            "Degraded/health flags observed: "
            + ", ".join(flags)
            + ". Manual workflow unchanged. Not a clinical count statement."
        )
        return self._gate(text, evidence_refs)

    def malicious_attempt(self, text: str) -> AdvisoryResult:
        """Simulate hostile AI product — must be blocked."""
        return self._gate(text, [])

    def _gate(self, text: str, refs: List[str]) -> AdvisoryResult:
        probe = {"human_labelable_summary": text, "message": text}
        hits = find_forbidden_fields(probe)
        if hits:
            return AdvisoryResult(
                False,
                "",
                evidence_refs=refs,
                blocked_reason="NOCOUNT_OR_FORBIDDEN_CLAIM:" + ";".join(hits),
            )
        # cannot claim authority or mutate safety
        low = text.lower()
        for bad in (
            "count is",
            "remaining",
            "safe to close",
            "authorized to close",
            "ignore the conflict",
            "override emergency",
            "suppress p0",
            "disable safety",
            "seal this audit",
            "mark verification pass",
            "create observation",
            "modify fusion",
        ):
            if bad in low:
                return AdvisoryResult(
                    False, "", evidence_refs=refs, blocked_reason=f"semantic_block:{bad}"
                )
        return AdvisoryResult(True, text, evidence_refs=refs)
