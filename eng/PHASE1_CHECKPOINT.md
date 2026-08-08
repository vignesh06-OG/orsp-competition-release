# Phase 1 Checkpoint — Engineering Scaffold Foundation

**Date:** 2026-08-08  
**Status:** COMPLETE AND STABLE  
**Label:** Bench / engineering only — NOT FOR PATIENT USE

## Completed

1. `eng/` repository layout for Phase-1 modules  
2. `orsp_event` package:
   - ICD-shaped device + FUS JSON schemas (subset)
   - NOCOUNT / doctrine forbidden-field scanner
   - Event builder helpers  
3. `orsp_simulator` package:
   - Scenarios: `scn03_nominal_disposal`, `scn04_rapid_disposals`, `scn_ir_only`
   - Emitter writes **device JSONL** and separate **GT JSONL** (eng-only watermark)
   - CLI: `python -m orsp_simulator`  
4. `configs/fusion_policy_v0.json` numeric freeze (draft)  
5. Automated tests:
   - `tests/nocount/` — forbidden fields / phrases  
   - `tests/integration/` — emitter validity + GT separation  
6. `pyproject.toml` install + pytest config  

## Not in this phase (intentionally)

- Fusion engine  
- Audit hash chain  
- AI / supervisor runtime  
- Firmware / hardware  
- Clinical HMI  
- Hospital integration  

## How to verify this checkpoint

```bash
cd eng
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m orsp_simulator emit -s scn03_nominal_disposal -o /tmp/orsp_scn03.jsonl
```

## Next phase (when commanded)

**Phase 2:** Fusion engine v0 consuming JSONL OBS → FUS_DISPOSAL_PASSAGE using `fusion_policy_v0.json`, plus conflict/single-channel caps and NOCOUNT on FUS egress.
