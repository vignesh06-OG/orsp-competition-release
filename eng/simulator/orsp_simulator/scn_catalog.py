"""SCN-01..SCN-30 catalog — maps to world/lab packs with GT isolation.

Each entry is engineering-reproducible via scenario_id + seed + pack.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from .lab import FAULT_PACKS, lab_emit, run_world_scenario
from .world import FaultState

# Canonical catalog from ORSP-SIM-001 intent
SCN_CATALOG: Dict[str, Dict[str, Any]] = {
    "SCN-01": {"desc": "Item introduction & tray place", "pack": "nominal", "n": 1},
    "SCN-02": {"desc": "Item movement multi-zone (eng approx as multi dispose)", "pack": "nominal", "n": 3},
    "SCN-03": {"desc": "Nominal disposal tagged", "pack": "nominal", "n": 1},
    "SCN-04": {"desc": "Rapid 30 disposals", "pack": "rapid_burst", "n": 30},
    "SCN-05": {"desc": "Emergency additions rate", "pack": "rapid_burst", "n": 10, "extra": {"emergency": True}},
    "SCN-06": {"desc": "Clumped bloody sponges", "pack": "clumped_soil", "n": 1},
    "SCN-07": {"desc": "RFID dropout", "pack": "rfid_unavailable", "n": 1},
    "SCN-08": {"desc": "IR dropout", "pack": "ir_unavailable", "n": 1},
    "SCN-09": {"desc": "Cam/mic dropout", "pack": "camera_unavailable", "n": 1},
    "SCN-10": {"desc": "RFID vs mass disagreement path", "pack": "nominal", "n": 1, "extra": {"strip_mass": True}},
    "SCN-11": {"desc": "RFID multipath ghosts", "pack": "rfid_ghost", "n": 1},
    "SCN-12": {"desc": "Load drift ramp", "pack": "load_drift", "n": 1},
    "SCN-13": {"desc": "IR false triggers", "pack": "ir_false_trigger", "n": 1},
    "SCN-14": {"desc": "Camera occlusion", "pack": "camera_occluded", "n": 1},
    "SCN-15": {"desc": "Mic unavailable", "pack": "mic_unavailable", "n": 1},
    "SCN-16": {"desc": "Time-sync degradation", "pack": "sync_degraded", "n": 1},
    "SCN-17": {"desc": "Handover conflict (workflow flag)", "pack": "nominal", "n": 1, "extra": {"handover_conflict": True}},
    "SCN-18": {"desc": "Protocol drift timeout skip (flag)", "pack": "nominal", "n": 1, "extra": {"protocol_skip": True}},
    "SCN-19": {"desc": "Network outage island", "pack": "network_down", "n": 1},
    "SCN-20": {"desc": "Power brownout flag via spoof pack companion", "pack": "nominal", "n": 1, "extra": {"brownout": True}},
    "SCN-21": {"desc": "Cyber tamper unsigned", "pack": "spoof", "n": 1},
    "SCN-22": {"desc": "Replay marker scenario", "pack": "nominal", "n": 1, "extra": {"replay": True}},
    "SCN-23": {"desc": "SWC bypass", "pack": "bypass", "n": 1},
    "SCN-24": {"desc": "Simultaneous multi activity", "pack": "nominal", "n": 5},
    "SCN-25": {"desc": "Shift change during emergency flag", "pack": "nominal", "n": 1, "extra": {"emergency": True, "handover_conflict": True}},
    "SCN-26": {"desc": "PTP loss during burst", "pack": "sync_lost", "n": 5},
    "SCN-27": {"desc": "Spoof high-rate", "pack": "spoof", "n": 10},
    "SCN-28": {"desc": "Clock step backward", "pack": "clock_rollback", "n": 1},
    "SCN-29": {"desc": "Liner missing (eng flag only)", "pack": "nominal", "n": 1, "extra": {"liner_missing": True}},
    "SCN-30": {"desc": "Post-emergency re-entry gap flag", "pack": "nominal", "n": 1, "extra": {"emergency_clear_gap": True}},
}


def run_scn(
    scn_id: str, *, seed: int = 1
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], Dict[str, Any]]:
    if scn_id not in SCN_CATALOG:
        raise KeyError(f"unknown {scn_id}")
    meta_def = SCN_CATALOG[scn_id]
    pack = meta_def["pack"]
    n = int(meta_def.get("n", 1))
    extra = dict(meta_def.get("extra") or {})

    if pack == "rapid_burst" or n >= 30:
        events, gt, meta = lab_emit("rapid_burst", seed=seed)
    else:
        events, gt, meta = lab_emit(pack, seed=seed, n_items=n)

    if extra.get("strip_mass"):
        events = [e for e in events if e.get("payload_type") != "OBS_MASS_DELTA"]

    meta = {
        **meta,
        "scenario_id": scn_id,
        "description": meta_def["desc"],
        "seed": seed,
        "extra_flags": extra,
        "expected_eng_notes": _expected(scn_id),
    }
    return events, gt, meta


def _expected(scn_id: str) -> str:
    return {
        "SCN-03": "multi-modal FUS possible",
        "SCN-04": "high OBS volume",
        "SCN-07": "FUS without RFID contributor",
        "SCN-11": "multipath flags / conflict",
        "SCN-16": "sync degraded caps",
        "SCN-19": "empty OBS if network_down",
        "SCN-21": "spoof sig markers",
        "SCN-23": "GT_BYPASS no throat",
        "SCN-26": "sync LOST kappa cap",
        "SCN-28": "clock rollback degraded",
    }.get(scn_id, "see VPM mapping")


def list_scn() -> List[str]:
    return sorted(SCN_CATALOG.keys(), key=lambda x: int(x.split("-")[1]))
