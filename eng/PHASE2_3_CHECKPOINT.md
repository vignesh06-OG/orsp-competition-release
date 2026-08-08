# Phase 2–3 (+ audit/safety/verify slice) Checkpoint

**Status:** STABLE  
**Date:** 2026-08-08  
**Label:** ENGINEERING BENCH — NOT FOR CLINICAL USE  

## Implemented (real code, tests executed)

| Module | Path | Capability |
|--------|------|------------|
| Fusion v0 | `fusion/orsp_fusion/` | Deterministic disposal fusion from OBS only; κ, bands, conflicts, sync caps, single-channel caps; NOCOUNT on egress |
| Policy | `configs/fusion_policy_v0.json` | Loaded by engine |
| World + physics | `simulator/orsp_simulator/world.py` | GT world + fault-altered sensor physics |
| Lab packs | `simulator/orsp_simulator/lab.py` | nominal, rfid_*, ir_*, sync_*, bypass, spoof, rapid_burst, … |
| Audit chain | `audit/orsp_audit/` | append, seal, amend-only, hash verify, export fail on tamper, idempotent msg_id |
| Safety SM | `safety/orsp_safety/` | emergency, P0 never suppressed, fail-open physical_lockout=false, re-entry warnings |
| Verification runner | `verification/orsp_verification/` | Executable VER-* with PASS/FAIL/NOT_RUN; evidence JSON |
| Demo path | `tools/demo_path.py` | End-to-end demos without fake outcomes |
| NOCOUNT expanded | `event/orsp_event/forbidden.py` | More semantic fields/phrases |

## Test evidence (this checkpoint)

```
pytest: 39 passed
verification runner: 18 PASS (registered subset)
```

## Explicitly NOT done (honest)

- Full ADV-001…025 matrix (subset wired: 001,003,004,012,015,018,020)
- Full SCN-01…30 library
- Eng web UI console
- AI advisory layer
- Real hardware / HAL drivers
- Cryptographic device attestation (still eng-unsigned / spoof marker)
- Hospital FHIR/HL7 stack
- Clinical HMI
- 60601 / HF summative

## Doctrine holds

- Fusion does not import simulator world/GT modules  
- GT labeled ENGINEERING_GROUND_TRUTH_NOT_CLINICAL_COUNT  
- No legal count fields in FUS  
- physical_lockout remains false  
- Verification does not mark unregistered tests PASS  

## Commands

```bash
cd eng && source .venv/bin/activate
pytest -q
python -m orsp_simulator lab -p rfid_ghost -o /tmp/g.jsonl
python -m orsp_fusion.cli -e /tmp/g.jsonl -o /tmp/gf.jsonl
python -m orsp_verification.runner --all
python tools/demo_path.py
```

## Next

- Wire remaining ADV/VPM checks  
- HAL interfaces  
- Minimal eng evidence UI (causal, not dashboard theatre)  
- AI advisory last  
