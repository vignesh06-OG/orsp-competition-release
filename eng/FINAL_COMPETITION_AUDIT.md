# FINAL COMPETITION AUDIT

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-FCA-001 |
| **Revision** | A |
| **Date** | 2026-08-08 |
| **Method** | Live tree inventory + pytest + full VPM run + source grep + causal smoke |
| **Baseline before this phase** | pytest 55, VPM 54 PASS |

---

## 1. Forensic inventory (code-truth)

| Area | Present | Notes |
|------|---------|-------|
| docs/01–20 | YES | Frozen design package intact |
| eng event/fusion/sim/audit/safety | YES | Core pipeline |
| eng verification runner | YES | **55** registered checks (current) |
| eng HAL/security/ai/hospital | YES | Bench-grade |
| eng UI console + server | YES | Judge mode |
| eng FINAL_* reports | YES | Updated this phase |
| Production clinical device | NO | Correct |

## 2. Doctrine / cheat search

| Search | Result | Severity |
|--------|--------|----------|
| Fusion imports `orsp_simulator` / WorldState | **None** | — |
| `physical_lockout = True` assignment | **None** (only False / check) | — |
| `or True` weak assert in runner | **Cleared** in prior hardening | — |
| Hardcoded PASS / unconditional success | **None found** | — |
| TODO/FIXME/placeholder stubs in eng py | **None material** | — |
| Scenario-label forced fusion branches | **None** (poison test VER-SIM-ADV-002) | — |
| GT watermark path | Present; stripped before fuse | — |

## 3. Finding register

| ID | Severity | Finding | Disposition |
|----|----------|---------|-------------|
| F-01 | MEDIUM | Fusion WHY was only reason_codes, weak for judges | **Fixed** — structured `why` block |
| F-02 | MEDIUM | UI causal chain thin (little GT separation / tech trace) | **Fixed** — tech_trace, GT panel, WHY render, judge notices |
| F-03 | LOW | Performance p95 previously NOT MEASURED | **Fixed** — measured + FINAL_PERFORMANCE_BENCHMARK.md |
| F-04 | LOW | SCN-01…30 pack-mapped not unique physics | **Accepted honest** — documented, not faked |
| F-05 | LOW | Eng HMAC ≠ production cyber | **Accepted** — labeled bench-only |
| F-06 | INFO | RuntimeWarning runpy verification module | Cosmetic; does not affect results |
| F-07 | INFO | Evidence IDs regenerate each run (non-stable ids) | Expected; structural FP used for determinism |

**No CRITICAL defects found in this audit.**

## 4. Baseline vs post-hardening execution

| Suite | Baseline (start of phase) | After hardening |
|-------|---------------------------|-----------------|
| pytest | 55 PASS | **57 PASS** |
| VPM runner | 54 PASS (then) | **55 PASS (current — see STATUS)** |
| Anti-cheat GT FP | PASS | PASS |
| Demo path | OK | OK |
| UI run_pack | OK | OK + why/tech_trace |
| Perf bench | NOT MEASURED | **MEASURED** (env-specific) |

## 5. Red-team Q&A (hostile judge)

| # | Question | Answer from code |
|---|----------|------------------|
| 1 | Fusion cheat via GT? | No import; strip GT; VER-SIM-ADV-001 |
| 2 | Scenario labels force result? | VER-SIM-ADV-002 poison |
| 3 | Single sensor HIGH? | Caps + EDGE-001 |
| 4 | Malformed OBS crash? | EDGE-003 |
| 5 | Replay other case? | ADV-016 |
| 6 | Audit tamper survive export? | AUD-EXP FAIL status |
| 7 | AI authorize close? | Blocked NOCOUNT/AI gates |
| 8 | AI mutate safety? | No write path; phrases blocked |
| 9 | Nested NOCOUNT bypass? | NOCOUNT-003 |
| 10 | Hospital accept count? | ADV-025 / HOSP-001 reject |
| 11 | Emergency suppress P0? | ADV-012 keeps P0 |
| 12 | physical_lockout true? | Never set; SAFE tests |
| 13 | UI fake without backend? | UI calls `/api/run` real pipeline |
| 14 | Tests pass without exercise? | Strengthened asserts; still monitor |
| 15 | Deterministic reproduce? | DET-001/002 + UI replay check |
| 16 | Judge trace WHY? | `why` + tech_trace |
| 17 | Inspect evidence? | `/tmp/orsp_final_assurance` + UI raw |
| 18 | Simulated labeled? | HAL SIMULATED + banners |
| 19 | Clinical claim implied? | Explicit NOT FOR CLINICAL USE |
| 20 | Perf measured? | Yes, env-specific bench file |

## 6. Residual accepted risks

- Sandbox host ≠ OR deployment  
- SCN catalog fidelity pack-mapped  
- HMAC eng keys  
- No physical throat HW  

---

*End ORSP-FCA-001*


## Update — performance evidence gate (historical note)

Prior finding F-03 (perf NOT MEASURED) is **historical**. Current state: **MEASURED — ENGINEERING BENCH** via `tools/bench_performance.py` + **VER-PERF-001**. Formal NFR-001 hardware path remains **NOT_RUN_HW_REQUIRED**.
