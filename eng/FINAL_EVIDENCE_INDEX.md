# FINAL EVIDENCE INDEX

| Field | Value |
|-------|-------|
| **Bundle dir** | `eng/evidence_bundle/` (after `tools/build_evidence_bundle.py`) |
| **VPM live dir** | `/tmp/orsp_final_competition` or bundle `vpm_evidence/` |
| **Software** | orsp-eng-0.3.0 |
| **Policy** | fusion_policy_v0 |

## Contents (expected after bundle build)

| Artifact | Proves |
|----------|--------|
| `final_gate.json` | Aggregated live gate PASS/FAIL |
| `final_gate_stdout.txt` | Human-readable gate log |
| `fusion_examples.json` | Nominal/ghost/bypass/sync/spoof WHY |
| `audit_tamper.json` | OK → VERIFY_FAILED |
| `nocount_ai_block.json` | Field scan + AI block |
| `replay.json` | STRUCTURAL_REPLAY_MATCH |
| `vpm_evidence/VER-*.json` | Per-test evidence |
| `FINAL_PERFORMANCE_BENCHMARK.md` | Env-specific ms metrics |
| `INDEX.json` | Manifest + versions |

## How to regenerate

```bash
cd eng && source .venv/bin/activate
python tools/final_gate.py --json FINAL_GATE_RESULT.json
python tools/build_evidence_bundle.py
```

## Labels

ENGINEERING BENCH · NOT FOR CLINICAL USE · NOT A LEGAL COUNT SYSTEM · NOT REGULATORY APPROVED
