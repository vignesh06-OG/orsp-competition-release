# ORSP
### Operating Room Safety Proof

> An attackable engineering evidence bench for operating-room safety software — designed to remain honest when observations conflict, RFID lies, records are tampered with, or AI is pushed beyond its authority.

<p align="center">
  <code>ENGINEERING BENCH</code> ·
  <code>VERIFIED</code> ·
  <code>57 TESTS PASSING</code> ·
  <code>FINAL GATE PASS</code> ·
  <code>NOT FOR CLINICAL USE</code>
</p>

---

## 🚀 Live Demonstration

**[Open the ORSP Live Evidence Console](https://orsp-competition-release.vercel.app/)**

> The live deployment exposes the evidence console and executable verification flows used for the competition demonstration.

*Alternate plain-text link:* https://orsp-competition-release.vercel.app/

---

## 🛑 Why ORSP?

"The dangerous failure is not simply a wrong count. It is software creating false confidence that a count is authoritative."

ORSP intentionally separates the architectural components of a surgical safety system to enforce integrity:

- **OBSERVATIONS** from **GROUND TRUTH**
- **FUSION** from **AUTHORITY**

By doing this, the system guarantees that if the physical sensors fail or disagree, the system degrades to explicit uncertainty rather than inventing a false "correct" state.

---

## 🏗️ Core Architecture

```mermaid
flowchart LR
    A[Simulated Multi-Modal Sensors] --> B[OBS]
    B --> C[Deterministic Fusion]
    C --> D[Uncertainty + WHY]
    D --> E[Safety / Authority Gates]
    E --> F[Audit + Evidence]
    F --> G[Adversarial Verification]
    
    GT[GROUND TRUTH] -.-x C
```

*(Note: Ground Truth is explicitly isolated and cannot influence the fusion decision pipeline.)*

---

## ⚡ Three Key Differentiators

### 1. OBS-Only Anti-Cheat Fusion
Fusion consumes physical observations rather than scenario labels or ground truth.

### 2. Explicit Uncertainty
Conflicts, multipath conditions, caps, and deterministic WHY reasoning remain visible instead of being hidden behind a single confidence number.

### 3. Authority + Integrity Boundaries
AI remains advisory, `NOCOUNT` blocks legal count/closure semantics, and audit tampering becomes immediately detectable.

---

## 🔴 Red-Team Verification

The system includes adversarial verification flows to prove its claims under attack:

| Attack | What it demonstrates |
|--------|----------------------|
| **GT Poison** | GT cannot silently force fusion |
| **RFID Ghost** | Multipath/conflict handling |
| **Bypass** | GT does not become fusion input |
| **Audit Tamper** | Hash-chain integrity failure |
| **AI Forbidden** | Forbidden authority claims blocked |
| **NOCOUNT** | Legal-count / closure semantics rejected |
| **Deterministic Replay** | Reproducible structural result |

---

## 📊 Verified Results

Performance figures are engineering-bench characterization and should be read from the current `FINAL_PERFORMANCE_BENCHMARK.json` after an evidence rebuild.

Current verifiable metrics from the latest pipeline gate:

- **pytest:** 57 PASS
- **VPM (Verification Protocol):** PASS
- **Final Gate:** PASS
- **p95_match (Replay):** STRUCTURAL_REPLAY_MATCH
- **Fusion Benchmark (p95):** 4.18 ms
- **E2E Benchmark (p95):** 10.15 ms
- **Performance Classification:** MEASURED — ENGINEERING BENCH

---

## ⚠️ Explicit Limits

- Sensors are simulated.
- Physical IR→FUS hardware path is not validated.
- NFR-001 is not claimed as passed/validated.
- SCN-01…30 are pack-mapped, not 30 unique physical worlds.
- HMAC is engineering-grade, not production HSM/TPM.
- **Clinical validation is not claimed.**
- **Legal surgical count authority is intentionally forbidden.**
- **AI is advisory-only.**

---

## 🎬 Competition Demo Flow

During the demonstration, follow this judge-facing sequence:

1. **Judge → nominal:** Baseline observation of an ideal multi-modal consensus.
2. **Judge → RFID ghost:** Shows explicit conflict and `WHY` resolution without silently averaging away anomalies.
3. **Judge → bypass:** Confirms fail-closed behavior when required fields are missing.
4. **Red Team → GT poison:** Proves that attempting to mutate ground truth yields a "GT stripped / ignored by fusion" defense.
5. **Red Team → audit tamper:** Demonstrates hash-chain verification failure (`VERIFY_FAILED`).
6. **Red Team → AI forbidden:** Blocks unauthorized attempts by AI to claim closure capability.
7. **Red Team → NOCOUNT:** Ensures the system structurally rejects hospital-legal count assertions.
8. **Deterministic Replay Check:** Verifies seed-reproducible structural outcomes.

---

## ⚡ Quick Start

To run the verification suite and evidence console locally:

```bash
cd eng
source .venv/bin/activate
pytest -q
python ui/server.py
```

---

## 📦 Evidence

This project produces a regenerable evidence bundle containing the verified artifacts establishing safety and compliance claims.

Key files include:
- `eng/verification_evidence/evidence_bundle/INDEX.json`
- `eng/FINAL_GATE_RESULT.json`
- `eng/FINAL_PERFORMANCE_BENCHMARK.json`
- VPM evidence, Replay evidence, Audit tamper evidence, and NOCOUNT/AI evidence.

---

## 📁 Repository Structure

```text
├── docs/                     # Design doctrine and NFR documentation
├── eng/                      # Engineering and execution logic
│   ├── tools/                # Gates and evidence generators
│   ├── ui/                   # Evidence console frontend and server
│   ├── verification_evidence/# Sealed artifact outputs
│   ├── FINAL_GATE_RESULT.json
│   └── FINAL_PERFORMANCE_BENCHMARK.json
├── tests/                    # 57 automated pytest validations
├── requirements.txt          # Python dependencies
├── vercel.json               # Vercel deployment configuration
└── README.md
```

---

## 🛠️ Technical Philosophy

- **OBS-only fusion:** Eradicating Ground Truth from decision boundaries.
- **AI non-authoritative:** AI is advisory and explicitly untrusted for clinical counts.
- **Fail-open care:** System failure must not block the patient's critical surgical procedure.
- **Fail-closed integrity:** The audit and evidence trail must never lie or compromise hashes.
- **Sealed audit:** Immutability for legal/engineering review.
- **Deterministic verification:** 100% reproducible structural replay.
- **Explicit uncertainty:** Presenting the reality of the sensors, not a smoothed-over lie.
- **No legal-count authority:** Only a human surgeon authorizes surgical closure.

---

<br/>

> **Engineering demonstration only. NOT FOR CLINICAL USE. NOT A LEGAL SURGICAL COUNT SYSTEM.**
