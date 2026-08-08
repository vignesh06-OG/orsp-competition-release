# OPERATING ROOM SAFETY PLATFORM
## SYSTEM REQUIREMENTS SPECIFICATION (SRS)
### Contractual Engineering Baseline

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-SRS-001 |
| **Title** | System Requirements Specification |
| **Revision** | A |
| **Status** | Released — Contractual Baseline |
| **Classification** | Controlled Design Input; Design History File (DHF); Configuration Baseline |
| **Style basis** | IEEE 29148:2018 (requirements engineering); IEC 62304:2006+A1 (software safety process alignment at requirements level); ISO 13485 design inputs; ISO 14971 risk-derived requirements |
| **Audience** | Systems engineering; hardware; software (IEC 62304); AI/ML; human factors; cybersecurity; quality; regulatory affairs; hospital biomedical/IT; suppliers |
| **Upstream architecture (informative/trace targets)** | ORSP-HW-ARCH-001; ORSP-AI-ARCH-001; ORSP-UX-WF-001; ORSP-SF-001 |
| **Modification policy** | Changes require CCB approval and impact analysis on verification, risk file, and architecture docs |
| **Scope** | System-level requirements only. No implementation design, no source code, no UI mockups, no algorithms as code. |
| **Language** | Requirements use “shall” (mandatory), “should” (recommended), “may” (optional). Priority field governs contractual binding within shalls. |

---

# DOCUMENT CHANGE HISTORY

| Rev | Date | Description |
|-----|------|-------------|
| A | 2026-08-07 | Initial contractual baseline — full SRS |

---

# 0. INTRODUCTION

## 0.1 Purpose

This SRS establishes the **contractual engineering baseline** for the Operating Room Safety Platform (“the System”). It defines what the System shall do and the constraints under which it shall operate, sufficient to drive architecture refinement, detailed design, verification, validation, and supplier agreements.

## 0.2 System overview

The System is a multi-appliance operating-room safety platform comprising Smart Shadow Tray (SST), Smart Waste Chute (SWC), Edge Hub, sensing/fusion path, intelligence (advisory) layer, and nurse-facing workflow surfaces. The System generates multi-modal evidence, workflow advisories, and audit artifacts. **The System shall not perform deterministic legal counting of sponges, instruments, or sharps as sole clinical authority.**

## 0.3 Definitions and acronyms

| Term | Definition |
|------|------------|
| Evidence Object | Time-scoped, multi-modal, integrity-protected record of a physical occurrence class with confidence and contributors |
| Legal count | Hospital-mandated human (or hospital-designated count-of-record) arithmetic total for RSI prevention documentation |
| Advisory | Non-authoritative System output requiring human judgment |
| P0–P3 | Event processing priorities per ORSP-SF-001 |
| κ (kappa) | Fusion confidence score ∈ [0,1] |
| Circulator | Circulating registered nurse primary console user |
| Degraded mode | Operation with one or more channels ablated or sync limited |
| CCB | Change Control Board |
| DHF | Design History File |
| SOUP | Software of Unknown Provenance (IEC 62304) |
| PHI | Protected Health Information |
| UDI | Unique Device Identification |

## 0.4 Requirement attributes (normative format)

Every requirement in Sections 1–12 contains:

| Attribute | Meaning |
|-----------|---------|
| **ID** | Unique stable identifier |
| **Statement** | “The System shall…” imperative |
| **Rationale** | Why the requirement exists (safety, clinical, regulatory, operational) |
| **Priority** | **M** Must (release blocker) / **S** Should (planned release) / **C** Could (roadmap, tracked) |
| **Verification** | **T** Test / **I** Inspection / **A** Analysis / **D** Demonstration / **R** Review (design/document) — primary method listed; combinations allowed |
| **Traceability** | Upstream architecture/risk/standard tags |

### 0.4.1 Verification method codes

- **T** — Protocol test on system/subsystem  
- **I** — Visual/physical inspection  
- **A** — Analysis, calculation, static review, interface scan  
- **D** — Demonstration in simulated or clinical environment  
- **R** — Design review / document review / trace matrix review  

### 0.4.2 Priority contractual meaning

- **M**: Required for labeled commercial clinical release.  
- **S**: Required unless waived by CCB with risk justification.  
- **C**: Not required for initial release; retained in baseline for roadmap.

## 0.5 Requirement identification scheme

```
ORSP-SRS-<AREA>-<NNN>

AREA:
  SYS  System-wide / functional cross-cutting
  FNC  Functional
  NFR  Non-functional
  HWR  Hardware
  AI   AI advisory
  SNS  Sensor
  PWR  Power
  CYB  Cybersecurity
  SAF  Safety
  HFE  Human factors
  INT  Hospital integration
  AUD  Audit
  REG  Regulatory
```

## 0.6 System boundary context

```
                 ┌─────────────────────────────────────────┐
                 │     HOSPITAL ECOSYSTEM (external)       │
                 │  EHR/HL7/FHIR  SPD  Biomed  IdP  Time   │
                 └───────────────────┬─────────────────────┘
                                     │ INT.*
                 ┌───────────────────▼─────────────────────┐
                 │              OR SAFETY PLATFORM         │
                 │  SST │ SWC │ Hub │ Fusion │ AI │ HFE UI │
                 │              (this SRS)                 │
                 └───────────────────┬─────────────────────┘
                                     │
                 ┌───────────────────▼─────────────────────┐
                 │  USERS: Circulator, Scrub, Relief,      │
                 │  Charge, SPD, Biomed, QI/Risk           │
                 └─────────────────────────────────────────┘
```

## 0.7 Assumptions and dependencies

1. Hospital maintains official count procedure and count-of-record independent of this System.  
2. Facility provides suitable power, mounting points, and (where used) network segmentation.  
3. Users are trained perioperative personnel.  
4. Sterile processing follows validated IFU for autoclave modules.  
5. RFID tags used are compatible per System compatibility matrix.

## 0.8 Exclusions

- Autonomous surgical robotics control  
- In-body imaging diagnosis of retained items as a primary imaging device  
- HR performance scoring of staff  
- Implementation designs and source code  

---

# 1. FUNCTIONAL REQUIREMENTS

## 1.1 General system functions

**ORSP-SRS-FNC-001**  
**Statement:** The System shall provide multi-modal sensing of instrument-tray activity and waste-disposal pathway activity in the operating room.  
**Rationale:** Core clinical evidence generation mission.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** HW-ARCH §1–3; SF-001 §1–2  

**ORSP-SRS-FNC-002**  
**Statement:** The System shall generate time-ordered Evidence Objects describing physical occurrence classes without asserting legal count totals.  
**Rationale:** Separate evidence from legal counting authority.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §1.3; AI-ARCH §0  

**ORSP-SRS-FNC-003**  
**Statement:** The System shall not emit legal count totals, running tallies, or items-remaining values as authoritative clinical outputs.  
**Rationale:** Prevent use error and regulatory misclassification as count-of-record.  
**Priority:** M  
**Verification:** A, T (interface scan VM-NOCOUNT)  
**Traceability:** AI-ARCH G1; UX CL9; SF-001 VM-NOCOUNT-01  

**ORSP-SRS-FNC-004**  
**Statement:** The System shall support human-declared workflow phases including at least: room ready, patient in, setup complete, timeout complete, intra-operative, count process, closing, patient out, and turnover.  
**Rationale:** Phase context for monitoring and audit.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH M1; UX S0–S11  

**ORSP-SRS-FNC-005**  
**Statement:** The System shall accept human phase pin overrides that take precedence over inferred phase for downstream advisories.  
**Rationale:** Human authority hierarchy.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M1 §3.8  

**ORSP-SRS-FNC-006**  
**Statement:** The System shall continuously monitor workflow state using multi-modal evidence and human declarations as inputs to a workflow state estimate.  
**Rationale:** Contextualize advisories.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH M1  

**ORSP-SRS-FNC-007**  
**Statement:** The System shall detect protocol drift against a versioned hospital-configurable protocol graph.  
**Rationale:** Process safety without numeric counting.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2  

**ORSP-SRS-FNC-008**  
**Statement:** The System shall provide speech understanding that maps operating-room utterances to structured dialog acts relevant to safety workflow.  
**Rationale:** Hands-busy environment.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH M3  

**ORSP-SRS-FNC-009**  
**Statement:** The System shall detect multi-modal anomalies relative to phase and procedure class baselines.  
**Rationale:** Early awareness of unexpected patterns.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M4  

**ORSP-SRS-FNC-010**  
**Statement:** The System shall validate shift-handover completeness against a hospital-configurable structured schema.  
**Rationale:** Communication failure is a known OR risk.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH M5; UX S7  

**ORSP-SRS-FNC-011**  
**Statement:** The System shall support emergency workflow adaptation profiles that suppress non-critical advisories while preserving device hazard signaling.  
**Rationale:** Reduce cognitive load during crisis without hiding equipment hazards.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH M6; UX S6  

**ORSP-SRS-FNC-012**  
**Statement:** The System shall generate an evidence-linked audit timeline for each case.  
**Rationale:** QI and medicolegal reconstruction.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** AI-ARCH M7; SF-001 §3.2.9  

**ORSP-SRS-FNC-013**  
**Statement:** The System shall compute forward-looking process-gap risk indicators without presenting them as in-body retained-item diagnoses.  
**Rationale:** Proactive checks without false diagnostic claims.  
**Priority:** M  
**Verification:** T, A, R  
**Traceability:** AI-ARCH M8; G13  

**ORSP-SRS-FNC-014**  
**Statement:** The System shall provide a safety supervisor function that inhibits forbidden output classes including deterministic legal counts and autonomous close-cavity directives.  
**Rationale:** Hard safety doctrine enforcement.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH §11  

**ORSP-SRS-FNC-015**  
**Statement:** The System shall fuse multi-sensor observations into corroborated Evidence Objects per a version-pinned fusion policy.  
**Rationale:** Reduce single-sensor false stories.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §7  

**ORSP-SRS-FNC-016**  
**Statement:** The System shall assign confidence scores to fused Evidence Objects and retain conflict annotations when channels disagree.  
**Rationale:** Honesty under uncertainty.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §8–9  

**ORSP-SRS-FNC-017**  
**Statement:** The System shall support human count-process scaffolding that records attestations without calculating legal totals.  
**Rationale:** Support AORN-style process while preserving human authority.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX S5; AI-ARCH §0  

**ORSP-SRS-FNC-018**  
**Statement:** The System shall support human-declared count discrepancy workflows with step attestation and notification logging.  
**Rationale:** Hospital discrepancy protocols are human-led.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX S5b  

**ORSP-SRS-FNC-019**  
**Statement:** The System shall bind sterile shadow plates to the sensing core using plate identity verification before indicating tray-ready status.  
**Rationale:** Poka-yoke against wrong pocket map.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH F11; SF-001 FUS_LINER/plate  

**ORSP-SRS-FNC-020**  
**Statement:** The System shall verify waste-liner presence identity before indicating chute-ready status while remaining physically fail-open for disposal.  
**Rationale:** Chain of custody without blocking care.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** HW-ARCH §3.2.2; SF-001  

**ORSP-SRS-FNC-021**  
**Statement:** The System shall timestamp all clinical evidence and human declarations to a common case timeline.  
**Rationale:** Auditability and fusion correctness.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §4  

**ORSP-SRS-FNC-022**  
**Statement:** The System shall operate in degraded sensing modes when channels fail, with explicit degraded indication and continued manual workflow support.  
**Rationale:** Fail open for care.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** SF-001 §6–7.4; HW-ARCH §12  

**ORSP-SRS-FNC-023**  
**Statement:** The System shall locally buffer evidence when connectivity to the Edge Hub or hospital network is lost and shall forward buffered evidence upon restoration without silent discard of P0 events.  
**Rationale:** Island-mode continuity and integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §10.8, §16.1.3; HW-ARCH F12  

**ORSP-SRS-FNC-024**  
**Statement:** The System shall provide device self-test (BIST) capability executable before case start.  
**Rationale:** Readiness assurance.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §11; UX S0  

**ORSP-SRS-FNC-025**  
**Statement:** The System shall distinguish simulation/training mode from live clinical mode with an unmistakable persistent indicator in training mode.  
**Rationale:** Prevent simulated data treated as clinical.  
**Priority:** M  
**Verification:** D, I  
**Traceability:** UX §11  

**ORSP-SRS-FNC-026**  
**Statement:** The System shall allow authorized users to acknowledge, snooze (where permitted), and escalate advisories and warnings.  
**Rationale:** Human control of attention.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §3.3; AI-ARCH §15  

**ORSP-SRS-FNC-027**  
**Statement:** The System shall not require network cloud connectivity for core sensing, local fusion, device hazards, and manual workflow support during a case.  
**Rationale:** OR availability.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH §1.2; SF-001 island mode  

**ORSP-SRS-FNC-028**  
**Statement:** The System shall support configurable hospital protocol packs selectable per case type.  
**Rationale:** Local policy variation.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2  

**ORSP-SRS-FNC-029**  
**Statement:** The System shall version-pin fusion policy, protocol pack, and intelligence model identifiers for the duration of each case.  
**Rationale:** Reproducibility and regulatory change control.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH G11; SF-001 fusion_policy_id  

**ORSP-SRS-FNC-030**  
**Statement:** The System shall provide field-replaceable unit identity reporting for batteries, plates, electronics sleds, throat inserts, and camera window cartridges.  
**Rationale:** Maintenance and UDI traceability.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §11.2  

**ORSP-SRS-FNC-031**  
**Statement:** The System shall record all human overrides with user identity, role, timestamp, reason code, and immutable log linkage.  
**Rationale:** Accountability and safety analysis.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH §15  

**ORSP-SRS-FNC-032**  
**Statement:** The System shall support dual attestation for handover acceptance when configured by hospital policy.  
**Rationale:** Two-person communication control.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S7; AI-ARCH M5  

**ORSP-SRS-FNC-033**  
**Statement:** The System shall support emergency declaration by authenticated human action with optional speech-assisted invoke that requires confirmation per configuration.  
**Rationale:** Crisis entry must be fast yet protected from accidental activation as configured.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** UX S6; AI-ARCH M6  

**ORSP-SRS-FNC-034**  
**Statement:** The System shall force post-emergency re-entry advisories for hospital-configured essential protocol nodes after emergency clear.  
**Rationale:** Prevent skipped safety rituals after crisis.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6 §8.9  

**ORSP-SRS-FNC-035**  
**Statement:** The System shall provide evidence mirror views during human count process labeled as non-authoritative.  
**Rationale:** Support discrepancy review without implying AI count.  
**Priority:** M  
**Verification:** D, I  
**Traceability:** UX S5  

**ORSP-SRS-FNC-036**  
**Statement:** The System shall detect and report disposal-path mismatch patterns such as bag mass change without throat evidence during an active case as advisory evidence.  
**Rationale:** Bypass detection without asserting counts.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 C-07  

**ORSP-SRS-FNC-037**  
**Statement:** The System shall support specimen pathway declarations and timestamps for chain documentation.  
**Rationale:** Specimen loss is a perioperative risk.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX §5.4  

**ORSP-SRS-FNC-038**  
**Statement:** The System shall provide room turnover checklists and device reset readiness indication between cases.  
**Rationale:** Infection control and readiness.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX S10  

**ORSP-SRS-FNC-039**  
**Statement:** The System shall support case seal by authorized user after audit review, after which clinical evidence chain is immutable except via signed amendments.  
**Rationale:** Medicolegal integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.3; UX S11  

**ORSP-SRS-FNC-040**  
**Statement:** The System shall export case packages for hospital QI and archival systems.  
**Rationale:** Integration with hospital records.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.8; INT requirements  

**ORSP-SRS-FNC-041**  
**Statement:** The System shall provide biomeds with diagnostic health reports including channel state, calibration state, and sync class.  
**Rationale:** Maintainability.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** SF-001 §6; HW-ARCH §11  

**ORSP-SRS-FNC-042**  
**Statement:** The System shall support gold-tag and reference-mass verification routines for service personnel.  
**Rationale:** Metrology confidence.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH L1–L2; SF-001 §6.5  

**ORSP-SRS-FNC-043**  
**Statement:** The System shall associate each case with a unique case identifier and bind all evidence to that identifier.  
**Rationale:** Data integrity and retrieval.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 Evidence Object schema  

**ORSP-SRS-FNC-044**  
**Statement:** The System shall support multiple SST form factors (Mayo, back table, cart) under a common evidence model.  
**Rationale:** OR layout variation.  
**Priority:** S  
**Verification:** T, I  
**Traceability:** HW-ARCH §2.2.1  

**ORSP-SRS-FNC-045**  
**Statement:** The System shall provide real-time device status to the circulator including battery state, seal/moisture health, and connectivity state.  
**Rationale:** Situational awareness.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX S0, S4  

**ORSP-SRS-FNC-046**  
**Statement:** The System shall rate-limit non-critical alerts under a configurable clinical alert philosophy while never coalescing distinct P0 device hazards into a single dismissible unit that hides individual hazards.  
**Rationale:** Alarm fatigue vs hazard visibility.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH §11; SF-001 §5  

**ORSP-SRS-FNC-047**  
**Statement:** The System shall support language packs for speech dialog-act recognition per marketed configuration.  
**Rationale:** Multilingual teams.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M3; G14  

**ORSP-SRS-FNC-048**  
**Statement:** The System shall allow charge-nurse override paths for incomplete handover or unresolved digital seal blockers with mandatory reason capture.  
**Rationale:** Clinical pragmatism with accountability.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S7, S9  

**ORSP-SRS-FNC-049**  
**Statement:** The System shall present AI-origin outputs with an origin indicator distinct from human-attested data.  
**Rationale:** Prevent automation bias and authority confusion.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** UX AI_VIOLET; AI-ARCH labeling  

**ORSP-SRS-FNC-050**  
**Statement:** The System shall support silent observational mode in which advisories are suppressed from users while evidence continues to record, for validation studies when configured by authorized personnel.  
**Rationale:** Clinical validation without interference.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 §12; REG validation  

**ORSP-SRS-FNC-051**  
**Statement:** The System shall detect tray freefall/impact hazard events and signal them as critical device hazards.  
**Rationale:** Instrument dump and injury risk.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH IMU; SF-001 HAZ_FREEFALL  

**ORSP-SRS-FNC-052**  
**Statement:** The System shall detect electronics bay moisture ingress and signal it as a critical device hazard.  
**Rationale:** Electrical safety and device integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §6; SF-001 HAZ_MOISTURE  

**ORSP-SRS-FNC-053**  
**Statement:** The System shall provide qualitative zone churn / disturbance evidence for tray activity without converting tag lists into legal inventory completeness claims.  
**Rationale:** Useful evidence bounded by non-count doctrine.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §7.3.2–7.3.3  

**ORSP-SRS-FNC-054**  
**Statement:** The System shall support RFID power-class profiles selectable for implant/pacing risk rooms.  
**Rationale:** EMC / patient safety coexistence.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** HW-ARCH §4.2; IEC 60601-1-2  

**ORSP-SRS-FNC-055**  
**Statement:** The System shall log firmware, fusion policy, protocol pack, and model versions into each sealed case package.  
**Rationale:** Post-market surveillance and complaint investigation.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** REG; AI-ARCH G11  

**ORSP-SRS-FNC-056**  
**Statement:** The System shall provide an open-items list aggregating unacknowledged warnings/criticals and incomplete mandatory attestations for a case.  
**Rationale:** Single place for unfinished safety work.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** UX §5.1  

**ORSP-SRS-FNC-057**  
**Statement:** The System shall support legal hold flagging of case packages by authorized roles.  
**Rationale:** Litigation preservation.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX S11; SF-001 store ops  

**ORSP-SRS-FNC-058**  
**Statement:** The System shall reject or quarantine evidence objects that fail cryptographic integrity verification.  
**Rationale:** Tamper resistance.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11; CYB  

**ORSP-SRS-FNC-059**  
**Statement:** The System shall provide SPD-oriented status for autoclave-bound plates including identity and cycle-count tracking where tags support it.  
**Rationale:** Reprocessing workflow.  
**Priority:** S  
**Verification:** D, T  
**Traceability:** HW-ARCH §5; UX role matrix  

**ORSP-SRS-FNC-060**  
**Statement:** The System shall allow configuration of mandatory versus optional checklist items per hospital policy without requiring manufacturer software redesign.  
**Rationale:** Customer configuration under control.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX checklists; AI protocol packs  

**ORSP-SRS-FNC-061**  
**Statement:** The System shall capture laterality and procedure context confirmation before patient-in completion.  
**Rationale:** Wrong-site surgery prevention support.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** UX S1  

**ORSP-SRS-FNC-062**  
**Statement:** The System shall support timeout section attestation and a human-authorized timeout-complete seal.  
**Rationale:** Universal protocol support.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S3  

**ORSP-SRS-FNC-063**  
**Statement:** The System shall issue a critical protocol drift signal when incision-correlated evidence appears before timeout-complete attestation, when that node is configured as mandatory.  
**Rationale:** Never-event prevention support.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2; UX S3  

**ORSP-SRS-FNC-064**  
**Statement:** The System shall support relief handover sessions linking outgoing and incoming user identities.  
**Rationale:** Accountability for shift change.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S7  

**ORSP-SRS-FNC-065**  
**Statement:** The System shall compare outgoing and incoming human-stated handover claims for conflict annotation without inventing clinical totals.  
**Rationale:** Catch communication mismatches.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M5  

**ORSP-SRS-FNC-066**  
**Statement:** The System shall provide a closing-window mode that elevates mandatory attestation visibility.  
**Rationale:** Highest risk period for RSI process gaps.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX S8  

**ORSP-SRS-FNC-067**  
**Statement:** The System shall refuse digital case seal when configured mandatory critical items remain open, unless an authorized override with reason is recorded.  
**Rationale:** Force attention before archival closure.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S9–S11  

**ORSP-SRS-FNC-068**  
**Statement:** The System shall not physically lock waste disposal or instrument access based on advisory state.  
**Rationale:** Fail open for patient care.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §1.3; SAF  

**ORSP-SRS-FNC-069**  
**Statement:** The System shall support user authentication and role differentiation for Circulator, Relief, Charge, Biomed, QI/Read-only, and SPD as configured.  
**Rationale:** Least privilege and clinical roles.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S0; CYB  

**ORSP-SRS-FNC-070**  
**Statement:** The System shall provide voice and touch parity for hospital-configured critical declarations including emergency, count-process start/complete attestation, and timeout complete.  
**Rationale:** HFE in sterile busy environment.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX §0.2 CL7  

**ORSP-SRS-FNC-071**  
**Statement:** The System shall display automatic speech recognition captions for interpreted voice commands for a minimum of 4 seconds.  
**Rationale:** Error detection by user.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX §3.2  

**ORSP-SRS-FNC-072**  
**Statement:** The System shall provide a scrap/cancel action for the last voice interpretation.  
**Rationale:** Error recovery.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §3.2; AI-ARCH M3  

**ORSP-SRS-FNC-073**  
**Statement:** The System shall support concern entry with severity and free text at any active case phase.  
**Rationale:** Safety voice for staff.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §5.3  

**ORSP-SRS-FNC-074**  
**Statement:** The System shall include open concerns automatically in handover and audit artifacts.  
**Rationale:** Prevent lost safety information.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §5.3  

**ORSP-SRS-FNC-075**  
**Statement:** The System shall support configurable RFID tag family compatibility profiles.  
**Rationale:** Interoperate with hospital sponge/instrument tagging ecosystems.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §18 risk; SNS  

**ORSP-SRS-FNC-076**  
**Statement:** The System shall generate neutral, non-punitive advisory text without staff-blame causal language in automated narratives.  
**Rationale:** Safety culture and HFE.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** AI-ARCH M7; UX §7  

**ORSP-SRS-FNC-077**  
**Statement:** The System shall require evidence-link citations for generated audit narrative sentences or mark them as human-supplied.  
**Rationale:** Hallucination control.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH M7 §9.9  

**ORSP-SRS-FNC-078**  
**Statement:** The System shall support amendment notes after case seal without deleting original evidence.  
**Rationale:** Correction with integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.7  

**ORSP-SRS-FNC-079**  
**Statement:** The System shall provide LED light-pipe status on SST and SWC with at least nominal, attention, and fault states interpretable without the console.  
**Rationale:** Scrub glanceability.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §2.4; UX §6  

**ORSP-SRS-FNC-080**  
**Statement:** The System shall time-synchronize SST, SWC, and Hub clocks to support multi-modal fusion within specified skew classes.  
**Rationale:** Fusion correctness is a safety parameter.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §4  

---

## 1.2 Functional requirements — extended clinical operations

**ORSP-SRS-FNC-081**  
**Statement:** The System shall support concurrent parallel flags for emergency mode, handover active, and degraded sensing alongside primary phase.  
**Rationale:** Real OR concurrency.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M1 taxonomy  

**ORSP-SRS-FNC-082**  
**Statement:** The System shall record disposal passage evidence classes using multi-modal corroboration recipes defined in the fusion policy.  
**Rationale:** Core SWC function.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §7.3.1  

**ORSP-SRS-FNC-083**  
**Statement:** The System shall record tray disturbance and zone tag observation evidence classes for SST scopes.  
**Rationale:** Core SST function.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §7.3.2–7.3.3  

**ORSP-SRS-FNC-084**  
**Statement:** The System shall ablate failed sensor channels from fusion weighting automatically upon health FAILED state.  
**Rationale:** Prevent poisoned fusion.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.3, §7.4  

**ORSP-SRS-FNC-085**  
**Statement:** The System shall cap fusion confidence according to synchronization class, including zero fused clinical advisory confidence when sync is lost per policy.  
**Rationale:** Unsynced data must not create false high confidence.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §4.4, §8  

**ORSP-SRS-FNC-086**  
**Statement:** The System shall process P0 hazard events via a short path that does not wait for probabilistic fusion windows.  
**Rationale:** Deterministic hazards need immediate signaling.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 SF-T7, §5  

**ORSP-SRS-FNC-087**  
**Statement:** The System shall retain alternate hypotheses when conflict state is unresolved.  
**Rationale:** SF-T8 no silent correction.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §9  

**ORSP-SRS-FNC-088**  
**Statement:** The System shall support hospital-configured silence durations for non-critical advisories during emergency or manual silence requests.  
**Rationale:** Crisis usability.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §5.5; AI-ARCH §15  

**ORSP-SRS-FNC-089**  
**Statement:** The System shall re-present silenced non-critical advisories after silence expiry if still applicable.  
**Rationale:** Prevent permanent loss of attention items.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §5.5  

**ORSP-SRS-FNC-090**  
**Statement:** The System shall support read-only QI access to sealed cases without permission to alter evidence chain.  
**Rationale:** Separation of duties.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB; UX roles  

**ORSP-SRS-FNC-091**  
**Statement:** The System shall provide configuration management interfaces restricted to authorized biomed/admin roles for protocol packs, alert thresholds within allowed bounds, and integration endpoints.  
**Rationale:** Controlled customization.  
**Priority:** M  
**Verification:** T  
**Traceability:** REG change control  

**ORSP-SRS-FNC-092**  
**Statement:** The System shall validate configuration packages for authenticity and compatibility before activation.  
**Rationale:** Prevent malicious or corrupt packs.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB  

**ORSP-SRS-FNC-093**  
**Statement:** The System shall support at least one Mayo-stand SST and one SWC concurrently paired to a single Edge Hub as a minimum room configuration.  
**Rationale:** Typical room deployment.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** HW-ARCH §14.5  

**ORSP-SRS-FNC-094**  
**Statement:** The System should support additional SST-B sectional plates on the same hub within published scaling limits.  
**Rationale:** Larger sets.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH SST-B  

**ORSP-SRS-FNC-095**  
**Statement:** The System shall provide a pre-case readiness gate that blocks live case start while P0 device hazards are active.  
**Rationale:** Do not start with known critical device faults.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S0  

**ORSP-SRS-FNC-096**  
**Statement:** The System shall allow case continuation if non-P0 sensors degrade after start, with degraded indication.  
**Rationale:** Mid-case fail open.  
**Priority:** M  
**Verification:** T  
**Traceability:** SAF; SF-001  

**ORSP-SRS-FNC-097**  
**Statement:** The System shall support user correction of speech dialog-act classifications via audited quick picks.  
**Rationale:** Recover from ASR/NLU errors.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M3 §5.8  

**ORSP-SRS-FNC-098**  
**Statement:** The System shall disable long-term raw audio retention by default and retain features/dialog acts per hospital policy.  
**Rationale:** Privacy.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** AI-ARCH M3 §5.9; CYB  

**ORSP-SRS-FNC-099**  
**Statement:** The System shall not provide real-time staff performance scoring dashboards driven by live AI outputs.  
**Rationale:** Anti-surveillance default; safety culture.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** AI-ARCH G9  

**ORSP-SRS-FNC-100**  
**Statement:** The System shall provide a complete IFU-driven functional behavior set for setup, use, turnover, and reprocessing interactions as testable use scenarios.  
**Rationale:** IEC 62366 and training baseline.  
**Priority:** M  
**Verification:** D, R  
**Traceability:** UX end-to-end; HFE  

---

# 2. NON-FUNCTIONAL REQUIREMENTS

**ORSP-SRS-NFR-001**  
**Statement:** The System shall meet an end-to-end latency from dual-IR disposal trigger to fused Evidence Object emission of ≤ 500 ms plus the configured association window at p95 under nominal load.  
**Rationale:** Clinical usefulness of real-time evidence.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-LAT-02  

**ORSP-SRS-NFR-002**  
**Statement:** The System shall assert P0 freefall or moisture hazards to the Hub within ≤ 50 ms p95 on wired links from local detection.  
**Rationale:** Rapid hazard signaling.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-LAT-01  

**ORSP-SRS-NFR-003**  
**Statement:** The System shall update workflow state estimates within ≤ 200 ms of relevant edge events at p95.  
**Rationale:** AI-ARCH latency budget.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M1 §3.5  

**ORSP-SRS-NFR-004**  
**Statement:** The System shall deliver emergency keyword spotting decisions within ≤ 200 ms of utterance end-pointing at the edge.  
**Rationale:** Crisis responsiveness.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M3  

**ORSP-SRS-NFR-005**  
**Statement:** The System shall finalize speech dialog-act classification within ≤ 1.0 s after end-of-utterance at p95 under nominal OR noise profiles.  
**Rationale:** Interactive usability.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M3 §5.5  

**ORSP-SRS-NFR-006**  
**Statement:** The System shall produce a full-case audit timeline draft within ≤ 60 s after patient-out declaration.  
**Rationale:** Operational throughput.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M7 §9.5  

**ORSP-SRS-NFR-007**  
**Statement:** The System shall sustain local evidence buffering for ≥ 24 hours of nominal event rates when islanded.  
**Rationale:** Network outage resilience.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §16.1.3; HW-ARCH F12  

**ORSP-SRS-NFR-008**  
**Statement:** The System shall achieve dropped P0 event rate of zero under normal operation including transient congestion, via retry until acknowledged or nonvolatile stored.  
**Rationale:** Critical hazard integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-DROP-01  

**ORSP-SRS-NFR-009**  
**Statement:** The System shall limit dropped P2 fused evidence under stress load to < 0.1% with explicit drop logging.  
**Rationale:** Audit completeness.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 VM-DROP-02  

**ORSP-SRS-NFR-010**  
**Statement:** The System shall maintain wired steady-state time skew ≤ 10 ms p95 between appliances and Hub when PTP or approved wired sync is available.  
**Rationale:** Fusion quality.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-SYNC-01  

**ORSP-SRS-NFR-011**  
**Statement:** The System shall maintain holdover skew < 50 ms after 60 s of sync disconnect with local TCXO free-run design targets.  
**Rationale:** Short outage tolerance.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 VM-SYNC-02  

**ORSP-SRS-NFR-012**  
**Statement:** The System shall support continuous case durations of ≥ 12 hours without mandatory reboot.  
**Rationale:** Long procedures and delayed cases.  
**Priority:** M  
**Verification:** T  
**Traceability:** Clinical ops  

**ORSP-SRS-NFR-013**  
**Statement:** The System shall complete cold start to ready-for-BIST within ≤ 120 s from power application under nominal temperature.  
**Rationale:** Room turnover time.  
**Priority:** S  
**Verification:** T  
**Traceability:** Ops  

**ORSP-SRS-NFR-014**  
**Statement:** The System shall achieve mean time between failures (electronics sled) design goal ≥ 50,000 hours under specified environmental profile.  
**Rationale:** Reliability target from hardware architecture.  
**Priority:** S  
**Verification:** A, T (reliability demo sample)  
**Traceability:** HW-ARCH §11.3  

**ORSP-SRS-NFR-015**  
**Statement:** The System shall support MTTR ≤ 15 minutes for L1 faults when FRU spares are on site.  
**Rationale:** OR uptime.  
**Priority:** S  
**Verification:** D, A  
**Traceability:** HW-ARCH §11.3  

**ORSP-SRS-NFR-016**  
**Statement:** The System shall operate in ambient temperature 10 °C to 30 °C continuous for clinical use and tolerate storage −20 °C to 50 °C as specified in IFU.  
**Rationale:** Hospital environment.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH env; IEC 60601  

**ORSP-SRS-NFR-017**  
**Statement:** The System shall operate in relative humidity 30% to 75% non-condensing continuous clinical use, with defined recovery after condensation events.  
**Rationale:** OR climate and transport.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH  

**ORSP-SRS-NFR-018**  
**Statement:** The System shall remain safe and not produce hazardous false P0 storms beyond risk-file limits during IEC 60601-1-2 EMC immunity tests.  
**Rationale:** EMC essential coexistence.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 60601-1-2; HW-ARCH §10.3  

**ORSP-SRS-NFR-019**  
**Statement:** The System shall limit false HIGH-confidence disposal Evidence Objects to < 1% on manufacturer golden scripted suites.  
**Rationale:** Trustworthiness.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-FA-01  

**ORSP-SRS-NFR-020**  
**Statement:** The System shall achieve ≥ 95% detection of scripted dual-tagged disposal passages as at least LOW-confidence evidence on golden suites.  
**Rationale:** Coverage of intended evidence.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 VM-COV-02; VM-MISS-01  

**ORSP-SRS-NFR-021**  
**Statement:** The System should maintain per-channel HEALTHY coverage ≥ 98% of case time excluding intentional cleaning intervals in fleet monitoring.  
**Rationale:** Service quality KPI.  
**Priority:** C  
**Verification:** A (fleet)  
**Traceability:** SF-001 VM-COV-01  

**ORSP-SRS-NFR-022**  
**Statement:** The System shall support at least 50 concurrent open historical cases on Hub storage for review without deleting active case buffers.  
**Rationale:** Operational backlog.  
**Priority:** S  
**Verification:** T  
**Traceability:** AUD  

**ORSP-SRS-NFR-023**  
**Statement:** The System shall encrypt PHI-adjacent data at rest on Hub using industry-accepted cryptographic algorithms approved in the cybersecurity plan.  
**Rationale:** Confidentiality.  
**Priority:** M  
**Verification:** I, A, T  
**Traceability:** CYB; IEC 81001-5-1  

**ORSP-SRS-NFR-024**  
**Statement:** The System shall encrypt data in transit on hospital IP networks using TLS 1.2+ or successor configurations approved in the cybersecurity plan.  
**Rationale:** Confidentiality and integrity in transit.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** CYB  

**ORSP-SRS-NFR-025**  
**Statement:** The System shall be configurable for dark-theme clinical display as default to reduce glare.  
**Rationale:** HFE under OR lighting.  
**Priority:** S  
**Verification:** I  
**Traceability:** UX §0.3  

**ORSP-SRS-NFR-026**  
**Statement:** The System shall support localization of user-visible strings for marketed languages without firmware hardware change.  
**Rationale:** Global markets and HFE.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX §13; G14  

**ORSP-SRS-NFR-027**  
**Statement:** The System shall keep nurse primary task paths achievable with ≤ 2 touch interactions or 1 successful voice utterance for hospital-defined critical acts.  
**Rationale:** Cognitive load.  
**Priority:** M  
**Verification:** D (HF)  
**Traceability:** UX CL6  

**ORSP-SRS-NFR-028**  
**Statement:** The System shall meet WCAG-oriented contrast targets for primary clinical text on default themes as specified in HFE file.  
**Rationale:** Legibility.  
**Priority:** S  
**Verification:** I, A  
**Traceability:** UX typography  

**ORSP-SRS-NFR-029**  
**Statement:** The System shall recover automatically from transient wireless packet loss without user intervention for non-P0 streams.  
**Rationale:** Robustness.  
**Priority:** M  
**Verification:** T  
**Traceability:** NFR resilience  

**ORSP-SRS-NFR-030**  
**Statement:** The System shall provide audible and visual signals for critical alerts configurable to night/quiet profiles while keeping visual critical persistent.  
**Rationale:** Night OR operations.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX §10  

**ORSP-SRS-NFR-031**  
**Statement:** The System shall constrain non-critical alert acoustic signals to levels compatible with OR communication, per HFE acoustic plan.  
**Rationale:** Alarm fatigue and communication.  
**Priority:** S  
**Verification:** T, D  
**Traceability:** IEC 62366; alarm philosophy  

**ORSP-SRS-NFR-032**  
**Statement:** The System shall support software/firmware update without loss of sealed historical cases.  
**Rationale:** Data preservation.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB update; AUD  

**ORSP-SRS-NFR-033**  
**Statement:** The System shall complete a standard pre-case BIST within ≤ 60 s.  
**Rationale:** Turnover efficiency.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX S0  

**ORSP-SRS-NFR-034**  
**Statement:** The System shall log performance metrics sufficient to compute latency and drop KPIs without storing unnecessary PHI.  
**Rationale:** Post-market monitoring.  
**Priority:** S  
**Verification:** I, T  
**Traceability:** SF-001 §12; IF-CLD-TLM  

**ORSP-SRS-NFR-035**  
**Statement:** The System shall operate correctly under simultaneous electrosurgery activation per EMC test protocol without permanent loss of essential safe states defined in the risk file.  
**Rationale:** Real OR EMC.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH install; 60601-1-2  

**ORSP-SRS-NFR-036**  
**Statement:** The System should scale Hub CPU/memory utilization to < 70% average under nominal multi-appliance load to preserve headroom.  
**Rationale:** Performance margin.  
**Priority:** C  
**Verification:** T  
**Traceability:** Engineering practice  

**ORSP-SRS-NFR-037**  
**Statement:** The System shall provide deterministic boot order and watchdog recovery for Hub and appliance firmware hang conditions.  
**Rationale:** Availability.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH watchdog  

**ORSP-SRS-NFR-038**  
**Statement:** The System shall maintain clock monotonicity for case-relative timestamps even if hospital wall clock steps.  
**Rationale:** Timeline integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 time domains  

**ORSP-SRS-NFR-039**  
**Statement:** The System shall support decommission that cryptographically erases or destroys data-bearing media per hospital policy options.  
**Rationale:** End-of-life privacy.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** HW-ARCH §15.5; CYB  

**ORSP-SRS-NFR-040**  
**Statement:** The System shall be installable in a standard OR within one working day for a typical room kit by trained field engineers and biomed staff.  
**Rationale:** Deployment feasibility.  
**Priority:** S  
**Verification:** D  
**Traceability:** HW-ARCH §15  

---

# 3. HARDWARE REQUIREMENTS

**ORSP-SRS-HWR-001**  
**Statement:** The System shall include a Smart Shadow Tray subsystem providing a defined instrument staging surface with integrated sensing.  
**Rationale:** Primary sterile-adjacent appliance.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §2  

**ORSP-SRS-HWR-002**  
**Statement:** The System shall include a Smart Waste Chute subsystem providing a controlled disposal aperture with multi-modal throat sensing.  
**Rationale:** Disposal evidence path.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §3  

**ORSP-SRS-HWR-003**  
**Statement:** The System shall include an Edge Hub that aggregates appliance data, performs time synchronization authority functions, and hosts edge processing.  
**Rationale:** Room-level aggregation.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §1.2  

**ORSP-SRS-HWR-004**  
**Statement:** SST-M working surface dimensions shall be 500 × 350 mm ± 10 mm or an approved alternate documented in design output.  
**Rationale:** Mayo compatibility.  
**Priority:** S  
**Verification:** I  
**Traceability:** HW-ARCH §2.2.1  

**ORSP-SRS-HWR-005**  
**Statement:** SST-M mass including battery shall not exceed 3.5 kg.  
**Rationale:** Nurse lift and mayo loading.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §2.4  

**ORSP-SRS-HWR-006**  
**Statement:** SST sterile-touch plates shall be constructible from PPSU or hard-coat anodized aluminum 6061 or other materials justified by biocompatibility and autoclave validation.  
**Rationale:** Sterilization and cleanability.  
**Priority:** M  
**Verification:** I, A, T  
**Traceability:** HW-ARCH §5, §7  

**ORSP-SRS-HWR-007**  
**Statement:** Autoclave-rated S1 modules shall withstand steam sterilization at 134 °C pre-vacuum cycles per validated IFU cycle count.  
**Rationale:** SPD workflow.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §5  

**ORSP-SRS-HWR-008**  
**Statement:** Electronics bays shall not be user-autoclaved and shall be labeled accordingly.  
**Rationale:** Prevent destruction and hazards.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §5.3  

**ORSP-SRS-HWR-009**  
**Statement:** SST sealed sensing face and core shall achieve IP68 rating when assembled per IFU.  
**Rationale:** Fluid immunity.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §8  

**ORSP-SRS-HWR-010**  
**Statement:** SST electronics bay mated condition shall achieve at least IP67.  
**Rationale:** Splash protection.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §8  

**ORSP-SRS-HWR-011**  
**Statement:** SWC sensing throat assembled shall achieve at least IP66 and should achieve IP67.  
**Rationale:** Spray and fluid exposure.  
**Priority:** M (IP66) / S (IP67)  
**Verification:** T  
**Traceability:** HW-ARCH §8  

**ORSP-SRS-HWR-012**  
**Statement:** SWC mobile base electronics shall achieve at least IP65.  
**Rationale:** Floor mopping environment.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §8  

**ORSP-SRS-HWR-013**  
**Statement:** Edge Hub shall achieve at least IP54 in OR cabinet installation and IP65 when marketed for exposed mounting.  
**Rationale:** Environment-appropriate protection.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §8  

**ORSP-SRS-HWR-014**  
**Statement:** External patient-indirect contact materials shall be evaluated per ISO 10993-1 biological evaluation plan applicable to contact category.  
**Rationale:** Biocompatibility.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** HW-ARCH §7.2; REG  

**ORSP-SRS-HWR-015**  
**Statement:** External housings shall demonstrate chemical resistance to hospital disinfectants listed in IFU including alcohol 70%, quaternary ammonium, bleach dilutions per IFU, and povidone-iodine exposure per test plan.  
**Rationale:** Cleanability durability.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §7.2  

**ORSP-SRS-HWR-016**  
**Statement:** The System shall not use latex in nurse-touch paths.  
**Rationale:** Allergy risk.  
**Priority:** M  
**Verification:** I, A  
**Traceability:** HW-ARCH §7.3  

**ORSP-SRS-HWR-017**  
**Statement:** SWC throat internal diameter shall be in the range 120–150 mm unless an approved geometric restrictor is installed per configuration.  
**Rationale:** Accept laps; optional instrument rejection.  
**Priority:** S  
**Verification:** I  
**Traceability:** HW-ARCH §3.2.1  

**ORSP-SRS-HWR-018**  
**Statement:** SWC shall include a one-way flap or baffle to reduce splashback and backflow.  
**Rationale:** Contamination control.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §3  

**ORSP-SRS-HWR-019**  
**Statement:** SWC flap shall be tool-free removable for cleaning as an FRU.  
**Rationale:** Serviceability and infection control.  
**Priority:** M  
**Verification:** D  
**Traceability:** HW-ARCH §11.2  

**ORSP-SRS-HWR-020**  
**Statement:** SWC base footprint shall not exceed 450 × 450 mm.  
**Rationale:** OR circulation.  
**Priority:** S  
**Verification:** I  
**Traceability:** HW-ARCH §3.3  

**ORSP-SRS-HWR-021**  
**Statement:** SWC shall include locking casters and remain stable at tip angles greater than 15° with full bag per test procedure.  
**Rationale:** Tip hazard mitigation.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §3.3  

**ORSP-SRS-HWR-022**  
**Statement:** SST shall provide tool-free separation of autoclave plate from sensor core.  
**Rationale:** SPD workflow.  
**Priority:** M  
**Verification:** D  
**Traceability:** HW-ARCH §5.4  

**ORSP-SRS-HWR-023**  
**Statement:** Shadow plate registration to antenna map shall be within ±0.5 mm via mechanical locator features.  
**Rationale:** Zone accuracy.  
**Priority:** S  
**Verification:** T, I  
**Traceability:** HW-ARCH §2.2.3  

**ORSP-SRS-HWR-024**  
**Statement:** All exposed accessible edges on clinical appliances shall have radius ≥ 2 mm or equivalent chamfer mitigating glove snag and injury.  
**Rationale:** HFE and injury prevention.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §2.4  

**ORSP-SRS-HWR-025**  
**Statement:** Connectors in fluid risk zones shall be IP68 when mated with cap or shall use inductive power/data across sealed boundaries.  
**Rationale:** Fluid ingress control.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** HW-ARCH §6.2  

**ORSP-SRS-HWR-026**  
**Statement:** Electronics assemblies in sealed bays shall use conformal coating and/or potting per approved process.  
**Rationale:** Reliability in humidity/fluid risk.  
**Priority:** M  
**Verification:** I, A  
**Traceability:** HW-ARCH §2.3, §6  

**ORSP-SRS-HWR-027**  
**Statement:** Optical windows shall use sapphire or chemically strengthened glass with hydrophobic coating intent as specified in design output.  
**Rationale:** Scratch and soil resistance.  
**Priority:** S  
**Verification:** I, T  
**Traceability:** HW-ARCH §4.4, §7  

**ORSP-SRS-HWR-028**  
**Statement:** SST shall support mayo-stand clamp mounting compatible with facility mayo stands identified in site survey.  
**Rationale:** Installability.  
**Priority:** M  
**Verification:** D, I  
**Traceability:** HW-ARCH §9  

**ORSP-SRS-HWR-029**  
**Statement:** Appliances shall provide captive fasteners for service access where fasteners are required.  
**Rationale:** Prevent loose fasteners in OR.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §11.2  

**ORSP-SRS-HWR-030**  
**Statement:** Each FRU and device shall bear UDI labeling as required by regulatory plan.  
**Rationale:** UDI compliance.  
**Priority:** M  
**Verification:** I  
**Traceability:** REG; HW-ARCH §16  

**ORSP-SRS-HWR-031**  
**Statement:** Battery packs shall be hot-swappable with ride-through of at least 50 ms during swap or equivalent seamless dual-input design.  
**Rationale:** No reboot mid-case on swap.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §10.2  

**ORSP-SRS-HWR-032**  
**Statement:** Battery chemistry shall be LiFePO₄ or alternative justified by thermal safety analysis in the risk file.  
**Rationale:** Thermal stability preference.  
**Priority:** S  
**Verification:** I, A  
**Traceability:** HW-ARCH §10.2  

**ORSP-SRS-HWR-033**  
**Statement:** Battery packs shall be UN38.3 transportation certified at cell/pack level as applicable.  
**Rationale:** Shipping safety.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** HW-ARCH §10.2  

**ORSP-SRS-HWR-034**  
**Statement:** Structural frames in kick/impact zones shall use 316L stainless steel or justified equivalent.  
**Rationale:** Corrosion and cleanability.  
**Priority:** S  
**Verification:** I  
**Traceability:** HW-ARCH §7  

**ORSP-SRS-HWR-035**  
**Statement:** SWC shall include bag-present sensing and liner RFID identity sensing.  
**Rationale:** Chain of custody and readiness.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §3  

**ORSP-SRS-HWR-036**  
**Statement:** SWC shall include dual IR break-beams spaced to enable direction estimation.  
**Rationale:** Passage quality.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §4.1; SF-001  

**ORSP-SRS-HWR-037**  
**Statement:** SST shall include a distributed load-cell array of at least four cells for Mayo form factor.  
**Rationale:** Mass disturbance sensing.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §4.3  

**ORSP-SRS-HWR-038**  
**Statement:** Appliances shall include IMU sensing for shock, tilt, and freefall detection.  
**Rationale:** Hazard and abuse detection.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §4.1  

**ORSP-SRS-HWR-039**  
**Statement:** Moisture detection tapes or equivalent ingress sensors shall be installed at electronics seal witness points with external inspectability or electronic report.  
**Rationale:** Early leak detection.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §6; SF-001  

**ORSP-SRS-HWR-040**  
**Statement:** Shadow plates shall provide drainage features directing fluid to a disposable absorbent path, not into electronics.  
**Rationale:** Fluid management.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §2.2.3  

**ORSP-SRS-HWR-041**  
**Statement:** Hardware markings on S1 parts shall be laser-etched or equally durable non-flaking methods.  
**Rationale:** Particulate and legibility.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §2.2.3  

**ORSP-SRS-HWR-042**  
**Statement:** The System shall provide mechanical secondary retention (e.g., strap) option for Mayo SST in addition to primary clamp.  
**Rationale:** Drop mitigation residual risk control.  
**Priority:** S  
**Verification:** I, D  
**Traceability:** HW-ARCH F08  

**ORSP-SRS-HWR-043**  
**Statement:** Autoclave plate mechanical design life shall be ≥ 2,000 cycles as a design goal validated by sample testing.  
**Rationale:** Service life.  
**Priority:** S  
**Verification:** T, A  
**Traceability:** HW-ARCH §11.3  

**ORSP-SRS-HWR-044**  
**Statement:** Manufacturing processes for seals, potting, and sterile disposables shall be under controlled process validation.  
**Rationale:** ISO 13485 process control.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** HW-ARCH §13  

**ORSP-SRS-HWR-045**  
**Statement:** Appliances shall default to MR Unsafe labeling unless an MR Conditional claim is validated and approved.  
**Rationale:** MRI safety.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** HW-ARCH §16  

**ORSP-SRS-HWR-046**  
**Statement:** LED indicators shall be sealed light-pipe designs compatible with cleaning and IP targets.  
**Rationale:** Durability and cleanability.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §2.4  

**ORSP-SRS-HWR-047**  
**Statement:** SWC camera shall use global-shutter monochrome sensing with IR illumination capability for lighting independence.  
**Rationale:** OR lighting variability and blood color independence.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §4.4  

**ORSP-SRS-HWR-048**  
**Statement:** Hardware shall support service genealogy via serialized FRUs recorded in manufacturing execution records.  
**Rationale:** Traceability and complaints.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** HW-ARCH §13  

**ORSP-SRS-HWR-049**  
**Statement:** Edge Hub mounting shall support wall rail and equipment boom shelf installation options.  
**Rationale:** Facility variation.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §9  

**ORSP-SRS-HWR-050**  
**Statement:** All clinical appliances shall remain operable for manual clinical workflow (physical disposal and tray use) when powered off.  
**Rationale:** Fail open.  
**Priority:** M  
**Verification:** D  
**Traceability:** SAF; HW-ARCH §1.3  

---

# 4. AI ADVISORY REQUIREMENTS

**ORSP-SRS-AI-001**  
**Statement:** The System intelligence layer shall operate strictly in an advisory capacity and shall not exercise sole authority over clinical count sign-off.  
**Rationale:** Safety doctrine.  
**Priority:** M  
**Verification:** R, T, D  
**Traceability:** AI-ARCH §0  

**ORSP-SRS-AI-002**  
**Statement:** The System shall not generate outputs that authorize tissue/cavity closure.  
**Rationale:** Prevent autonomous close decisions.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** AI-ARCH G2  

**ORSP-SRS-AI-003**  
**Statement:** The System shall label intelligence outputs with severity classes limited to OBSERVATION, ADVISORY, WARNING, and CRITICAL as defined in architecture.  
**Rationale:** Consistent clinical communication.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** AI-ARCH §0  

**ORSP-SRS-AI-004**  
**Statement:** The Workflow State Estimator shall output primary phase, confidence, quality flag, and evidence summary.  
**Rationale:** Consumable phase contract.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M1  

**ORSP-SRS-AI-005**  
**Statement:** The Workflow State Estimator shall not use legal sponge/instrument integers as training targets for phase labels.  
**Rationale:** Prevent count leakage into phase.  
**Priority:** M  
**Verification:** R, A  
**Traceability:** AI-ARCH M1 §3.4  

**ORSP-SRS-AI-006**  
**Statement:** Protocol drift detection shall identify skip, reorder, timing, role-absence, and unexpected-event drift types.  
**Rationale:** Coverage of process deviations.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2  

**ORSP-SRS-AI-007**  
**Statement:** Protocol drift detection shall not encode numeric count discrepancy as an AI-judged integer mismatch.  
**Rationale:** Non-count doctrine.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** AI-ARCH M2 §4.9  

**ORSP-SRS-AI-008**  
**Statement:** When protocol packs are unavailable, the System shall disable drift severities above ADVISORY except for a minimal hard-rule subset configured by safety policy.  
**Rationale:** Fail soft on missing config.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2 §4.7  

**ORSP-SRS-AI-009**  
**Statement:** Speech understanding shall emit dialog acts including timeout, count-process declarations, handover, emergency, and concern classes without executing device actuation that impedes care.  
**Rationale:** Safe voice integration.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M3  

**ORSP-SRS-AI-010**  
**Statement:** Speech understanding shall support a degraded mode limited to emergency keyword spotting when full NLU is unavailable.  
**Rationale:** Resilience.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M3 §5.7  

**ORSP-SRS-AI-011**  
**Statement:** Anomaly detection shall classify anomalies into types including sensor-fault suspect, workflow oddity, disposal-path mismatch, sterile-zone churn, and tamper suspect.  
**Rationale:** Actionable taxonomy.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M4  

**ORSP-SRS-AI-012**  
**Statement:** Anomaly detection shall not use supervised labels defined as integer count discrepancy.  
**Rationale:** Forbidden training target.  
**Priority:** M  
**Verification:** R, A  
**Traceability:** AI-ARCH M4 §6.4  

**ORSP-SRS-AI-013**  
**Statement:** Handover validation shall score completeness and readback alignment of human claims and shall not invent totals.  
**Rationale:** Communication quality only.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M5  

**ORSP-SRS-AI-014**  
**Statement:** Handover validation failure or unavailability shall not lock personnel out of the operating room.  
**Rationale:** Fail open.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** AI-ARCH M5 §7.9  

**ORSP-SRS-AI-015**  
**Statement:** Emergency adaptation suggested by AI shall require human confirmation before full profile activation unless hospital policy explicitly configures otherwise with risk acceptance.  
**Rationale:** Prevent false emergency suppression regimes.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6  

**ORSP-SRS-AI-016**  
**Statement:** Emergency adaptation shall not suppress device hazard alarms for moisture, freefall, or battery critical.  
**Rationale:** Non-negotiable hazards.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6 §8.9  

**ORSP-SRS-AI-017**  
**Statement:** Audit timeline generation shall link narrative sentences to evidence identifiers or mark human-supplied content.  
**Rationale:** Factual integrity.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH M7  

**ORSP-SRS-AI-018**  
**Statement:** Audit timeline generation shall provide a fallback evidence-list mode without natural-language generation when NLG quality checks fail.  
**Rationale:** Avoid hallucinated prose.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M7 §9.7  

**ORSP-SRS-AI-019**  
**Statement:** Risk prediction outputs shall include uncertainty/calibration bands and actionable human process checks.  
**Rationale:** Responsible communication of probability.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** AI-ARCH M8  

**ORSP-SRS-AI-020**  
**Statement:** Risk prediction shall not present probability of retained item inside the patient body as a diagnostic claim; RSI-related endpoints shall be framed as process-gap risk if enabled.  
**Rationale:** Misuse prevention.  
**Priority:** M  
**Verification:** R, T, I  
**Traceability:** AI-ARCH M8; G13  

**ORSP-SRS-AI-021**  
**Statement:** The Safety Supervisor shall block emission of legal_count fields and close-cavity directives at the output boundary.  
**Rationale:** Last-line inhibit.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH §11.2  

**ORSP-SRS-AI-022**  
**Statement:** The Safety Supervisor shall prevent mid-case silent hot-swap of model versions.  
**Rationale:** Reproducibility.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH §11.1  

**ORSP-SRS-AI-023**  
**Statement:** Edge tier shall host at least workflow state estimation light path, light anomaly detection, and safety supervisor functions sufficient for degraded operation without cloud.  
**Rationale:** Availability topology.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** AI-ARCH §1.2  

**ORSP-SRS-AI-024**  
**Statement:** Intelligence models shall be change-controlled with datasheets describing intended use, training data scope, and known limitations.  
**Rationale:** AI/ML regulatory expectations.  
**Priority:** M  
**Verification:** R  
**Traceability:** AI-ARCH §12  

**ORSP-SRS-AI-025**  
**Statement:** Default field configuration shall use locked models; continuous learning shall be off unless enabled under regulated change control.  
**Rationale:** Predictability and safety.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** AI-ARCH §12.4  

**ORSP-SRS-AI-026**  
**Statement:** Hard safety order violations configured as critical shall raise WARNING/CRITICAL within ≤ 1 s of detecting evidence supporting the violation.  
**Rationale:** Timely protocol protection.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2 §4.5  

**ORSP-SRS-AI-027**  
**Statement:** AI advisory text shall be non-diagnostic regarding surgical technique quality scoring of individuals.  
**Rationale:** Safety culture and scope limits.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** AI-ARCH G9; M4 §6.9  

**ORSP-SRS-AI-028**  
**Statement:** The System shall support human acknowledgment reason codes for drift and anomaly alerts including false positive and emergency judgment.  
**Rationale:** Feedback and accountability.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M2/M4 overrides  

**ORSP-SRS-AI-029**  
**Statement:** The System shall pin and record model versions used for each sealed case.  
**Rationale:** Investigation reproducibility.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH G11  

**ORSP-SRS-AI-030**  
**Statement:** Multilingual safety-critical phrase coverage shall be validated before a language is claimed in marketing/IFU.  
**Rationale:** Parity of safety.  
**Priority:** M  
**Verification:** T, R  
**Traceability:** AI-ARCH G14  

**ORSP-SRS-AI-031**  
**Statement:** Risk scores shall refresh at least every 60 s or on major phase change during active cases when the risk module is enabled.  
**Rationale:** Timeliness.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M8 §10.5  

**ORSP-SRS-AI-032**  
**Statement:** The System shall allow authorized disablement of individual risk endpoints.  
**Rationale:** Hospital governance.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI-ARCH M8 §10.8  

**ORSP-SRS-AI-033**  
**Statement:** Intelligence outputs shall remain available as observations when confidence is low, with quality flags, rather than silently fabricating high confidence.  
**Rationale:** Honesty under uncertainty.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH failure modes  

**ORSP-SRS-AI-034**  
**Statement:** The System shall support total intelligence failure mode in which hardware hazard LEDs and manual workflow continue without software advisories.  
**Rationale:** Fail open.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** AI-ARCH §14 I01  

**ORSP-SRS-AI-035**  
**Statement:** Training and evaluation datasets shall be versioned and PHI-minimized per data governance plan.  
**Rationale:** Privacy and reproducibility.  
**Priority:** M  
**Verification:** R  
**Traceability:** AI-ARCH §12.1  

**ORSP-SRS-AI-036**  
**Statement:** The System shall not use speech models for covert workplace surveillance scoring by default.  
**Rationale:** Ethical and policy constraint.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** AI-ARCH M3 §5.9  

**ORSP-SRS-AI-037**  
**Statement:** Advisory recommendations shall be limited to process checks and shall not prescribe pharmacologic or surgical therapeutic plans.  
**Rationale:** Scope of device.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** AI-ARCH §18  

**ORSP-SRS-AI-038**  
**Statement:** The System shall perform output constraint checks to ensure audit narratives do not include unsupported causal blame language patterns defined in the safety copy deck.  
**Rationale:** Harmful output control.  
**Priority:** S  
**Verification:** T, A  
**Traceability:** AI-ARCH M7; UX §7  

**ORSP-SRS-AI-039**  
**Statement:** Edge and near-edge AI services shall authenticate to each other using credentials managed under the cybersecurity plan.  
**Rationale:** Trust boundaries.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB; AI-ARCH topology  

**ORSP-SRS-AI-040**  
**Statement:** The System shall provide a documented fallback matrix mapping each AI function failure to user-visible behavior and residual clinical process.  
**Rationale:** Predictable degraded behavior.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** AI-ARCH §14  

---

# 5. SENSOR REQUIREMENTS

**ORSP-SRS-SNS-001**  
**Statement:** The System shall include HF RFID sensing as primary for SST near-field zone observations.  
**Rationale:** Controlled read range in metal-rich OR.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** HW-ARCH §4.2  

**ORSP-SRS-SNS-002**  
**Statement:** The System shall include UHF tunnel RFID sensing for SWC throat passage identity when tags are present.  
**Rationale:** Disposal identity evidence.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §4.2  

**ORSP-SRS-SNS-003**  
**Statement:** RFID inventories for clinical evidence shall prefer event-triggered bursts rather than continuous high-power transmission.  
**Rationale:** EMC and coexistence.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** HW-ARCH §4.2; SF-001  

**ORSP-SRS-SNS-004**  
**Statement:** The System shall monitor RFID antenna health using VSWR or equivalent and gold-tag heartbeat methods.  
**Rationale:** Detect antenna failure.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6; HW-ARCH F01  

**ORSP-SRS-SNS-005**  
**Statement:** Load sensing on SST shall support filtered resolution design target of 0.5 g at array level under lab conditions.  
**Rationale:** Light item disturbance detection capability target.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §4.3  

**ORSP-SRS-SNS-006**  
**Statement:** SWC bag scale shall support 0–30 kg range with 1 g resolution design target under lab conditions.  
**Rationale:** Bag presence and fill monitoring.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §4.3  

**ORSP-SRS-SNS-007**  
**Statement:** SWC shall include throat impulse load sensing independent of RFID.  
**Rationale:** Untagged passage corroboration.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §4.3  

**ORSP-SRS-SNS-008**  
**Statement:** Dual IR beams shall report beam state and passage preamble with direction when timing is consistent.  
**Rationale:** Passage trigger quality.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 SRC-IR  

**ORSP-SRS-SNS-009**  
**Statement:** Camera path shall produce passage features suitable for corroboration and shall not be the sole dependency for disposal evidence in nominal configuration.  
**Rationale:** Robustness to blood/fog.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** HW-ARCH §4.4; SF-001 §7.4  

**ORSP-SRS-SNS-010**  
**Statement:** Microphone path shall provide acoustic corroboration features and shall be ablated automatically when noise floor exceeds quality thresholds.  
**Rationale:** Avoid false acoustic support.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 SRC-MIC  

**ORSP-SRS-SNS-011**  
**Statement:** IMU shall detect freefall and shock events with timestamp resolution ≤ 1 ms design target.  
**Rationale:** Hazard path timing.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §4.3  

**ORSP-SRS-SNS-012**  
**Statement:** Environmental sensing shall include temperature and humidity logging for case/storage envelope evidence.  
**Rationale:** Context and reliability.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §4.1  

**ORSP-SRS-SNS-013**  
**Statement:** Moisture ingress sensing shall generate P0 hazard events when thresholds are crossed.  
**Rationale:** Electrical safety.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 HAZ_MOISTURE  

**ORSP-SRS-SNS-014**  
**Statement:** Each sensor channel shall implement heartbeat reporting at intervals defined in SF-001 health table or stricter.  
**Rationale:** Offline detection.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.2  

**ORSP-SRS-SNS-015**  
**Statement:** Sensor channels shall expose health states UNKNOWN, HEALTHY, DEGRADED, FAILED, and RECOVERING.  
**Rationale:** Standard health model.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.1  

**ORSP-SRS-SNS-016**  
**Statement:** Failed channels shall contribute zero weight to fusion.  
**Rationale:** Prevent bad data dominance.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.1  

**ORSP-SRS-SNS-017**  
**Statement:** Mass channels with expired calibration shall be marked DEGRADED and shall cap related confidence.  
**Rationale:** Metrology integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.5  

**ORSP-SRS-SNS-018**  
**Statement:** Sensor quality flags shall include at least multipath_suspect, collision_window, untared, drift_high, dual_mismatch, fog, low_light, and high_noise where applicable to the modality.  
**Rationale:** Fusion quality inputs.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** SF-001 §2  

**ORSP-SRS-SNS-019**  
**Statement:** All sensor observations used for clinical evidence shall be signed at the device per cybersecurity requirements.  
**Rationale:** Authenticity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11; CYB  

**ORSP-SRS-SNS-020**  
**Statement:** RFID tag ID lists observed in a window may be stored as non-authoritative observations and shall not be exported as legal counts.  
**Rationale:** Non-count doctrine.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** SF-001 §1.3; §16.4  

**ORSP-SRS-SNS-021**  
**Statement:** Camera raw frame long-term retention shall be configurable and default to minimal retention consistent with feature storage.  
**Rationale:** Privacy.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** SF-001 §11.5  

**ORSP-SRS-SNS-022**  
**Statement:** SWC shall support capacitive skirt or equivalent external bypass detection sensing.  
**Rationale:** Anti-bypass evidence.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §3.2.2  

**ORSP-SRS-SNS-023**  
**Statement:** Lid/open-state sensing shall be provided on SWC.  
**Rationale:** State awareness.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §3.2.2  

**ORSP-SRS-SNS-024**  
**Statement:** Sensor sampling and event detection shall function across the environmental operating range in NFR.  
**Rationale:** Environmental robustness.  
**Priority:** M  
**Verification:** T  
**Traceability:** NFR-016/017  

**ORSP-SRS-SNS-025**  
**Statement:** Gold-tag fixtures shall be supported for daily BIST of RFID paths.  
**Rationale:** Serviceability.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §6.2  

**ORSP-SRS-SNS-026**  
**Statement:** Reference mass standards shall be supported for load verification procedures.  
**Rationale:** Calibration verify.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH L1  

**ORSP-SRS-SNS-027**  
**Statement:** Optical path shall report fog/occlusion quality metrics to health monitoring.  
**Rationale:** Degrade gracefully.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 HLT_CAM_FOG  

**ORSP-SRS-SNS-028**  
**Statement:** IR path shall detect emitter failure via echo/supervision mechanism.  
**Rationale:** Fail detection.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §10.3  

**ORSP-SRS-SNS-029**  
**Statement:** IMU shall implement self-test capable of detecting stuck axis conditions.  
**Rationale:** Hazard path integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §10.6  

**ORSP-SRS-SNS-030**  
**Statement:** Sensor firmware shall assign monotonic sequence numbers per device uplink stream.  
**Rationale:** Gap detection and ordering.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 IF-HW-EVT  

**ORSP-SRS-SNS-031**  
**Statement:** Time stamping at device shall provide resolution meeting SF-001 precision table for each modality class.  
**Rationale:** Sync/fusion.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §4.3  

**ORSP-SRS-SNS-032**  
**Statement:** Fusion association windows shall be configurable within controlled bounds by fusion_policy_id without violating maximum skew rules for HIGH confidence.  
**Rationale:** Tuning under change control.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 §4.5.1  

**ORSP-SRS-SNS-033**  
**Statement:** The System shall implement conflict catalog behaviors C-01 through C-12 as annotated outcomes rather than silent drops.  
**Rationale:** Defined conflict handling.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §9.2  

**ORSP-SRS-SNS-034**  
**Statement:** Disposal fusion degraded recipes shall follow the channel-availability matrix in SF-001 §7.4 or a CCB-approved successor policy.  
**Rationale:** Predictable degradation.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §7.4  

**ORSP-SRS-SNS-035**  
**Statement:** Sensor path shall support emergency high-rate audit capture mode increasing storage density of P1/P2 events.  
**Rationale:** Crisis forensics.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6; SF-001 §5.2  

**ORSP-SRS-SNS-036**  
**Statement:** Multipath-suspect RFID observations shall reduce confidence contributions per fusion policy.  
**Rationale:** Ghost tag control.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 C-01, C-11  

**ORSP-SRS-SNS-037**  
**Statement:** The System shall quarantine unsynchronized observations from HIGH confidence fusion per sync class rules.  
**Rationale:** Time safety parameter.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §3.2.4, §4.4  

**ORSP-SRS-SNS-038**  
**Statement:** Environmental envelope violations shall be logged and shall not by themselves assert legal count impacts.  
**Rationale:** Scope control.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 SRC-ENV  

**ORSP-SRS-SNS-039**  
**Statement:** Sensor compatibility matrices for third-party tagged sponges/instruments shall be documented per released configuration.  
**Rationale:** Interoperability claims control.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** HW-ARCH open risks  

**ORSP-SRS-SNS-040**  
**Statement:** Any single-channel disposal observation shall be confidence-capped and severity-limited per SF-001 policy.  
**Rationale:** Reduce nuisance and false assurance.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §7.4, §8.3  

---

# 6. POWER REQUIREMENTS

**ORSP-SRS-PWR-001**  
**Statement:** The System shall support isolated medical-grade 24 VDC distribution from hospital AC via means providing appropriate MOPP per IEC 60601-1 analysis.  
**Rationale:** Patient vicinity electrical safety.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** HW-ARCH §10.2  

**ORSP-SRS-PWR-002**  
**Statement:** Edge Hub shall operate from hospital-grade AC and/or PoE++ (802.3bt) as configured.  
**Rationale:** Install flexibility.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-003**  
**Statement:** SST-M average power shall not exceed 8 W nominal with peaks ≤ 15 W during RFID bursts, exclusive of charging inefficiencies, as design budget.  
**Rationale:** Thermal and battery sizing.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-004**  
**Statement:** SST-B average power shall not exceed 15 W nominal with peaks ≤ 30 W as design budget.  
**Rationale:** Power planning.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-005**  
**Statement:** SWC average power shall not exceed 12 W nominal with peaks ≤ 25 W as design budget.  
**Rationale:** Battery shift life.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-006**  
**Statement:** Edge Hub average power shall not exceed 40 W nominal with peaks ≤ 60 W as design budget.  
**Rationale:** Thermal/install.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-007**  
**Statement:** SST-M on battery shall support ≥ 4 hours of nominal case operation and should support ≥ 8 hours.  
**Rationale:** Case duration coverage.  
**Priority:** M (≥4 h) / S (≥8 h)  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-008**  
**Statement:** SWC on battery shall support ≥ 10 hours nominal shift operation.  
**Rationale:** Full shift mobility.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-009**  
**Statement:** SST-B shall provide battery UPS backup of ≥ 30 minutes on mains loss.  
**Rationale:** Bridge outages.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH §10.1  

**ORSP-SRS-PWR-010**  
**Statement:** The System shall provide clear user indication of battery state of charge and critical battery hazard at defined thresholds.  
**Rationale:** Prevent unexpected shutdown.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX; HAZ_BATTERY  

**ORSP-SRS-PWR-011**  
**Statement:** Battery critical conditions shall generate P0 hazard events.  
**Rationale:** Priority handling.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001  

**ORSP-SRS-PWR-012**  
**Statement:** Hot-swap shall not reset case context or erase volatile evidence not yet persisted; design shall persist or ride through.  
**Rationale:** Data integrity during swap.  
**Priority:** M  
**Verification:** T  
**Traceability:** HWR-031; NFR  

**ORSP-SRS-PWR-013**  
**Statement:** Charging circuits shall enforce pack temperature and voltage limits per cell manufacturer constraints.  
**Rationale:** Fire safety.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** HW-ARCH F04  

**ORSP-SRS-PWR-014**  
**Statement:** Leakage currents shall comply with IEC 60601-1 limits for the defined classification and applied parts strategy in the safety dossier.  
**Rationale:** Electrical safety.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 60601-1  

**ORSP-SRS-PWR-015**  
**Statement:** Protective earth connections, where used, shall be clearly marked and tested at install.  
**Rationale:** Install safety.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** HW-ARCH §15  

**ORSP-SRS-PWR-016**  
**Statement:** The System shall not require daisy-chained consumer power strips for normal installation.  
**Rationale:** Hospital electrical policy.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** HW-ARCH §10.2  

**ORSP-SRS-PWR-017**  
**Statement:** Wireless appliances shall enter a safe low-power state on critically low battery after user warnings, without creating electrical hazard.  
**Rationale:** Controlled shutdown.  
**Priority:** M  
**Verification:** T  
**Traceability:** SAF  

**ORSP-SRS-PWR-018**  
**Statement:** Power supply units shall be medical-grade and part of the ME system electrical analysis.  
**Rationale:** Regulatory electrical safety.  
**Priority:** M  
**Verification:** I, A  
**Traceability:** IEC 60601-1  

**ORSP-SRS-PWR-019**  
**Statement:** Battery SOH below 80% shall be service-indicatable and should trigger replacement planning notices for biomed.  
**Rationale:** Maintenance.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH L3  

**ORSP-SRS-PWR-020**  
**Statement:** Inductive coupling, where used, shall meet thermal and efficiency limits such that accessible surface temperatures comply with IEC 60601-1.  
**Rationale:** Burn hazard prevention.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 60601-1; HW-ARCH  

**ORSP-SRS-PWR-021**  
**Statement:** Inrush and fuse coordination shall prevent nuisance breaker trips on hospital circuits specified in install guide.  
**Rationale:** Install reliability.  
**Priority:** S  
**Verification:** T  
**Traceability:** HW-ARCH install  

**ORSP-SRS-PWR-022**  
**Statement:** Power loss at Hub shall not create unrecognized silent alteration of already-sealed cases.  
**Rationale:** Integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** AUD; CYB  

**ORSP-SRS-PWR-023**  
**Statement:** Appliances shall report power source mode (mains/battery/inductive) to Hub health services.  
**Rationale:** Diagnostics.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 HLT  

**ORSP-SRS-PWR-024**  
**Statement:** Dock chargers for SWC shall be designed for overnight charge from standard hospital power within ≤ 6 hours from 10% to 90% design target.  
**Rationale:** Shift logistics.  
**Priority:** S  
**Verification:** T  
**Traceability:** Ops  

**ORSP-SRS-PWR-025**  
**Statement:** EMC filters and grounding scheme shall be part of controlled design enabling 60601-1-2 compliance testing.  
**Rationale:** EMC.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** HW-ARCH §10.3  

---

# 7. CYBERSECURITY REQUIREMENTS

**ORSP-SRS-CYB-001**  
**Statement:** The System shall implement a cybersecurity risk management process aligned to IEC 81001-5-1 and applicable FDA guidance for the product’s lifecycle.  
**Rationale:** Regulatory cyber expectations.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 81001-5-1  

**ORSP-SRS-CYB-002**  
**Statement:** Each device uplink clinical evidence message shall be cryptographically signed by a device-unique key protected in a secure element or equivalent.  
**Rationale:** Authenticity and non-spoofing.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 §11.2  

**ORSP-SRS-CYB-003**  
**Statement:** Each fused Evidence Object shall be cryptographically signed by the Hub.  
**Rationale:** Integrity of fusion outputs.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.2  

**ORSP-SRS-CYB-004**  
**Statement:** Evidence storage shall maintain an append-only hash chain per case.  
**Rationale:** Tamper evidence.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.3–11.4  

**ORSP-SRS-CYB-005**  
**Statement:** The System shall detect and alert on physical tamper switch events as P0/P1 integrity events.  
**Rationale:** Physical attack surface.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 INT_TAMPER  

**ORSP-SRS-CYB-006**  
**Statement:** The System shall detect sequence gaps and clock anomalies and log integrity events.  
**Rationale:** Replay/loss detection.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.3  

**ORSP-SRS-CYB-007**  
**Statement:** Replay of prior case evidence into an active case shall be rejected via case_id, session nonce, and timestamp window controls.  
**Rationale:** Replay defense.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.4  

**ORSP-SRS-CYB-008**  
**Statement:** User authentication shall integrate with hospital IdP protocols supported in the integration matrix (e.g., LDAP/SAML/OIDC as marketed) or local controlled accounts when offline.  
**Rationale:** Enterprise security.  
**Priority:** M  
**Verification:** T  
**Traceability:** INT; UX S0  

**ORSP-SRS-CYB-009**  
**Statement:** Role-based access control shall enforce least privilege for clinical, biomed, admin, and QI roles.  
**Rationale:** Authorization.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-069  

**ORSP-SRS-CYB-010**  
**Statement:** PHI at rest shall be encrypted per NFR-023.  
**Rationale:** Confidentiality.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** NFR-023  

**ORSP-SRS-CYB-011**  
**Statement:** PHI in transit on IP networks shall be encrypted per NFR-024.  
**Rationale:** Confidentiality.  
**Priority:** M  
**Verification:** T  
**Traceability:** NFR-024  

**ORSP-SRS-CYB-012**  
**Statement:** Wireless links between appliances and Hub shall use authenticated encryption approved in the cybersecurity plan.  
**Rationale:** Local RF attack surface.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 IF-HW-EVT  

**ORSP-SRS-CYB-013**  
**Statement:** Firmware and configuration updates shall be authenticated, integrity-protected, and applied under access control with audit logs.  
**Rationale:** Supply chain and update security.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 81001-5-1  

**ORSP-SRS-CYB-014**  
**Statement:** The System shall not expose unnecessary open USB host ports in the OR-accessible surfaces.  
**Rationale:** Reduce attack surface.  
**Priority:** M  
**Verification:** I  
**Traceability:** HW-ARCH §16  

**ORSP-SRS-CYB-015**  
**Statement:** Network services shall bind only to required ports/interfaces documented in the SBOM/network diagram.  
**Rationale:** Attack surface minimization.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** CYB plan  

**ORSP-SRS-CYB-016**  
**Statement:** A software bill of materials (SBOM) shall be produced for each software release.  
**Rationale:** Vulnerability management.  
**Priority:** M  
**Verification:** R  
**Traceability:** FDA cyber; IEC 81001-5-1  

**ORSP-SRS-CYB-017**  
**Statement:** SOUP components shall be inventoried with versions and known anomaly lists per IEC 62304.  
**Rationale:** SOUP control.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 62304  

**ORSP-SRS-CYB-018**  
**Statement:** Security event logs shall record authentication failures, privilege changes, integrity failures, and update attempts.  
**Rationale:** Detection and investigation.  
**Priority:** M  
**Verification:** T  
**Traceability:** AuditEvent mapping  

**ORSP-SRS-CYB-019**  
**Statement:** Security logs shall be protected against unauthorized alteration.  
**Rationale:** Log integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 hash chain concepts  

**ORSP-SRS-CYB-020**  
**Statement:** Cloud telemetry shall be disabled by default and shall transmit only de-identified metrics unless a hospital agreement enables otherwise.  
**Rationale:** Privacy default.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** SF-001 §16.9  

**ORSP-SRS-CYB-021**  
**Statement:** The System shall support remote connectivity only through hospital-controlled network paths; vendor remote access, if any, shall require hospital authorization.  
**Rationale:** Zero standing vendor access default.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** Hospital security  

**ORSP-SRS-CYB-022**  
**Statement:** Cryptographic keys shall be unique per device and rotatable under controlled procedures.  
**Rationale:** Key management.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** SF-001 §11.2  

**ORSP-SRS-CYB-023**  
**Statement:** Failed signature verification shall quarantine content and raise integrity alerts; content shall not be treated as trusted clinical evidence.  
**Rationale:** Fail closed for integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11.2; SF-T2  

**ORSP-SRS-CYB-024**  
**Statement:** The System shall harden against common network vulnerability classes per testing plan (e.g., OWASP-aligned where web services exist).  
**Rationale:** Vulnerability reduction.  
**Priority:** M  
**Verification:** T  
**Traceability:** Cyber test plan  

**ORSP-SRS-CYB-025**  
**Statement:** Password or local credential policy shall meet hospital-configurable complexity and lockout rules when local accounts are used.  
**Rationale:** Credential hygiene.  
**Priority:** M  
**Verification:** T  
**Traceability:** Access control  

**ORSP-SRS-CYB-026**  
**Statement:** Session timeouts shall be configurable and shall lock console after inactivity while not interrupting background sensing/recording.  
**Rationale:** Balance security and clinical continuity.  
**Priority:** M  
**Verification:** T  
**Traceability:** HFE + CYB  

**ORSP-SRS-CYB-027**  
**Statement:** Export packages shall include detached or embedded signatures and manifests with hash roots.  
**Rationale:** Downstream integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.8  

**ORSP-SRS-CYB-028**  
**Statement:** The System shall provide a documented secure decommission process including key zeroization and data sanitization options.  
**Rationale:** End of life.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** NFR-039  

**ORSP-SRS-CYB-029**  
**Statement:** Malware protection strategy appropriate to the platform (allow-listing, signed binaries, minimized OS) shall be defined and verified.  
**Rationale:** Endpoint hardening.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** IEC 81001-5-1  

**ORSP-SRS-CYB-030**  
**Statement:** Time synchronization sources shall be authenticated or plausibility-checked to reduce time-shift attacks impacting audit.  
**Rationale:** Timeline attacks.  
**Priority:** S  
**Verification:** T, A  
**Traceability:** SF-001 clock anomaly  

**ORSP-SRS-CYB-031**  
**Statement:** The System shall rate-limit authentication attempts and alert on brute-force patterns.  
**Rationale:** Credential attacks.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB  

**ORSP-SRS-CYB-032**  
**Statement:** Developer debug interfaces shall be disabled or authenticated on production units.  
**Rationale:** Production hardening.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** Manufacturing  

**ORSP-SRS-CYB-033**  
**Statement:** PHI display minimization shall follow hospital policy tokens (e.g., limited identifiers on shared screens).  
**Rationale:** Shoulder-surf and privacy.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX S1; IF-HOSP-DEMOG  

**ORSP-SRS-CYB-034**  
**Statement:** The System shall support audit of who accessed which case package and when.  
**Rationale:** Access accountability.  
**Priority:** M  
**Verification:** T  
**Traceability:** FHIR AuditEvent intent  

**ORSP-SRS-CYB-035**  
**Statement:** Security patches for critical vulnerabilities shall follow a defined maximum response timeline in the PMS/cyber plan.  
**Rationale:** Post-market cyber.  
**Priority:** M  
**Verification:** R  
**Traceability:** REG PMS  

**ORSP-SRS-CYB-036**  
**Statement:** Any AI cloud path shall prevent exfiltration of full PHI evidence chains unless explicitly contracted and controlled.  
**Rationale:** Data boundary.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** AI-ARCH; SF-001 §16.9  

**ORSP-SRS-CYB-037**  
**Statement:** The System shall validate that safety supervisor inhibit rules cannot be disabled by non-privileged users.  
**Rationale:** Protect doctrine enforcer.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH §11  

**ORSP-SRS-CYB-038**  
**Statement:** Certificate/key expiry shall be monitorable by biomed before outage.  
**Rationale:** Availability under PKI.  
**Priority:** S  
**Verification:** T  
**Traceability:** Ops  

**ORSP-SRS-CYB-039**  
**Statement:** Penetration testing shall be performed per release cadence defined in cyber plan before major clinical software release.  
**Rationale:** Independent assurance.  
**Priority:** M  
**Verification:** T, R  
**Traceability:** CYB plan  

**ORSP-SRS-CYB-040**  
**Statement:** The System shall implement network segmentation guidance in install documentation recommending clinical device VLAN isolation.  
**Rationale:** Defense in depth (procedural + technical).  
**Priority:** M  
**Verification:** R, I  
**Traceability:** HW-ARCH install; INT  

---

# 8. SAFETY REQUIREMENTS

**ORSP-SRS-SAF-001**  
**Statement:** The System shall be developed under an ISO 14971-compliant risk management process with a living risk management file.  
**Rationale:** Medical device safety law/regulation expectation.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 14971  

**ORSP-SRS-SAF-002**  
**Statement:** The System shall fail open with respect to physical clinical workflow (counting, disposal, instrument access) under software, sensing, or power faults.  
**Rationale:** Do not impede emergency care.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** HW-ARCH §1.3; G4  

**ORSP-SRS-SAF-003**  
**Statement:** The System shall fail closed with respect to unauthenticated or integrity-failed evidence being presented as trusted.  
**Rationale:** Integrity safety.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-T2  

**ORSP-SRS-SAF-004**  
**Statement:** Electrical safety shall comply with IEC 60601-1 for the defined ME equipment/system classification.  
**Rationale:** Basic safety.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** IEC 60601-1  

**ORSP-SRS-SAF-005**  
**Statement:** EMC shall comply with IEC 60601-1-2 for the intended OR environment.  
**Rationale:** Coexistence with ESUs and monitors.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 60601-1-2  

**ORSP-SRS-SAF-006**  
**Statement:** Essential performance shall be defined in the safety dossier; loss of advisory fusion alone shall not be claimed as essential performance without risk-file justification.  
**Rationale:** Clarify 60601 essential performance boundary.  
**Priority:** M  
**Verification:** R, A  
**Traceability:** SF-001 §15.1  

**ORSP-SRS-SAF-007**  
**Statement:** Device hazard signals for moisture ingress, freefall/impact, and battery critical shall be prioritized over non-critical advisories and shall remain available in emergency advisory suppression.  
**Rationale:** Hazard visibility.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6; SF-001 P0  

**ORSP-SRS-SAF-008**  
**Statement:** The System shall not make autonomous therapeutic decisions.  
**Rationale:** Scope control.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** AI-ARCH §18  

**ORSP-SRS-SAF-009**  
**Statement:** IFU and on-device labeling shall state that the System does not replace manual count procedures.  
**Rationale:** Use-error mitigation.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** ISO 14971 use error; UX  

**ORSP-SRS-SAF-010**  
**Statement:** Usability engineering shall comply with IEC 62366-1 including summative evaluation of critical tasks.  
**Rationale:** Use safety.  
**Priority:** M  
**Verification:** D, R  
**Traceability:** IEC 62366-1; UX §12  

**ORSP-SRS-SAF-011**  
**Statement:** Critical tasks for HF validation shall include at least: emergency declare/clear, timeout complete, count-process attest, handover dual accept, degraded mode continuation, and case seal.  
**Rationale:** Highest risk interactions.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** UX §12  

**ORSP-SRS-SAF-012**  
**Statement:** The System shall mitigate the hazardous misconception that fused tag lists equal legal counts via labeling, UX watermarks, training, and forbidden-field enforcement.  
**Rationale:** Top use error.  
**Priority:** M  
**Verification:** D, T, R  
**Traceability:** SF-001 §1.5; UX S5  

**ORSP-SRS-SAF-013**  
**Statement:** Biocompatibility risks for patient-indirect materials shall be reduced ALAP per ISO 10993 evaluations.  
**Rationale:** Biological safety.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** ISO 10993  

**ORSP-SRS-SAF-014**  
**Statement:** Infection prevention shall be supported via cleanability design, IP ratings, sterile barrier disposables, and SPD IFU.  
**Rationale:** Nosocomial risk.  
**Priority:** M  
**Verification:** R, D, T  
**Traceability:** HW-ARCH §5–8  

**ORSP-SRS-SAF-015**  
**Statement:** Sharp edges, tip-over, clamp slip, and drop hazards shall be controlled per risk controls in hardware design and verified.  
**Rationale:** Mechanical hazards.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** HW-ARCH FMEA  

**ORSP-SRS-SAF-016**  
**Statement:** Thermal hazards on accessible surfaces shall meet IEC 60601-1 limits in normal and single-fault conditions as applicable.  
**Rationale:** Burn prevention.  
**Priority:** M  
**Verification:** T  
**Traceability:** IEC 60601-1  

**ORSP-SRS-SAF-017**  
**Statement:** Fire/electrical battery hazards shall be controlled via chemistry selection, protection circuitry, and enclosure venting design as applicable.  
**Rationale:** Fire safety.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** HW-ARCH F04  

**ORSP-SRS-SAF-018**  
**Statement:** Software items shall be safety-classified per IEC 62304 and developed to the rigor of that class.  
**Rationale:** Software safety.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 62304  

**ORSP-SRS-SAF-019**  
**Statement:** Single-fault conditions in sensing shall not produce undetected trusted HIGH-confidence false clinical assurance beyond risk-file acceptance.  
**Rationale:** Detectability of faults.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** ISO 14971; SF-001 health  

**ORSP-SRS-SAF-020**  
**Statement:** Alarm/alert philosophy shall be documented and validated for fatigue and discoverability tradeoffs.  
**Rationale:** Alert-related harm.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** AI-ARCH G7; UX  

**ORSP-SRS-SAF-021**  
**Statement:** Emergency mode shall widen anomaly thresholds as configured but shall not disable integrity or device hazard pathways.  
**Rationale:** Balanced crisis behavior.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6  

**ORSP-SRS-SAF-022**  
**Statement:** The System shall provide residual risk disclosures in IFU for known limitations including multipath RFID and optical soiling.  
**Rationale:** Informed use.  
**Priority:** M  
**Verification:** R  
**Traceability:** HW-ARCH §18; ISO 14971  

**ORSP-SRS-SAF-023**  
**Statement:** Safety-related configuration changes shall require authorized roles and shall be audit logged.  
**Rationale:** Configuration control.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB; REG  

**ORSP-SRS-SAF-024**  
**Statement:** The System shall support post-market surveillance data collection for adverse events and false assurance complaints.  
**Rationale:** PMS.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** REG  

**ORSP-SRS-SAF-025**  
**Statement:** Any function that could contribute to delayed care shall be evaluated in the risk file with clinical advisory input.  
**Rationale:** Workflow timing harm.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 14971  

**ORSP-SRS-SAF-026**  
**Statement:** The System shall implement watchdog timers on appliance and Hub controllers to recover from hang states.  
**Rationale:** Availability safety.  
**Priority:** M  
**Verification:** T  
**Traceability:** HW-ARCH §2.3  

**ORSP-SRS-SAF-027**  
**Statement:** Critical safety claims in labeling shall be traceable to verification evidence.  
**Rationale:** Regulatory truthfulness.  
**Priority:** M  
**Verification:** R  
**Traceability:** REG  

**ORSP-SRS-SAF-028**  
**Statement:** The System shall not inhibit egress or physically restrain users based on digital state.  
**Rationale:** Emergency freedom of movement.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** AI-ARCH M5; SAF-002  

**ORSP-SRS-SAF-029**  
**Statement:** Dual independent channels shall be preferred for elevating disposal evidence severity above ADVISORY.  
**Rationale:** Reduce false assurance.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** SF-001 §8.3  

**ORSP-SRS-SAF-030**  
**Statement:** Risk controls implemented in this System shall be verified for effectiveness per ISO 14971.  
**Rationale:** Control effectiveness.  
**Priority:** M  
**Verification:** T, R  
**Traceability:** ISO 14971  

---

# 9. HUMAN FACTORS REQUIREMENTS

**ORSP-SRS-HFE-001**  
**Statement:** The System shall be designed for use by gloved perioperative nurses in high-noise, high-interruption OR environments.  
**Rationale:** Context of use.  
**Priority:** M  
**Verification:** D, R  
**Traceability:** UX §0.1; IEC 62366  

**ORSP-SRS-HFE-002**  
**Statement:** Primary touch targets for critical actions shall be at least 48×48 dp equivalent and should be 56–64 dp.  
**Rationale:** Glove operation.  
**Priority:** M / S  
**Verification:** I, D  
**Traceability:** UX CL12  

**ORSP-SRS-HFE-003**  
**Statement:** Color shall not be the only channel for critical status; text and/or icons shall redundant-code severity.  
**Rationale:** Color vision deficiency and quick parse.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** UX §9  

**ORSP-SRS-HFE-004**  
**Statement:** Severity color tokens shall follow the clinical palette defined in UX specification (green/amber/orange/red/blue/violet meanings).  
**Rationale:** Consistency.  
**Priority:** M  
**Verification:** I  
**Traceability:** UX §0.3  

**ORSP-SRS-HFE-005**  
**Statement:** Each in-case screen shall present a single primary prompt answering what the user needs to do now.  
**Rationale:** CL2 minimal load.  
**Priority:** M  
**Verification:** D, R  
**Traceability:** UX CL2  

**ORSP-SRS-HFE-006**  
**Statement:** Navigation depth for mid-case critical tasks shall not require more than one level of menu nesting.  
**Rationale:** CL3.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX CL3  

**ORSP-SRS-HFE-007**  
**Statement:** Chrome positions for phase, emergency control, and open items shall remain spatially stable for the duration of a case.  
**Rationale:** Spatial memory.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX CL4  

**ORSP-SRS-HFE-008**  
**Statement:** AI-origin content shall use a distinct visual origin rail/indicator and shall not use full-bleed red/green solely to imply AI authority.  
**Rationale:** Authority clarity.  
**Priority:** M  
**Verification:** I  
**Traceability:** UX AI_VIOLET  

**ORSP-SRS-HFE-009**  
**Statement:** Count-process evidence mirror shall display an explicit non-authoritative watermark/label.  
**Rationale:** Prevent count misconception.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** UX S5  

**ORSP-SRS-HFE-010**  
**Statement:** Forbidden user-visible strings shall include meaning-equivalents of “count is incorrect,” “N sponges missing,” and “safe to close” as automated assertions.  
**Rationale:** Hazardous copy ban.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** UX §7  

**ORSP-SRS-HFE-011**  
**Statement:** Emergency UI shall use enlarged targets, confirm-hold or equivalent guard, and reduced non-essential content.  
**Rationale:** Crisis use.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX S6  

**ORSP-SRS-HFE-012**  
**Statement:** Voice caption feedback shall be shown for interpreted commands.  
**Rationale:** Error detection.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX §3.2  

**ORSP-SRS-HFE-013**  
**Statement:** Low-confidence voice interpretations shall require touch confirmation before committing state changes.  
**Rationale:** Prevent mis-hears.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §3.2  

**ORSP-SRS-HFE-014**  
**Statement:** Scrub-facing LED meanings shall be documented and limited to nominal/attention/fault glance states.  
**Rationale:** Peripheral user simplicity.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** UX §6  

**ORSP-SRS-HFE-015**  
**Statement:** Handover UI shall use accordion/section progressive disclosure to avoid wall-of-text.  
**Rationale:** Cognitive load.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX S7  

**ORSP-SRS-HFE-016**  
**Statement:** Training/simulation mode shall use a persistent unmistakable banner including words equivalent to “SIMULATION — NOT PATIENT.”  
**Rationale:** Mode error prevention.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** UX §11  

**ORSP-SRS-HFE-017**  
**Statement:** Summative HF testing shall measure critical task completion, error rates, and knowledge that AI does not provide legal counts.  
**Rationale:** Validation of use safety.  
**Priority:** M  
**Verification:** D, R  
**Traceability:** UX §12  

**ORSP-SRS-HFE-018**  
**Statement:** Users shall be able to silence soft advisories within ≤ 2 s during emergency drills.  
**Rationale:** Crisis performance metric.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX §12  

**ORSP-SRS-HFE-019**  
**Statement:** Alert acoustic patterns shall differentiate CRITICAL from WARNING.  
**Rationale:** Discriminability.  
**Priority:** M  
**Verification:** D, T  
**Traceability:** UX §0.3  

**ORSP-SRS-HFE-020**  
**Statement:** The System shall support left/right primary action layout preference for handedness where console form factor allows.  
**Rationale:** Inclusive design.  
**Priority:** C  
**Verification:** D  
**Traceability:** UX §9  

**ORSP-SRS-HFE-021**  
**Statement:** Text on alerts shall target approximately grade 7–8 reading level in English source copy.  
**Rationale:** Rapid comprehension.  
**Priority:** S  
**Verification:** A, R  
**Traceability:** UX §13  

**ORSP-SRS-HFE-022**  
**Statement:** Degraded sensing shall be indicated by a persistent strip with plain-language impact statement.  
**Rationale:** Mode awareness.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX §5.2; CL10  

**ORSP-SRS-HFE-023**  
**Statement:** Timeout full-screen ritual mode shall be available to reduce distraction during timeout.  
**Rationale:** Team attention.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX S3  

**ORSP-SRS-HFE-024**  
**Statement:** Intra-op home shall default to calm minimal content when no action is required.  
**Rationale:** “Empty calm is success.”  
**Priority:** M  
**Verification:** D  
**Traceability:** UX S4  

**ORSP-SRS-HFE-025**  
**Statement:** Risk probabilities should be hidden by default behind expand, showing process-check language first.  
**Rationale:** Reduce number anxiety/misuse.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX S4; AI M8  

**ORSP-SRS-HFE-026**  
**Statement:** Case seal shall require deliberate confirmation (hold or two-step).  
**Rationale:** Prevent accidental seal.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S11  

**ORSP-SRS-HFE-027**  
**Statement:** IFU and quick-reference cards shall be provided for circulator, scrub LED meanings, SPD plate handling, and biomed FRU swap.  
**Rationale:** Training layers.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** HFE file  

**ORSP-SRS-HFE-028**  
**Statement:** The System shall minimize reliance on raw hex tag display for nurse tasks.  
**Rationale:** UX §14.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX §14  

**ORSP-SRS-HFE-029**  
**Statement:** Night mode or reduced blue light option should be available for nighttime ORs.  
**Rationale:** Fatigue.  
**Priority:** C  
**Verification:** D  
**Traceability:** UX §10  

**ORSP-SRS-HFE-030**  
**Statement:** Accessibility: screen-reader labels shall exist for core controls on docked console configurations claiming accessibility support.  
**Rationale:** Inclusive access.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX §9  

**ORSP-SRS-HFE-031**  
**Statement:** Motion shall not use continuous bouncing or strobing for non-critical elements; critical alerts pulse at most once then static.  
**Rationale:** Fatigue and photosensitivity.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** UX §0.3  

**ORSP-SRS-HFE-032**  
**Statement:** Handover shall automatically surface open warnings/criticals so outgoing nurse cannot omit them by navigation error.  
**Rationale:** Memory support.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** UX S7  

**ORSP-SRS-HFE-033**  
**Statement:** User feedback (haptic/tone) shall be optional for advisories and mandatory-pattern for critical device hazards unless quiet profile substitutes validated visual insistence.  
**Rationale:** Alarm philosophy.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX §3.3  

**ORSP-SRS-HFE-034**  
**Statement:** Onboarding shall include a knowledge check that AI outputs are not legal counts before first live use privileges in training programs.  
**Rationale:** Use-error control.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** SAF-012; UX §12  

**ORSP-SRS-HFE-035**  
**Statement:** Controls shall reject palm/accidental glove presses via target sizing and rejection techniques appropriate to hardware.  
**Rationale:** Accidental activation.  
**Priority:** S  
**Verification:** D  
**Traceability:** UX §3.1  

---

# 10. HOSPITAL INTEGRATION REQUIREMENTS

**ORSP-SRS-INT-001**  
**Statement:** The System shall accept case/encounter context from hospital systems via HL7 v2 and/or FHIR interfaces as marketed.  
**Rationale:** Reduce manual entry error.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.10  

**ORSP-SRS-INT-002**  
**Statement:** The System shall map Encounter/Procedure/laterality fields into case context without depending on them for physical fusion correctness.  
**Rationale:** Sensing independence from EHR outages.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.10  

**ORSP-SRS-INT-003**  
**Statement:** The System shall flag stale chart context when refresh age exceeds configured threshold.  
**Rationale:** Wrong-context risk.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S1  

**ORSP-SRS-INT-004**  
**Statement:** The System shall support export of case packages consumable by hospital QI archives.  
**Rationale:** Records.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-040  

**ORSP-SRS-INT-005**  
**Statement:** FHIR export mapping shall use Device, DeviceMetric, Observation, Encounter, AuditEvent, and Provenance resources as applicable without encoding fusion outputs as laboratory quantitative sponge counts.  
**Rationale:** Semantic safety.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** SF-001 §16.8.2  

**ORSP-SRS-INT-006**  
**Statement:** HL7 v2 outbound messages, if enabled, shall not label System outputs as authoritative surgical count totals.  
**Rationale:** Misintegration prevention.  
**Priority:** M  
**Verification:** A, T  
**Traceability:** SF-001 §16.8.3  

**ORSP-SRS-INT-007**  
**Statement:** The System shall integrate with hospital time sources on a best-effort basis while retaining Hub authority for fusion time.  
**Rationale:** Align wall clocks without corrupting fusion.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §4.1  

**ORSP-SRS-INT-008**  
**Statement:** The System shall support enterprise authentication per CYB-008.  
**Rationale:** IT standards.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB-008  

**ORSP-SRS-INT-009**  
**Statement:** Install documentation shall specify network ports, VLAN recommendations, and firewall needs.  
**Rationale:** Secure deployability.  
**Priority:** M  
**Verification:** R  
**Traceability:** CYB-040; HW-ARCH §15  

**ORSP-SRS-INT-010**  
**Statement:** The System shall operate core functions without EHR connectivity after case context has been established or manually entered.  
**Rationale:** EHR outage resilience.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-027  

**ORSP-SRS-INT-011**  
**Statement:** Manual case context entry shall be available when ADT/FHIR feed is unavailable.  
**Rationale:** Continuity.  
**Priority:** M  
**Verification:** D  
**Traceability:** UX S0–S1  

**ORSP-SRS-INT-012**  
**Statement:** The System should support CMMS work-order friendly device identifiers and service logs export for biomed.  
**Rationale:** Hospital maintenance systems.  
**Priority:** C  
**Verification:** T  
**Traceability:** HW-ARCH sustainment  

**ORSP-SRS-INT-013**  
**Statement:** Integration messages containing PHI shall be encrypted in transit and access-controlled.  
**Rationale:** HIPAA/jurisdictional privacy.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB  

**ORSP-SRS-INT-014**  
**Statement:** The System shall provide an interface control document (ICD) for hospital integration engineers.  
**Rationale:** Implementable integration.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEEE 29148 stakeholder needs  

**ORSP-SRS-INT-015**  
**Statement:** Implant/pacing flags from EHR, when present, shall be capable of selecting reduced RFID power profiles.  
**Rationale:** Patient safety coexistence.  
**Priority:** S  
**Verification:** T  
**Traceability:** FNC-054; UX S1  

**ORSP-SRS-INT-016**  
**Statement:** The System shall support NTP/PTP facility references where available without requiring them for basic operation.  
**Rationale:** Flexible IT environments.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §4  

**ORSP-SRS-INT-017**  
**Statement:** Data retention defaults shall be configurable to hospital legal schedules within storage limits.  
**Rationale:** Records policy.  
**Priority:** M  
**Verification:** T  
**Traceability:** AUD  

**ORSP-SRS-INT-018**  
**Statement:** The System shall provide unique device instance identities compatible with hospital asset tracking.  
**Rationale:** Biomed inventory.  
**Priority:** M  
**Verification:** I  
**Traceability:** UDI; Device resource  

**ORSP-SRS-INT-019**  
**Statement:** Integration failures shall raise biomed/IT visible health alerts without stopping fail-open clinical use.  
**Rationale:** Balanced response.  
**Priority:** M  
**Verification:** T  
**Traceability:** SAF-002  

**ORSP-SRS-INT-020**  
**Statement:** The System should support optional notification to hospital messaging systems when discrepancy protocol is human-declared.  
**Rationale:** Team communication.  
**Priority:** C  
**Verification:** T  
**Traceability:** UX S5b  

**ORSP-SRS-INT-021**  
**Statement:** Vendor cloud connections, if any, shall be documented in a data-flow diagram provided to the hospital.  
**Rationale:** Transparency.  
**Priority:** M  
**Verification:** R  
**Traceability:** CYB-020  

**ORSP-SRS-INT-022**  
**Statement:** The System shall support test/validation message modes that cannot be confused with live clinical cases.  
**Rationale:** Safe interface testing.  
**Priority:** S  
**Verification:** T  
**Traceability:** HFE training mode  

**ORSP-SRS-INT-023**  
**Statement:** Site acceptance testing scripts for integration shall be provided covering ADT in, export out, and auth.  
**Rationale:** IQ/OQ support.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** HW-ARCH §15  

**ORSP-SRS-INT-024**  
**Statement:** The System shall allow hospital configuration of which FHIR/HL7 fields are displayed vs stored.  
**Rationale:** Local privacy policy.  
**Priority:** S  
**Verification:** T  
**Traceability:** CYB-033  

**ORSP-SRS-INT-025**  
**Statement:** Multi-OR deployments shall support unique room identifiers and prevent cross-room appliance mis-pairing by authenticated pairing procedures.  
**Rationale:** Wrong-room data hazard.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB; SAF  

---

# 11. AUDIT REQUIREMENTS

**ORSP-SRS-AUD-001**  
**Statement:** The System shall record an immutable-after-seal chronological evidence chain for each case.  
**Rationale:** Medicolegal and QI.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11; UX S11  

**ORSP-SRS-AUD-002**  
**Statement:** The audit chain shall include FUS, selected OBS, HAZ, HLT transitions, HUM declarations, INT events, and AI output references as configured.  
**Rationale:** Completeness.  
**Priority:** M  
**Verification:** T, I  
**Traceability:** SF-001 lifecycle  

**ORSP-SRS-AUD-003**  
**Statement:** Each audit timeline narrative entry shall cite evidence IDs or be marked human-supplied.  
**Rationale:** Anti-hallucination.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M7  

**ORSP-SRS-AUD-004**  
**Statement:** The System shall record user identity and role for attestations, overrides, emergency declare/clear, handover accepts, and seals.  
**Rationale:** Accountability.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-031  

**ORSP-SRS-AUD-005**  
**Statement:** The System shall record timestamps in both global and case-relative forms.  
**Rationale:** Readable and absolute time.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 time domains  

**ORSP-SRS-AUD-006**  
**Statement:** The System shall record fusion_policy_id, protocol_pack_id, software versions, and model versions in the case package.  
**Rationale:** Reproducibility.  
**Priority:** M  
**Verification:** I, T  
**Traceability:** FNC-055  

**ORSP-SRS-AUD-007**  
**Statement:** Post-seal amendments shall be append-only signed notes linked to prior records without deletion of originals.  
**Rationale:** Correction with integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.7  

**ORSP-SRS-AUD-008**  
**Statement:** The System shall support export packages with manifest, hash root, and signatures.  
**Rationale:** Transfer integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §16.8  

**ORSP-SRS-AUD-009**  
**Statement:** The System shall support legal hold that prevents retention purge.  
**Rationale:** Litigation.  
**Priority:** S  
**Verification:** T  
**Traceability:** FNC-057  

**ORSP-SRS-AUD-010**  
**Statement:** Access to audit packages shall be logged.  
**Rationale:** Access accountability.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB-034  

**ORSP-SRS-AUD-011**  
**Statement:** Audit exports shall include a human-readable summary and a machine-readable evidence section.  
**Rationale:** Dual audience QI/engineering.  
**Priority:** M  
**Verification:** I  
**Traceability:** UX S11; SF-001  

**ORSP-SRS-AUD-012**  
**Statement:** The System shall watermark decision-support reconstructions as not being the sole legal count record.  
**Rationale:** Legal misuse prevention.  
**Priority:** M  
**Verification:** I  
**Traceability:** UX S11; AI-ARCH M7  

**ORSP-SRS-AUD-013**  
**Statement:** Dropped-event integrity logs shall be retained when P2/P3 drops occur under congestion.  
**Rationale:** Explain gaps.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 VM-DROP-02  

**ORSP-SRS-AUD-014**  
**Statement:** Sync quality reports shall be included in case packages.  
**Rationale:** Evidence trust assessment.  
**Priority:** S  
**Verification:** I, T  
**Traceability:** SF-001 §16.8.1  

**ORSP-SRS-AUD-015**  
**Statement:** Device health summaries shall be included in case packages.  
**Rationale:** Interpret evidence strength.  
**Priority:** M  
**Verification:** I  
**Traceability:** SF-001  

**ORSP-SRS-AUD-016**  
**Statement:** Emergency intervals shall be explicitly bounded in the audit timeline with profile and actor.  
**Rationale:** Crisis reconstruction.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M6/M7  

**ORSP-SRS-AUD-017**  
**Statement:** Handover sessions shall appear as first-class audit segments with completeness and conflict outcomes.  
**Rationale:** Communication forensics.  
**Priority:** M  
**Verification:** T  
**Traceability:** AI-ARCH M5  

**ORSP-SRS-AUD-018**  
**Statement:** Training/simulation cases shall be stored separately or flagged to prevent mixing with clinical legal records.  
**Rationale:** Record purity.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §11  

**ORSP-SRS-AUD-019**  
**Statement:** The System shall retain raw contributor references necessary to explain each FUS object.  
**Rationale:** Explainability.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 contributors[]  

**ORSP-SRS-AUD-020**  
**Statement:** Audit retention and purge shall require authorized roles and shall be logged.  
**Rationale:** Control over destruction.  
**Priority:** M  
**Verification:** T  
**Traceability:** CYB  

**ORSP-SRS-AUD-021**  
**Statement:** The System shall provide search/retrieve of cases by case_id, room, date range, and patient token per privacy policy.  
**Rationale:** Operational retrieval.  
**Priority:** M  
**Verification:** T  
**Traceability:** QI ops  

**ORSP-SRS-AUD-022**  
**Statement:** Clock anomaly events shall be visible in audit integrity sections.  
**Rationale:** Timeline trust.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 INT_CLOCK  

**ORSP-SRS-AUD-023**  
**Statement:** The System shall record silence/snooze actions with actor and duration.  
**Rationale:** Understand missed attentions.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX §5.5  

**ORSP-SRS-AUD-024**  
**Statement:** Discrepancy protocol steps human-attested shall be fully captured in audit.  
**Rationale:** RSI event investigation.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S5b  

**ORSP-SRS-AUD-025**  
**Statement:** Export shall support hospital-configured inclusion/exclusion of camera snapshots versus features-only.  
**Rationale:** Privacy vs fidelity balance.  
**Priority:** S  
**Verification:** T  
**Traceability:** SF-001 privacy  

**ORSP-SRS-AUD-026**  
**Statement:** The System shall verify hash chain continuity on export and fail export packaging if chain is broken, with diagnostic error.  
**Rationale:** Detect corruption before handoff.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §11  

**ORSP-SRS-AUD-027**  
**Statement:** Multi-user edits to narrative drafts before seal shall be attribution-tracked.  
**Rationale:** Authorship clarity.  
**Priority:** S  
**Verification:** T  
**Traceability:** UX S11 human_edit_log  

**ORSP-SRS-AUD-028**  
**Statement:** The System shall store reason codes for charge overrides affecting seal or handover completeness.  
**Rationale:** Governance.  
**Priority:** M  
**Verification:** T  
**Traceability:** UX S7/S9  

**ORSP-SRS-AUD-029**  
**Statement:** Audit features shall function in island mode for local seal and later export when connectivity returns.  
**Rationale:** Network independence.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-023  

**ORSP-SRS-AUD-030**  
**Statement:** The System shall not permit ordinary users to delete P0 hazard records from a case chain.  
**Rationale:** Safety record integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** SF-001 §5.3  

---

# 12. REGULATORY REQUIREMENTS

**ORSP-SRS-REG-001**  
**Statement:** The System shall be developed and maintained under an ISO 13485-compliant quality management system.  
**Rationale:** Device QMS expectation in major markets.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485  

**ORSP-SRS-REG-002**  
**Statement:** Design inputs, outputs, reviews, verification, validation, and transfer shall be documented in the DHF.  
**Rationale:** Design controls.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485 / 21 CFR 820.30 (as applicable)  

**ORSP-SRS-REG-003**  
**Statement:** This SRS shall be configuration-managed as a contractual baseline with revision control.  
**Rationale:** IEEE 29148 baseline practice.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEEE 29148  

**ORSP-SRS-REG-004**  
**Statement:** Software development shall follow IEC 62304 appropriate to safety class, including planning, requirements, architecture, implementation, integration, testing, and maintenance processes.  
**Rationale:** Software lifecycle regulation.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 62304  

**ORSP-SRS-REG-005**  
**Statement:** Risk management shall comply with ISO 14971 throughout lifecycle.  
**Rationale:** Safety.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 14971  

**ORSP-SRS-REG-006**  
**Statement:** Usability engineering file shall comply with IEC 62366-1.  
**Rationale:** Use safety.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 62366-1  

**ORSP-SRS-REG-007**  
**Statement:** Electrical ME system shall comply with IEC 60601-1 and collateral standards as applicable (including 60601-1-2 EMC and 60601-1-6 collateral alignment with usability).  
**Rationale:** Electrical safety/EMC.  
**Priority:** M  
**Verification:** T, R  
**Traceability:** IEC 60601 series  

**ORSP-SRS-REG-008**  
**Statement:** Cybersecurity shall align to IEC 81001-5-1 and applicable regional guidance.  
**Rationale:** Cyber regulation.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** IEC 81001-5-1  

**ORSP-SRS-REG-009**  
**Statement:** UDI assignment and labeling shall comply with applicable regional UDI rules for the markets of distribution.  
**Rationale:** Identification.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** UDI regs  

**ORSP-SRS-REG-010**  
**Statement:** Labeling shall include indications, contraindications, warnings, IP ratings, electrical ratings, MR status, and “does not replace manual count” statements.  
**Rationale:** Safe use labeling.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** SAF-009; HW-ARCH §16  

**ORSP-SRS-REG-011**  
**Statement:** Sterile disposable kits shall be produced under controlled sterilization validation (e.g., ISO 11135/11137 as applicable to modality).  
**Rationale:** Sterile supply.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** HW-ARCH §5  

**ORSP-SRS-REG-012**  
**Statement:** Biocompatibility evaluation shall comply with ISO 10993-1 strategy for contact nature.  
**Rationale:** Biological safety.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** ISO 10993  

**ORSP-SRS-REG-013**  
**Statement:** The regulatory classification strategy (e.g., accessory vs SaMD elements) shall be documented by Regulatory Affairs and reflected in submission artifacts; engineering shall preserve non-count advisory scope unless strategy explicitly changes under CCB.  
**Rationale:** Classification depends on claims.  
**Priority:** M  
**Verification:** R  
**Traceability:** AI-ARCH; HW-ARCH §16  

**ORSP-SRS-REG-014**  
**Statement:** Clinical evaluation / performance evaluation appropriate to market (e.g., EU MDR clinical evaluation, FDA clinical/nonclinical evidence) shall be planned and executed per RA strategy.  
**Rationale:** Market authorization.  
**Priority:** M  
**Verification:** R  
**Traceability:** MDR/FDA  

**ORSP-SRS-REG-015**  
**Statement:** Post-market surveillance and vigilance processes shall be defined and fed by field data including cyber and false-assurance complaints.  
**Rationale:** Lifecycle safety.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485 PMS  

**ORSP-SRS-REG-016**  
**Statement:** SOUP and third-party component licenses/obligations shall be managed and disclosed as required.  
**Rationale:** Compliance and security.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEC 62304  

**ORSP-SRS-REG-017**  
**Statement:** Traceability shall be maintained from requirements to design outputs to verification to risk controls.  
**Rationale:** Design control backbone.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485; IEEE 29148  

**ORSP-SRS-REG-018**  
**Statement:** Changes affecting safety, cyber, or intended use shall undergo impact analysis and CCB approval before release.  
**Rationale:** Change control.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485  

**ORSP-SRS-REG-019**  
**Statement:** Manufacturing shall be under controlled processes with device history records (DHR) per unit/lot.  
**Rationale:** Production control.  
**Priority:** M  
**Verification:** R, I  
**Traceability:** ISO 13485; HW-ARCH §13  

**ORSP-SRS-REG-020**  
**Statement:** Installation qualification, operational qualification, and performance qualification templates shall be provided for hospital deployment.  
**Rationale:** Customer site validation.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** HW-ARCH §15  

**ORSP-SRS-REG-021**  
**Statement:** Symbols on labeling shall follow ISO 15223-1 as applicable.  
**Rationale:** Labeling standards.  
**Priority:** M  
**Verification:** I  
**Traceability:** ISO 15223-1  

**ORSP-SRS-REG-022**  
**Statement:** Information to be provided by the manufacturer shall comply with IEC 20417 / relevant labeling norms as applicable to ME equipment.  
**Rationale:** Accompanying documents.  
**Priority:** S  
**Verification:** R  
**Traceability:** IEC 20417  

**ORSP-SRS-REG-023**  
**Statement:** Privacy and data protection design shall support compliance with applicable regimes (e.g., HIPAA, GDPR) via technical and organizational measures defined with hospital customers.  
**Rationale:** Legal privacy.  
**Priority:** M  
**Verification:** R, T  
**Traceability:** CYB; INT  

**ORSP-SRS-REG-024**  
**Statement:** Claims in marketing shall not exceed validated intended use, especially regarding counting and RSI detection.  
**Rationale:** Misbranding risk.  
**Priority:** M  
**Verification:** R  
**Traceability:** REG strategy; SAF  

**ORSP-SRS-REG-025**  
**Statement:** AI/ML-specific documentation (model cards/datasheets, locked vs adaptive status, SPC for models if needed) shall be maintained for submission and PMS.  
**Rationale:** AI regulatory expectations.  
**Priority:** M  
**Verification:** R  
**Traceability:** AI-ARCH §12  

**ORSP-SRS-REG-026**  
**Statement:** Essential principles / general safety and performance requirements checklists (market-specific) shall be completed with trace to this SRS and verification.  
**Rationale:** Conformity assessment.  
**Priority:** M  
**Verification:** R  
**Traceability:** MDR/other  

**ORSP-SRS-REG-027**  
**Statement:** Shippers and pack-outs shall protect IP seals and calibrate-sensitive items per validated packaging.  
**Rationale:** Distribution integrity.  
**Priority:** S  
**Verification:** T  
**Traceability:** ISO 13485 distribution  

**ORSP-SRS-REG-028**  
**Statement:** Languages of IFU shall match markets of distribution with controlled translation process.  
**Rationale:** Comprehension/safety.  
**Priority:** M  
**Verification:** R  
**Traceability:** HFE; REG  

**ORSP-SRS-REG-029**  
**Statement:** Residual risks shall be disclosed per ISO 14971 and labeling regulations.  
**Rationale:** Informed residual risk.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 14971  

**ORSP-SRS-REG-030**  
**Statement:** The System’s unique forbidden-output rule (no deterministic legal counting) shall be verified at each software release via automated interface/requirements tests as part of design verification.  
**Rationale:** Permanent safety doctrine control.  
**Priority:** M  
**Verification:** T, A  
**Traceability:** SF-001 VM-NOCOUNT-01; FNC-003  

---

# 13. SYSTEM-WIDE CROSS-CUTTING REQUIREMENTS

**ORSP-SRS-SYS-001**  
**Statement:** The System shall enforce the authority hierarchy: surgeon clinical authority and nurse count procedure supersede institutional digital policy configuration which supersedes AI advisories.  
**Rationale:** Governance of conflict.  
**Priority:** M  
**Verification:** R, D  
**Traceability:** AI-ARCH §0; package README  

**ORSP-SRS-SYS-002**  
**Statement:** The System shall be composed of SST, SWC, Edge Hub, fusion/evidence path, intelligence advisory path, and user workflow path as logical elements.  
**Rationale:** Architecture baseline.  
**Priority:** M  
**Verification:** I, R  
**Traceability:** All ARCH docs  

**ORSP-SRS-SYS-003**  
**Statement:** Requirements in this SRS take precedence over architecture documents in case of conflict until CCB reconciles; architectures are design outputs responding to this baseline upon adoption.  
**Rationale:** Contractual hierarchy note for Rev A adoption.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEEE 29148  

**ORSP-SRS-SYS-004**  
**Statement:** The System shall provide unique requirement traceability identifiers stable across revisions (IDs in this document).  
**Rationale:** Trace toolability.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEEE 29148  

**ORSP-SRS-SYS-005**  
**Statement:** Manufacturer shall maintain a requirements traceability matrix (RTM) linking each M-priority requirement to design output and verification record.  
**Rationale:** Design control.  
**Priority:** M  
**Verification:** R  
**Traceability:** REG-017  

**ORSP-SRS-SYS-006**  
**Statement:** The System shall support a minimum viable clinical room kit: one SST-M, one SWC, one Edge Hub, power isolation kit, and disposable starter set.  
**Rationale:** Deployable unit of sale.  
**Priority:** M  
**Verification:** I, D  
**Traceability:** HW-ARCH §14.5  

**ORSP-SRS-SYS-007**  
**Statement:** Field service shall be possible using FRU swaps without full system replacement for batteries, plates, flaps, throat inserts, camera windows, and electronics sleds.  
**Rationale:** Service model.  
**Priority:** M  
**Verification:** D  
**Traceability:** HW-ARCH §11  

**ORSP-SRS-SYS-008**  
**Statement:** The System shall provide consistent case_id binding across sensing, AI, UX events, and exports.  
**Rationale:** End-to-end integrity.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-043  

**ORSP-SRS-SYS-009**  
**Statement:** All externally normative interfaces shall be documented in ICD artifacts derived from SF-001 Section 16 and this SRS.  
**Rationale:** Supplier and hospital integration.  
**Priority:** M  
**Verification:** R  
**Traceability:** SF-001 §16  

**ORSP-SRS-SYS-010**  
**Statement:** The System shall implement configuration identity reporting (versions of HW BOM revision, FW, fusion policy, protocol pack, AI models) on demand to authorized users.  
**Rationale:** Complaint handling and audits.  
**Priority:** M  
**Verification:** T  
**Traceability:** FNC-055  

**ORSP-SRS-SYS-011**  
**Statement:** Destructive manufacturing or service actions affecting calibration shall force recalibration before return to clinical service.  
**Rationale:** Metrology safety.  
**Priority:** M  
**Verification:** T, R  
**Traceability:** SNS cal  

**ORSP-SRS-SYS-012**  
**Statement:** The System shall provide bilingual capability pathway before dual-language clinical claims are made.  
**Rationale:** G14 parity.  
**Priority:** S  
**Verification:** T  
**Traceability:** AI G14; HFE  

**ORSP-SRS-SYS-013**  
**Statement:** Document control shall ensure IFU version matches software/hardware compatibility matrix.  
**Rationale:** Prevent mismatched instructions.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485  

**ORSP-SRS-SYS-014**  
**Statement:** The System shall define and test island, degraded, emergency, training, and normal operating modes as first-class modes.  
**Rationale:** Mode management safety.  
**Priority:** M  
**Verification:** T, D  
**Traceability:** Multiple ARCH  

**ORSP-SRS-SYS-015**  
**Statement:** Mode transitions shall be audited and user-visible.  
**Rationale:** Mode awareness.  
**Priority:** M  
**Verification:** T  
**Traceability:** HFE; AUD  

**ORSP-SRS-SYS-016**  
**Statement:** The System shall provide manufacturer contact and adverse event reporting path in accompanying documents.  
**Rationale:** Vigilance.  
**Priority:** M  
**Verification:** I  
**Traceability:** REG PMS  

**ORSP-SRS-SYS-017**  
**Statement:** Suppliers of critical components (RFID modules, batteries, load cells) shall be qualified under purchasing controls.  
**Rationale:** Supply quality.  
**Priority:** M  
**Verification:** R  
**Traceability:** ISO 13485 purchasing  

**ORSP-SRS-SYS-018**  
**Statement:** The System shall support English as source language for requirements, risk, and core UI strings at Rev A.  
**Rationale:** Baseline market.  
**Priority:** M  
**Verification:** I  
**Traceability:** REG-028  

**ORSP-SRS-SYS-019**  
**Statement:** Verification protocols shall reference requirement IDs from this SRS explicitly.  
**Rationale:** Bidirectional trace.  
**Priority:** M  
**Verification:** R  
**Traceability:** IEEE 29148  

**ORSP-SRS-SYS-020**  
**Statement:** Any future addition of deterministic counting features shall require a new intended use, risk file revision, regulatory reassessment, and major SRS revision—not a silent minor change.  
**Rationale:** Prevent scope creep into count-of-record device without controls.  
**Priority:** M  
**Verification:** R  
**Traceability:** FNC-003; REG-013  

---

# 14. REQUIREMENTS SUMMARY COUNTS

| Area | Prefix | Count | M | S | C |
|------|--------|------:|--:|--:|--:|
| Functional | FNC | 100 | 88 | 11 | 1 |
| Non-functional | NFR | 40 | 24 | 13 | 3 |
| Hardware | HWR | 50 | 40 | 10 | 0 |
| AI Advisory | AI | 40 | 36 | 4 | 0 |
| Sensor | SNS | 40 | 35 | 5 | 0 |
| Power | PWR | 25 | 18 | 7 | 0 |
| Cybersecurity | CYB | 40 | 36 | 4 | 0 |
| Safety | SAF | 30 | 30 | 0 | 0 |
| Human Factors | HFE | 35 | 26 | 7 | 2 |
| Hospital Integration | INT | 25 | 19 | 4 | 2 |
| Audit | AUD | 30 | 24 | 6 | 0 |
| Regulatory | REG | 30 | 28 | 2 | 0 |
| System-wide | SYS | 20 | 18 | 2 | 0 |
| **TOTAL** | | **505** | **422** | **75** | **8** |

Note: Counts are by enumerated IDs in Sections 1–13. Priority split is approximate for dual-priority items counted at higher binding level where both listed.

---

# 15. VERIFICATION STRATEGY (SUMMARY)

| Method | Typical use in this baseline |
|--------|------------------------------|
| T Test | Latency, fusion, signing, RBAC, BIST, EMC pre-scans, battery runtime |
| I Inspection | Labels, IP samples, UDI, watermarks, materials certificates |
| A Analysis | Leakage budgets, trace matrices, forbidden-field static scans, reliability predictions |
| D Demonstration | HF summative, clinical dry-runs, install day, fail-open workflows |
| R Review | QMS, risk file, model datasheets, IFU, cyber plan, DHF completeness |

Release gate for clinical commercial build: all **M** requirements verified or waived by CCB with explicit residual risk acceptance.

---

# 16. TRACEABILITY MODEL

```
 Stakeholder needs / Intended use
              │
              ▼
        ORSP-SRS-001  (this baseline)
              │
              ├────────► Risk controls (ISO 14971 file)
              ├────────► Architecture (HW/AI/UX/SF)
              ├────────► Detailed design outputs
              ├────────► Verification protocols & records
              └────────► Validation (clinical/HF) protocols & records
```

Primary reverse trace tags used in requirements: `HW-ARCH`, `AI-ARCH`, `UX`, `SF-001`, standard numbers.

---

# 17. OPEN REQUIREMENTS / TBDs (tracked, not silent)

| TBD ID | Topic | Resolution owner |
|--------|-------|------------------|
| TBD-001 | Final ME essential performance list | Safety + RA |
| TBD-002 | Market-specific classification | RA |
| TBD-003 | Exact PoE vs AC SKU split | Hardware PM |
| TBD-004 | HF summative site and sample size | HFE |
| TBD-005 | Regional UHF band SKUs | Hardware/RF |
| TBD-006 | EHR vendor validation matrix priority list | Integration |

TBDs do not relax M requirements already stated; they refine parameters.

---

# 18. APPENDIX A — PRIORITY LEGEND

| Priority | Meaning |
|----------|---------|
| M | Must — contractual for release |
| S | Should — planned; waivable with CCB + risk |
| C | Could — roadmap |

---

# 19. APPENDIX B — VERIFICATION METHOD LEGEND

| Code | Method |
|------|--------|
| T | Test |
| I | Inspection |
| A | Analysis |
| D | Demonstration |
| R | Review |

---

# 20. DOCUMENT ENDORSEMENT

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Systems Engineering Lead | | | |
| Hardware Engineering Lead | | | |
| Software Engineering Lead (IEC 62304) | | | |
| AI/ML Lead | | | |
| Human Factors Lead | | | |
| Cybersecurity Lead | | | |
| Risk Manager | | | |
| Quality Assurance | | | |
| Regulatory Affairs | | | |
| Clinical / Nursing Advisor | | | |
| Product / Program Manager | | | |

---

# 21. APPROVAL STATEMENT

ORSP-SRS-001 Revision A is hereby established as the **contractual engineering baseline** for the OR Safety Platform. Design outputs shall satisfy these requirements. Implementation choices are unconstrained except by these requirements, applicable standards, and the frozen architecture documents where adopted as design outputs. **No requirement in this SRS authorizes deterministic legal counting by the System.**

---

*End of ORSP-SRS-001 Rev A — System Requirements Specification*  
*IEEE 29148 / IEC 62304 style • 505 enumerated requirements • No code • No UI mockups • No implementation*
