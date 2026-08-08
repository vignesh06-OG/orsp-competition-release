# OR Safety Platform — Design Package

**Classification:** Controlled design inputs/outputs for FDA/ISO medical device engineering  
**Phase:** Design → Proof readiness (ORSP-13…20)  
**Contractual requirements baseline:** ORSP-SRS-001  
**Hard prohibition:** Never legal surgical count-of-record; AI advisory only; fail-open care; fail-closed integrity.

## Document index

### Architecture baseline (01–12)

| # | ID | Path |
|---|-----|------|
| 01 | ORSP-HW-ARCH-001 | [docs/01_HARDWARE_ARCHITECTURE.md](docs/01_HARDWARE_ARCHITECTURE.md) |
| 02 | ORSP-AI-ARCH-001 | [docs/02_INTELLIGENCE_LAYER_ARCHITECTURE.md](docs/02_INTELLIGENCE_LAYER_ARCHITECTURE.md) |
| 03 | ORSP-UX-WF-001 | [docs/03_NURSE_WORKFLOW_UX_SPEC.md](docs/03_NURSE_WORKFLOW_UX_SPEC.md) |
| 04 | ORSP-SF-001 | [docs/04_SENSOR_FUSION_EVENT_PROCESSING.md](docs/04_SENSOR_FUSION_EVENT_PROCESSING.md) |
| 05 | ORSP-SRS-001 | [docs/05_SYSTEM_REQUIREMENTS_SPECIFICATION.md](docs/05_SYSTEM_REQUIREMENTS_SPECIFICATION.md) |
| 06 | ORSP-ICD-001 | [docs/06_INTERFACE_CONTROL_DOCUMENT.md](docs/06_INTERFACE_CONTROL_DOCUMENT.md) |
| 07 | ORSP-SW-ARCH-001 | [docs/07_SOFTWARE_ARCHITECTURE.md](docs/07_SOFTWARE_ARCHITECTURE.md) |
| 08 | ORSP-DB-001 | [docs/08_DATABASE_ARCHITECTURE.md](docs/08_DATABASE_ARCHITECTURE.md) |
| 09 | ORSP-CYBER-001 | [docs/09_CYBERSECURITY_ARCHITECTURE.md](docs/09_CYBERSECURITY_ARCHITECTURE.md) |
| 10 | ORSP-VER-001 | [docs/10_VERIFICATION_STRATEGY.md](docs/10_VERIFICATION_STRATEGY.md) |
| 11 | ORSP-RISK-001 | [docs/11_RISK_MANAGEMENT_FILE.md](docs/11_RISK_MANAGEMENT_FILE.md) |
| 12 | ORSP-REG-001 | [docs/12_REGULATORY_ROADMAP.md](docs/12_REGULATORY_ROADMAP.md) |

### Design-to-proof (13–20)

| # | ID | Path |
|---|-----|------|
| 13 | ORSP-RTM-001 | [docs/13_REQUIREMENTS_TRACEABILITY_MATRIX.md](docs/13_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| 14 | ORSP-FMEA-001 | [docs/14_EXPANDED_FMEA_FTA.md](docs/14_EXPANDED_FMEA_FTA.md) |
| 15 | ORSP-VPM-001 | [docs/15_VERIFICATION_PROTOCOL_MASTER.md](docs/15_VERIFICATION_PROTOCOL_MASTER.md) |
| 16 | ORSP-PHW-001 | [docs/16_PROTOTYPE_HARDWARE_SPECIFICATION.md](docs/16_PROTOTYPE_HARDWARE_SPECIFICATION.md) |
| 17 | ORSP-SIM-001 | [docs/17_OR_DIGITAL_TWIN_SIMULATOR_SPEC.md](docs/17_OR_DIGITAL_TWIN_SIMULATOR_SPEC.md) |
| 18 | ORSP-SDD-001 | [docs/18_SOFTWARE_DETAILED_DESIGN.md](docs/18_SOFTWARE_DETAILED_DESIGN.md) |
| 19 | ORSP-RT-001 | [docs/19_ORSP_RED_TEAM_ATTACK_REPORT.md](docs/19_ORSP_RED_TEAM_ATTACK_REPORT.md) |
| 20 | ORSP-IRD-001 | [docs/20_IMPLEMENTATION_READINESS_REVIEW.md](docs/20_IMPLEMENTATION_READINESS_REVIEW.md) |

## Authority hierarchy

1. Surgeon clinical authority  
2. Nurse count / protocol procedure (human)  
3. Institutional policy  
4. AI advisory (lowest)

## Gate status

- **Clinical pilot / regulatory approval claims:** NO-GO  
- **Engineering bench demonstration:** **READY** (see `eng/FINAL_ENGINEERING_READINESS_REPORT.md`)  
- **pytest:** 57 passed · **VPM runner:** 55 PASS · Judge guide: `eng/FINAL_DEMO_GUIDE.md`  

## Engineering bench

```bash
cd eng && source .venv/bin/activate   # after pip install -e ".[dev]"
pytest -q
python -m orsp_verification.runner --all
python ui/server.py                   # evidence console :8765
```
