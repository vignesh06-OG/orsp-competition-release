"""Minimal scenario definitions for Phase-1 emitter.

SCN IDs align with ORSP-SIM-001 naming where applicable.
Ground truth is returned separately from ICD observations.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence


@dataclass
class GroundTruthAct:
    """Engineering-only truth. Never an ICD clinical count field."""

    act_type: str
    t_ms: int
    eng_item_ids: List[str] = field(default_factory=list)
    notes: str = ""


@dataclass
class Scenario:
    scenario_id: str
    description: str
    seed: int
    case_id: str
    # sequence of (t_ms offset, payload_type, payload, qos, appliance)
    observations: Sequence[Dict[str, Any]]
    ground_truth: Sequence[GroundTruthAct]


def scn03_nominal_disposal() -> Scenario:
    """Tagged soft-good disposal with IR + impulse + RFID + bag mass."""
    case_id = "case-eng-scn03"
    obs: List[Dict[str, Any]] = [
        {
            "t_ms": 0,
            "payload_type": "OBS_IR_PASSAGE",
            "qos": "Q1",
            "appliance_type": "SWC",
            "device_id": "sim-swc-001",
            "payload": {
                "direction": "IN",
                "dt_beams_ms": 12.5,
                "beam_quality": "OK",
            },
        },
        {
            "t_ms": 5,
            "payload_type": "OBS_IMPULSE",
            "qos": "Q1",
            "appliance_type": "SWC",
            "device_id": "sim-swc-001",
            "payload": {"peak": 4.2, "duration_ms": 18},
        },
        {
            "t_ms": 8,
            "payload_type": "OBS_RFID_TAG",
            "qos": "Q2",
            "appliance_type": "SWC",
            "device_id": "sim-swc-001",
            "payload": {
                "tag_id": "tag-sponge-aa11",
                "antenna_id": "uhf-tunnel-a",
                "zone_id": "SCP-SWC-THROAT",
                "rssi_dbm": -47.0,
                "flags": [],
            },
        },
        {
            "t_ms": 40,
            "payload_type": "OBS_MIC_EVENT",
            "qos": "Q3",
            "appliance_type": "SWC",
            "device_id": "sim-swc-001",
            "payload": {"signature_ref": "flap-click-v1", "energy": 0.62},
        },
        {
            "t_ms": 120,
            "payload_type": "OBS_MASS_DELTA",
            "qos": "Q2",
            "appliance_type": "SWC",
            "device_id": "sim-swc-001",
            "payload": {
                "array_id": "bag-scale",
                "delta_g": 22.0,
                "window_ms": 200,
                "tare_id": "tare-1",
                "flags": [],
            },
        },
    ]
    return Scenario(
        scenario_id="scn03_nominal_disposal",
        description="Nominal multi-modal disposal passage (eng)",
        seed=3,
        case_id=case_id,
        observations=obs,
        ground_truth=[
            GroundTruthAct(
                act_type="GT_DISPOSE_PASS",
                t_ms=0,
                eng_item_ids=["eng-item-001"],
                notes="single tagged soft good — ENGINEERING TRUTH ONLY",
            )
        ],
    )


def scn04_rapid_disposals(n: int = 30, span_ms: int = 60000) -> Scenario:
    """Rapid N passages for stress (observations only; GT lists N acts)."""
    case_id = "case-eng-scn04"
    obs: List[Dict[str, Any]] = []
    gt: List[GroundTruthAct] = []
    if n < 1:
        n = 1
    step = max(span_ms // n, 1)
    for i in range(n):
        t = i * step
        tag = f"tag-sponge-{i:04d}"
        obs.append(
            {
                "t_ms": t,
                "payload_type": "OBS_IR_PASSAGE",
                "qos": "Q1",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "payload": {
                    "direction": "IN",
                    "dt_beams_ms": 10.0 + (i % 5),
                    "beam_quality": "OK",
                },
            }
        )
        obs.append(
            {
                "t_ms": t + 3,
                "payload_type": "OBS_IMPULSE",
                "qos": "Q1",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "payload": {"peak": 3.0 + (i % 7) * 0.1, "duration_ms": 15},
            }
        )
        obs.append(
            {
                "t_ms": t + 6,
                "payload_type": "OBS_RFID_TAG",
                "qos": "Q2",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "payload": {
                    "tag_id": tag,
                    "antenna_id": "uhf-tunnel-a",
                    "zone_id": "SCP-SWC-THROAT",
                    "rssi_dbm": -50.0,
                    "flags": [],
                },
            }
        )
        gt.append(
            GroundTruthAct(
                act_type="GT_DISPOSE_PASS",
                t_ms=t,
                eng_item_ids=[f"eng-item-{i:04d}"],
                notes="ENGINEERING TRUTH ONLY — not clinical count",
            )
        )
    return Scenario(
        scenario_id="scn04_rapid_disposals",
        description=f"{n} rapid disposals over ~{span_ms}ms (eng stress)",
        seed=4,
        case_id=case_id,
        observations=obs,
        ground_truth=gt,
    )


def scn_ir_only_false_potential() -> Scenario:
    """IR-only chatter — should not become HIGH fusion later."""
    return Scenario(
        scenario_id="scn_ir_only",
        description="IR passage without secondary support",
        seed=5,
        case_id="case-eng-ir-only",
        observations=[
            {
                "t_ms": 0,
                "payload_type": "OBS_IR_PASSAGE",
                "qos": "Q2",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "payload": {
                    "direction": "UNKNOWN",
                    "dt_beams_ms": 2.0,
                    "beam_quality": "OK",
                },
            }
        ],
        ground_truth=[
            GroundTruthAct(
                act_type="GT_FALSE_OR_NOISE",
                t_ms=0,
                eng_item_ids=[],
                notes="hand wave / noise — ENGINEERING TRUTH ONLY",
            )
        ],
    )


SCENARIOS = {
    "scn03_nominal_disposal": scn03_nominal_disposal,
    "scn04_rapid_disposals": lambda: scn04_rapid_disposals(30, 60000),
    "scn_ir_only": scn_ir_only_false_potential,
}


def get_scenario(name: str) -> Scenario:
    if name not in SCENARIOS:
        known = ", ".join(sorted(SCENARIOS))
        raise KeyError(f"unknown scenario {name!r}. known: {known}")
    return SCENARIOS[name]()
