# ORSP — Operating Room Safety Proof System

> "An attackable safety-evidence architecture for operating-room software — designed to be hard to fool, not merely easy to demo."

🚀 LIVE DEMO  
**[https://orsp-competition-release.vercel.app/](https://orsp-competition-release.vercel.app/)**

<p align="center">
  <code>Engineering Bench</code> ·
  <code>57 Tests Passing</code> ·
  <code>55 Verification Protocols Passing</code> ·
  <code>Final Gate PASS</code> ·
  <code>Vercel Deployment PASS</code> ·
  <code>NOT FOR CLINICAL USE</code>
</p>

---

## What is ORSP?

**ORSP is NOT a legal surgical counting system.**

It is an engineering evidence bench that demonstrates how safety software can enforce integrity when observations conflict, sensors fail, or systems are attacked.

**Architecture:**
```mermaid
flowchart TD
    A[Simulated multi-modal observations] --> B[OBS-only deterministic fusion]
    B --> C[Explicit uncertainty + conflict handling]
    C --> D[Authority limits / NOCOUNT]
    D --> E[Sealed audit integrity]
    E --> F[Adversarial verification]
    F --> G[Regenerable evidence bundle]
```

---

## Why ORSP is different

- **OBS-only anti-cheat fusion**
- **Ground-truth isolation**
- **Explicit uncertainty and deterministic WHY**
- **Fail-open care / fail-closed integrity**
- **AI non-authoritative / NOCOUNT**
- **Tamper-evident audit chain**
- **Adversarial verification**
- **Deterministic replay**
- **Regenerable evidence bundle**

---

## Live Demonstration

The live console allows you to observe the following deterministic verification flows:

- **nominal:** Observe a baseline consensus across ideal multi-modal sensors.
- **RFID ghost:** See explicit conflict and deterministic WHY resolution without averaging away anomalies.
- **bypass:** Confirm fail-closed behavior when required fields are bypassed.
- **GT poison:** Prove that attempting to mutate ground truth yields a "GT stripped / ignored" defense.
- **audit tamper:** Demonstrate a hash-chain verification failure.
- **AI forbidden:** Block unauthorized attempts by AI to claim closure capability.
- **NOCOUNT:** Ensure the system structurally rejects legal-count assertions.
- **deterministic replay:** Verify seed-reproducible structural outcomes.

---

## Proof / Verification

Current verified metrics from the pipeline:

- **pytest:** 57 PASS
- **VPM:** 55 PASS / 0 FAIL / 0 ERROR
- **Final gate:** PASS
- **p95_match:** true

*Note: If referencing performance, please refer to the authoritative `FINAL_PERFORMANCE_BENCHMARK.json` in the evidence bundle. All performance numbers represent **SOFTWARE BENCH CHARACTERIZATION ON SIMULATED OBS** and must never be described as physical sensor latency, OR latency, clinical latency, or NFR-001 validation.*

---

## Safety / Claim Boundaries

- Sensors are simulated on this benchmark.
- Physical IR→fusion NFR-001 hardware validation is not claimed.
- Clinical validation is not claimed.
- FDA/regulatory approval is not claimed.
- Legal surgical counting authority is not claimed.
- AI cannot authorize closure or legal counting.
- HMAC is engineering-grade, not production HSM/TPM.
- SCN-01…30 are pack-mapped scenarios, not 30 unique physical worlds.

---

## Technology

- Python
- pytest
- HTML / CSS / JavaScript
- Vercel

---

## Repository Structure

```text
eng/
├── ui/
├── tools/
├── evidence_bundle/
└── tests/
```

---

## Running Locally

To run the verification suite and evidence console on your local engineering bench:

```bash
cd eng
source .venv/bin/activate
pytest -q
python tools/build_evidence_bundle.py
python ui/server.py
```

Then visit:
**http://127.0.0.1:8765/**

---

## Deployment

The live verifiable demonstration is deployed at:

**[https://orsp-competition-release.vercel.app/](https://orsp-competition-release.vercel.app/)**

Both the deployed root UI and API endpoints have been verified passing in the latest Vercel deployment.

---

## Evidence

The `evidence_bundle` contains machine-generated proof artifacts including:

- INDEX
- final gate
- fusion examples
- audit tamper
- NOCOUNT / AI block
- replay
- VPM evidence
- performance evidence

---

## Competition Positioning

> **ORSP does not try to prove that a simulated system is clinically safe. It demonstrates how safety software can be made attackable, auditable, reproducible, and explicit about what it cannot claim.**
