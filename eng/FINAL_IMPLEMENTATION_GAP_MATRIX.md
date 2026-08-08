# ORSP-FINAL-GAP-001 — Final Implementation Gap Matrix (Code-Truth Baseline)

| Field | Value |
|-------|-------|
| **Revision** | B (post Phase 2–3 code inspection) |
| **Date** | 2026-08-08 |
| **Method** | Repository code inventory + pytest 44 PASS baseline |
| **Honesty** | Status from code, not aspiration |

## Status legend

IMPLEMENTED · PARTIAL · SIMULATED · BENCH ONLY · NOT RUN · NOT IMPLEMENTED · CLINICAL DEFERRED

## Capability matrix

| Capability | Status | Evidence / path |
|------------|--------|-----------------|
| Event schemas DEV/FUS | IMPLEMENTED | `event/orsp_event/schemas.py` |
| NOCOUNT field/phrase scan | IMPLEMENTED | `forbidden.py` + tests |
| OBS emitter (scenario) | IMPLEMENTED | `emitter.py`, 3 base scenarios |
| World physics + fault packs | PARTIAL | `world.py`, `lab.py` (~18 packs) |
| SCN-01…30 library | PARTIAL | 3 named + lab packs; full IDs incomplete |
| Fusion v0 disposal | IMPLEMENTED | `fusion/orsp_fusion/engine.py` |
| Fusion edge matrix full | PARTIAL | core edges tested; expand |
| GT isolation from fusion | IMPLEMENTED | import tests + strip GT |
| Audit hash chain seal/amend | IMPLEMENTED | `audit/orsp_audit/chain.py` |
| Safety SM emergency/P0 | IMPLEMENTED | `safety/orsp_safety/` |
| Fail-open physical_lockout=false | IMPLEMENTED | safety SM + VER-SAFE |
| Verification runner | PARTIAL | 18 registered VER/ADV |
| ADV-001…025 complete | PARTIAL | subset PASS; remainder NOT_RUN |
| Deterministic replay package | NOT IMPLEMENTED | |
| HAL interfaces | NOT IMPLEMENTED | |
| Eng evidence UI | NOT IMPLEMENTED | |
| Machine RTM navigation | NOT IMPLEMENTED | |
| Crypto sign/verify events | PARTIAL | eng-unsigned / spoof marker only |
| AI advisory | NOT IMPLEMENTED | correctly deferred till now |
| Hospital FHIR/HL7 | NOT IMPLEMENTED | |
| Real hardware drivers | NOT IMPLEMENTED | BENCH HARDWARE REQUIRED |
| Clinical HMI / legal count | CLINICAL DEFERRED | must never implement as authority |
| Regulatory clearance claims | CLINICAL DEFERRED | |

## Doctrine holds (code)

| Doctrine | Hold |
|----------|------|
| NOCOUNT | YES (expand continuously) |
| OBS≠GT | YES |
| Fusion≠GT | YES |
| Fail-open lockout | YES |
| No false PASS on missing tests | YES |

## Priority for this phase

1. Complete ADV/VPM registration with real execution  
2. SCN catalog 01–30 via world/lab mapping  
3. Replay package + determinism test  
4. HAL interfaces + sim drivers  
5. Crypto HMAC sign/verify eng-grade  
6. Evidence console UI  
7. AI advisory constrained  
8. Hospital boundary reject count payloads  
9. Final readiness report  
