"""Scenario laboratory — deterministic scenario + fault packs for demos/ADV."""

from __future__ import annotations

from dataclasses import replace
from typing import Any, Callable, Dict, List, Optional, Tuple

from orsp_event.builder import build_device_event
from orsp_event.schemas import require_valid_device_event

from .scenarios import Scenario, GroundTruthAct, SCENARIOS, get_scenario
from .world import FaultState, SensorPhysics, WorldItem, WorldState


def _envelope_steps(
    steps: List[Dict[str, Any]], case_id: str, base_ts: int, mono0: int
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    import time

    events: List[Dict[str, Any]] = []
    seq = 0
    mono0 = mono0 or time.monotonic_ns()
    for step in sorted(steps, key=lambda s: s["t_ms"]):
        if step.get("_skip"):
            continue
        kwargs = {}
        if step.get("sync_class"):
            kwargs["sync_class"] = step["sync_class"]
        sig = step.get("force_sig", "eng-unsigned")
        # clock_rollback may yield negative relative t_ms — keep mono non-negative for schema
        rel = int(step["t_ms"])
        mono_ns = mono0 + rel * 1_000_000
        if mono_ns < 0:
            mono_ns = mono0 + abs(rel) * 1_000_000
        # global time may go backwards to express rollback (allowed as int)
        evt = build_device_event(
            step["payload_type"],
            step["payload"],
            device_id=step.get("device_id", "sim-swc-001"),
            seq=seq,
            qos=step.get("qos", "Q2"),
            appliance_type=step.get("appliance_type", "SWC"),
            case_id=case_id,
            ts_global_ms=base_ts + rel,
            ts_device_mono_ns=mono_ns,
            eng_sim_source=True,
            sig=sig,
            **kwargs,
        )
        # spoof: invalid sig still schema-ok; cyber layer rejects later
        if sig != "spoof-bad":
            require_valid_device_event(evt)
        else:
            # still must pass schema+nocount for transport; cyber flags separately
            from orsp_event.schemas import validate_device_event

            ok, _ = validate_device_event(evt)
            if not ok:
                raise ValueError("spoof event failed schema")
        events.append(evt)
        seq += 1
    return events, []


def run_world_scenario(
    name: str,
    *,
    faults: Optional[FaultState] = None,
    seed: int = 1,
    n_items: int = 1,
    soil: float = 0.0,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], Dict[str, Any]]:
    """Build OBS+GT from world physics for named lab scenarios."""
    import time

    faults = faults or FaultState()
    case_id = f"case-lab-{name}"
    w = WorldState(seed=seed, case_id=case_id, faults=faults)
    phys = SensorPhysics(w)
    steps: List[Dict[str, Any]] = []

    for i in range(n_items):
        w.t_ms = i * 500
        item = WorldItem(
            eng_id=f"item-{i:04d}",
            tagged=True,
            tag_id=f"tag-{i:04d}",
            mass_g=18.0 + i,
            orientation_ok=not faults.rfid_multipath,
            soil=soil,
        )
        w.items[item.eng_id] = item
        steps.extend(phys.dispose_item(item))

    base = int(time.time() * 1000)
    mono0 = time.monotonic_ns()
    events, _ = _envelope_steps(steps, case_id, base, mono0)
    if faults.network_down:
        # drop all but document GT still exists
        meta = {"network_down": True, "obs_dropped": len(events)}
        events = []
    else:
        meta = {"network_down": False}

    gt = list(w.gt_log)
    meta.update(
        {
            "scenario_lab": name,
            "seed": seed,
            "faults": faults.__dict__,
            "n_obs": len(events),
            "n_gt": len(gt),
            "label": "ENGINEERING_LAB_RUN",
        }
    )
    return events, gt, meta


# Named fault packs for ADV / demos
FAULT_PACKS: Dict[str, FaultState] = {
    "nominal": FaultState(),
    "rfid_unavailable": FaultState(rfid_unavailable=True),
    "rfid_ghost": FaultState(rfid_ghost=True, rfid_multipath=True),
    "rfid_collision": FaultState(rfid_collision=True),
    "ir_unavailable": FaultState(ir_unavailable=True),
    "ir_false_trigger": FaultState(ir_false_trigger=True),
    "load_drift": FaultState(load_drift_g_per_s=2.0),
    "camera_occluded": FaultState(camera_occluded=True),
    "camera_unavailable": FaultState(camera_unavailable=True),
    "mic_unavailable": FaultState(mic_unavailable=True),
    "sync_lost": FaultState(sync_class="LOST"),
    "sync_degraded": FaultState(sync_class="DEGRADED"),
    "clock_rollback": FaultState(clock_rollback_ms=3_600_000, sync_class="DEGRADED"),
    "network_down": FaultState(network_down=True),
    "spoof": FaultState(spoof_unsigned=True),
    "bypass": FaultState(bypass_dispose=True),
    "clumped_soil": FaultState(camera_occluded=True),
}


def lab_emit(pack_name: str, **kwargs: Any) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], Dict[str, Any]]:
    if pack_name == "rapid_burst":
        return run_world_scenario(
            "rapid_burst", faults=FaultState(), n_items=30, seed=kwargs.get("seed", 4)
        )
    if pack_name not in FAULT_PACKS:
        raise KeyError(f"unknown fault pack {pack_name}; known={sorted(FAULT_PACKS)}")
    soil = 0.9 if pack_name == "clumped_soil" else kwargs.pop("soil", 0.0)
    n = kwargs.pop("n_items", 1)
    return run_world_scenario(
        pack_name,
        faults=FAULT_PACKS[pack_name],
        n_items=n,
        soil=soil,
        seed=kwargs.get("seed", 1),
    )
