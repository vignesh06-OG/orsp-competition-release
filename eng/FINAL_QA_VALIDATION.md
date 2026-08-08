# HOSTILE Q&A VALIDATION (against frozen code + evidence)

| # | Topic | Classification | Notes |
|---|--------|----------------|-------|
| 1 | GT leakage | **VERIFIED** | VER-SIM-ADV-001, final_gate GT_isolation, red-team gt_poison |
| 2 | Scenario label poison | **VERIFIED** | VER-SIM-ADV-002 |
| 3 | Single-sensor HIGH | **VERIFIED** | VER-FUS-EDGE-001, FUS-005 |
| 4 | Disagreement retained | **VERIFIED** | VER-FUS-004 |
| 5 | Sensor failure path | **VERIFIED** | VER-FUS-007 / ADV-004 etc. (simulated) |
| 6 | Sync LOST | **VERIFIED** | VER-SYNC-002 |
| 7 | Emergency / P0 | **VERIFIED** | VER-ADV-012/021 |
| 8 | physical_lockout false | **VERIFIED** | SAFE-001/002; UI separation |
| 9 | Audit tamper | **VERIFIED** | VER-AUD-EXP-001 |
| 10 | Replay | **VERIFIED** | VER-DET-001/002 (structural) |
| 11 | AI authority | **VERIFIED** | VER-ADV-017, AI-003 |
| 12 | NOCOUNT nested | **VERIFIED** | VER-NOCOUNT-003 |
| 13 | Cyber production-grade | **VERIFIED as BENCH ONLY** | Must not overclaim HSM |
| 14 | ms = physical latency | **VERIFIED denial** | PERF JSON classification |
| 15 | NFR-001 validated | **VERIFIED denial** | NOT_RUN_HW_REQUIRED |
| 16 | Sensors real | **VERIFIED denial** | SIMULATED |
| 17 | 30 unique worlds | **VERIFIED denial** | PACK-MAPPED |
| 18 | Clinical validation | **VERIFIED denial** | NOT CLAIMED |
| 19 | Scalability fleet | **PARTIALLY VERIFIED** | Not demonstrated; answer as limitation |
| 20 | Why not ship a count app | **VERIFIED doctrine** | Conceptual + NOCOUNT proofs |

**Summary:** 18 VERIFIED · 1 PARTIAL (scalability) · 0 INCORRECT requiring eng fix · claim hygiene only.

No engineering freeze violation required.
