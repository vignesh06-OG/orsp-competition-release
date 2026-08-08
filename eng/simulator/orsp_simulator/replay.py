"""Deterministic replay package — scenario_id + seed + versions."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from orsp_fusion.engine import FusionEngine

from .scn_catalog import run_scn


def _fingerprint(objs: List[Dict[str, Any]]) -> str:
    raw = json.dumps(objs, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def run_replayable(
    scenario_id: str,
    seed: int,
    *,
    software_version: str = "orsp-eng-0.3.0",
    fusion_policy_id: str = "fusion_policy_v0",
) -> Dict[str, Any]:
    events, gt, meta = run_scn(scenario_id, seed=seed)
    # normalize timestamps for determinism of structural fingerprint:
    # use relative seq only in fingerprint of payload_types
    struct = [
        {
            "seq": e.get("seq"),
            "payload_type": e.get("payload_type"),
            "payload": e.get("payload"),
            "sync_class": e.get("sync_class"),
            "sig": e.get("sig"),
        }
        for e in events
    ]
    fus = FusionEngine().fuse_obs_stream(events)
    fus_struct = [
        {
            "band": f.get("confidence_band"),
            "kappa": f.get("confidence_kappa"),
            "decision": f.get("decision_class"),
            "conflict": f.get("conflict_state"),
            "codes": f.get("conflict_codes"),
            "contrib": [c["payload_type"] for c in f.get("contributors", [])],
            "flags": f.get("qualitative_flags"),
        }
        for f in fus
    ]
    pkg = {
        "scenario_id": scenario_id,
        "seed": seed,
        "software_version": software_version,
        "fusion_policy_id": fusion_policy_id,
        "meta": meta,
        "n_obs": len(events),
        "n_gt": len(gt),
        "n_fus": len(fus),
        "obs_fingerprint": _fingerprint(struct),
        "fus_fingerprint": _fingerprint(fus_struct),
        "gt_acts": [g.get("act_type") for g in gt],
        "label": "ENGINEERING_REPLAY_PACKAGE_NOT_CLINICAL",
    }
    return pkg


def assert_deterministic(scenario_id: str, seed: int = 7) -> bool:
    a = run_replayable(scenario_id, seed)
    b = run_replayable(scenario_id, seed)
    return (
        a["obs_fingerprint"] == b["obs_fingerprint"]
        and a["fus_fingerprint"] == b["fus_fingerprint"]
    )


def export_replay(path: Path, scenario_id: str, seed: int) -> Path:
    pkg = run_replayable(scenario_id, seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(pkg, indent=2, sort_keys=True), encoding="utf-8")
    return path
