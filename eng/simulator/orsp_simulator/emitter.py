"""Emit ICD device events from scenarios; keep GT separate."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from orsp_event.builder import build_device_event
from orsp_event.schemas import require_valid_device_event

from .scenarios import Scenario, get_scenario


def emit_scenario(
    scenario: Scenario,
    *,
    base_ts_global_ms: Optional[int] = None,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Return (device_events, ground_truth_records).

    ground_truth_records are engineering-only and must not be fed to clinical SUT APIs
    as authority counts.
    """
    import time

    base = base_ts_global_ms if base_ts_global_ms is not None else int(time.time() * 1000)
    events: List[Dict[str, Any]] = []
    seq_by_device: Dict[str, int] = {}

    # stable mono base
    mono0 = time.monotonic_ns()

    for step in scenario.observations:
        dev = step["device_id"]
        seq = seq_by_device.get(dev, 0)
        seq_by_device[dev] = seq + 1
        t_ms = int(step["t_ms"])
        evt = build_device_event(
            step["payload_type"],
            step["payload"],
            device_id=dev,
            seq=seq,
            qos=step.get("qos", "Q2"),
            appliance_type=step.get("appliance_type", "SWC"),
            case_id=scenario.case_id,
            ts_global_ms=base + t_ms,
            ts_device_mono_ns=mono0 + t_ms * 1_000_000,
            eng_sim_source=True,
            sync_class="NOMINAL",
        )
        require_valid_device_event(evt)
        events.append(evt)

    gt_records = []
    for g in scenario.ground_truth:
        rec = asdict(g)
        rec["case_id"] = scenario.case_id
        rec["scenario_id"] = scenario.scenario_id
        rec["label"] = "ENGINEERING_GROUND_TRUTH_NOT_CLINICAL_COUNT"
        gt_records.append(rec)

    return events, gt_records


def write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, separators=(",", ":"), sort_keys=True))
            f.write("\n")


def run_emit(
    scenario_name: str,
    out_events: Path,
    out_gt: Optional[Path] = None,
) -> Dict[str, Any]:
    scn = get_scenario(scenario_name)
    events, gt = emit_scenario(scn)
    write_jsonl(out_events, events)
    gt_path = out_gt or out_events.with_suffix(".gt.jsonl")
    write_jsonl(gt_path, gt)
    return {
        "scenario_id": scn.scenario_id,
        "n_events": len(events),
        "n_gt_acts": len(gt),
        "events_path": str(out_events),
        "gt_path": str(gt_path),
        "warning": "GT is engineering-only; never clinical legal count",
    }
