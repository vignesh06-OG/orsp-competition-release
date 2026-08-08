# 🏥 OR Safety Platform (ORSP) — Engineering Proof Readiness

<div align="center">

![Status: Engineering Freeze](https://img.shields.io/badge/Status-Engineering%20Freeze-blue?style=for-the-badge)
![Verified: PASS](https://img.shields.io/badge/Verification-55%2F55%20PASS-success?style=for-the-badge)
![E2E Performance](https://img.shields.io/badge/E2E%20p95-9.79%20ms-yellow?style=for-the-badge)

*Controlled design inputs/outputs for FDA/ISO medical device engineering*

</div>

<br>

<details open>
<summary><b>🚨 Core Operating Doctrine (Immutable)</b></summary>
<br>

- 🚫 **Never a legal surgical count-of-record.**
- 🤖 **AI is advisory only.** It does NOT have the authority to declare "safe to close".
- 🔓 **Fail-open care.** Physical lockout is always `false` to prevent interference in emergencies.
- 🔒 **Fail-closed integrity.** Audits are sealed and tamper-evident.

</details>

<details>
<summary><b>📂 Document Index</b></summary>
<br>

### Architecture Baseline (01–12)

| # | ID | Path |
|---|----|------|
| 01 | ORSP-HW-ARCH-001 | [01_HARDWARE_ARCHITECTURE.md](docs/01_HARDWARE_ARCHITECTURE.md) |
| 02 | ORSP-AI-ARCH-001 | [02_INTELLIGENCE_LAYER_ARCHITECTURE.md](docs/02_INTELLIGENCE_LAYER_ARCHITECTURE.md) |
| 03 | ORSP-UX-WF-001 | [03_NURSE_WORKFLOW_UX_SPEC.md](docs/03_NURSE_WORKFLOW_UX_SPEC.md) |
| 04 | ORSP-SF-001 | [04_SENSOR_FUSION_EVENT_PROCESSING.md](docs/04_SENSOR_FUSION_EVENT_PROCESSING.md) |
| 05 | ORSP-SRS-001 | [05_SYSTEM_REQUIREMENTS_SPECIFICATION.md](docs/05_SYSTEM_REQUIREMENTS_SPECIFICATION.md) |
| 06 | ORSP-ICD-001 | [06_INTERFACE_CONTROL_DOCUMENT.md](docs/06_INTERFACE_CONTROL_DOCUMENT.md) |
| 07 | ORSP-SW-ARCH-001 | [07_SOFTWARE_ARCHITECTURE.md](docs/07_SOFTWARE_ARCHITECTURE.md) |
| 08 | ORSP-DB-001 | [08_DATABASE_ARCHITECTURE.md](docs/08_DATABASE_ARCHITECTURE.md) |
| 09 | ORSP-CYBER-001 | [09_CYBERSECURITY_ARCHITECTURE.md](docs/09_CYBERSECURITY_ARCHITECTURE.md) |
| 10 | ORSP-VER-001 | [10_VERIFICATION_STRATEGY.md](docs/10_VERIFICATION_STRATEGY.md) |
| 11 | ORSP-RISK-001 | [11_RISK_MANAGEMENT_FILE.md](docs/11_RISK_MANAGEMENT_FILE.md) |
| 12 | ORSP-REG-001 | [12_REGULATORY_ROADMAP.md](docs/12_REGULATORY_ROADMAP.md) |

### Design-to-Proof (13–20)

| # | ID | Path |
|---|----|------|
| 13 | ORSP-RTM-001 | [13_REQUIREMENTS_TRACEABILITY_MATRIX.md](docs/13_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| 14 | ORSP-FMEA-001 | [14_EXPANDED_FMEA_FTA.md](docs/14_EXPANDED_FMEA_FTA.md) |
| 15 | ORSP-VPM-001 | [15_VERIFICATION_PROTOCOL_MASTER.md](docs/15_VERIFICATION_PROTOCOL_MASTER.md) |
| 16 | ORSP-PHW-001 | [16_PROTOTYPE_HARDWARE_SPECIFICATION.md](docs/16_PROTOTYPE_HARDWARE_SPECIFICATION.md) |
| 17 | ORSP-SIM-001 | [17_OR_DIGITAL_TWIN_SIMULATOR_SPEC.md](docs/17_OR_DIGITAL_TWIN_SIMULATOR_SPEC.md) |
| 18 | ORSP-SDD-001 | [18_SOFTWARE_DETAILED_DESIGN.md](docs/18_SOFTWARE_DETAILED_DESIGN.md) |
| 19 | ORSP-RT-001 | [19_ORSP_RED_TEAM_ATTACK_REPORT.md](docs/19_ORSP_RED_TEAM_ATTACK_REPORT.md) |
| 20 | ORSP-IRD-001 | [20_IMPLEMENTATION_READINESS_REVIEW.md](docs/20_IMPLEMENTATION_READINESS_REVIEW.md) |

</details>

<details>
<summary><b>⚖️ Authority Hierarchy</b></summary>
<br>

1. **Surgeon clinical authority**
2. **Nurse count / protocol procedure (human)**
3. **Institutional policy**
4. **AI advisory (lowest)**

</details>

<details>
<summary><b>✅ Gate Status & Verification</b></summary>
<br>

- ❌ **Clinical pilot / regulatory approval claims:** NO-GO
- ✅ **Engineering bench demonstration:** **READY** (see `eng/FINAL_ENGINEERING_READINESS_REPORT.md`)
- 🧪 **pytest:** 57 passed
- 🛡️ **VPM runner:** 55 PASS
- 📖 **Judge guide:** `eng/FINAL_DEMO_GUIDE.md`

</details>

<details>
<summary><b>💻 Running the Engineering Bench</b></summary>
<br>

```bash
cd eng && source .venv/bin/activate   # after pip install -e ".[dev]"
pytest -q
python -m orsp_verification.runner --all
python ui/server.py                   # evidence console :8765
```

</details>
