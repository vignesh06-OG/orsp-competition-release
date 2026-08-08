# OPERATING ROOM SAFETY PLATFORM
## RISK MANAGEMENT FILE (CORE)
### ISO 14971:2019 Aligned Design Baseline

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-RISK-001 |
| **Title** | Risk Management File — Core Hazards, FMEA, FTA, Benefit-Risk |
| **Revision** | A |
| **Status** | Released for Design Control (living document) |
| **Standard** | ISO 14971:2019; ISO/TR 24971 guidance informative |
| **Upstream** | ORSP-SRS-001; HW/AI/UX/SF/SW/ICD/CYBER architectures |
| **Scope** | Hazard identification, risk analysis (FMEA/FTA), evaluation, control, residual risk, benefit-risk, traceability to requirements |
| **Note** | This is the **core engineering RMF content**. Full commercial RMF also includes production/post-market appendices maintained in QMS. |
| **Exclusions** | Patient-specific clinical decisions; implementation code |

---

# 1. RISK MANAGEMENT PLAN (SUMMARY)

## 1.1 Intended use (risk context)

Adjunct OR platform providing multi-modal evidence, workflow advisories, and audit support for perioperative teams. **Does not replace manual surgical counts** or authorize cavity closure.

## 1.2 Reasonably foreseeable misuse

- Treating AI/fusion outputs as legal count  
- Skipping manual count because LEDs green  
- Ignoring degraded mode  
- Autoclaving electronics  
- Disabling supervisor/hazards  
- Using in MRI without claim  
- Relying on system during total power loss without manual process  

## 1.3 Patient / user / equipment harm categories

| Harm category | Examples |
|---------------|----------|
| H-PT | Retained surgical item; delay in care; wrong-site contribution; infection; burn; electrical |
| H-US | Nurse injury (drop, tip, sharp edge); allergy latex; alarm fatigue miss |
| H-EQ | Device damage; fire/battery; data breach (organizational harm) |
| H-OR | Legal/quality decision based on false record |

## 1.4 Risk acceptability policy (design default)

| Risk Index Band | Policy |
|-----------------|--------|
| **Red / Unacceptable** | Must reduce by design before release |
| **Yellow / Tolerable** | Accept only with benefit-risk + disclosure + residual monitoring |
| **Green / Broadly acceptable** | Accept with routine control |

### Scoring scales (semi-quantitative)

**Severity (S)**  
1 Negligible temporary inconvenience  
2 Minor temporary injury/delay  
3 Serious injury or significant care delay possible  
4 Critical permanent injury / RSI / major breach  
5 Catastrophic death / permanent major disability / systemic breach  

**Occurrence (O)** — probability of hazardous situation leading to harm in use lifetime context  
1 Improbable  
2 Remote  
3 Occasional  
4 Probable  
5 Frequent  

**Detectability (D)** — before harm (1=always detected … 5=undetectable)  

**RPN** = S × O × D (ordinal screening; not pure probability)  
**Risk Level** also judged by S×O matrix for patient safety primacy (high S cannot be “green” solely via low D gaming).

### S×O matrix (patient safety)

| | O1 | O2 | O3 | O4 | O5 |
|--|----|----|----|----|-----|
| S5 | Y | R | R | R | R |
| S4 | Y | Y | R | R | R |
| S3 | G | Y | Y | R | R |
| S2 | G | G | Y | Y | Y |
| S1 | G | G | G | Y | Y |

R=reduce required; Y=tolerable with justification; G=broadly acceptable.

---

# 2. HAZARD IDENTIFICATION

## 2.1 Sources

- Clinical literature RSI / count process failures  
- AORN count guideline gaps  
- Architecture FMEAs (HW, SF, AI, Cyber STRIDE)  
- HF use-error analysis  
- EMC/OR environment  
- SPD/reprocessing  
- Brainstorm + HAZOP-style on interfaces  

## 2.2 Hazard list (top-level)

| Hazard ID | Hazard | Foreseeable sequence theme |
|-----------|--------|----------------------------|
| HZ-01 | False assurance on item accountability | User skips/abbreviates manual count trusting System |
| HZ-02 | Missed device physical hazard | Moisture/freefall/battery not signaled or suppressed |
| HZ-03 | Care delayed by System lockout/alert storm | UI/physical block or cognitive freeze |
| HZ-04 | Misleading evidence / wrong timeline | Desync, spoof, multipath, NLG hallucination |
| HZ-05 | Wrong patient/procedure context | ADT error + inadequate confirm |
| HZ-06 | Infection / contamination | Uncleanable design, seal fail, SPD error |
| HZ-07 | Electrical shock / leakage | Isolation fault |
| HZ-08 | Thermal / fire battery | Pack fault, charger |
| HZ-09 | Mechanical injury | Tip, drop instruments, edges |
| HZ-10 | EMC disturbance of other ME / self | RFID/ESU interaction |
| HZ-11 | Privacy breach PHI | Export, speech, cloud |
| HZ-12 | Cyber compromise integrity | Tamper evidence, ransomware |
| HZ-13 | Lost audit after adverse event | Storage fail, purge error |
| HZ-14 | Emergency protocol skip after crisis | Soft suppress without re-entry |
| HZ-15 | Handover communication failure | False ALIGNED |
| HZ-16 | Autoclave of non-S1 / toxic fumes | Misprocess |
| HZ-17 | MRI projectile / interference | Mislabel use |
| HZ-18 | Alarm fatigue miss real warning | Nuisance rate |
| HZ-19 | Degraded sensing unnoticed | Silent channel death |
| HZ-20 | Configuration/protocol pack wrong | False CRITICAL or missed drift |

---

# 3. HAZARDOUS SITUATIONS & RISK ANALYSIS TABLE (CORE)

Legend: **Init** initial risk; **Res** residual after controls. Controls reference SRS IDs.

| HS ID | Hazardous situation | Harm | S | O_i | D_i | Init | Key risk controls (design) | O_r | D_r | Res | SRS / Design trace |
|-------|---------------------|------|---|-----|-----|------|----------------------------|-----|-----|-----|--------------------|
| HS-01 | User treats FUS tag list as legal count and skips manual count | RSI H-PT | 4 | 3 | 4 | R | No legal count outputs; watermarks; IFU; training knowledge check; supervisor deny; HF validation | 2 | 2 | Y | FNC-003, HFE-009/010/017, AI-001, SAF-009/012, REG-030 |
| HS-02 | AI emits “safe to close” | Premature close / RSI | 5 | 2 | 4 | R | Forbidden strings; supervisor; copy deck tests | 1 | 2 | Y | FNC-014, AI-002, HFE-010, VER NOCOUNT |
| HS-03 | High κ false disposal evidence | Misdirected search delay | 3 | 3 | 3 | Y | Multi-modal recipes; κ caps; VM-FA-01; conflicts retained | 2 | 2 | G/Y | SF-001, SNS-040, NFR-019 |
| HS-04 | Missed disposal evidence | Incomplete audit; user over-trust absence | 3 | 3 | 4 | Y | Multi-sensor; degraded flag; IFU absence≠zero; manual count primary | 2 | 2 | Y | NFR-020, FNC-022, SAF-022 |
| HS-05 | P0 moisture/freefall suppressed in emergency UI | Equipment hazard → injury | 4 | 2 | 4 | R | P0 bypass fusion; cannot silence; device LEDs independent | 1 | 1 | G | AI-016, SAF-007, FNC-051/052, SF P0 |
| HS-06 | Alert storm freezes circulator | Delay care | 3 | 3 | 3 | Y | Rate limit; emergency soft suppress; HF ≤2s silence | 2 | 2 | G | FNC-046, HFE-018, AI-011 |
| HS-07 | Physical lock of chute on advisory | Block disposal in crisis | 4 | 2 | 2 | R | **No physical lock on advisory**; fail open | 1 | 1 | G | FNC-068, SAF-002/028, HWR-050 |
| HS-08 | Desync fused story | Wrong audit reconstruction | 3 | 3 | 4 | Y | PTP/sync classes; κ cap LOST; quarantine | 2 | 2 | G | FNC-080, NFR-010, SF-001 §4 |
| HS-09 | Spoofed wireless OBS | False audit / assurance | 4 | 2 | 4 | R | Device sig, join auth, replay defenses | 1 | 2 | Y | CYB-002/007, ICD DEV |
| HS-10 | NLG hallucinated event | Legal misdirection | 4 | 3 | 4 | R | Evidence links mandatory; fallback list mode; seal policy | 1 | 2 | Y | AI-017/018, AUD-003, FNC-077 |
| HS-11 | Wrong patient context displayed | Wrong-site contribution | 5 | 2 | 3 | R | Confirm gate; stale flag; laterality emphasis | 1 | 2 | Y | FNC-061, INT-003, HFE S1 |
| HS-12 | Incision before timeout unnoticed | Never-event process break | 4 | 3 | 3 | Y | Drift CRITICAL; speech+HUM timeout seal | 2 | 2 | Y | FNC-063, AI-006/026 |
| HS-13 | Handover false ALIGNED | Lost specimen/info | 4 | 3 | 4 | R | Conflict compare; open CRITICAL force; dual attest; evidence attach | 2 | 2 | Y | FNC-065, AI-013/014, HFE-032 |
| HS-14 | Post-emergency skipped re-count process | RSI risk↑ | 4 | 3 | 3 | Y | Forced re-entry WARNINGs | 2 | 2 | Y | FNC-034, AI-016 path |
| HS-15 | Seal with open discrepancy | Incomplete resolution | 4 | 3 | 2 | Y | Digital seal block + charge override audited | 2 | 1 | Y | FNC-067, AUD-028 |
| HS-16 | Channel failed silent | False confidence | 3 | 3 | 4 | Y | Heartbeats; degraded strip; ablate weights | 2 | 2 | G | FNC-022, SNS-014/016, HFE-022 |
| HS-17 | Multipath ghost tags | Nuisance / mis-search | 2 | 4 | 3 | Y | Near-field HF tray; flags; κ penalty | 3 | 2 | G | SNS-001/036, HW RFID |
| HS-18 | Blood on camera sole trust | Miss passage | 3 | 3 | 3 | Y | Cam not sole; IR+mass+RFID recipes | 2 | 2 | G | SNS-009, HWR-047 |
| HS-19 | Battery fire | Burn/smoke OR | 5 | 2 | 3 | R | LiFePO₄ pref; protections; UN38.3; thermal design | 1 | 2 | Y | HWR-032, PWR-013, SAF-017 |
| HS-20 | Leakage current fault | Shock | 4 | 2 | 3 | R | 60601 isolation MOPP; install test | 1 | 2 | Y | PWR-001/014, SAF-004 |
| HS-21 | SWC tip-over | Injury/spill | 3 | 2 | 2 | Y | Stability test; casters lock; footprint | 1 | 2 | G | HWR-021 |
| HS-22 | Mayo tray drop | Instrument dump / injury | 3 | 3 | 3 | Y | Clamp design; secondary strap; freefall HAZ | 2 | 2 | Y | HWR-042, FNC-051 |
| HS-23 | Infection from uncleanable geometry | SSI contribution | 4 | 2 | 3 | Y | Materials; IP; SPD IFU; radii; no open foam | 1 | 2 | Y | HWR-015/024, SAF-014 |
| HS-24 | Autoclave electronics | Toxic/fail mid fleet | 3 | 3 | 3 | Y | Labels; tool-free plate only S1; training SPD | 2 | 2 | G | HWR-008, REG-010 |
| HS-25 | EMC desense / false P0 storm | Distraction or miss | 3 | 3 | 3 | Y | 60601-1-2; power profiles; risk limits | 2 | 2 | Y | NFR-018/035, SAF-005 |
| HS-26 | PHI speech retained | Breach harm org/patient dignity | 3 | 3 | 4 | Y | Default no raw audio; minimize; encrypt | 2 | 2 | G | AI-098 path FNC-098, CYB-010 |
| HS-27 | Ransomware on hub | Loss of record | 3 | 2 | 3 | Y | Backups; export; secure boot; segment | 2 | 2 | Y | CYBER T-07, AUD-008 |
| HS-28 | Insider deletes hazard records | Cover-up | 4 | 2 | 4 | R | Immutability seal; RBAC; chain | 1 | 2 | Y | AUD-030, CYB-004 |
| HS-29 | Cloud exfil evidence | Breach | 4 | 2 | 3 | R | Cloud default off; supervisor PHI sink block | 1 | 2 | Y | CYB-020/036 |
| HS-30 | Wrong protocol pack version | Missed drift / nuisance | 3 | 3 | 3 | Y | Signed packs; case pin; version in seal | 2 | 2 | G | FNC-029/092, CFG |
| HS-31 | Staff punitive scoring from AI | Culture harm / misuse | 2 | 3 | 3 | Y | Default OFF surveillance scoring | 1 | 1 | G | FNC-099, AI-036 |
| HS-32 | MR use of Unsafe device | Projectile | 5 | 2 | 3 | R | MR Unsafe label default | 1 | 1 | G | HWR-045 |
| HS-33 | Decommission data remnant | Breach | 3 | 2 | 3 | Y | Crypto erase procedure | 1 | 2 | G | NFR-039, CYB-028 |
| HS-34 | Training mode confused as live | Bad clinical record | 3 | 2 | 2 | Y | Persistent SIM banner; segregated audit | 1 | 1 | G | FNC-025, HFE-016 |
| HS-35 | Count discrepancy AI “resolves” numbers | Wrong close | 5 | 2 | 4 | R | Human-led S5b only; no AI arithmetic | 1 | 2 | Y | FNC-017/018, UX S5b |

---

# 4. FMEA (DESIGN) — EXTRACT CRITICAL ROWS

| Item | Function | Failure mode | Effect | S | O | D | RPN_i | Cause | Prevention / Detection controls | RPN_r | Status |
|------|----------|--------------|--------|---|---|---|-------|-------|--------------------------------|-------|--------|
| FMEA-001 | Legal count prohibition | Software emits tally | False authority | 5 | 2 | 4 | 40 | Spec drift | Supervisor; CI NOCOUNT; code review architecture | 10 | Controlled |
| FMEA-002 | Fusion disposal | False HIGH κ | Delay | 3 | 3 | 3 | 27 | Single channel trust | Multi-modal min recipes; VM-FA | 12 | Controlled |
| FMEA-003 | Fusion disposal | Miss tagged passage | Weak audit | 3 | 3 | 4 | 36 | RF fail | IR+impulse backup; HLT | 16 | Tolerable |
| FMEA-004 | Hazard moisture | No trip when wet | Shock/fire | 4 | 2 | 4 | 32 | Sensor open | Redundant sense path design goal; BIST continuity | 12 | Controlled |
| FMEA-005 | Hazard freefall | IMU stuck | Miss drop | 3 | 2 | 5 | 30 | IMU fail | Self-test; mechanical strap residual | 15 | Tolerable residual |
| FMEA-006 | Sync | LOST ignored | Bad FUS | 3 | 3 | 4 | 36 | SW bug | κ=0 fused clinical; tests | 8 | Controlled |
| FMEA-007 | Audit seal | Mutable after seal | Legal integrity loss | 4 | 2 | 4 | 32 | DB bug | Immutability tests; chain | 8 | Controlled |
| FMEA-008 | Update | Malicious FW accepted | Device own | 5 | 2 | 4 | 40 | Weak verify | Secure boot+sig+anti-rollback | 8 | Controlled |
| FMEA-009 | HMI emergency | Accidental declare | Soft suppress wrong time | 2 | 3 | 2 | 12 | UI | Hold confirm; HF | 6 | Acceptable |
| FMEA-010 | HMI emergency | Cannot clear | Stuck suppress | 3 | 2 | 2 | 12 | Logic | Clear path; timer re-eval | 6 | Controlled |
| FMEA-011 | Speech | Mis-hear closing | Wrong phase | 3 | 3 | 3 | 27 | ASR | Caption; touch seal authority; conf threshold | 12 | Controlled |
| FMEA-012 | Plate ID | Wrong plate seated | Zone map wrong | 3 | 3 | 3 | 27 | Human | RFID+pins poka-yoke ready gate | 8 | Controlled |
| FMEA-013 | Liner | Absent liner | Custody gap | 2 | 3 | 2 | 12 | Process | Sense+amber; fail open physical | 8 | Acceptable |
| FMEA-014 | Power | Mid-case reboot swap | Evidence loss | 3 | 2 | 3 | 18 | Design | Hot-swap ride-through; NV | 8 | Controlled |
| FMEA-015 | Hosp ADT | Wrong encounter bind | Wrong context | 5 | 2 | 3 | 30 | HIS error | Human confirm; stale | 12 | Controlled |
| FMEA-016 | AI handover | False ALIGNED | Miss conflict | 4 | 3 | 4 | 48 | Model | Planted conflict tests; form fields mandatory | 16 | Tolerable+monitor |
| FMEA-017 | Cyber ransomware | DB encrypt | Record loss | 3 | 2 | 3 | 18 | Malware | Backups exports segment | 10 | Tolerable |
| FMEA-018 | SPD | Autoclave bay | Fleet down | 2 | 3 | 2 | 12 | Misuse | Labels HF SPD | 6 | Acceptable |
| FMEA-019 | EMC | False P0 storm | Distraction | 3 | 3 | 2 | 18 | ESU | 60601-1-2; filters | 10 | Tolerable |
| FMEA-020 | Config | Unsigned pack | Hostile protocol | 4 | 2 | 3 | 24 | Attack | Signature mandatory | 6 | Controlled |

*(Expand in living FMEA worksheet to full BOM-level lines.)*

---

# 5. FAULT TREE ANALYSES (SUMMARY)

## 5.1 FTA-01 — Hazardous false assurance leading to skipped manual count

```
TOP: Skipped/abbreviated manual count due to System trust
 OR
  ├─ System displayed legal count-like total
  │    OR─ AI product count
  │    OR─ UI calculator
  │    OR─ Export OBX count
  ├─ System displayed “safe to close”
  ├─ Green LEDs interpreted as count complete
  │    AND─ Inadequate training
  │    AND─ Ambiguous IFU
  └─ Social pressure + System calm home screen
```

**Cut set controls:** eliminate count-like displays (design exclusion); training+knowledge test; IFU; LED meaning limited to device health not count complete; HF validate misconception rate →0 serious.

## 5.2 FTA-02 — Undetected P0 device hazard

```
TOP: User unaware of moisture/freefall/battery critical
 AND
  ├─ Local detector fails OR path broken
  ├─ Hub suppress OR HMI silence applied illegally
  └─ Independent LED path fails
```

**Controls:** robust detectors; independent LED; silence rules; tests zero illegal suppress; residual IMU stuck mitigated by mechanical design.

## 5.3 FTA-03 — Integrity failure of sealed case

```
TOP: Sealed case evidence altered undetected
 OR
  ├─ DB update after seal succeeds without amend
  ├─ Hash chain not verified on export
  ├─ Signing keys compromised
  └─ Export resign malicious
```

**Controls:** immutability; verify on export; TPM keys; dual control update signing; pen tests.

## 5.4 FTA-04 — RSI process gap without human awareness (advisory miss)

```
TOP: Closing proceeds with unattested count process and no warning
 AND
  ├─ HUM count attest missing
  ├─ Drift/closing warning not raised OR not perceived
  └─ Charge override without reason not required
```

**Controls:** closing window elevated checklist; seal block; override audit; HF open items.

---

# 6. RISK CONTROL OPTIONS APPLIED (ISO 14971 HIERARCHY)

| Preference | Examples in ORSP |
|------------|------------------|
| 1 Inherent safety by design | No physical lockout; no count engine exists; fail open care; LiFePO₄ preference; dual IR |
| 2 Protective measures | Supervisor; sig/verify; seal immutability; P0 path; IP seals; isolation PSU |
| 3 Information for safety | IFU disclaimers; watermarks; degraded strip; MR Unsafe; SPD labels; training |

All controls verified per ORSP-VER-001; effectiveness linked in RTM.

---

# 7. RESIDUAL RISK SUMMARY

| Residual theme | Level | Acceptability rationale |
|----------------|-------|-------------------------|
| User still may ignore training and skip counts | Y | Sociotechnical residual; mitigated ALAP; benefit of evidence/audit; PMS monitor incidents |
| RFID multipath ghosts | G/Y | Physics; multi-modal caps |
| IMU freefall miss if failed + no drop | Y | Mechanical retention residual |
| EHR wrong data with hurried confirm | Y | Human confirm residual |
| Zero-day cyber | Y | Segment+response; industry residual |
| NLG subtle bias language | G/Y | Filters+human edit seal |
| Alert under-sensitivity rare drifts | Y | Calibration PMS |

**No Red residual without CCB exception allowed for release.**

---

# 8. BENEFIT-RISK ANALYSIS

## 8.1 Benefits (intended)

1. Earlier visibility of process gaps (timeout order, closing attestations).  
2. Multi-modal disposal/tray **evidence** supporting discrepancy investigations.  
3. Structured handover validation reducing communication loss.  
4. Emergency-mode cognitive load reduction without hiding device hazards.  
5. Tamper-evident audit timeline for QI/M&M.  
6. Degraded-mode transparency vs silent sensor death.  

## 8.2 Risks (residual)

As Section 7 — primarily use-error false assurance and socio-technical count skipping; technical residuals multipath/EMC/cyber industry-class.

## 8.3 Benefit-risk conclusion (design intent)

For intended use as **adjunct advisory/evidence platform** with explicit non-replacement of manual counts, **benefits outweigh residual risks** when:

- All Red risks controlled to Yellow/Green  
- HF summative passes knowledge probe on non-counting  
- NOCOUNT verification gate green  
- PMS actively monitors count-skip near misses and false assurance complaints  

If marketing claims drift toward autonomous count-of-record, benefit-risk **must be reopened** (SYS-020).

---

# 9. PRODUCTION & POST-PRODUCTION RISK (OUTLINE)

| Phase | Activities |
|-------|------------|
| Production | Process FMEA seals/potting/cal; DHR; sampling IP |
| Distribution | Packaging validation; cold chain battery |
| Install | IQ electrical leakage; pairing security |
| Use PMS | Complaint coding HS-*; cyber vulns; HF feedback |
| Servicing | Cal expiry; FRU counterfeit controls |
| Decommission | Erase residual HS-33 |

---

# 10. RISK MANAGEMENT MATRIX TRACE (REQUIREMENTS)

| Control theme | Example SRS |
|---------------|-------------|
| No legal counting | FNC-003, AI-001, REG-030, SYS-020 |
| Fail open care | SAF-002, FNC-068, HWR-050 |
| Fail closed integrity | SAF-003, CYB-023, AUD-026 |
| P0 hazards | FNC-051/052, AI-016, SAF-007 |
| Sync safety | FNC-080, NFR-010/011 |
| HF misconception | HFE-009/010/017/034, SAF-012 |
| Cyber spoof/replay | CYB-002/007 |
| Seal integrity | FNC-039, AUD-001/007 |
| EMC/electrical | SAF-004/005, NFR-018, PWR-014 |
| Biocompatibility/infection | HWR-014/015, SAF-013/014 |
| Emergency re-entry | FNC-034 |
| Handover | FNC-064/065 |
| Training mode | FNC-025 |

---

# 11. RISK REVIEW & CCB TRIGGERS

Re-open analysis when:

- New AI model class or unlock continuous learning  
- ICD MAJOR change on evidence  
- Serious use error in field  
- Claim/labeling change toward counting  
- Critical cyber incident  
- New clinical specialty workflow pack  

---

# 12. OVERALL RESIDUAL RISK ACCEPTABILITY STATEMENT

The Risk Management Team concludes that, provided verification gates in ORSP-VER-001 are met and information for safety is implemented, **overall residual risk is acceptable relative to anticipated benefits** for the defined intended use.

---

# 13. TOOLS & RECORDS

| Record | Location intent |
|--------|-----------------|
| Full FMEA workbook | QMS PLM |
| HF use-error analysis | UEF |
| Cyber risk register | CYBER + this file link |
| Complaint trend HS tags | PMS DB |
| Benefit-risk memo | RA submission |

---

# 14. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Risk Management Chair | | |
| Clinical Safety Officer | | |
| Nursing Advisor | | |
| Systems Engineering | | |
| Cybersecurity | | |
| HFE | | |
| Quality | | |
| Regulatory Affairs | | |
| Executive Management (overall residual) | | |

---

*End of ORSP-RISK-001 Rev A — ISO 14971 Risk Management File (Core)*  
*FMEA + FTA + benefit-risk • Living document • Traced to SRS*
