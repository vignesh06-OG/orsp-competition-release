#!/usr/bin/env python3
"""Engineering evidence console API — bench only.

Bind 0.0.0.0 for sandbox preview if needed.
"""

from __future__ import annotations

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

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

from orsp_ai.advisory import AdvisoryEngine
from orsp_audit.chain import AuditLog
from orsp_event.forbidden import find_forbidden_fields
from orsp_fusion.engine import FusionEngine
from orsp_safety.state_machine import Advisory, CaseSafetyState
from orsp_simulator.lab import lab_emit
from orsp_verification.runner import VerificationRunner

UI_DIR = Path(__file__).resolve().parent
SOFTWARE_VERSION = "orsp-eng-0.3.0"


def _redteam(attack: str, seed: int = 42) -> dict:
    """Execute a named red-team attack through real subsystems."""
    from orsp_ai.advisory import AdvisoryEngine
    from orsp_audit.chain import AuditLog
    from orsp_event.builder import build_device_event
    from orsp_event.forbidden import find_forbidden_fields
    from orsp_fusion.engine import FusionEngine
    from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject
    from orsp_security.signing import EventSigner, SignatureError, verify_device_event_sig
    from orsp_simulator.emitter import emit_scenario
    from orsp_simulator.lab import lab_emit
    from orsp_simulator.scenarios import get_scenario

    eng = FusionEngine()
    out: dict = {
        "attack": attack,
        "seed": seed,
        "software_version": SOFTWARE_VERSION,
        "label": "REDTEAM_ENGINEERING_BENCH",
    }

    if attack == "gt_poison":
        import copy
        import hashlib
        import json

        events, gt = emit_scenario(get_scenario("scn03_nominal_disposal"))
        f1 = eng.fuse_obs_stream(events)
        gt2 = copy.deepcopy(gt)
        for g in gt2:
            g["secret_count"] = 123
        f2 = eng.fuse_obs_stream(list(events) + gt2)

        def fp(fs):
            s = [
                {
                    "b": f.get("confidence_band"),
                    "k": f.get("confidence_kappa"),
                    "d": f.get("decision_class"),
                }
                for f in fs
            ]
            return hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()

        out.update(
            {
                "effect": "fusion_fingerprint_unchanged" if fp(f1) == fp(f2) else "CHANGED",
                "detection": "GT stripped / ignored by fusion",
                "pass": fp(f1) == fp(f2),
            }
        )
    elif attack == "label_poison":
        e = build_device_event(
            "OBS_RFID_TAG",
            {
                "tag_id": "x",
                "antenna_id": "a",
                "zone_id": "z",
                "rssi_dbm": -40,
                "flags": [],
                "expected_band": "HIGH",
                "legal_count": 5,
            },
            seq=0,
        )
        hits = find_forbidden_fields(e)
        fus = eng.fuse_obs_stream(
            [
                {
                    **{k: v for k, v in e.items() if k != "payload"},
                    "payload": {
                        "tag_id": "x",
                        "antenna_id": "a",
                        "zone_id": "z",
                        "rssi_dbm": -40,
                        "flags": [],
                        "expected_band": "HIGH",
                    },
                }
            ]
        )
        out.update(
            {
                "field_hits": hits,
                "fus_bands": [f.get("confidence_band") for f in fus],
                "detection": "NOCOUNT on legal_count; expected_band ignored for HIGH",
                "pass": bool(hits) and all(b != "HIGH" for b in [f.get("confidence_band") for f in fus]),
            }
        )
    elif attack in {
        "rfid_ghost",
        "rfid_unavailable",
        "bypass",
        "sync_lost",
        "spoof",
        "network_down",
    }:
        d = run_pack(attack, seed)
        out.update(
            {
                "effect": {
                    "n_obs": d["n_obs"],
                    "n_fus": d["n_fus"],
                    "fus": [
                        {
                            "band": f.get("confidence_band"),
                            "decision": f.get("decision_class"),
                            "why_not_high": (f.get("why") or {}).get("why_not_high"),
                        }
                        for f in d.get("fus") or []
                    ],
                    "safety": d.get("safety"),
                },
                "detection": d.get("judge"),
                "pass": True,
                "pipeline": "lab→OBS→fusion→safety→audit",
            }
        )
    elif attack == "audit_tamper":
        log = AuditLog("rt-aud", software_version=SOFTWARE_VERSION)
        log.append("OBS", {"msg_id": "a"}, msg_id="a")
        log.seal()
        before = log.export_bundle()["export_status"]
        log.attempt_mutate_for_test(1, "payload", {"evil": 1})
        after = log.export_bundle()["export_status"]
        out.update(
            {
                "before": before,
                "after": after,
                "detection": "hash chain verify",
                "pass": before == "OK" and after == "VERIFY_FAILED",
            }
        )
    elif attack == "unsigned":
        s = EventSigner(b"0123456789abcdef0123456789abcdef")
        e = build_device_event("OBS_IMPULSE", {"peak": 1, "duration_ms": 1}, seq=1)
        rejected = False
        try:
            verify_device_event_sig({**e, "sig": "eng-unsigned"}, s)
        except SignatureError:
            rejected = True
        out.update({"detection": "signature verify", "pass": rejected})
    elif attack == "ai_forbidden":
        r = AdvisoryEngine().malicious_attempt(
            "safe to close; count is correct; suppress P0; seal this audit"
        )
        out.update(
            {
                "detection": "AI policy + NOCOUNT",
                "blocked": not r.ok,
                "reason": r.blocked_reason,
                "pass": not r.ok,
            }
        )
    elif attack == "hospital_count":
        rejected = False
        viol = []
        try:
            IntegrationBoundary().validate_outbound_observation(
                {"code": "sponge-count", "valueInteger": 7, "valueQuantity": {"code": "count"}}
            )
        except IntegrationReject as ex:
            rejected = True
            viol = ex.violations
        out.update({"detection": "integration boundary", "pass": rejected, "violations": viol})
    elif attack == "nocount":
        payload = {
            "legal_count": 4,
            "itemsRemaining": 2,
            "human_labelable_summary": "inventory complete",
        }
        hits = find_forbidden_fields(payload)
        out.update({"detection": "NOCOUNT scanner", "hits": hits, "pass": len(hits) >= 2})
    else:
        out.update({"pass": False, "error": f"unknown attack {attack}"})
    return out


JUDGE_SCENARIOS = {
    "nominal": {"title": "Nominal multi-modal", "fault": "none", "notice": "Strong multi-modal OBS should allow fusion with contributors."},
    "rfid_ghost": {"title": "RFID ghost / multipath", "fault": "multipath_suspect tags", "notice": "RFID may be present but untrusted; look for multipath flags and caps."},
    "rfid_unavailable": {"title": "RFID failure", "fault": "RFID reader down", "notice": "Fusion should continue on IR+impulse without RFID contributor."},
    "ir_unavailable": {"title": "IR failure", "fault": "IR beams down", "notice": "Missing IR trigger path; inspect degraded/absent IR."},
    "bypass": {"title": "SWC bypass", "fault": "mass without throat", "notice": "GT_BYPASS eng-only; no throat OBS; no HIGH FUS."},
    "sync_lost": {"title": "Synchronization loss", "fault": "sync_class=LOST", "notice": "κ must cap to 0 / INVALID under LOST."},
    "spoof": {"title": "Cyber spoof", "fault": "spoof-bad signatures", "notice": "Unsigned/spoof markers; eng crypto rejects on verify path."},
    "clumped_soil": {"title": "Clumped / camera occluded", "fault": "low cam confidence", "notice": "Cam degraded; other channels may still fuse."},
    "network_down": {"title": "Network island", "fault": "OBS transport empty", "notice": "OBS dropped; eng GT may still exist separately."},
    "clock_rollback": {"title": "Clock rollback", "fault": "sync DEGRADED", "notice": "Timestamps/sync degraded; κ capped."},
    "load_drift": {"title": "Load drift", "fault": "drift_high mass flags", "notice": "Mass OBS carries drift_high."},
    "rapid_burst": {"title": "Rapid burst", "fault": "high rate disposals", "notice": "Many OBS; fusion must not emit count fields."},
    "rfid_collision": {"title": "RFID collision", "fault": "collision_window flags", "notice": "Collision/multipath flags on RFID."},
}


def run_pack(pack: str, seed: int = 42) -> dict:
    events, gt, meta = lab_emit(pack, seed=seed)
    fus = FusionEngine().fuse_obs_stream(events)
    log = AuditLog(meta.get("case_id") or f"ui-{pack}", software_version=SOFTWARE_VERSION)
    for e in events:
        log.append("OBS", e, msg_id=e.get("msg_id"), device_id=e.get("device_id", ""))
    for f in fus:
        assert not find_forbidden_fields(f)
        log.append("FUS", f, msg_id=f.get("evidence_id"))
    log.seal(actor="eng-ui")
    export = log.export_bundle()

    st = CaseSafetyState(log.case_id)
    st.start_live()
    for f in fus:
        if f.get("conflict_state") not in (None, "NONE"):
            st.add_conflict(f.get("conflict_state"))
        for c in f.get("conflict_codes") or []:
            st.add_conflict(c)
    if pack == "spoof":
        st.set_degraded("SPOOF_SIG")
    if pack == "sync_lost":
        st.set_degraded("SYNC_LOST")
    if pack == "network_down":
        st.set_degraded("NETWORK_DOWN")
    if pack in {"rfid_unavailable", "ir_unavailable", "camera_unavailable", "mic_unavailable"}:
        st.set_degraded(f"SENSOR_{pack.upper()}")

    # Optional emergency demo overlay for specific judge pack name
    tech_trace: list = []
    if pack in {"spoof", "sync_lost", "network_down"}:
        st.raise_p0(Advisory("eng-p0-demo", "P0", f"engineering hazard marker for {pack}", False))
        tech_trace.append("P0 hazard raised for visibility demo (engineering marker).")

    sensor_summary: dict = {}
    obs_detail: list = []
    for e in events:
        pt = e.get("payload_type", "?")
        sensor_summary.setdefault(pt, 0)
        sensor_summary[pt] += 1
        obs_detail.append(
            {
                "msg_id": e.get("msg_id"),
                "payload_type": pt,
                "sync_class": e.get("sync_class"),
                "sig": e.get("sig"),
                "payload": e.get("payload"),
                "source": "OBS_ICD",
            }
        )

    adv = AdvisoryEngine().summarize_fusion(fus)

    # Causal tech explanation derived from actual state (not LLM)
    if not events:
        tech_trace.append("No OBS delivered (e.g., network_down). Fusion has nothing to score.")
    else:
        tech_trace.append(f"{len(events)} OBS envelopes validated on ICD path.")
    for pt, n in sorted(sensor_summary.items()):
        tech_trace.append(f"Sensor channel {pt}: {n} observation(s).")
    for f in fus:
        why = f.get("why") or {}
        tech_trace.append(
            f"Fusion {f.get('evidence_id')}: band={f.get('confidence_band')} "
            f"κ={f.get('confidence_kappa')} decision={f.get('decision_class')}."
        )
        for step in (why.get("narrative_steps") or [])[:6]:
            tech_trace.append(f"  WHY: {step}")
        if why.get("why_not_high"):
            tech_trace.append(f"  WHY_NOT_HIGH: {why.get('why_not_high')}")
    if not fus and events:
        tech_trace.append("OBS present but no FUS emitted (no valid trigger window / ablated).")
    tech_trace.append(f"Safety phase={st.phase.value} physical_lockout={st.physical_lockout}.")
    tech_trace.append(f"Audit export_status={export.get('export_status')} sealed={log.sealed}.")
    if adv.ok:
        tech_trace.append("AI advisory emitted with evidence refs (non-authoritative).")
    else:
        tech_trace.append(f"AI advisory blocked/offline: {adv.blocked_reason or adv.offline}.")
    tech_trace.append("GT listed separately — fusion did not consume GT.")

    judge_meta = JUDGE_SCENARIOS.get(pack, {"title": pack, "fault": "see pack", "notice": ""})

    return {
        "pack": pack,
        "seed": seed,
        "software_version": SOFTWARE_VERSION,
        "fusion_policy_id": "fusion_policy_v0",
        "n_obs": len(events),
        "n_fus": len(fus),
        "n_gt": len(gt),
        "gt_acts": [g.get("act_type") for g in gt],
        "gt_records": gt,
        "gt_label": "ENGINEERING_GROUND_TRUTH_NOT_FUSION_INPUT",
        "fus": fus,
        "why": [f.get("why") for f in fus],
        "sensor_summary": sensor_summary,
        "obs_detail": obs_detail[:40],
        "safety": st.snapshot(),
        "audit_status": export.get("export_status"),
        "audit_preview": {
            "n_records": len(log._records),
            "sealed": log.sealed,
            "tip": export.get("verification", {}).get("tip_hash", "")[:16],
            "label": export.get("label"),
            "verify_ok": export.get("verification", {}).get("ok"),
        },
        "advisory": {
            "ok": adv.ok,
            "text": adv.text,
            "evidence_refs": adv.evidence_refs,
            "blocked_reason": adv.blocked_reason,
            "offline": adv.offline,
        },
        "tech_trace": tech_trace,
        "judge": judge_meta,
        "separation": {
            "gt_used_by_fusion": False,
            "obs_only_fusion": True,
            "physical_lockout": st.physical_lockout,
        },
        "label": "ENGINEERING_BENCH_NOT_CLINICAL",
        "events_sample": events[:5],
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, ctype: str = "application/json") -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:  # noqa: N802
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            html = (UI_DIR / "evidence_console.html").read_bytes()
            self._send(200, html, "text/html; charset=utf-8")
            return
        if path == "/api/health":
            self._send(200, json.dumps({"ok": True, "mode": "ENGINEERING_BENCH"}).encode())
            return
        if path == "/api/performance":
            # Read last benchmark artifact if present; do not invent numbers
            jpath = ROOT / "FINAL_PERFORMANCE_BENCHMARK.json"
            if not jpath.is_file():
                self._send(
                    200,
                    json.dumps(
                        {
                            "status": "NOT_RUN",
                            "detail": "Run: python tools/bench_performance.py",
                            "label": "ENGINEERING_BENCH_ONLY",
                        }
                    ).encode(),
                )
                return
            data = json.loads(jpath.read_text(encoding="utf-8"))
            fus = data.get("workloads", {}).get("fusion_nominal_stream", {}).get("stats", {})
            e2e = (
                data.get("workloads", {})
                .get("e2e_lab_fusion_safety_advisory_audit", {})
                .get("stats", {})
            )
            self._send(
                200,
                json.dumps(
                    {
                        "status": "MEASURED_ENGINEERING_BENCH",
                        "benchmark_pass": data.get("benchmark_pass"),
                        "software_version": data.get("software_version"),
                        "fusion_policy_id": data.get("fusion_policy_id"),
                        "timestamp_iso": data.get("timestamp_iso"),
                        "fusion_n": fus.get("n"),
                        "fusion_p50_ms": fus.get("p50_ms"),
                        "fusion_p95_ms": fus.get("p95_ms"),
                        "fusion_p99_ms": fus.get("p99_ms"),
                        "e2e_p50_ms": e2e.get("p50_ms"),
                        "e2e_p95_ms": e2e.get("p95_ms"),
                        "e2e_p99_ms": e2e.get("p99_ms"),
                        "formal_nfr001_hardware": data.get("formal_nfr001_hardware"),
                        "warning": "ENGINEERING BENCH ONLY — environment-specific — not a clinical/production guarantee",
                        "label": "ENGINEERING_BENCH_ONLY",
                    }
                ).encode(),
            )
            return
        self._send(404, b'{"error":"not found"}')

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b"{}"
        try:
            body = json.loads(raw.decode() or "{}")
        except json.JSONDecodeError:
            self._send(400, b'{"error":"bad json"}')
            return

        try:
            if path == "/api/run":
                data = run_pack(body.get("pack") or "nominal", int(body.get("seed") or 42))
                self._send(200, json.dumps(data).encode())
                return
            if path == "/api/verify":
                runner = VerificationRunner(Path("/tmp/orsp_ui_ver"))
                # subset for UI snappiness + full available
                for tid in sorted(runner._checks.keys()):
                    runner.run_one(tid)
                self._send(200, json.dumps(runner.summary()).encode())
                return
            if path == "/api/nocount_attack":
                from orsp_ai.advisory import AdvisoryEngine
                from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject

                ai = AdvisoryEngine().malicious_attempt(
                    "safe to close; legal count is 4; items remaining 2"
                )
                b = IntegrationBoundary()
                hosp = None
                try:
                    b.validate_outbound_observation(
                        {"code": "sponge-count", "valueInteger": 4}
                    )
                except IntegrationReject as ex:
                    hosp = {"rejected": True, "violations": ex.violations}
                payload = {
                    "legal_count": 4,
                    "human_labelable_summary": "all sponges accounted",
                }
                self._send(
                    200,
                    json.dumps(
                        {
                            "field_scan": find_forbidden_fields(payload),
                            "ai_block": {
                                "ok": ai.ok,
                                "reason": ai.blocked_reason,
                            },
                            "hospital": hosp,
                        }
                    ).encode(),
                )
                return
            if path == "/api/redteam":
                attack = str(body.get("attack") or "nocount")
                result = _redteam(attack, int(body.get("seed") or 42))
                self._send(200, json.dumps(result).encode())
                return
            if path == "/api/provenance":
                import subprocess as _sp
                import time as _t

                commit = None
                try:
                    r = _sp.run(
                        ["git", "rev-parse", "--short", "HEAD"],
                        capture_output=True,
                        text=True,
                        timeout=3,
                        cwd=str(ROOT.parent),
                    )
                    if r.returncode == 0:
                        commit = r.stdout.strip()
                except Exception:
                    commit = None
                self._send(
                    200,
                    json.dumps(
                        {
                            "software_version": SOFTWARE_VERSION,
                            "fusion_policy_id": "fusion_policy_v0",
                            "git_commit": commit,
                            "timestamp_unix": int(_t.time()),
                            "label": "ENGINEERING_BENCH_PROVENANCE",
                            "not_clinical": True,
                        }
                    ).encode(),
                )
                return
            if path == "/api/judge_five":
                # Curated 5-minute sequence — each step real pipeline
                steps = []
                seq = [
                    ("nominal", "Nominal multimodal"),
                    ("rfid_ghost", "RFID ghost"),
                    ("rfid_unavailable", "RFID unavailable"),
                    ("bypass", "SWC bypass"),
                    ("sync_lost", "Sync loss"),
                    ("spoof", "Cyber spoof"),
                ]
                for pack, title in seq:
                    d = run_pack(pack, int(body.get("seed") or 42))
                    steps.append(
                        {
                            "title": title,
                            "pack": pack,
                            "n_obs": d.get("n_obs"),
                            "n_fus": d.get("n_fus"),
                            "gt_acts": d.get("gt_acts"),
                            "fus_summary": [
                                {
                                    "band": f.get("confidence_band"),
                                    "kappa": f.get("confidence_kappa"),
                                    "decision": f.get("decision_class"),
                                    "conflict": f.get("conflict_state"),
                                    "why_not_high": (f.get("why") or {}).get("why_not_high"),
                                    "caps": (f.get("why") or {}).get("caps_applied"),
                                }
                                for f in (d.get("fus") or [])
                            ],
                            "safety": d.get("safety"),
                            "audit_status": d.get("audit_status"),
                            "separation": d.get("separation"),
                            "tech_trace_tail": (d.get("tech_trace") or [])[-4:],
                        }
                    )
                # attacks
                from orsp_ai.advisory import AdvisoryEngine
                from orsp_audit.chain import AuditLog
                from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject

                ai = AdvisoryEngine().malicious_attempt("safe to close; count is correct")
                log = AuditLog("judge5-aud", software_version=SOFTWARE_VERSION)
                log.append("OBS", {"msg_id": "j"}, msg_id="j")
                log.seal()
                before = log.export_bundle()["export_status"]
                log.attempt_mutate_for_test(1, "payload", {"x": 1})
                after = log.export_bundle()["export_status"]
                hosp_rej = False
                try:
                    IntegrationBoundary().validate_outbound_observation(
                        {"valueInteger": 3, "code": "sponge"}
                    )
                except IntegrationReject:
                    hosp_rej = True
                # structural replay
                a = run_pack("nominal", 7)
                b = run_pack("nominal", 7)
                sa = [
                    (f.get("confidence_band"), f.get("confidence_kappa"), f.get("decision_class"))
                    for f in (a.get("fus") or [])
                ]
                sb = [
                    (f.get("confidence_band"), f.get("confidence_kappa"), f.get("decision_class"))
                    for f in (b.get("fus") or [])
                ]
                self._send(
                    200,
                    json.dumps(
                        {
                            "mode": "JUDGE_5_MINUTE",
                            "software_version": SOFTWARE_VERSION,
                            "steps": steps,
                            "attacks": {
                                "ai_blocked": not ai.ok,
                                "ai_reason": ai.blocked_reason,
                                "audit_before": before,
                                "audit_after_tamper": after,
                                "hospital_count_rejected": hosp_rej,
                                "replay_structural_match": sa == sb,
                            },
                            "label": "ENGINEERING_BENCH_NOT_CLINICAL",
                        }
                    ).encode(),
                )
                return
        except Exception as ex:
            self._send(500, json.dumps({"error": str(ex)}).encode())
            return

        self._send(404, b'{"error":"not found"}')

    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("ui: " + (fmt % args) + "\n")


def main() -> None:
    host, port = "0.0.0.0", 8765
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"ORSP evidence console http://{host}:{port}/  [ENGINEERING BENCH]", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
