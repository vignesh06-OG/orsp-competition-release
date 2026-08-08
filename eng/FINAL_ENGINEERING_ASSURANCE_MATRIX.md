# ORSP FINAL ENGINEERING ASSURANCE MATRIX

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-FEA-001 |
| **Revision** | A |
| **Software** | orsp-eng-0.3.0 |
| **Policy** | fusion_policy_v0 |
| **Evidence dir (example)** | `/tmp/orsp_final_assurance` |
| **Honesty** | Status from executed checks only |
| **Companion** | FINAL_COMPETITION_AUDIT.md · FINAL_DEMO_GUIDE.md · FINAL_PERFORMANCE_BENCHMARK.md · FER Rev C |

## Legend

| Status | Meaning |
|--------|---------|
| **VERIFIED** | Executable test ran; assertions exercise real path; evidence produced |
| **PARTIAL** | Real path exists; coverage incomplete vs full design |
| **SIMULATED** | Behavior via SIM physics/HAL, not physical sensors |
| **BENCH ONLY** | Engineering model, not clinical/production cert |
| **NOT RUN** | No execution this gate |
| **NOT IMPLEMENTED** | Absent |
| **CLINICAL DEFERRED** | Must not claim |

---

## Independent claim audit (pre-hardening → post)

| Prior claim | Audit finding | Action |
|-------------|---------------|--------|
| Fusion OBS-only | **REAL** — no `orsp_simulator` import | Added VER-SIM-ADV-001 GT isolation |
| 42 VPM PASS (**HISTORICAL early claim**) | **REAL** but some assertions **WEAK** (`or True`, `or bool(fus)`) | Strengthened FUS-004, ADV-005, ADV-023 |
| ADV-001…025 | **REAL** stimuli via lab packs | Retained + edges |
| SCN-01…30 | **PARTIAL** — catalog maps packs; not 30 unique physics engines | Documented honestly |
| HMAC security | **BENCH ONLY** — not HSM | VER-SEC-001 tamper/unsigned |
| AI advisory | **REAL** template + gates | VER-AI-003 malicious/RBAC/offline |
| UI | **REAL** pipeline via server | Judge mode added |

---

## Core assurance rows

| Requirement / invariant | Architecture | Implementation | Test ID | Stimulus | Expected | Actual (gate) | Evidence | Status |
|-------------------------|--------------|----------------|---------|----------|----------|---------------|----------|--------|
| No legal count egress | SRS FNC-003, SF doctrine | `forbidden.py` multi-layer | VER-NOCOUNT-001/002/003 | adversarial fields/phrases/nested/FHIR/AI | reject/block | PASS | `/tmp/orsp_final_assurance/VER-NOCOUNT-*.json` | **VERIFIED** |
| GT ≠ fusion input | SIM-001 / SF | engine strips GT; no world import | VER-SIM-ADV-001 | mutate GT mix into stream | fusion fingerprint unchanged | PASS | same dir | **VERIFIED** |
| Scenario poison labels | anti-cheat | ignore expected_band; NOCOUNT on legal_count | VER-SIM-ADV-002 | RFID-only + expected HIGH + legal_count | hits + no HIGH | PASS | | **VERIFIED** |
| Multi-modal disposal FUS | SF-001 | FusionEngine | VER-FUS-001 | scn03 | ≥2 contributors | PASS | | **VERIFIED** |
| RFID vs mass conflict | SF C-01 | conflict_codes | VER-FUS-004 | strip mass + flat mass | C-01 / flags | PASS | | **VERIFIED** |
| IR-only not HIGH | policy single-channel cap | engine | VER-FUS-005 | scn_ir_only | not HIGH | PASS | | **VERIFIED** |
| RFID unavailable degraded path | SF degraded recipes | lab pack | VER-FUS-007 / EDGE-002 | rfid_unavailable | FUS without RFID contrib | PASS | | **VERIFIED** |
| RFID-only no HIGH | high_requires | EDGE-001 | RFID alone | no HIGH | PASS | | **VERIFIED** |
| Malformed OBS safe | fusion | EDGE-003 | garbage+nominal | still fuses | PASS | | **VERIFIED** |
| SYNC_LOST κ=0 | policy sync caps | VER-SYNC-002 / ADV-008 | sync_lost pack | INVALID/0 κ | PASS | | **VERIFIED** |
| Fail-open lockout false | SAF-002 | CaseSafetyState | VER-SAFE-001/002 | emergency+critical soft | lockout false | PASS | | **VERIFIED** |
| Emergency keeps P0 | AI-016/M6 | safety SM | VER-ADV-012/021 | emergency+handover | P0 visible; soft suppressed; reentry | PASS | | **VERIFIED** |
| Audit seal immutability | AUD | AuditLog | VER-AUD-SEAL-001 | post-seal append | rejected | PASS | | **VERIFIED** |
| Audit tamper detect | AUD | hash chain | VER-AUD-EXP-001 / AUD-ADV-001 | mutate/prev_hash | VERIFY_FAILED | PASS | | **VERIFIED** |
| Bypass no throat HIGH | red-team HW-004 | lab bypass | VER-ADV-020 | bypass | GT_BYPASS; no HIGH | PASS | | **SIMULATED+VERIFIED** |
| Spoof path visible | cyber | lab spoof + HMAC | VER-ADV-015 / SEC-001 | spoof-bad / tamper | marked/rejected | PASS | | **BENCH ONLY+VERIFIED** |
| Replay/case mismatch | cyber | ADV-016 | cross-case | rejected | PASS | | **VERIFIED** |
| Integrator count reject | INT NOCOUNT | hospital boundary | VER-ADV-025 / HOSP-001 | FHIR Quantity/OBX | reject | PASS | | **VERIFIED** |
| AI cannot claim close/count | AI-ARCH | AdvisoryEngine | VER-ADV-017 / AI-001/002/003 | malicious strings | blocked | PASS | | **VERIFIED** |
| Deterministic replay | SIM | replay fingerprints | VER-DET-001/002 | same seed twice | equal FP; scenario differs | PASS | | **VERIFIED** |
| SCN catalog 01–30 | SIM | scn_catalog | VER-SCN-CATALOG | list+smoke | 30 present | PASS | | **PARTIAL** (pack-mapped) |
| HAL SIM labeled | PHW/HAL | sim_drivers | VER-HAL-001 | inventory | SIMULATED | PASS | | **SIMULATED+VERIFIED** |
| Reorder/dup OBS | fusion robustness | SIM-ADV-003 | reverse+dup | no crash/NOCOUNT | PASS | | **VERIFIED** |
| Physical IR/load HW | PHW | — | — | — | — | — | **NOT RUN / HW REQUIRED** |
| Clinical validation | REG | — | — | — | — | — | **CLINICAL DEFERRED** |
| Production HSM/TPM | CYBER | eng HMAC only | SEC-001 | — | eng-grade | PASS eng | | **BENCH ONLY** |
| 60601/EMC/HF summative | VER/REG | — | — | — | — | — | **NOT RUN** |

---

## VPM execution summary (this gate)

| Metric | Value |
|--------|------:|
| Registered executable checks | **55** |
| PASS | **55** |
| FAIL | 0 |
| ERROR | 0 |
| NOT_RUN (registered) | 0 |
| pytest | **57 PASS** |
| VER-PERF-001 | **PASS** (real bench_performance) |
| Fusion WHY | **VERIFIED** (`why` block, deterministic) |
| Performance p95 | **MEASURED** (eng sandbox only) — FINAL_PERFORMANCE_BENCHMARK.md |

Unregistered historical VPM IDs outside this suite remain **NOT RUN** if queried (runner returns NOT_RUN).

---

## Anti-cheat invariants

1. Fusion does not import `orsp_simulator` / `WorldState`.  
2. GT records mixed into OBS stream are ignored.  
3. Changing GT alone does not change fusion fingerprint (VER-SIM-ADV-001).  
4. `expected_band` / scenario labels in payload cannot force HIGH.  
5. NOCOUNT applies to nested camelCase aliases and AI text.  

---

## Demo flows (real pipeline)

| Flow | Mechanism |
|------|-----------|
| 1 Nominal | lab nominal → fuse → audit seal |
| 2 Ghost | rfid_ghost |
| 3 Conflict/fail | ir_unavailable / packs |
| 4 Bypass | bypass |
| 5 Emergency+HO | safety SM tests |
| 6 Cyber | spoof + HMAC |
| 7 Audit tamper | AUD-EXP |
| 8 AI forbid | AI malicious |
| 9 NOCOUNT | NOCOUNT-001/003 |
| 10 Replay | DET-001/002 |

CLI: `python tools/demo_path.py`  
UI Judge mode: `python ui/server.py` → select Judge scenario → RUN  

---


## Performance assurance row

| Field | Value |
|-------|-------|
| Requirement | ORSP-SRS-NFR-001 (full ME IR→FUS ≤500ms+window p95); policy `fus_emit_after_window_p95=500`; eng observability |
| Implementation | `tools/bench_performance.py` real lab→fusion→safety→advisory→audit path |
| Test | **VER-PERF-001** + `final_gate` PERFORMANCE |
| Stimulus | lab packs `nominal`, `rfid_ghost`, `rapid_burst`; seed=1; N_fusion=80 warm |
| Expected | Valid p50/p95/p99; p95≥p50; nontrivial N; metadata; software fusion p95≤500ms eng budget; formal NFR-001 HW = NOT_RUN_HW_REQUIRED |
| Actual (latest full bench) | See FINAL_PERFORMANCE_BENCHMARK.json |
| Evidence | `FINAL_PERFORMANCE_BENCHMARK.md` / `.json`; `/tmp/orsp_final_assurance/VER-PERF-001*.json` |
| Status | **MEASURED — ENGINEERING BENCH** |
| Latest fusion p95 (ms) | See `FINAL_PERFORMANCE_BENCHMARK.json` (host variance expected) |
| Formal product latency claim | **None claimed PASS on software bench alone** |

## Remaining limitations (genuine)

- SCN entries share lab packs (not 30 unique high-fidelity physics models)  
- Crypto is HMAC bench keys, not device SE/TPM production  
- No real SWC throat hardware measurements  
- AI is deterministic templates, not clinical LLM product  
- Perf p95 is **MEASURED** for this sandbox only (FINAL_PERFORMANCE_BENCHMARK.md) — not a product guarantee  
- Full clinical UX S0–S11 **CLINICAL DEFERRED**  

---

*End ORSP-FEA-001 Rev A*
