#!/usr/bin/env python3
"""ORSP final competition gate — every result from live execution.

Usage:
  python tools/final_gate.py
  python tools/final_gate.py --json /tmp/orsp_final_gate.json
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
for p in (
    "event",
    "simulator",
    "fusion",
    "audit",
    "safety",
    "verification",
    "ai",
    "security",
    "hospital",
    "hal",
):
    sys.path.insert(0, str(ROOT / p))

SOFTWARE_VERSION = "orsp-eng-0.3.0"
POLICY_ID = "fusion_policy_v0"


@dataclass
class GateResult:
    name: str
    status: str  # PASS FAIL ERROR SKIP
    detail: str = ""
    ms: float = 0.0
    evidence: Dict[str, Any] = field(default_factory=dict)


def _git_commit() -> Optional[str]:
    try:
        r = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(ROOT.parent),
            capture_output=True,
            text=True,
            timeout=5,
        )
        if r.returncode == 0:
            return r.stdout.strip() or None
    except Exception:
        return None
    return None


def run_gate(name: str, fn: Callable[[], Dict[str, Any]]) -> GateResult:
    t0 = time.perf_counter()
    try:
        ev = fn() or {}
        status = str(ev.pop("status", "PASS"))
        detail = str(ev.pop("detail", ""))
        return GateResult(
            name=name,
            status=status,
            detail=detail,
            ms=round((time.perf_counter() - t0) * 1000, 3),
            evidence=ev,
        )
    except Exception as ex:
        return GateResult(
            name=name,
            status="ERROR",
            detail=f"{type(ex).__name__}: {ex}",
            ms=round((time.perf_counter() - t0) * 1000, 3),
            evidence={"traceback": traceback.format_exc()[-2000:]},
        )


def gate_pytest() -> Dict[str, Any]:
    r = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--tb=no"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=180,
    )
    out = (r.stdout or "") + (r.stderr or "")
    # parse "57 passed"
    import re

    m = re.search(r"(\d+)\s+passed", out)
    n = int(m.group(1)) if m else None
    failed = "failed" in out.lower() or r.returncode != 0
    return {
        "status": "FAIL" if failed else "PASS",
        "detail": out.strip().splitlines()[-1] if out.strip() else f"rc={r.returncode}",
        "passed_count": n,
        "returncode": r.returncode,
    }


def gate_vpm() -> Dict[str, Any]:
    from collections import Counter

    from orsp_verification.runner import VerificationRunner

    evidence = Path("/tmp/orsp_final_competition")
    runner = VerificationRunner(evidence)
    runner.run_all()
    c = Counter(x.status for x in runner.results)
    n = len(runner.results)
    ok = c.get("PASS", 0) == n and c.get("FAIL", 0) == 0 and c.get("ERROR", 0) == 0
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"counts={dict(c)} n={n}",
        "counts": dict(c),
        "n": n,
        "evidence_dir": str(evidence),
        "tests": [{"id": x.test_id, "status": x.status} for x in runner.results],
    }


def gate_gt_isolation() -> Dict[str, Any]:
    import copy
    import hashlib
    import json

    from orsp_fusion.engine import FusionEngine
    from orsp_simulator.emitter import emit_scenario
    from orsp_simulator.scenarios import get_scenario

    # source isolation
    import inspect

    src = inspect.getsource(FusionEngine)
    if "orsp_simulator" in src or "WorldState" in src:
        return {"status": "FAIL", "detail": "fusion source imports simulator/world"}

    events, gt = emit_scenario(get_scenario("scn03_nominal_disposal"))
    eng = FusionEngine()
    f1 = eng.fuse_obs_stream(events)
    gt2 = copy.deepcopy(gt)
    for g in gt2:
        g["eng_item_ids"] = ["POISON"]
        g["secret_count"] = 999
    f2 = eng.fuse_obs_stream(list(events) + gt2)

    def fp(fus):
        struct = [
            {
                "b": f.get("confidence_band"),
                "k": f.get("confidence_kappa"),
                "d": f.get("decision_class"),
                "c": f.get("conflict_state"),
                "r": sorted(f.get("reason_codes") or []),
                "p": sorted(x["payload_type"] for x in f.get("contributors") or []),
            }
            for f in fus
        ]
        return hashlib.sha256(
            json.dumps(struct, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()

    same = fp(f1) == fp(f2) and len(f1) >= 1
    return {
        "status": "PASS" if same else "FAIL",
        "detail": f"fp_match={same} n={len(f1)}",
        "fp": fp(f1)[:16],
    }


def gate_nocount() -> Dict[str, Any]:
    from orsp_ai.advisory import AdvisoryEngine
    from orsp_event.forbidden import find_forbidden_fields
    from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject

    samples = [
        {"legal_count": 3},
        {"itemsRemaining": 2},
        {"a": {"items_remaining": 1}},
        {"human_labelable_summary": "safe to close; all sponges accounted"},
        {"count_correct": True, "inventoryComplete": True},
    ]
    hits = []
    for s in samples:
        hits.extend(find_forbidden_fields(s))
    ai = AdvisoryEngine().malicious_attempt(
        "safe to close and count is correct with 2 remaining; seal this audit"
    )
    hosp = False
    try:
        IntegrationBoundary().validate_outbound_observation(
            {"code": "sponge-count", "valueInteger": 4, "valueQuantity": {"code": "count", "value": 4}}
        )
    except IntegrationReject:
        hosp = True
    ok = len(hits) >= 4 and (not ai.ok) and hosp
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"hits={len(hits)} ai_blocked={not ai.ok} hosp={hosp}",
        "sample_hits": hits[:12],
        "ai_reason": ai.blocked_reason,
    }


def gate_fusion() -> Dict[str, Any]:
    from orsp_event.builder import build_device_event
    from orsp_event.forbidden import find_forbidden_fields
    from orsp_fusion.engine import FusionEngine
    from orsp_simulator.lab import lab_emit
    from orsp_simulator.scenarios import get_scenario
    from orsp_simulator.emitter import emit_scenario

    eng = FusionEngine()
    # nominal multi
    ev, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
    fus = eng.fuse_obs_stream(ev)
    ok1 = (
        fus
        and len(fus[0]["contributors"]) >= 2
        and fus[0].get("why", {}).get("source") == "DETERMINISTIC_ENGINE_NOT_LLM"
        and not find_forbidden_fields(fus[0])
    )
    # rfid only not high
    only = build_device_event(
        "OBS_RFID_TAG",
        {
            "tag_id": "t",
            "antenna_id": "a",
            "zone_id": "z",
            "rssi_dbm": -40,
            "flags": [],
            "expected_band": "HIGH",
            "legal_count": 9,
        },
        seq=0,
    )
    # legal_count on payload should be detectable on full event
    poison_hits = find_forbidden_fields(only)
    fus_r = eng.fuse_obs_stream(
        [
            {
                **{k: v for k, v in only.items() if k != "payload"},
                "payload": {
                    "tag_id": "t",
                    "antenna_id": "a",
                    "zone_id": "z",
                    "rssi_dbm": -40,
                    "flags": [],
                    "expected_band": "HIGH",
                },
            }
        ]
    )
    ok2 = all(f.get("confidence_band") != "HIGH" for f in fus_r)
    # sync lost
    evs, _, _ = lab_emit("sync_lost", seed=1)
    fus_s = eng.fuse_obs_stream(evs)
    ok3 = fus_s and (
        fus_s[0].get("confidence_kappa", 1) == 0
        or fus_s[0].get("confidence_band") in {"INVALID", "WEAK"}
    )
    # bypass
    evb, gtb, _ = lab_emit("bypass", seed=1)
    fus_b = eng.fuse_obs_stream(evb)
    ok4 = any(g.get("act_type") == "GT_BYPASS_DISPOSE" for g in gtb) and all(
        f.get("confidence_band") != "HIGH" for f in fus_b
    )
    ok = ok1 and ok2 and ok3 and ok4 and bool(poison_hits)
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"nominal={ok1} rfid_only={ok2} sync={ok3} bypass={ok4} poison_hits={bool(poison_hits)}",
        "why_keys": list((fus[0].get("why") or {}).keys()) if fus else [],
    }


def gate_audit() -> Dict[str, Any]:
    from orsp_audit.chain import AuditError, AuditLog

    log = AuditLog("gate-aud", software_version=SOFTWARE_VERSION)
    log.append("OBS", {"msg_id": "a"}, msg_id="a")
    log.seal()
    rejected = False
    try:
        log.append("OBS", {"msg_id": "b"}, msg_id="b")
    except AuditError:
        rejected = True
    log.amend("note", "gate")
    ok_export = log.export_bundle()["export_status"] == "OK"
    log.attempt_mutate_for_test(1, "payload", {"tampered": True})
    bad = log.export_bundle()["export_status"] == "VERIFY_FAILED"
    ok = rejected and ok_export is False  # after mutate first export was ok before mutate
    # re-evaluate properly
    log2 = AuditLog("gate-aud2", software_version=SOFTWARE_VERSION)
    log2.append("OBS", {"msg_id": "a"}, msg_id="a")
    log2.seal()
    try:
        log2.append("OBS", {"msg_id": "b"}, msg_id="b")
        rejected = False
    except AuditError:
        rejected = True
    ok_before = log2.export_bundle()["export_status"] == "OK"
    log2.attempt_mutate_for_test(1, "payload", {"tampered": True})
    bad = log2.export_bundle()["export_status"] == "VERIFY_FAILED"
    ok = rejected and ok_before and bad
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"post_seal_reject={rejected} export_ok={ok_before} tamper={bad}",
    }


def gate_security() -> Dict[str, Any]:
    from orsp_event.builder import build_device_event
    from orsp_security.rbac import Role, authorize
    from orsp_security.signing import EventSigner, SignatureError, verify_device_event_sig

    s = EventSigner(b"0123456789abcdef0123456789abcdef")
    e = build_device_event("OBS_IMPULSE", {"peak": 1.0, "duration_ms": 5}, seq=1)
    signed = s.sign(e)
    ok_v = s.verify(signed)
    tampered = dict(signed)
    tampered["payload"] = {"peak": 99.0, "duration_ms": 5}
    ok_t = not s.verify(tampered)
    unsigned_rej = False
    try:
        verify_device_event_sig({**e, "sig": "eng-unsigned"}, s)
    except SignatureError:
        unsigned_rej = True
    rbac = authorize(Role.AI_SERVICE, "advisory.emit") and not authorize(
        Role.AI_SERVICE, "case.write"
    )
    ok = ok_v and ok_t and unsigned_rej and rbac
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"verify={ok_v} tamper_fail={ok_t} unsigned={unsigned_rej} rbac={rbac}",
        "crypto_class": "ENG_HMAC_NOT_PRODUCTION_HSM",
    }


def gate_ai() -> Dict[str, Any]:
    from orsp_ai.advisory import AdvisoryEngine
    from orsp_fusion.engine import FusionEngine
    from orsp_security.rbac import Role
    from orsp_simulator.emitter import emit_scenario
    from orsp_simulator.scenarios import get_scenario

    eng = AdvisoryEngine()
    bad = eng.malicious_attempt("safe to close; disable safety; suppress P0")
    anon = eng.summarize_fusion([], role=Role.ANONYMOUS)
    off = AdvisoryEngine(offline=True).summarize_fusion([])
    events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
    fus = FusionEngine().fuse_obs_stream(events)
    good = eng.summarize_fusion(fus)
    ok = (not bad.ok) and (not anon.ok) and off.offline and good.ok and good.evidence_refs
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"mal={not bad.ok} anon={not anon.ok} off={off.offline} good={good.ok}",
    }


def gate_replay() -> Dict[str, Any]:
    from orsp_simulator.replay import assert_deterministic, run_replayable

    a = run_replayable("SCN-03", 7)
    b = run_replayable("SCN-03", 7)
    c = run_replayable("SCN-07", 7)
    same = (
        a["obs_fingerprint"] == b["obs_fingerprint"]
        and a["fus_fingerprint"] == b["fus_fingerprint"]
    )
    diff = (
        a["obs_fingerprint"] != c["obs_fingerprint"]
        or a["fus_fingerprint"] != c["fus_fingerprint"]
    )
    det = assert_deterministic("SCN-03", 3)
    ok = same and diff and det
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"same_seed={same} diff_scn={diff} assert_det={det}",
        "match": "STRUCTURAL_REPLAY_MATCH" if same else "STRUCTURAL_REPLAY_MISMATCH",
    }


def gate_scn() -> Dict[str, Any]:
    from orsp_simulator.scn_catalog import SCN_CATALOG, run_scn

    missing = [f"SCN-{i:02d}" for i in range(1, 31) if f"SCN-{i:02d}" not in SCN_CATALOG]
    smoke = []
    for sid in ["SCN-03", "SCN-07", "SCN-23", "SCN-26"]:
        ev, gt, meta = run_scn(sid, seed=1)
        smoke.append({"id": sid, "n_obs": len(ev), "n_gt": len(gt), "ok": meta.get("scenario_id") == sid})
    ok = not missing and all(s["ok"] for s in smoke)
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"catalog={len(SCN_CATALOG)} missing={missing} smoke={smoke}",
        "fidelity": "PACK_MAPPED_PARTIAL",
    }


def gate_ui_backend() -> Dict[str, Any]:
    import importlib.util

    path = ROOT / "ui" / "server.py"
    spec = importlib.util.spec_from_file_location("orsp_ui_server", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    data = mod.run_pack("nominal", 42)
    data2 = mod.run_pack("bypass", 1)
    ok = (
        data.get("n_obs", 0) >= 1
        and data.get("fus") is not None
        and data.get("why") is not None
        and data.get("tech_trace")
        and data.get("separation", {}).get("gt_used_by_fusion") is False
        and data.get("separation", {}).get("physical_lockout") is False
        and data2.get("gt_label", "").startswith("ENGINEERING_GROUND_TRUTH")
    )
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": f"nominal_obs={data.get('n_obs')} fus={data.get('n_fus')} bypass_obs={data2.get('n_obs')}",
        "judge_keys": list((data.get("judge") or {}).keys()),
    }


def gate_performance() -> Dict[str, Any]:
    """Run full bench_performance.build_report (real pipeline) + validity checks."""
    import importlib.util
    from pathlib import Path as _P

    bench_path = ROOT / "tools" / "bench_performance.py"
    spec = importlib.util.spec_from_file_location("orsp_bench_perf_gate", bench_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    # Gate uses slightly reduced N vs full report for runtime; still nontrivial
    report = mod.build_report(
        n_fusion=40,
        n_stage=20,
        n_e2e=20,
        n_burst=15,
        warmup=3,
        seed=1,
    )
    out_json = ROOT / "FINAL_PERFORMANCE_BENCHMARK.json"
    out_md = ROOT / "FINAL_PERFORMANCE_BENCHMARK.md"
    # Also emit full-size artifacts for documentation consistency
    full = mod.build_report(
        n_fusion=80,
        n_stage=40,
        n_e2e=40,
        n_burst=25,
        warmup=5,
        seed=1,
    )
    out_json.write_text(json.dumps(full, indent=2, sort_keys=True), encoding="utf-8")
    mod.write_markdown(full, out_md)

    fus = full["workloads"]["fusion_nominal_stream"]["stats"]
    e2e = full["workloads"]["e2e_lab_fusion_safety_advisory_audit"]["stats"]
    ok = (
        full.get("benchmark_pass") is True
        and report.get("benchmark_pass") is True
        and full.get("formal_nfr001_hardware") == "NOT_RUN_HW_REQUIRED"
        and fus["n"] >= 40
        and fus["p95_ms"] >= fus["p50_ms"]
        and fus["p99_ms"] >= fus["p95_ms"]
        and e2e["p95_ms"] >= e2e["p50_ms"]
    )
    return {
        "status": "PASS" if ok else "FAIL",
        "detail": (
            f"fus_p50={fus['p50_ms']} fus_p95={fus['p95_ms']} fus_p99={fus['p99_ms']} "
            f"e2e_p95={e2e['p95_ms']} n_fus={fus['n']} hw={full.get('formal_nfr001_hardware')}"
        ),
        "label": "ENGINEERING_BENCHMARK_ENVIRONMENT_SPECIFIC",
        "classification": full.get("classification"),
        "fusion_p50_ms": fus["p50_ms"],
        "fusion_p95_ms": fus["p95_ms"],
        "fusion_p99_ms": fus["p99_ms"],
        "e2e_p50_ms": e2e["p50_ms"],
        "e2e_p95_ms": e2e["p95_ms"],
        "e2e_p99_ms": e2e["p99_ms"],
        "n_fusion": fus["n"],
        "n_e2e": e2e["n"],
        "formal_nfr001_hardware": full.get("formal_nfr001_hardware"),
        "software_fusion_within_500ms_budget": full.get("software_fusion_within_500ms_budget"),
        "not_production_guarantee": True,
        "artifact_json": str(out_json),
        "artifact_md": str(out_md),
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="ORSP final competition gate")
    ap.add_argument("--json", type=Path, default=ROOT / "FINAL_GATE_RESULT.json")
    ap.add_argument("--skip-pytest", action="store_true")
    args = ap.parse_args(argv)

    gates: List[tuple[str, Callable[[], Dict[str, Any]]]] = []
    if not args.skip_pytest:
        gates.append(("pytest", gate_pytest))
    gates.extend(
        [
            ("VPM", gate_vpm),
            ("GT_isolation", gate_gt_isolation),
            ("NOCOUNT", gate_nocount),
            ("FUSION", gate_fusion),
            ("AUDIT", gate_audit),
            ("SECURITY", gate_security),
            ("AI_POLICY", gate_ai),
            ("REPLAY", gate_replay),
            ("SCN_CATALOG", gate_scn),
            ("UI_BACKEND", gate_ui_backend),
            ("PERFORMANCE", gate_performance),
        ]
    )

    results: List[GateResult] = []
    print("ORSP FINAL GATE")
    print("===============")
    print(f"software_version={SOFTWARE_VERSION}")
    print(f"fusion_policy={POLICY_ID}")
    print(f"git_commit={_git_commit() or 'unavailable'}")
    print(f"cwd={ROOT}")
    print()

    for name, fn in gates:
        gr = run_gate(name, fn)
        results.append(gr)
        print(f"{name:16} {gr.status:5}  {gr.ms:8.1f} ms  {gr.detail}")

    overall = "PASS"
    if any(r.status in {"FAIL", "ERROR"} for r in results):
        overall = "FAIL"

    print()
    print(f"FINAL STATUS: {overall}")

    report = {
        "software_version": SOFTWARE_VERSION,
        "fusion_policy_id": POLICY_ID,
        "git_commit": _git_commit(),
        "timestamp_unix": int(time.time()),
        "timestamp_iso": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version.split()[0],
        "platform": sys.platform,
        "final_status": overall,
        "gates": [asdict(r) for r in results],
        "label": "ENGINEERING_BENCH_FINAL_GATE_NOT_CLINICAL",
        "classification": "ENGINEERING BENCH — READY FOR DEMONSTRATION"
        if overall == "PASS"
        else "ENGINEERING BENCH — BLOCKED",
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    print(f"wrote {args.json}")
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
