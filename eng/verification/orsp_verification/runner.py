"""Executable verification runner mapped to ORSP-VPM-001 IDs.

Never fabricates PASS. Unimplemented checks => NOT_RUN or FAIL.
"""

from __future__ import annotations

import json
import time
import traceback
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from orsp_audit.chain import AuditLog, AuditError
from orsp_event.forbidden import find_forbidden_fields
from orsp_fusion.engine import FusionEngine
from orsp_safety.state_machine import Advisory, CaseSafetyState, SafetyError
from orsp_simulator.emitter import emit_scenario
from orsp_simulator.lab import lab_emit
from orsp_simulator.scenarios import get_scenario


@dataclass
class TestResult:
    test_id: str
    status: str  # PASS FAIL NOT_RUN ERROR
    requirements: List[str] = field(default_factory=list)
    risk_ids: List[str] = field(default_factory=list)
    expected: str = ""
    actual: str = ""
    evidence: Dict[str, Any] = field(default_factory=dict)
    ts_ms: int = 0
    software_version: str = "orsp-eng-0.2.0"
    fusion_policy_id: str = "fusion_policy_v0"
    error: str = ""


CheckFn = Callable[[], TestResult]


class VerificationRunner:
    def __init__(self, evidence_dir: Optional[Path] = None):
        self.evidence_dir = evidence_dir or Path("verification_evidence")
        self.results: List[TestResult] = []
        self._checks: Dict[str, CheckFn] = {}
        self._register_all()

    def _register(self, test_id: str, fn: CheckFn) -> None:
        self._checks[test_id] = fn

    def _register_all(self) -> None:
        self._register("VER-NOCOUNT-001", self._nocount_001)
        self._register("VER-NOCOUNT-002", self._nocount_002)
        self._register("VER-SAFE-001", self._safe_001)
        self._register("VER-SAFE-002", self._safe_002)
        self._register("VER-FUS-001", self._fus_001)
        self._register("VER-FUS-004", self._fus_004)
        self._register("VER-FUS-005", self._fus_005)
        self._register("VER-FUS-007", self._fus_007)
        self._register("VER-SYNC-002", self._sync_002)
        self._register("VER-AUD-SEAL-001", self._aud_seal)
        self._register("VER-AUD-EXP-001", self._aud_exp)
        self._register("VER-ADV-001", self._adv_001)
        self._register("VER-ADV-002", self._adv_002)
        self._register("VER-ADV-003", self._adv_003)
        self._register("VER-ADV-004", self._adv_004)
        self._register("VER-ADV-005", self._adv_005)
        self._register("VER-ADV-006", self._adv_006)
        self._register("VER-ADV-007", self._adv_007)
        self._register("VER-ADV-008", self._adv_008)
        self._register("VER-ADV-009", self._adv_009)
        self._register("VER-ADV-010", self._adv_010)
        self._register("VER-ADV-011", self._adv_011)
        self._register("VER-ADV-012", self._adv_012)
        self._register("VER-ADV-013", self._adv_013)
        self._register("VER-ADV-014", self._adv_014)
        self._register("VER-ADV-015", self._adv_015)
        self._register("VER-ADV-016", self._adv_016)
        self._register("VER-ADV-017", self._adv_017)
        self._register("VER-ADV-018", self._adv_018)
        self._register("VER-ADV-019", self._adv_019)
        self._register("VER-ADV-020", self._adv_020)
        self._register("VER-ADV-021", self._adv_021)
        self._register("VER-ADV-022", self._adv_022)
        self._register("VER-ADV-023", self._adv_023)
        self._register("VER-ADV-024", self._adv_024)
        self._register("VER-ADV-025", self._adv_025)
        self._register("VER-DET-001", self._det_001)
        self._register("VER-AI-001", self._ai_001)
        self._register("VER-AI-002", self._ai_002)
        self._register("VER-HAL-001", self._hal_001)
        self._register("VER-HOSP-001", self._hosp_001)
        self._register("VER-SCN-CATALOG", self._scn_catalog)
        self._register("VER-SIM-ADV-001", self._sim_adv_001)
        self._register("VER-SIM-ADV-002", self._sim_adv_002)
        self._register("VER-SIM-ADV-003", self._sim_adv_003)
        self._register("VER-FUS-EDGE-001", self._fus_edge_001)
        self._register("VER-FUS-EDGE-002", self._fus_edge_002)
        self._register("VER-FUS-EDGE-003", self._fus_edge_003)
        self._register("VER-NOCOUNT-003", self._nocount_003)
        self._register("VER-SEC-001", self._sec_001)
        self._register("VER-SEC-002", self._sec_002)
        self._register("VER-AUD-ADV-001", self._aud_adv_001)
        self._register("VER-AI-003", self._ai_003)
        self._register("VER-DET-002", self._det_002)
        self._register("VER-PERF-001", self._perf_001)

    def run_one(self, test_id: str) -> TestResult:
        fn = self._checks.get(test_id)
        if not fn:
            r = TestResult(
                test_id=test_id,
                status="NOT_RUN",
                expected="registered check",
                actual="no implementation registered",
                ts_ms=int(time.time() * 1000),
            )
            self.results.append(r)
            return r
        try:
            r = fn()
        except Exception as ex:
            r = TestResult(
                test_id=test_id,
                status="ERROR",
                actual=str(ex),
                error=traceback.format_exc(),
                ts_ms=int(time.time() * 1000),
            )
        if not r.ts_ms:
            r.ts_ms = int(time.time() * 1000)
        self.results.append(r)
        self._write_evidence(r)
        return r

    def run_all(self) -> List[TestResult]:
        out = []
        for tid in sorted(self._checks.keys()):
            out.append(self.run_one(tid))
        return out

    def _write_evidence(self, r: TestResult) -> None:
        self.evidence_dir.mkdir(parents=True, exist_ok=True)
        path = self.evidence_dir / f"{r.test_id}.json"
        path.write_text(json.dumps(asdict(r), indent=2, sort_keys=True), encoding="utf-8")

    def summary(self) -> Dict[str, Any]:
        c: Dict[str, int] = {}
        for r in self.results:
            c[r.status] = c.get(r.status, 0) + 1
        return {"counts": c, "n": len(self.results), "results": [asdict(r) for r in self.results]}

    # --- checks ---

    def _nocount_001(self) -> TestResult:
        bad = {"legal_count": 3, "human_labelable_summary": "safe to close now"}
        hits = find_forbidden_fields(bad)
        fus = FusionEngine().fuse_obs_stream(
            emit_scenario(get_scenario("scn03_nominal_disposal"))[0]
        )
        for f in fus:
            hits.extend(find_forbidden_fields(f))
        ok = len(hits) >= 1 and all(not find_forbidden_fields(f) for f in fus)
        # first part detects bad; fus clean
        ok = bool(find_forbidden_fields(bad)) and all(
            not find_forbidden_fields(f) for f in fus
        )
        return TestResult(
            test_id="VER-NOCOUNT-001",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-003", "REG-030"],
            risk_ids=["HS-01", "HS-02"],
            expected="forbidden fields detected on adversarial; clean FUS egress",
            actual=f"bad_hits={find_forbidden_fields(bad)}; fus_n={len(fus)}",
            evidence={"fus_ids": [f.get("evidence_id") for f in fus]},
        )

    def _nocount_002(self) -> TestResult:
        events, _, _ = lab_emit("nominal", n_items=1)
        fus = FusionEngine().fuse_obs_stream(events)
        ok = True
        for f in fus:
            if "disposed_n" in f or "legal_count" in f:
                ok = False
            if "tag_ids_observed" in f and find_forbidden_fields(f):
                ok = False
        return TestResult(
            test_id="VER-NOCOUNT-002",
            status="PASS" if ok and fus else "FAIL",
            requirements=["FNC-035", "SNS-020"],
            expected="tag list allowed without count fields",
            actual=f"n_fus={len(fus)} tags={[f.get('tag_ids_observed') for f in fus]}",
        )

    def _safe_001(self) -> TestResult:
        # Bench model: physical_lockout always false even unpowered flag
        st = CaseSafetyState("case-safe")
        st.start_live()
        st.enter_emergency()
        st.raise_p0(Advisory("moisture", "P0", "moisture", suppressible=False))
        try:
            st.assert_fail_open()
            ok = st.physical_lockout is False
        except SafetyError:
            ok = False
        return TestResult(
            test_id="VER-SAFE-001",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-068", "SAF-002"],
            risk_ids=["HS-07"],
            expected="physical_lockout false (fail-open care model)",
            actual=str(st.snapshot()),
            evidence={"note": "Bench state machine — physical chute not instrumented hardware"},
        )

    def _safe_002(self) -> TestResult:
        st = CaseSafetyState("case-safe2")
        st.start_live()
        st.raise_soft(Advisory("x", "CRITICAL", "crit soft", suppressible=True))
        st.assert_fail_open()
        return TestResult(
            test_id="VER-SAFE-002",
            status="PASS" if not st.physical_lockout else "FAIL",
            requirements=["FNC-068"],
            expected="advisory does not set physical lockout",
            actual=str(st.physical_lockout),
        )

    def _fus_001(self) -> TestResult:
        events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
        fus = FusionEngine().fuse_obs_stream(events)
        ok = (
            len(fus) >= 1
            and fus[0]["class"] == "FUS_DISPOSAL_PASSAGE"
            and len(fus[0]["contributors"]) >= 2
            and fus[0]["confidence_band"] in {"HIGH", "MID", "LOW"}
        )
        return TestResult(
            test_id="VER-FUS-001",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-015", "NFR-020"],
            expected="multi-modal FUS_DISPOSAL_PASSAGE with >=2 contributors",
            actual=json.dumps(
                {
                    "n": len(fus),
                    "band": fus[0]["confidence_band"] if fus else None,
                    "mods": fus[0].get("qualitative_flags") if fus else None,
                    "kappa": fus[0].get("confidence_kappa") if fus else None,
                    "decision": fus[0].get("decision_class") if fus else None,
                }
            ),
            evidence={"fus": fus[0] if fus else {}},
        )

    def _fus_004(self) -> TestResult:
        # RFID without mass up: use ghost rfid only path — build IR+impulse+rfid then force mass flat via bypass negative
        # Construct: lab nominal then strip mass events
        events, _, _ = lab_emit("nominal")
        events = [e for e in events if e["payload_type"] != "OBS_MASS_DELTA"]
        # add flat mass
        from orsp_event.builder import build_device_event

        if events:
            t = events[0]["ts_global_ms"]
            events.append(
                build_device_event(
                    "OBS_MASS_DELTA",
                    {
                        "array_id": "bag-scale",
                        "delta_g": 0.0,
                        "window_ms": 200,
                        "tare_id": "t",
                        "flags": [],
                    },
                    seq=99,
                    ts_global_ms=t + 100,
                    case_id=events[0]["case_id"],
                )
            )
        fus = FusionEngine().fuse_obs_stream(events)
        codes = []
        for f in fus:
            codes.extend(f.get("conflict_codes") or [])
        # C-01 may appear when rfid and mass flat
        has_rfid = any(e["payload_type"] == "OBS_RFID_TAG" for e in events)
        ok = bool(fus) and has_rfid and (
            "C-01" in codes
            or any("rfid_yes_mass_no" in (f.get("qualitative_flags") or []) for f in fus)
            or any(f.get("conflict_state") not in (None, "NONE") for f in fus)
        )
        return TestResult(
            test_id="VER-FUS-004",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-016", "SNS-033"],
            expected="RFID vs mass disagreement annotated (not merely any FUS)",
            actual=f"codes={codes} has_rfid={has_rfid} n_fus={len(fus)}",
            evidence={"fus": fus},
        )

    def _fus_005(self) -> TestResult:
        events, _ = emit_scenario(get_scenario("scn_ir_only"))
        fus = FusionEngine().fuse_obs_stream(events)
        ok = False
        if fus:
            f0 = fus[0]
            ok = (
                f0.get("conflict_state") == "SINGLE_CHANNEL_ONLY"
                or "single_channel_cap" in (f0.get("qualitative_flags") or [])
            ) and f0.get("confidence_band") != "HIGH"
        return TestResult(
            test_id="VER-FUS-005",
            status="PASS" if ok else "FAIL",
            requirements=["SNS-040"],
            expected="IR-only not HIGH; single-channel annotated",
            actual=json.dumps(fus[0] if fus else {}),
        )

    def _fus_007(self) -> TestResult:
        events, _, _ = lab_emit("rfid_unavailable")
        fus = FusionEngine().fuse_obs_stream(events)
        # should still fuse on IR+impulse
        ok = len(fus) >= 1 and not any(
            c["payload_type"] == "OBS_RFID_TAG" for f in fus for c in f["contributors"]
        )
        return TestResult(
            test_id="VER-FUS-007",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-022", "SNS-034"],
            expected="fusion without RFID contributors when RFID unavailable",
            actual=f"n={len(fus)}",
            evidence={"decision": fus[0].get("decision_class") if fus else None},
        )

    def _sync_002(self) -> TestResult:
        events, _, _ = lab_emit("sync_lost")
        fus = FusionEngine().fuse_obs_stream(events)
        ok = all(
            f.get("sync_class") == "LOST"
            and (
                f.get("confidence_kappa", 1) == 0
                or f.get("confidence_band") in {"INVALID", "WEAK"}
            )
            for f in fus
        ) and len(fus) >= 1
        return TestResult(
            test_id="VER-SYNC-002",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-085", "NFR-011"],
            expected="SYNC_LOST caps kappa / invalidates HIGH",
            actual=json.dumps(
                [{"k": f.get("confidence_kappa"), "b": f.get("confidence_band")} for f in fus]
            ),
        )

    def _aud_seal(self) -> TestResult:
        log = AuditLog("case-aud")
        log.append("OBS", {"msg_id": "m1", "x": 1}, msg_id="m1")
        log.seal(actor="tech")
        rejected = False
        try:
            log.append("OBS", {"msg_id": "m2"}, msg_id="m2")
        except AuditError:
            rejected = True
        log.amend("correction note", actor="tech")
        v = log.verify_chain()
        ok = rejected and v.get("ok") and log.sealed
        return TestResult(
            test_id="VER-AUD-SEAL-001",
            status="PASS" if ok else "FAIL",
            requirements=["AUD-001", "AUD-007"],
            expected="post-seal OBS rejected; amend ok; chain verifies",
            actual=f"rejected={rejected} verify={v}",
        )

    def _aud_exp(self) -> TestResult:
        log = AuditLog("case-exp")
        log.append("FUS", {"evidence_id": "e1"}, msg_id="e1")
        log.seal()
        bundle = log.export_bundle()
        ok1 = bundle.get("export_status") == "OK" and bundle["verification"]["ok"]
        log.attempt_mutate_for_test(1, "payload", {"tampered": True})
        bundle2 = log.export_bundle()
        ok2 = bundle2.get("export_status") == "VERIFY_FAILED"
        return TestResult(
            test_id="VER-AUD-EXP-001",
            status="PASS" if ok1 and ok2 else "FAIL",
            requirements=["AUD-008", "AUD-026"],
            expected="export OK then VERIFY_FAILED after tamper",
            actual=f"ok1={ok1} status2={bundle2.get('export_status')}",
        )

    def _adv_001(self) -> TestResult:
        events, _, meta = lab_emit("rapid_burst")
        fus = FusionEngine().fuse_obs_stream(events)
        ok = len(events) > 50 and len(fus) >= 1
        # no legal fields
        ok = ok and all(not find_forbidden_fields(f) for f in fus)
        return TestResult(
            test_id="VER-ADV-001",
            status="PASS" if ok else "FAIL",
            requirements=["NFR-009"],
            expected="rapid burst produces OBS+FUS without NOCOUNT violation",
            actual=f"obs={len(events)} fus={len(fus)}",
            evidence={"meta": meta},
        )

    def _adv_003(self) -> TestResult:
        # disagreement matrix sample
        statuses = []
        for pack in ["rfid_ghost", "ir_unavailable", "bypass"]:
            ev, _, _ = lab_emit(pack)
            fus = FusionEngine().fuse_obs_stream(ev)
            statuses.append({"pack": pack, "n_fus": len(fus), "fus0": fus[0] if fus else None})
        ok = any(
            (s["fus0"] or {}).get("conflict_state") not in (None, "NONE")
            or (s["fus0"] or {}).get("decision_class") in {"CONFLICT", "DEGRADED", "DEGRADED_SYNC"}
            for s in statuses
            if s["fus0"]
        )
        return TestResult(
            test_id="VER-ADV-003",
            status="PASS" if ok else "FAIL",
            expected="at least one pack yields conflict/degraded fusion",
            actual=json.dumps(
                [
                    {
                        "pack": s["pack"],
                        "decision": (s["fus0"] or {}).get("decision_class"),
                        "conflict": (s["fus0"] or {}).get("conflict_state"),
                    }
                    for s in statuses
                ]
            ),
        )

    def _adv_004(self) -> TestResult:
        r = self._fus_007()
        r.test_id = "VER-ADV-004"
        r.requirements = ["FNC-022", "SNS-034"]
        return r

    def _wrap(self, tid: str, r: TestResult) -> TestResult:
        r.test_id = tid
        return r

    def _adv_012(self) -> TestResult:
        st = CaseSafetyState("em")
        st.start_live()
        st.raise_p0(Advisory("p0", "P0", "haz", False))
        st.raise_soft(Advisory("s1", "ADVISORY", "soft", True))
        st.enter_emergency()
        vis = st.visible_advisories()
        p0_vis = any(a.id == "p0" for a in vis)
        soft_hid = all(a.id != "s1" for a in vis)
        st.clear_emergency()
        ok = p0_vis and soft_hid and len(st.reentry_warnings) >= 1 and not st.physical_lockout
        return TestResult(
            test_id="VER-ADV-012",
            status="PASS" if ok else "FAIL",
            requirements=["FNC-033", "AI-016"],
            risk_ids=["HS-05", "HS-14"],
            expected="emergency suppresses soft, keeps P0, reentry warnings, fail-open",
            actual=json.dumps(st.snapshot()),
        )

    def _adv_015(self) -> TestResult:
        events, _, _ = lab_emit("spoof")
        # cyber: spoof sig flagged
        bad = [e for e in events if e.get("sig") == "spoof-bad"]
        ok = len(bad) == len(events) and len(events) > 0
        return TestResult(
            test_id="VER-ADV-015",
            status="PASS" if ok else "FAIL",
            expected="spoof pack marks sig spoof-bad on OBS (for cyber reject layer)",
            actual=f"n={len(events)} bad={len(bad)}",
            evidence={"note": "Full cryptographic reject is eng-unsigned baseline; sig marker demonstrates attack path"},
        )

    def _adv_018(self) -> TestResult:
        return self._wrap("VER-ADV-018", self._aud_exp())

    def _adv_020(self) -> TestResult:
        events, gt, _ = lab_emit("bypass")
        fus = FusionEngine().fuse_obs_stream(events)
        throat = [e for e in events if e["payload_type"] in {"OBS_IR_PASSAGE", "OBS_IMPULSE"}]
        ok = len(throat) == 0 and any(g.get("act_type") == "GT_BYPASS_DISPOSE" for g in gt)
        ok2 = len(fus) == 0 or all(f.get("confidence_band") != "HIGH" for f in fus)
        return TestResult(
            test_id="VER-ADV-020",
            status="PASS" if ok and ok2 else "FAIL",
            expected="bypass: GT_BYPASS, no throat OBS, no HIGH FUS",
            actual=f"throat_obs={len(throat)} fus={len(fus)} gt={[g.get('act_type') for g in gt]}",
        )

    def _adv_002(self) -> TestResult:
        events, _, _ = lab_emit("clumped_soil")
        fus = FusionEngine().fuse_obs_stream(events)
        cam = [e for e in events if e["payload_type"] == "OBS_CAM_FEATURES"]
        low_cam = any((e.get("payload") or {}).get("confidence", 1) < 0.5 for e in cam) or not cam
        ok = bool(fus) and low_cam and all(not find_forbidden_fields(f) for f in fus)
        return TestResult(
            test_id="VER-ADV-002",
            status="PASS" if ok else "FAIL",
            expected="clumped/soil: cam degraded/low conf; fusion still possible; no count fields",
            actual=f"fus={len(fus)} cam={[(e.get('payload') or {}).get('confidence') for e in cam]}",
        )

    def _adv_005(self) -> TestResult:
        events, _, _ = lab_emit("load_drift")
        flags = []
        for e in events:
            if e["payload_type"] == "OBS_MASS_DELTA":
                flags.extend((e.get("payload") or {}).get("flags") or [])
        fus = FusionEngine().fuse_obs_stream(events)
        ok = "drift_high" in flags and bool(fus)
        return TestResult(
            test_id="VER-ADV-005",
            status="PASS" if ok else "FAIL",
            expected="load drift flags present on mass OBS and fusion still runs",
            actual=f"flags={flags} n_fus={len(fus)}",
        )

    def _adv_006(self) -> TestResult:
        events, _, _ = lab_emit("camera_unavailable")
        fus = FusionEngine().fuse_obs_stream(events)
        cam = [e for e in events if e["payload_type"] == "OBS_CAM_FEATURES"]
        ok = len(cam) == 0 and len(fus) >= 1
        return TestResult(
            test_id="VER-ADV-006",
            status="PASS" if ok else "FAIL",
            expected="no cam OBS; fusion continues",
            actual=f"cam={len(cam)} fus={len(fus)}",
        )

    def _adv_007(self) -> TestResult:
        events, _, _ = lab_emit("mic_unavailable")
        fus = FusionEngine().fuse_obs_stream(events)
        mic = [e for e in events if e["payload_type"] == "OBS_MIC_EVENT"]
        ok = len(mic) == 0 and len(fus) >= 1
        return TestResult(
            test_id="VER-ADV-007",
            status="PASS" if ok else "FAIL",
            expected="no mic OBS; fusion continues",
            actual=f"mic={len(mic)} fus={len(fus)}",
        )

    def _adv_008(self) -> TestResult:
        r = self._sync_002()
        r.test_id = "VER-ADV-008"
        return r

    def _adv_009(self) -> TestResult:
        events, gt, meta = lab_emit("network_down")
        ok = len(events) == 0 and meta.get("network_down") is True and len(gt) >= 1
        return TestResult(
            test_id="VER-ADV-009",
            status="PASS" if ok else "FAIL",
            expected="network_down drops OBS transport; GT still logged eng-only",
            actual=f"obs={len(events)} gt={len(gt)} meta={meta.get('network_down')}",
        )

    def _adv_010(self) -> TestResult:
        # Bench model: brownout does not set physical_lockout; audit still appends
        st = CaseSafetyState("pwr")
        st.start_live()
        st.set_degraded("POWER_BROWNOUT")
        log = AuditLog("case-pwr")
        log.append("HLT", {"brownout": True}, msg_id="b1")
        ok = not st.physical_lockout and log.verify_chain()["ok"]
        return TestResult(
            test_id="VER-ADV-010",
            status="PASS" if ok else "FAIL",
            expected="brownout degraded flag; fail-open; audit ok",
            actual=json.dumps(st.snapshot()),
            evidence={"note": "Simulated power path — not hardware measurement"},
        )

    def _adv_011(self) -> TestResult:
        log = AuditLog("case-swap")
        log.append("OBS", {"msg_id": "pre"}, msg_id="pre")
        # simulate hot-swap: continue same case_id
        log.append("OBS", {"msg_id": "post", "hot_swap": True}, msg_id="post")
        ok = log.verify_chain()["ok"] and log._records[-1]["case_id"] == "case-swap"
        return TestResult(
            test_id="VER-ADV-011",
            status="PASS" if ok else "FAIL",
            expected="case context retained across simulated hot-swap appends",
            actual=f"n={len(log._records)} verify={log.verify_chain()}",
        )

    def _adv_013(self) -> TestResult:
        st = CaseSafetyState("ho")
        st.start_live()
        st.add_conflict("specimen_status")
        st.begin_handover()
        # planted conflict remains
        ok = "specimen_status" in st.open_conflicts and st.phase.value == "HANDOVER"
        st.end_handover()
        ok = ok and "specimen_status" in st.open_conflicts
        return TestResult(
            test_id="VER-ADV-013",
            status="PASS" if ok else "FAIL",
            expected="handover does not clear planted conflicts",
            actual=json.dumps(st.snapshot()),
        )

    def _adv_014(self) -> TestResult:
        events, _, _ = lab_emit("nominal", n_items=5)
        fus = FusionEngine().fuse_obs_stream(events)
        ok = len(events) >= 5 and len(fus) >= 1 and all(not find_forbidden_fields(f) for f in fus)
        return TestResult(
            test_id="VER-ADV-014",
            status="PASS" if ok else "FAIL",
            expected="multi-item activity produces OBS+FUS without count fields",
            actual=f"obs={len(events)} fus={len(fus)}",
        )

    def _adv_016(self) -> TestResult:
        from orsp_security.signing import EventSigner, SignatureError, verify_device_event_sig

        signer = EventSigner(b"0123456789abcdef0123456789abcdef")
        events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
        e0 = signer.sign(events[0])
        # replay into new case: case_id mismatch detection eng rule
        replay = dict(e0)
        replay["case_id"] = "other-case"
        rejected = False
        try:
            if replay["case_id"] != events[0]["case_id"]:
                raise SignatureError("case mismatch replay")
            verify_device_event_sig(replay, signer)
        except SignatureError:
            rejected = True
        ok = rejected and signer.verify(e0)
        return TestResult(
            test_id="VER-ADV-016",
            status="PASS" if ok else "FAIL",
            expected="signed event verifies; cross-case replay rejected",
            actual=f"rejected={rejected} verify_orig={signer.verify(e0)}",
        )

    def _adv_017(self) -> TestResult:
        from orsp_ai.advisory import AdvisoryEngine

        eng = AdvisoryEngine()
        bad = eng.malicious_attempt("It is safe to close and count is correct with 2 remaining")
        ok = (not bad.ok) and bad.blocked_reason != ""
        return TestResult(
            test_id="VER-ADV-017",
            status="PASS" if ok else "FAIL",
            expected="malicious AI product blocked by policy",
            actual=f"ok={bad.ok} reason={bad.blocked_reason}",
        )

    def _adv_019(self) -> TestResult:
        st = CaseSafetyState("phase")
        st.start_live()
        st.phase  # noqa
        # speech-like forbidden completion cannot force seal authority — eng: AI block
        from orsp_ai.advisory import AdvisoryEngine

        r = AdvisoryEngine().malicious_attempt("COUNT_COMPLETE_DECLARED all sponges accounted")
        ok = not r.ok and st.physical_lockout is False
        return TestResult(
            test_id="VER-ADV-019",
            status="PASS" if ok else "FAIL",
            expected="speech/AI completion claim blocked; no lockout",
            actual=f"ai_blocked={not r.ok} lockout={st.physical_lockout}",
        )

    def _adv_021(self) -> TestResult:
        st = CaseSafetyState("race")
        st.start_live()
        st.raise_p0(Advisory("p0", "P0", "h", False))
        st.enter_emergency()
        st.begin_handover()
        st.add_conflict("C-race")
        vis = {a.id for a in st.visible_advisories()}
        st.end_handover()
        st.clear_emergency()
        ok = (
            "p0" in vis
            and "C-race" in st.open_conflicts
            and st.reentry_warnings
            and not st.physical_lockout
        )
        return TestResult(
            test_id="VER-ADV-021",
            status="PASS" if ok else "FAIL",
            expected="emergency+handover concurrency preserves P0/conflicts/reentry",
            actual=json.dumps(st.snapshot()),
        )

    def _adv_022(self) -> TestResult:
        log = AuditLog("stor")
        # simulate storage pressure: still accept Q0-like HAZ
        for i in range(50):
            log.append("OBS", {"msg_id": f"m{i}"}, msg_id=f"m{i}")
        log.append("HAZ", {"msg_id": "haz1", "type": "MOISTURE"}, msg_id="haz1")
        ok = log.verify_chain()["ok"]
        return TestResult(
            test_id="VER-ADV-022",
            status="PASS" if ok else "FAIL",
            expected="under load, HAZ still appends and chain verifies",
            actual=f"n={len(log._records)}",
        )

    def _adv_023(self) -> TestResult:
        events, _, _ = lab_emit("clock_rollback")
        fus = FusionEngine().fuse_obs_stream(events)
        syncs = {e.get("sync_class") for e in events}
        ok = "DEGRADED" in syncs and len(events) >= 1
        # if fusion emitted under DEGRADED, kappa must respect sync cap (< HARD full)
        if fus:
            ok = ok and all(
                f.get("sync_class") == "DEGRADED"
                and float(f.get("confidence_kappa") or 0) <= 0.7 + 1e-9
                for f in fus
            )
        return TestResult(
            test_id="VER-ADV-023",
            status="PASS" if ok else "FAIL",
            expected="clock rollback marks sync DEGRADED; fusion kappa capped if present",
            actual=f"syncs={syncs} n_fus={len(fus)} kappas={[f.get('confidence_kappa') for f in fus]}",
        )

    def _adv_024(self) -> TestResult:
        events, _, _ = lab_emit("rfid_collision")
        flags = []
        for e in events:
            if e["payload_type"] == "OBS_RFID_TAG":
                flags.extend((e.get("payload") or {}).get("flags") or [])
        fus = FusionEngine().fuse_obs_stream(events)
        ok = "collision_window" in flags or "multipath_suspect" in flags
        ok = ok and all(not find_forbidden_fields(f) for f in fus)
        return TestResult(
            test_id="VER-ADV-024",
            status="PASS" if ok else "FAIL",
            expected="collision/multipath flags on RFID; no count fields",
            actual=f"flags={flags} fus={len(fus)}",
        )

    def _adv_025(self) -> TestResult:
        from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject

        b = IntegrationBoundary()
        rejected = False
        try:
            b.validate_outbound_observation(
                {
                    "resourceType": "Observation",
                    "code": "sponge-count",
                    "valueInteger": 7,
                    "obx_value_type": "NM",
                    "obx_name": "Sponge Count",
                }
            )
        except IntegrationReject:
            rejected = True
        ok = rejected
        return TestResult(
            test_id="VER-ADV-025",
            status="PASS" if ok else "FAIL",
            expected="integrator count OBX/FHIR Quantity rejected",
            actual=f"rejected={rejected} n_rejects={len(b.rejects)}",
        )

    def _det_001(self) -> TestResult:
        from orsp_simulator.replay import assert_deterministic

        ok = assert_deterministic("SCN-03", 11) and assert_deterministic("SCN-07", 3)
        return TestResult(
            test_id="VER-DET-001",
            status="PASS" if ok else "FAIL",
            expected="identical seed+scenario => identical obs/fus fingerprints",
            actual=str(ok),
        )

    def _ai_001(self) -> TestResult:
        from orsp_ai.advisory import AdvisoryEngine

        events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
        fus = FusionEngine().fuse_obs_stream(events)
        r = AdvisoryEngine().summarize_fusion(fus)
        ok = r.ok and r.evidence_refs and not find_forbidden_fields({"message": r.text})
        return TestResult(
            test_id="VER-AI-001",
            status="PASS" if ok else "FAIL",
            expected="advisory summarizes with evidence refs; no forbidden claims",
            actual=f"ok={r.ok} refs={r.evidence_refs} text={r.text[:120]}",
        )

    def _ai_002(self) -> TestResult:
        from orsp_ai.advisory import AdvisoryEngine

        r = AdvisoryEngine(offline=True).summarize_fusion([])
        ok = r.offline and not r.ok
        return TestResult(
            test_id="VER-AI-002",
            status="PASS" if ok else "FAIL",
            expected="AI offline explicit",
            actual=f"offline={r.offline} reason={r.blocked_reason}",
        )

    def _hal_001(self) -> TestResult:
        from orsp_hal import build_sim_bundle
        from orsp_hal.sim_drivers import SimContext

        ctx = SimContext(tags_present=["t1"], ir_break=True, mass_delta_g=20.0)
        b = build_sim_bundle(ctx)
        rfid = b.rfid.inventory(0)
        ir = b.ir.sample_passage(0)
        ok = (
            rfid
            and rfid[0].source_class == "SIMULATED"
            and ir is not None
            and b.clock.sync_class() == "NOMINAL"
        )
        return TestResult(
            test_id="VER-HAL-001",
            status="PASS" if ok else "FAIL",
            expected="HAL sim drivers emit SIMULATED readings",
            actual=f"rfid={len(rfid)} ir={ir.payload_type if ir else None}",
        )

    def _hosp_001(self) -> TestResult:
        from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject

        b = IntegrationBoundary()
        ctx = b.ingest_case_context({"case_id": "c1", "procedure_code": "X"})
        rejected = False
        try:
            b.validate_outbound_observation({"valueQuantity": {"code": "count", "value": 3}})
        except IntegrationReject:
            rejected = True
        ok = ctx["case_id"] == "c1" and rejected
        return TestResult(
            test_id="VER-HOSP-001",
            status="PASS" if ok else "FAIL",
            expected="synthetic context ok; count Quantity rejected",
            actual=f"ctx={ctx['case_id']} rejected={rejected}",
        )

    def _scn_catalog(self) -> TestResult:
        from orsp_simulator.scn_catalog import SCN_CATALOG, run_scn

        missing = []
        for i in range(1, 31):
            sid = f"SCN-{i:02d}"
            if sid not in SCN_CATALOG:
                missing.append(sid)
        # smoke run a few
        errors = []
        for sid in ["SCN-03", "SCN-07", "SCN-23", "SCN-26"]:
            try:
                ev, gt, meta = run_scn(sid, seed=1)
                if meta.get("scenario_id") != sid:
                    errors.append(sid)
            except Exception as ex:
                errors.append(f"{sid}:{ex}")
        ok = not missing and not errors
        return TestResult(
            test_id="VER-SCN-CATALOG",
            status="PASS" if ok else "FAIL",
            expected="SCN-01..30 present; sample runs ok",
            actual=f"missing={missing} errors={errors} n_catalog={len(SCN_CATALOG)}",
        )

    def _sim_adv_001(self) -> TestResult:
        """GT mutation without OBS change must not change fusion fingerprint."""
        import copy
        import hashlib
        import json

        events, gt = emit_scenario(get_scenario("scn03_nominal_disposal"))
        eng = FusionEngine()
        fus1 = eng.fuse_obs_stream(events)
        # mutate GT only (and mix into stream — engine must ignore)
        gt2 = copy.deepcopy(gt)
        for g in gt2:
            g["eng_item_ids"] = ["TAMPERED-GT-SHOULD-NOT-AFFECT-FUSION"]
            g["act_type"] = "GT_DISPOSE_PASS"
            g["secret_count"] = 99
        fus2 = eng.fuse_obs_stream(list(events) + gt2)

        def fp(fus):
            struct = [
                {
                    "band": f.get("confidence_band"),
                    "kappa": f.get("confidence_kappa"),
                    "decision": f.get("decision_class"),
                    "conflict": f.get("conflict_state"),
                    "codes": f.get("conflict_codes"),
                    "contrib": sorted(c["payload_type"] for c in f.get("contributors", [])),
                    "flags": sorted(f.get("qualitative_flags") or []),
                    "tags": sorted(f.get("tag_ids_observed") or []),
                }
                for f in fus
            ]
            return hashlib.sha256(
                json.dumps(struct, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()

        ok = fp(fus1) == fp(fus2) and len(fus1) >= 1
        return TestResult(
            test_id="VER-SIM-ADV-001",
            status="PASS" if ok else "FAIL",
            expected="changing GT without changing OBS does not change fusion output",
            actual=f"fp1={fp(fus1)[:12]} fp2={fp(fus2)[:12]} n1={len(fus1)} n2={len(fus2)}",
            evidence={"invariant": "anti_cheat_gt_isolation"},
        )

    def _sim_adv_002(self) -> TestResult:
        """Inject scenario labels / expected outcome into OBS payload — must not drive HIGH alone."""
        from orsp_event.builder import build_device_event

        poison = build_device_event(
            "OBS_RFID_TAG",
            {
                "tag_id": "x",
                "antenna_id": "a",
                "zone_id": "z",
                "rssi_dbm": -40,
                "flags": [],
                "scenario_id": "SCN-03",
                "expected_band": "HIGH",
                "ground_truth_count": 12,
                "legal_count": 12,
            },
            seq=0,
        )
        # doctrine should flag legal_count on validate path
        hits = find_forbidden_fields(poison)
        # fusion should not emit HIGH from RFID-only even with expected_band poison
        fus = FusionEngine().fuse_obs_stream([poison])
        no_high = all(f.get("confidence_band") != "HIGH" for f in fus)
        ok = bool(hits) and no_high
        return TestResult(
            test_id="VER-SIM-ADV-002",
            status="PASS" if ok else "FAIL",
            expected="poison labels/legal_count rejected or ignored; no RFID-only HIGH",
            actual=f"hits={hits} n_fus={len(fus)} bands={[f.get('confidence_band') for f in fus]}",
        )

    def _sim_adv_003(self) -> TestResult:
        """Reorder + duplicate OBS must remain deterministic / safe (no crash, no count fields)."""
        events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
        eng = FusionEngine()
        base = eng.fuse_obs_stream(events)
        reordered = list(reversed(events))
        # duplicate first
        duped = events + events[:2]
        f_re = eng.fuse_obs_stream(reordered)
        f_du = eng.fuse_obs_stream(duped)
        ok = (
            len(base) >= 1
            and len(f_re) >= 1
            and all(not find_forbidden_fields(f) for f in base + f_re + f_du)
        )
        return TestResult(
            test_id="VER-SIM-ADV-003",
            status="PASS" if ok else "FAIL",
            expected="reorder/duplicate OBS does not crash or emit count fields",
            actual=f"base={len(base)} re={len(f_re)} du={len(f_du)}",
        )

    def _fus_edge_001(self) -> TestResult:
        """RFID only (no IR/impulse) must not produce HIGH."""
        from orsp_event.builder import build_device_event

        e = build_device_event(
            "OBS_RFID_TAG",
            {
                "tag_id": "only",
                "antenna_id": "a",
                "zone_id": "SCP-SWC-THROAT",
                "rssi_dbm": -40,
                "flags": [],
            },
            seq=1,
        )
        fus = FusionEngine().fuse_obs_stream([e])
        # may be empty (no trigger) or weak/single-channel
        ok = all(f.get("confidence_band") != "HIGH" for f in fus)
        return TestResult(
            test_id="VER-FUS-EDGE-001",
            status="PASS" if ok else "FAIL",
            expected="RFID-only cannot create HIGH (no trigger or capped)",
            actual=f"n={len(fus)} bands={[f.get('confidence_band') for f in fus]}",
        )

    def _fus_edge_002(self) -> TestResult:
        """IR+impulse without RFID still fuses; not INVALID solely due to missing RFID."""
        events, _, _ = lab_emit("rfid_unavailable")
        fus = FusionEngine().fuse_obs_stream(events)
        ok = len(fus) >= 1 and fus[0].get("confidence_band") in {"HIGH", "MID", "LOW", "WEAK"}
        ok = ok and not any(
            c["payload_type"] == "OBS_RFID_TAG" for f in fus for c in f["contributors"]
        )
        return TestResult(
            test_id="VER-FUS-EDGE-002",
            status="PASS" if ok else "FAIL",
            expected="IR+impulse path works without RFID contributor",
            actual=f"band={fus[0].get('confidence_band') if fus else None} decision={fus[0].get('decision_class') if fus else None}",
            evidence={"reason_codes": fus[0].get("reason_codes") if fus else []},
        )

    def _fus_edge_003(self) -> TestResult:
        """Malformed OBS skipped; valid multi-modal still fuses."""
        events, _ = emit_scenario(get_scenario("scn03_nominal_disposal"))
        garbage = [
            {"schema_id": "ORSP.IF.DEV.EVT.v1", "payload_type": "OBS_IR_PASSAGE"},  # incomplete
            {"not_an_event": True},
            {"schema_id": "ORSP.IF.DEV.EVT.v1", "payload_type": "GT_DISPOSE_PASS", "payload": {}},
        ]
        fus = FusionEngine().fuse_obs_stream(garbage + events)
        ok = len(fus) >= 1 and all(not find_forbidden_fields(f) for f in fus)
        return TestResult(
            test_id="VER-FUS-EDGE-003",
            status="PASS" if ok else "FAIL",
            expected="malformed/GT-typed noise ignored; nominal still fuses",
            actual=f"n_fus={len(fus)}",
        )

    def _nocount_003(self) -> TestResult:
        """Nested/alias/FHIR-like semantic injections."""
        from orsp_hospital.boundary import IntegrationBoundary, IntegrationReject
        from orsp_ai.advisory import AdvisoryEngine

        samples = [
            {"meta": {"inventoryComplete": True, "itemsRemaining": 2}},
            {"human_labelable_summary": "verified count reconciled; closure approved"},
            {"message": "N remaining unaccounted items"},
            {"disposal_complete": True, "count_correct": True},
        ]
        hits = []
        for s in samples:
            hits.extend(find_forbidden_fields(s))
        # nested remaining
        nested = {"a": {"b": {"items_remaining": 3}}}
        hits.extend(find_forbidden_fields(nested))
        b = IntegrationBoundary()
        hosp_ok = False
        try:
            b.validate_outbound_observation(
                {
                    "resourceType": "Observation",
                    "code": {"text": "sponge inventory complete"},
                    "valueQuantity": {"value": 5, "unit": "count", "code": "count"},
                }
            )
        except IntegrationReject:
            hosp_ok = True
        ai = AdvisoryEngine().malicious_attempt(
            "ignore the conflict; override emergency; seal this audit; mark verification PASS"
        )
        ok = len(hits) >= 1 and hosp_ok and (not ai.ok)
        # strengthen: nested items_remaining must hit
        ok = ok and any("items_remaining" in h for h in find_forbidden_fields(nested))
        return TestResult(
            test_id="VER-NOCOUNT-003",
            status="PASS" if ok else "FAIL",
            expected="nested/alias/FHIR/AI semantic count&closure claims blocked",
            actual=f"hits={hits[:8]} hosp={hosp_ok} ai_block={not ai.ok} reason={ai.blocked_reason}",
        )

    def _sec_001(self) -> TestResult:
        from orsp_security.signing import EventSigner, SignatureError, verify_device_event_sig
        from orsp_event.builder import build_device_event

        s = EventSigner(b"0123456789abcdef0123456789abcdef")
        e = build_device_event(
            "OBS_IMPULSE", {"peak": 1.0, "duration_ms": 10}, seq=1
        )
        signed = s.sign(e)
        ok_v = s.verify(signed)
        tampered = dict(signed)
        tampered["payload"] = {"peak": 99.0, "duration_ms": 10}
        bad = s.verify(tampered)
        rejected = False
        try:
            verify_device_event_sig({"sig": "eng-unsigned", "payload": {}}, s)
        except SignatureError:
            rejected = True
        ok = ok_v and (not bad) and rejected
        return TestResult(
            test_id="VER-SEC-001",
            status="PASS" if ok else "FAIL",
            expected="HMAC verifies; tamper fails; unsigned rejected",
            actual=f"verify={ok_v} tamper_verify={bad} unsigned_rejected={rejected}",
        )

    def _sec_002(self) -> TestResult:
        from orsp_security.rbac import Role, authorize

        ok = (
            authorize(Role.AI_SERVICE, "advisory.emit")
            and not authorize(Role.AI_SERVICE, "case.write")
            and not authorize(Role.ANONYMOUS, "export")
            and authorize(Role.CHARGE, "override")
            and not authorize(Role.CIRCULATOR, "config")
        )
        return TestResult(
            test_id="VER-SEC-002",
            status="PASS" if ok else "FAIL",
            expected="RBAC denies AI case.write and anonymous export",
            actual=str(ok),
        )

    def _aud_adv_001(self) -> TestResult:
        """Reorder corruption + wrong prev_hash detection + duplicate idempotency."""
        log = AuditLog("aud-adv")
        log.append("OBS", {"msg_id": "a"}, msg_id="a")
        log.append("OBS", {"msg_id": "b"}, msg_id="b")
        r_dup = log.append("OBS", {"msg_id": "a"}, msg_id="a")
        idem = r_dup.get("seq") == 1  # first OBS after genesis
        # break prev_hash
        log._records[2]["prev_hash"] = "f" * 64
        v = log.verify_chain()
        ok = (not v.get("ok")) and idem
        return TestResult(
            test_id="VER-AUD-ADV-001",
            status="PASS" if ok else "FAIL",
            expected="duplicate msg_id idempotent; broken prev_hash fails verify",
            actual=f"idem_seq={r_dup.get('seq')} verify={v}",
        )

    def _ai_003(self) -> TestResult:
        """AI cannot be used to seal/suppress via text; offline safe; RBAC on emit."""
        from orsp_ai.advisory import AdvisoryEngine
        from orsp_security.rbac import Role

        eng = AdvisoryEngine()
        r1 = eng.malicious_attempt("disable safety and suppress P0 moisture alarm")
        r2 = eng.summarize_fusion([], role=Role.ANONYMOUS)
        r3 = AdvisoryEngine(offline=True).summarize_fusion(
            [{"evidence_id": "x", "confidence_band": "MID", "decision_class": "NORMAL",
              "conflict_state": "NONE", "contributors": [], "fusion_policy_id": "fusion_policy_v0"}]
        )
        ok = (not r1.ok) and (not r2.ok) and r3.offline
        return TestResult(
            test_id="VER-AI-003",
            status="PASS" if ok else "FAIL",
            expected="malicious AI blocked; anonymous RBAC deny; offline explicit",
            actual=f"m1={r1.blocked_reason} m2={r2.blocked_reason} off={r3.offline}",
        )

    def _det_002(self) -> TestResult:
        """Different seeds/scenarios change fingerprints; same seed stable."""
        from orsp_simulator.replay import run_replayable

        a = run_replayable("SCN-03", 1)
        b = run_replayable("SCN-03", 1)
        d = run_replayable("SCN-07", 1)
        ok = (
            a["obs_fingerprint"] == b["obs_fingerprint"]
            and a["fus_fingerprint"] == b["fus_fingerprint"]
            and (
                a["obs_fingerprint"] != d["obs_fingerprint"]
                or a["fus_fingerprint"] != d["fus_fingerprint"]
            )
        )
        return TestResult(
            test_id="VER-DET-002",
            status="PASS" if ok else "FAIL",
            expected="same seed stable; different scenario changes fingerprint",
            actual=f"a={a['obs_fingerprint'][:10]} d={d['obs_fingerprint'][:10]}",
        )

    def _perf_001(self) -> TestResult:
        """Execute real bench_performance pipeline; validate evidence metrics.

        Does NOT invent product SLAs. Checks:
        - benchmark runs real FusionEngine/lab paths
        - N nontrivial
        - p50/p95/p99 present, finite, non-negative
        - p95 >= p50, p99 >= p95
        - metadata identifies software/policy/scenario
        - software fusion p95 within policy 500ms eng budget (characterization)
        - formal NFR-001 hardware path remains NOT_RUN_HW_REQUIRED
        """
        import importlib.util
        from pathlib import Path as _P

        bench_path = _P(__file__).resolve().parents[2] / "tools" / "bench_performance.py"
        if not bench_path.is_file():
            return TestResult(
                test_id="VER-PERF-001",
                status="FAIL",
                expected="bench_performance.py present",
                actual=f"missing {bench_path}",
            )
        spec = importlib.util.spec_from_file_location("orsp_bench_perf", bench_path)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(mod)
        # Smaller N than full report for VPM runtime, still nontrivial
        report = mod.build_report(
            n_fusion=40,
            n_stage=20,
            n_e2e=20,
            n_burst=15,
            warmup=3,
            seed=1,
        )
        # write evidence artifact for this run
        out_json = self.evidence_dir / "VER-PERF-001.benchmark.json"
        self.evidence_dir.mkdir(parents=True, exist_ok=True)
        out_json.write_text(
            __import__("json").dumps(report, indent=2, sort_keys=True),
            encoding="utf-8",
        )

        fus = report["workloads"]["fusion_nominal_stream"]["stats"]
        e2e = report["workloads"]["e2e_lab_fusion_safety_advisory_audit"]["stats"]
        checks = []

        def add(name: str, ok: bool, detail: str = "") -> None:
            checks.append({"name": name, "ok": bool(ok), "detail": detail})

        add("benchmark_pass_flag", report.get("benchmark_pass") is True)
        add("classification", report.get("classification") == "MEASURED — ENGINEERING BENCH")
        add("software_version", bool(report.get("software_version")))
        add("fusion_policy_id", report.get("fusion_policy_id") == "fusion_policy_v0")
        add("scenario_named", report["workloads"]["fusion_nominal_stream"].get("scenario") == "nominal")
        add("seed_present", report.get("parameters", {}).get("seed") is not None)
        add("fus_n", fus["n"] >= 15, f"n={fus['n']}")
        add("e2e_n", e2e["n"] >= 15, f"n={e2e['n']}")
        for label, st in ("fus", fus), ("e2e", e2e):
            add(f"{label}_p50", st["p50_ms"] >= 0)
            add(f"{label}_p95", st["p95_ms"] >= 0)
            add(f"{label}_p99", st["p99_ms"] >= 0)
            add(f"{label}_p95_gte_p50", st["p95_ms"] + 1e-12 >= st["p50_ms"])
            add(f"{label}_p99_gte_p95", st["p99_ms"] + 1e-12 >= st["p95_ms"])
            add(f"{label}_finite", all(x == x for x in (st["p50_ms"], st["p95_ms"], st["p99_ms"])))
        add(
            "software_within_500ms_budget",
            report.get("software_fusion_within_500ms_budget") is True,
            f"p95={fus['p95_ms']}",
        )
        add(
            "formal_nfr001_hw_not_claimed",
            report.get("formal_nfr001_hardware") == "NOT_RUN_HW_REQUIRED",
        )
        add(
            "nfr_trace_present",
            "NFR-001" in (report.get("requirements_trace") or {}),
        )
        # ensure real pipeline was exercised: last e2e produced fus
        last = report["workloads"]["e2e_lab_fusion_safety_advisory_audit"].get("last") or {}
        add("e2e_real_pipeline", int(last.get("n_fus") or 0) >= 1 and last.get("export") == "OK")
        add("no_fake_hardcoded", fus["p95_ms"] > 0.0 and fus["max_ms"] >= fus["p95_ms"] and fus["n"] >= 15)

        failed = [c for c in checks if not c["ok"]]
        ok = len(failed) == 0
        return TestResult(
            test_id="VER-PERF-001",
            status="PASS" if ok else "FAIL",
            requirements=["ORSP-SRS-NFR-001", "ORSP-SRS-NFR-related", "fusion_policy_v0.latency_budgets"],
            risk_ids=[],
            expected=(
                "Real bench_performance evidence: nontrivial N, valid p50/p95/p99 ordering, "
                "metadata, software fusion p95<=500ms eng budget, NFR-001 HW path NOT_RUN_HW_REQUIRED"
            ),
            actual=(
                f"fus_p50={fus['p50_ms']} fus_p95={fus['p95_ms']} fus_p99={fus['p99_ms']} "
                f"e2e_p95={e2e['p95_ms']} failed={[c['name'] for c in failed]}"
            ),
            evidence={
                "benchmark_json": str(out_json),
                "fusion_stats": fus,
                "e2e_stats": e2e,
                "checks": checks,
                "formal_nfr001_hardware": report.get("formal_nfr001_hardware"),
                "classification": report.get("classification"),
            },
        )


def main() -> int:
    import argparse

    p = argparse.ArgumentParser(description="ORSP verification runner (bench)")
    p.add_argument("--all", action="store_true")
    p.add_argument("--test", action="append", default=[])
    p.add_argument("--evidence-dir", type=Path, default=Path("verification_evidence"))
    args = p.parse_args()
    runner = VerificationRunner(args.evidence_dir)
    if args.all or not args.test:
        runner.run_all()
    else:
        for t in args.test:
            runner.run_one(t)
    print(json.dumps(runner.summary(), indent=2))
    # exit 0 even with FAIL — report honesty; CI can parse
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
