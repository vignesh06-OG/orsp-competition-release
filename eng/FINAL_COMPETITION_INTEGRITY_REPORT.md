# FINAL COMPETITION INTEGRITY REPORT

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-FCIR-001 |
| **Revision** | A |
| **Date (UTC)** | 2026-08-08 |
| **Software** | orsp-eng-0.3.0 |
| **Policy** | fusion_policy_v0 |
| **Authoritative numbers source** | Fresh single-chain: `tools/build_evidence_bundle.py` → `FINAL_GATE_RESULT.json` + `FINAL_PERFORMANCE_BENCHMARK.json` + `evidence_bundle/INDEX.json` |

---

## 1. Executive verdict

# **READY**

No material correctness or evidence-integrity defect remains after:

- stale documentation count fixes (42/54 → current **55**),
- performance evidence regeneration with honest NFR-001 HW scope,
- **single-chain** evidence bundle (no double-run p95 desync),
- live full gate PASS,
- anti-cheat source scan clean for fusion/simulator leakage and `or True`.

**No further feature additions are recommended before submission** unless a new real defect is discovered.

---

## 2. Current authoritative numbers

| Metric | Value |
|--------|------:|
| pytest | **57 PASS** |
| VPM n | **55** |
| VPM PASS / FAIL / ERROR | **55 / 0 / 0** |
| Final gate | **PASS** |
| Software perf class | **MEASURED — ENGINEERING BENCH** |
| Fusion p50 / p95 / p99 (ms) | **5.3038 / 5.4073 / 5.5397** |
| Fusion N / warmup | **80 / 5** |
| E2E p50 / p95 / p99 (ms) | **13.606 / 13.9058 / 14.3036** |
| E2E N | **40** |
| Bundle consistency `p95_match` | **true** |
| NFR-001 physical IR→FUS | **NOT_RUN / HW REQUIRED** |
| Sensors | **SIMULATED** |
| SCN-01…30 | **PACK-MAPPED** (not 30 unique physics worlds) |
| HMAC | **eng-grade ≠ production HSM/TPM** |
| Clinical / regulatory / legal count | **NOT CLAIMED** |

Benchmark timestamp (UTC): **2026-08-08T19:38:01Z** (see JSON).

---

## 3. Performance evidence status

| Item | Status |
|------|--------|
| Software fusion latency (lab OBS → FUS) | **MEASURED — ENGINEERING BENCH** |
| Software E2E (lab→fus→safety→adv→audit) | **MEASURED — ENGINEERING BENCH** |
| VER-PERF-001 | **PASS** (executes real `build_report`) |
| Formal NFR-001 hardware dual-IR→hub FUS | **NOT_RUN / HW REQUIRED** |
| Physical RFID/IR/load device latency | **NOT_RUN / HW REQUIRED** |
| Network uplink / UI frame / association-window wait / production soak | **NOT_RUN** (distinguished) |
| Product/clinical real-time guarantee | **NOT CLAIMED** |

Can 5.x ms be called physical system latency? **No.** Software bench only.

---

## 4. Physical NFR-001 status

**NOT_RUN / HW REQUIRED**

NFR-001 (≤500 ms p95 IR trigger → FUS + window) is a **system** requirement. This bench characterizes **software fusion of pre-built OBS** only. Formal pass/fail of NFR-001 on ME hardware is **not** claimed.

---

## 5. Documentation consistency audit

| Occurrence class | Disposition |
|------------------|-------------|
| Current FINAL_* claiming 57/55/MEASURED | **CURRENT** |
| `FINAL_COMPETITION_STATUS.md` Rev C | **AUTHORITATIVE snapshot** |
| Historical PHASE*/early gap “44/42” | **HISTORICAL** |
| Audit tables mentioning prior 54 / “previously NOT MEASURED” | **HISTORICAL** (explicitly labeled) |
| Stale “VPM 54” in readiness audit method line | **FIXED → 55** |
| Simultaneous current NOT MEASURED + MEASURED | **ELIMINATED** for current docs |
| Doctrine “legal count” strings in code | **ACCEPTABLE** (blocklists / warnings) |

---

## 6. Evidence freshness audit

| Step | Result |
|------|--------|
| Wiped `/tmp/orsp_final_*` + `evidence_bundle` | Done |
| Live pytest | 57 PASS |
| Live final_gate (inside bundle build) | PASS |
| Perf JSON/MD written by gate PERFORMANCE | Same run |
| Bundle copies gate+perf (no second perf run) | `p95_match: true` |
| VPM evidence copied from live gate path | 55 PASS suite |

Defect found and fixed during integrity work: **bundle previously re-ran gate and desynced p95**. Fixed by single-run copy.

---

## 7. UI/CLI consistency

| Check | Result |
|-------|--------|
| `/api/run` uses lab→fusion→safety→audit | YES |
| GT separated; `gt_used_by_fusion=false` | YES |
| WHY block present on FUS | YES |
| `/api/performance` reads real JSON | YES (no invented numbers) |
| Judge/redteam/five-minute use backend | YES |
| CLI demo_path real pipeline | YES |

---

## 8. Anti-cheat scan

| Pattern | Matches in eng production paths |
|---------|----------------------------------|
| `or True` | **None** |
| `physical_lockout = True` | **None** |
| Fusion imports `orsp_simulator` / `WorldState` | **None** |
| Hardcoded final_gate PASS | **None** (computes from gate statuses) |
| Hardcoded benchmark p95 | **None** (computed from samples) |
| Weak `p95!=0 or max>=0` | **Fixed** earlier to strict `p95>0 and max>=p95` |

---

## 9. Hostile judge Q&A

| # | Question | CLAIM → PROOF → STATUS → LIMITATION |
|---|----------|-------------------------------------|
| 1 | VPM count? | **55** → final_gate VPM evidence n=55 → VERIFIED → — |
| 2 | pytest count? | **57** → pytest -q → VERIFIED → — |
| 3 | What measured? | Software fusion/E2E/lab/audit/replay stages → PERF JSON → MEASURED eng → host-specific |
| 4 | What not measured? | Physical IR→FUS, device RF, network, UI frames, soak → NOT_RUN → HW/clinical |
| 5 | 5.x ms physical latency? | **No** → bench scope docs → FORBIDDEN CLAIM |
| 6 | NFR-001 validated? | **No** → `NOT_RUN_HW_REQUIRED` → NOT CLAIMED |
| 7 | 30 unique physics worlds? | **No** → pack-mapped catalog → PARTIAL |
| 8 | Production cyber? | **No** → eng HMAC label → BENCH ONLY |
| 9 | Clinical-ready? | **No** → banners/docs → CLINICAL DEFERRED |
| 10 | AI legal count? | **No** → NOCOUNT/AI tests → VERIFIED block |
| 11 | GT affect fusion? | **No** → GT_isolation gate + SIM-ADV-001 → VERIFIED |
| 12 | Labels force HIGH? | **No** → SIM-ADV-002 / FUS-EDGE → VERIFIED |
| 13 | Audit tamper detect? | **Yes** → AUD-EXP VERIFY_FAILED → VERIFIED |
| 14 | Structural replay? | **Yes** → DET-001/002 / REPLAY gate → VERIFIED |
| 15 | UI=CLI backend? | **Yes** → same lab/fusion modules → VERIFIED |
| 16 | Bundle regenerable? | **Yes** → `build_evidence_bundle.py` → VERIFIED |
| 17 | final_gate live? | **Yes** → subprocess pytest+VPM+checks → VERIFIED |

---

## 10. Remaining genuine limitations

1. All sensing **SIMULATED**  
2. SCN-01…30 **pack-mapped**  
3. HMAC **not** production HSM/TPM/secure boot  
4. NFR-001 **hardware** path untested  
5. No clinical validation / regulatory approval  
6. Perf numbers **environment-specific**; variance expected across hosts  
7. Historical markdown may still mention old counts (labeled historical)

---

## 11. Exact reproduction commands

```bash
cd /home/user/or-safety-platform/eng
source .venv/bin/activate
rm -rf evidence_bundle /tmp/orsp_final_assurance /tmp/orsp_final_competition
pytest -q
python tools/build_evidence_bundle.py
# reads: FINAL_GATE_RESULT.json, FINAL_PERFORMANCE_BENCHMARK.json,
#        evidence_bundle/INDEX.json (consistency.p95_match must be true)
python tools/demo_path.py
python ui/server.py   # http://127.0.0.1:8765/
```

---

## 12. Final verdict

# **READY**

**ENGINEERING BENCH — READY FOR DEMONSTRATION**

No further feature work recommended before submission unless a new real defect appears.

---

*End ORSP-FCIR-001 Rev A*
