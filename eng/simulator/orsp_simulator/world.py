"""Deterministic engineering world model + sensor physics.

GROUND TRUTH stays internal. OBS are generated from world state.
Fusion must never import this module's GT as authority.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set


def _rng(seed: int, salt: str) -> float:
    """Deterministic 0..1 from seed+salt."""
    h = hashlib.sha256(f"{seed}:{salt}".encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF


@dataclass
class WorldItem:
    eng_id: str
    tagged: bool = True
    tag_id: str = ""
    mass_g: float = 20.0
    orientation_ok: bool = True
    soil: float = 0.0  # 0 clean .. 1 heavy soil


@dataclass
class FaultState:
    """Fault injection — alters physics, not UI badges alone."""

    rfid_unavailable: bool = False
    rfid_ghost: bool = False
    rfid_multipath: bool = False
    rfid_collision: bool = False
    ir_unavailable: bool = False
    ir_false_trigger: bool = False
    load_drift_g_per_s: float = 0.0
    mass_hand_disturb_g: float = 0.0
    camera_unavailable: bool = False
    camera_occluded: bool = False
    mic_unavailable: bool = False
    imu_stuck: bool = False
    sync_class: str = "NOMINAL"  # HARD NOMINAL SOFT DEGRADED LOST
    clock_rollback_ms: int = 0
    network_down: bool = False
    power_brownout: bool = False
    spoof_unsigned: bool = False
    bypass_dispose: bool = False  # mass into bag without throat


@dataclass
class WorldState:
    seed: int
    case_id: str
    t_ms: int = 0
    items: Dict[str, WorldItem] = field(default_factory=dict)
    bag_mass_g: float = 0.0
    faults: FaultState = field(default_factory=FaultState)
    gt_log: List[Dict[str, Any]] = field(default_factory=list)

    def log_gt(self, act_type: str, **kwargs: Any) -> None:
        rec = {
            "act_type": act_type,
            "t_ms": self.t_ms,
            "case_id": self.case_id,
            "label": "ENGINEERING_GROUND_TRUTH_NOT_CLINICAL_COUNT",
            **kwargs,
        }
        self.gt_log.append(rec)


class SensorPhysics:
    """Generate OBS payloads from world + faults."""

    def __init__(self, world: WorldState):
        self.w = world

    def dispose_item(self, item: WorldItem) -> List[Dict[str, Any]]:
        """Return list of OBS step dicts (not full envelopes) at current t."""
        steps: List[Dict[str, Any]] = []
        t = self.w.t_ms
        f = self.w.faults

        if f.bypass_dispose:
            # physical bypass: bag mass only
            self.w.bag_mass_g += item.mass_g
            self.w.log_gt(
                "GT_BYPASS_DISPOSE",
                eng_item_ids=[item.eng_id],
                notes="ENGINEERING — bypass around chute",
            )
            steps.append(
                {
                    "t_ms": t + 50,
                    "payload_type": "OBS_MASS_DELTA",
                    "qos": "Q2",
                    "appliance_type": "SWC",
                    "device_id": "sim-swc-001",
                    "sync_class": f.sync_class,
                    "payload": {
                        "array_id": "bag-scale",
                        "delta_g": item.mass_g + f.mass_hand_disturb_g,
                        "window_ms": 200,
                        "tare_id": "tare-1",
                        "flags": ["drift_high"] if f.load_drift_g_per_s else [],
                    },
                }
            )
            return steps

        self.w.log_gt(
            "GT_DISPOSE_PASS",
            eng_item_ids=[item.eng_id],
            notes="ENGINEERING TRUTH ONLY — not clinical count",
        )

        # IR
        if f.ir_false_trigger and not f.ir_unavailable:
            steps.append(
                {
                    "t_ms": t - 5,
                    "payload_type": "OBS_IR_PASSAGE",
                    "qos": "Q2",
                    "appliance_type": "SWC",
                    "device_id": "sim-swc-001",
                    "sync_class": f.sync_class,
                    "payload": {
                        "direction": "UNKNOWN",
                        "dt_beams_ms": 1.0,
                        "beam_quality": "OK",
                    },
                }
            )
        if not f.ir_unavailable:
            steps.append(
                {
                    "t_ms": t,
                    "payload_type": "OBS_IR_PASSAGE",
                    "qos": "Q1",
                    "appliance_type": "SWC",
                    "device_id": "sim-swc-001",
                    "sync_class": f.sync_class,
                    "payload": {
                        "direction": "IN",
                        "dt_beams_ms": 11.0 + _rng(self.w.seed, f"ir{item.eng_id}") * 4,
                        "beam_quality": "OK",
                    },
                }
            )

        # Impulse
        steps.append(
            {
                "t_ms": t + 4,
                "payload_type": "OBS_IMPULSE",
                "qos": "Q1",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "sync_class": f.sync_class,
                "payload": {
                    "peak": 3.5 + item.mass_g / 20.0,
                    "duration_ms": 16,
                },
            }
        )

        # RFID
        if not f.rfid_unavailable and item.tagged:
            flags: List[str] = []
            if f.rfid_multipath or not item.orientation_ok:
                flags.append("multipath_suspect")
            if f.rfid_collision:
                flags.append("collision_window")
            read_ok = item.orientation_ok or _rng(self.w.seed, item.eng_id) > 0.3
            if read_ok or f.rfid_ghost:
                tag = item.tag_id or f"tag-{item.eng_id}"
                if f.rfid_ghost:
                    tag = f"ghost-{tag}"
                    flags.append("multipath_suspect")
                steps.append(
                    {
                        "t_ms": t + 7,
                        "payload_type": "OBS_RFID_TAG",
                        "qos": "Q2",
                        "appliance_type": "SWC",
                        "device_id": "sim-swc-001",
                        "sync_class": f.sync_class,
                        "payload": {
                            "tag_id": tag,
                            "antenna_id": "uhf-tunnel-a",
                            "zone_id": "SCP-SWC-THROAT",
                            "rssi_dbm": -48.0 if not flags else -62.0,
                            "flags": flags,
                        },
                    }
                )

        # Camera
        if not f.camera_unavailable:
            conf = 0.1 if f.camera_occluded or item.soil > 0.6 else 0.8
            steps.append(
                {
                    "t_ms": t + 9,
                    "payload_type": "OBS_CAM_FEATURES",
                    "qos": "Q3",
                    "appliance_type": "SWC",
                    "device_id": "sim-swc-001",
                    "sync_class": f.sync_class,
                    "payload": {
                        "confidence": conf,
                        "occluded": f.camera_occluded,
                        "feature_ref": "pass-blob-v1",
                    },
                }
            )

        # Mic
        if not f.mic_unavailable:
            steps.append(
                {
                    "t_ms": t + 10,
                    "payload_type": "OBS_MIC_EVENT",
                    "qos": "Q3",
                    "appliance_type": "SWC",
                    "device_id": "sim-swc-001",
                    "sync_class": f.sync_class,
                    "payload": {"signature_ref": "flap-click-v1", "energy": 0.55},
                }
            )

        # Bag mass
        drift = f.load_drift_g_per_s * (t / 1000.0)
        self.w.bag_mass_g += item.mass_g
        steps.append(
            {
                "t_ms": t + 80,
                "payload_type": "OBS_MASS_DELTA",
                "qos": "Q2",
                "appliance_type": "SWC",
                "device_id": "sim-swc-001",
                "sync_class": f.sync_class,
                "payload": {
                    "array_id": "bag-scale",
                    "delta_g": item.mass_g + drift + f.mass_hand_disturb_g,
                    "window_ms": 200,
                    "tare_id": "tare-1",
                    "flags": ["drift_high"] if f.load_drift_g_per_s > 0 else [],
                },
            }
        )

        if f.clock_rollback_ms:
            for s in steps:
                s["t_ms"] = s["t_ms"] - f.clock_rollback_ms
                s["sync_class"] = "DEGRADED"

        if f.spoof_unsigned:
            for s in steps:
                s["force_sig"] = "spoof-bad"

        return steps
