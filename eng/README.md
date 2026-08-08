# ORSP Engineering Bench Proof

**Classification:** ENGINEERING BENCH — READY FOR DEMONSTRATION  
**NOT FOR CLINICAL USE · NOT A LEGAL COUNT SYSTEM · NOT REGULATORY APPROVED**

Software version: **0.3.0** · Fusion policy: **fusion_policy_v0** · **ENGINEERING FREEZE**  
pytest **57** · VPM **55 PASS** · Judge UI + deterministic WHY + perf bench

## Quick start

```bash
cd eng
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m orsp_verification.runner --all --evidence-dir /tmp/orsp_ver
python tools/demo_path.py
python ui/server.py   # http://0.0.0.0:8765/
```

## Pipeline

```
SCN/Lab pack → GT world (eng-only) → sensor physics → OBS
  → Fusion v0 (OBS-only) → Safety SM → AI advisory (gated)
  → Audit chain → Verification evidence
```

## Layout

| Path | Role |
|------|------|
| `event/` | Schemas, NOCOUNT |
| `simulator/` | World, lab packs, SCN-01…30, replay |
| `fusion/` | Deterministic fusion engine |
| `audit/` | Hash chain seal/amend/export |
| `safety/` | Emergency / fail-open SM |
| `hal/` | Driver interfaces + SIM backends |
| `security/` | HMAC sign/verify, RBAC |
| `ai/` | Evidence-linked advisory + blocks |
| `hospital/` | Integration boundary (reject counts) |
| `verification/` | VPM runner (55 checks) |
| `tools/final_gate.py` | Single competition gate (live execution) |
| `tools/build_evidence_bundle.py` | Evidence package builder |
| `evidence_bundle/` | Generated evidence (after gate) |
| `ui/` | Causal evidence console |
| `tools/demo_path.py` | Judge demo CLI |

## Doctrine

- Manual count remains human/hospital authority  
- AI cannot authorize closure or mutate fusion truth  
- Fail-open physical care (`physical_lockout=false`)  
- Fail-closed integrity (seal/export verify)  
- GT never enters fusion  

## Reports

- `FINAL_IMPLEMENTATION_GAP_MATRIX.md`  
- `FINAL_ENGINEERING_READINESS_REPORT.md`  
