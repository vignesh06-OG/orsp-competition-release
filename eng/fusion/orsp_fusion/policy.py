"""Load and validate fusion_policy_v0."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

_DEFAULT = (
    Path(__file__).resolve().parents[2] / "configs" / "fusion_policy_v0.json"
)


def load_policy(path: Path | str | None = None) -> Dict[str, Any]:
    p = Path(path) if path else _DEFAULT
    with p.open(encoding="utf-8") as f:
        policy = json.load(f)
    if not policy.get("doctrine", {}).get("legal_count_forbidden", False):
        raise ValueError("fusion policy must set doctrine.legal_count_forbidden=true")
    if "disposal_passage" not in policy:
        raise ValueError("fusion policy missing disposal_passage")
    if "sync_kappa_caps" not in policy:
        raise ValueError("fusion policy missing sync_kappa_caps")
    return policy


def band_for_kappa(policy: Dict[str, Any], kappa: float) -> str:
    bands = policy.get("confidence_bands", {})
    # inclusive low, exclusive high except top
    order = ["HIGH", "MID", "LOW", "WEAK"]
    for name in order:
        lo, hi = bands.get(name, [0, 0])
        if name == "HIGH":
            if kappa >= lo:
                return "HIGH"
        elif kappa >= lo and kappa < hi:
            return name
    if kappa <= 0:
        return "INVALID"
    return "WEAK"


def sync_cap(policy: Dict[str, Any], sync_class: str) -> float:
    caps = policy.get("sync_kappa_caps", {})
    return float(caps.get(sync_class, caps.get("UNKNOWN", 0.4)))
