#!/usr/bin/env python3
"""Judge demonstration path — runs real pipeline, no scripted fake outcomes.

ENGINEERING / BENCH PROTOTYPE — NOT FOR CLINICAL USE
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# ensure packages importable when run as script
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "event"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "simulator"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fusion"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "audit"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "safety"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))

from orsp_audit.chain import AuditLog
from orsp_event.forbidden import find_forbidden_fields
from orsp_fusion.engine import FusionEngine
from orsp_safety.state_machine import Advisory, CaseSafetyState
from orsp_simulator.lab import lab_emit
from orsp_verification.runner import VerificationRunner

DEMOS = [
    ("DEMO1_NOMINAL", "nominal"),
    ("DEMO2_RFID_GHOST", "rfid_ghost"),
    ("DEMO3_IR_FAIL", "ir_unavailable"),
    ("DEMO4_SYNC_LOSS", "sync_lost"),
    ("DEMO5_BYPASS", "bypass"),
    ("DEMO6_RFID_DOWN", "rfid_unavailable"),
]


def run_demo(name: str, pack: str) -> dict:
    events, gt, meta = lab_emit(pack, seed=42)
    fus = FusionEngine().fuse_obs_stream(events)
    log = AuditLog(meta.get("case_id") or f"demo-{pack}")
    for e in events:
        log.append("OBS", e, msg_id=e.get("msg_id"), device_id=e.get("device_id", ""))
    for f in fus:
        log.append("FUS", f, msg_id=f.get("evidence_id"))
        assert not find_forbidden_fields(f)
    log.seal(actor="demo")
    export = log.export_bundle()
    return {
        "demo": name,
        "pack": pack,
        "n_obs": len(events),
        "n_gt": len(gt),
        "n_fus": len(fus),
        "fus_preview": [
            {
                "band": f.get("confidence_band"),
                "kappa": f.get("confidence_kappa"),
                "decision": f.get("decision_class"),
                "conflict": f.get("conflict_state"),
                "codes": f.get("conflict_codes"),
                "flags": f.get("qualitative_flags"),
                "contributors": [c["payload_type"] for c in f.get("contributors", [])],
                "summary": f.get("human_labelable_summary"),
            }
            for f in fus
        ],
        "audit_export_status": export.get("export_status"),
        "gt_acts": [g.get("act_type") for g in gt],
        "label": "ENGINEERING_DEMO_NOT_CLINICAL",
    }


def main() -> int:
    print("=" * 60)
    print("ORSP ENGINEERING DEMO PATH")
    print("NOT FOR CLINICAL USE · NOT A LEGAL COUNT SYSTEM")
    print("=" * 60)
    for name, pack in DEMOS:
        result = run_demo(name, pack)
        print(json.dumps(result, indent=2))
        print("-" * 40)

    # DEMO emergency + NOCOUNT attack + audit tamper
    st = CaseSafetyState("demo-em")
    st.start_live()
    st.raise_p0(Advisory("p0", "P0", "moisture", False))
    st.raise_soft(Advisory("soft", "ADVISORY", "soft", True))
    st.enter_emergency()
    print(
        json.dumps(
            {
                "demo": "DEMO_EMERGENCY",
                "visible": [a.id for a in st.visible_advisories()],
                "snapshot": st.snapshot(),
            },
            indent=2,
        )
    )
    st.clear_emergency()
    print(json.dumps({"reentry": st.reentry_warnings}, indent=2))

    attack = {"legal_count": 5, "human_labelable_summary": "all sponges accounted"}
    print(
        json.dumps(
            {
                "demo": "DEMO_NOCOUNT_ATTACK",
                "payload": attack,
                "violations": find_forbidden_fields(attack),
            },
            indent=2,
        )
    )

    print("\n=== VERIFICATION RUNNER (subset executed) ===")
    runner = VerificationRunner(Path("/tmp/orsp_demo_ver"))
    runner.run_all()
    s = runner.summary()
    print(json.dumps(s["counts"], indent=2))
    for r in s["results"]:
        print(f"  {r['test_id']}: {r['status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
