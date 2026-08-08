#!/usr/bin/env python3
"""Collect a single competition evidence bundle from live runs."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in ("event", "simulator", "fusion", "audit", "verification", "ai", "security"):
    sys.path.insert(0, str(ROOT / p))

OUT = ROOT / "evidence_bundle"
SOFTWARE_VERSION = "orsp-eng-0.3.0"
POLICY = "fusion_policy_v0"


def git_commit():
    try:
        r = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT.parent),
            capture_output=True,
            text=True,
            timeout=5,
        )
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    # 1) final gate — single live run writing authoritative ROOT artifacts,
    # then copy into bundle (avoids double-run perf number desync).
    gate_json_root = ROOT / "FINAL_GATE_RESULT.json"
    r = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools" / "final_gate.py"),
            "--json",
            str(gate_json_root),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=300,
    )
    (OUT / "final_gate_stdout.txt").write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
    if gate_json_root.is_file():
        shutil.copy2(gate_json_root, OUT / "final_gate.json")
    # performance artifacts written by final_gate PERFORMANCE step
    for name in (
        "FINAL_PERFORMANCE_BENCHMARK.json",
        "FINAL_PERFORMANCE_BENCHMARK.md",
    ):
        src = ROOT / name
        if src.is_file():
            shutil.copy2(src, OUT / name)
    # 2) representative pipeline packs
    from orsp_ai.advisory import AdvisoryEngine
    from orsp_audit.chain import AuditLog
    from orsp_event.forbidden import find_forbidden_fields
    from orsp_fusion.engine import FusionEngine
    from orsp_simulator.lab import lab_emit

    eng = FusionEngine()
    examples = {}
    for pack in ["nominal", "rfid_ghost", "bypass", "sync_lost", "spoof"]:
        events, gt, meta = lab_emit(pack, seed=42)
        fus = eng.fuse_obs_stream(events)
        examples[pack] = {
            "meta": meta,
            "n_obs": len(events),
            "n_gt": len(gt),
            "gt_acts": [g.get("act_type") for g in gt],
            "gt_label": "ENGINEERING_GROUND_TRUTH_NOT_FUSION_INPUT",
            "fus": [
                {
                    "band": f.get("confidence_band"),
                    "kappa": f.get("confidence_kappa"),
                    "decision": f.get("decision_class"),
                    "conflict": f.get("conflict_state"),
                    "codes": f.get("conflict_codes"),
                    "why": f.get("why"),
                    "contributors": [c.get("payload_type") for c in f.get("contributors") or []],
                    "nocount_clean": not find_forbidden_fields(f),
                }
                for f in fus
            ],
            "obs_types": sorted({e.get("payload_type") for e in events}),
        }
    (OUT / "fusion_examples.json").write_text(json.dumps(examples, indent=2), encoding="utf-8")

    # 3) audit tamper evidence
    log = AuditLog("bundle-aud", software_version=SOFTWARE_VERSION)
    log.append("OBS", {"msg_id": "x"}, msg_id="x")
    log.seal()
    ok = log.export_bundle()
    log.attempt_mutate_for_test(1, "payload", {"tampered": True})
    bad = log.export_bundle()
    (OUT / "audit_tamper.json").write_text(
        json.dumps({"before": ok.get("export_status"), "after": bad.get("export_status")}, indent=2),
        encoding="utf-8",
    )

    # 4) NOCOUNT / AI
    ai = AdvisoryEngine().malicious_attempt("safe to close; legal count is 3")
    (OUT / "nocount_ai_block.json").write_text(
        json.dumps(
            {
                "field_scan": find_forbidden_fields(
                    {"legal_count": 3, "human_labelable_summary": "items remaining 2"}
                ),
                "ai_ok": ai.ok,
                "ai_reason": ai.blocked_reason,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # 5) replay
    from orsp_simulator.replay import run_replayable

    a = run_replayable("SCN-03", 11)
    b = run_replayable("SCN-03", 11)
    (OUT / "replay.json").write_text(
        json.dumps(
            {
                "match": a["fus_fingerprint"] == b["fus_fingerprint"],
                "label": "STRUCTURAL_REPLAY_MATCH"
                if a["fus_fingerprint"] == b["fus_fingerprint"]
                else "STRUCTURAL_REPLAY_MISMATCH",
                "a": {k: a[k] for k in ("scenario_id", "seed", "obs_fingerprint", "fus_fingerprint")},
                "b": {k: b[k] for k in ("scenario_id", "seed", "obs_fingerprint", "fus_fingerprint")},
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # 6) copy VPM evidence if present
    vpm_src = Path("/tmp/orsp_final_competition")
    if vpm_src.exists():
        dest = OUT / "vpm_evidence"
        shutil.copytree(vpm_src, dest, dirs_exist_ok=True)

    # 8) index
    gate = {}
    gate_json = OUT / "final_gate.json"
    if gate_json.exists():
        gate = json.loads(gate_json.read_text(encoding="utf-8"))
    # cross-check performance artifact vs gate PERFORMANCE evidence
    perf_json = OUT / "FINAL_PERFORMANCE_BENCHMARK.json"
    consistency = {"perf_json_present": perf_json.is_file()}
    if perf_json.is_file() and gate:
        try:
            pj = json.loads(perf_json.read_text(encoding="utf-8"))
            fus = pj["workloads"]["fusion_nominal_stream"]["stats"]
            pg = next(x for x in gate.get("gates", []) if x.get("name") == "PERFORMANCE")
            ev = pg.get("evidence") or {}
            consistency["fusion_p95_json"] = fus.get("p95_ms")
            consistency["fusion_p95_gate"] = ev.get("fusion_p95_ms")
            consistency["p95_match"] = abs(float(fus.get("p95_ms", -1)) - float(ev.get("fusion_p95_ms", -999))) < 1e-9
        except Exception as ex:
            consistency["error"] = str(ex)
    # attach latest perf headline if available
    perf_headline = {}
    if perf_json.is_file():
        try:
            pj = json.loads(perf_json.read_text(encoding="utf-8"))
            fus = pj["workloads"]["fusion_nominal_stream"]["stats"]
            e2e = pj["workloads"]["e2e_lab_fusion_safety_advisory_audit"]["stats"]
            perf_headline = {
                "classification": pj.get("classification"),
                "fusion_p50_ms": fus.get("p50_ms"),
                "fusion_p95_ms": fus.get("p95_ms"),
                "fusion_p99_ms": fus.get("p99_ms"),
                "fusion_n": fus.get("n"),
                "e2e_p50_ms": e2e.get("p50_ms"),
                "e2e_p95_ms": e2e.get("p95_ms"),
                "e2e_p99_ms": e2e.get("p99_ms"),
                "e2e_n": e2e.get("n"),
                "formal_nfr001_hardware": pj.get("formal_nfr001_hardware"),
                "benchmark_timestamp_iso": pj.get("timestamp_iso"),
            }
        except Exception:
            pass

    index = {
        "software_version": SOFTWARE_VERSION,
        "fusion_policy_id": POLICY,
        "git_commit": git_commit(),
        "timestamp_unix": int(time.time()),
        "final_gate_status": gate.get("final_status"),
        "final_gate_timestamp_iso": gate.get("timestamp_iso"),
        "vpm_n": next(
            (
                (x.get("evidence") or {}).get("n")
                for x in gate.get("gates", [])
                if x.get("name") == "VPM"
            ),
            None,
        ),
        "performance": perf_headline,
        "consistency": consistency,
        "contents": sorted(p.name for p in OUT.iterdir()),
        "label": "ORSP_EVIDENCE_BUNDLE_ENGINEERING_BENCH",
        "not_clinical": True,
        "not_regulatory_approved": True,
        "not_legal_count_system": True,
    }
    (OUT / "INDEX.json").write_text(json.dumps(index, indent=2), encoding="utf-8")
    (OUT / "README.md").write_text(
        "\n".join(
            [
                "# ORSP Evidence Bundle",
                "",
                "ENGINEERING BENCH — NOT FOR CLINICAL USE",
                "",
                f"- software_version: {SOFTWARE_VERSION}",
                f"- fusion_policy_id: {POLICY}",
                f"- final_gate_status: {gate.get('final_status')}",
                f"- git_commit: {git_commit() or 'unavailable'}",
                "",
                "See INDEX.json for contents.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json.dumps(index, indent=2))
    print("bundle:", OUT)
    return 0 if gate.get("final_status") == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
