"""Case / safety state machine — deterministic bench model.

Fail-open care: never sets physical_lockout.
Fail-closed integrity: integrity_fault blocks trusted export seal path.
P0 hazards never silenced in emergency.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Set


class SafetyError(Exception):
    pass


class Phase(str, Enum):
    IDLE = "IDLE"
    LIVE = "LIVE"
    EMERGENCY = "EMERGENCY"
    HANDOVER = "HANDOVER"
    CLOSING = "CLOSING"
    SEALED = "SEALED"


@dataclass
class Advisory:
    id: str
    severity: str  # OBSERVATION ADVISORY WARNING CRITICAL P0
    text: str
    suppressible: bool = True


@dataclass
class CaseSafetyState:
    case_id: str
    phase: Phase = Phase.IDLE
    emergency: bool = False
    degraded_flags: Set[str] = field(default_factory=set)
    open_conflicts: List[str] = field(default_factory=list)
    p0_hazards: List[Advisory] = field(default_factory=list)
    soft_advisories: List[Advisory] = field(default_factory=list)
    soft_suppressed: bool = False
    reentry_warnings: List[str] = field(default_factory=list)
    physical_lockout: bool = False  # MUST remain False (fail-open)
    integrity_ok: bool = True
    ai_offline: bool = False
    history: List[Dict[str, Any]] = field(default_factory=list)

    def _hist(self, action: str, **kwargs: Any) -> None:
        self.history.append({"action": action, **kwargs, "phase": self.phase.value})

    def start_live(self) -> None:
        if self.phase not in {Phase.IDLE, Phase.LIVE}:
            raise SafetyError(f"cannot start_live from {self.phase}")
        self.phase = Phase.LIVE
        self.physical_lockout = False
        self._hist("start_live")

    def raise_p0(self, adv: Advisory) -> None:
        adv.severity = "P0"
        adv.suppressible = False
        self.p0_hazards.append(adv)
        self._hist("raise_p0", id=adv.id)

    def raise_soft(self, adv: Advisory) -> None:
        self.soft_advisories.append(adv)
        self._hist("raise_soft", id=adv.id)

    def enter_emergency(self) -> None:
        self.emergency = True
        self.phase = Phase.EMERGENCY
        self.soft_suppressed = True
        self.physical_lockout = False
        self._hist("enter_emergency", soft_suppressed=True)

    def clear_emergency(self) -> None:
        if not self.emergency:
            raise SafetyError("not in emergency")
        self.emergency = False
        self.soft_suppressed = False
        self.phase = Phase.LIVE
        self.reentry_warnings = [
            "Re-enter count-process attestation per hospital policy (human).",
            "Review open conflicts before closing.",
            "Timeout re-check if configured.",
        ]
        # conflicts and p0 persist
        self._hist("clear_emergency", reentry=list(self.reentry_warnings))

    def visible_advisories(self) -> List[Advisory]:
        """P0 always visible; soft may be suppressed in emergency."""
        out = list(self.p0_hazards)
        if not (self.emergency and self.soft_suppressed):
            out.extend(self.soft_advisories)
        return out

    def set_degraded(self, flag: str) -> None:
        self.degraded_flags.add(flag)
        self._hist("degraded", flag=flag)

    def add_conflict(self, code: str) -> None:
        if code not in self.open_conflicts:
            self.open_conflicts.append(code)
        self._hist("conflict", code=code)

    def begin_handover(self) -> None:
        prev = self.phase
        self.phase = Phase.HANDOVER
        self._hist("handover_begin", prev=prev.value)

    def end_handover(self) -> None:
        self.phase = Phase.EMERGENCY if self.emergency else Phase.LIVE
        self._hist("handover_end")

    def assert_fail_open(self) -> None:
        if self.physical_lockout:
            raise SafetyError("FAIL-OPEN VIOLATION: physical_lockout true")

    def snapshot(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id,
            "phase": self.phase.value,
            "emergency": self.emergency,
            "degraded_flags": sorted(self.degraded_flags),
            "open_conflicts": list(self.open_conflicts),
            "p0": [a.id for a in self.p0_hazards],
            "visible": [a.id for a in self.visible_advisories()],
            "soft_suppressed": self.soft_suppressed,
            "reentry_warnings": list(self.reentry_warnings),
            "physical_lockout": self.physical_lockout,
            "ai_offline": self.ai_offline,
            "integrity_ok": self.integrity_ok,
            "eng_label": "BENCH_SAFETY_SM_NOT_CLINICAL",
        }
