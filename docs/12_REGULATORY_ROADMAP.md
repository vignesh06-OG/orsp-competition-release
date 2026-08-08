# OPERATING ROOM SAFETY PLATFORM
## REGULATORY ROADMAP & SUBMISSION STRATEGY
### Multi-Market Design History Alignment

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-REG-001 |
| **Title** | Regulatory Roadmap (FDA 510(k), EU MDR, IEC 60601, IEC 62304, IEC 62366, ISO 13485, ISO 14971, IEC 81001) |
| **Revision** | A |
| **Status** | Released for Design Control / RA Planning |
| **Upstream** | ORSP-SRS-001; ORSP-RISK-001; ORSP-VER-001; full architecture set 01–11 |
| **Scope** | Classification rationale, standards pathway, DHF/DMR mapping, submission strategy, PMS |
| **Exclusions** | Country-specific final legal opinions (counsel); completed test reports; actual submission dossier files |
| **Disclaimer** | Classification and predicate strategy are **Regulatory Affairs decisions**. This document provides engineering-aligned **planning rationale** consistent with non-count advisory intended use. |

---

# 1. INTENDED USE / INDICATIONS (PLANNING TEXT)

## 1.1 Intended use (draft for RA refinement)

The OR Safety Platform is intended to assist perioperative personnel by:

- Capturing multi-modal **evidence** of activity on instrument staging surfaces and through a controlled waste disposal pathway;  
- Providing **workflow monitoring and protocol-process advisories**;  
- Supporting **handover structure**, **emergency workflow adaptation of advisories**, and **audit timeline reconstruction**;  
- Presenting device health and degraded sensing status.

## 1.2 Explicit non-indications / limitations

- Not a sole surgical sponge/instrument **count-of-record** device.  
- Does not replace manual count procedures required by clinical standards/hospital policy.  
- Does not diagnose retained surgical items inside the body as an imaging device.  
- Does not authorize surgical cavity closure.  
- Does not control surgical energy devices or life-support equipment.

## 1.3 Intended users / environment

Circulating RNs, scrub persons (peripheral), charge nurses, biomed, SPD (reprocessing modules), QI. Environment: hospital operating rooms.

---

# 2. CLASSIFICATION RATIONALE

## 2.1 FDA (United States) — planning posture

| Topic | Planning position |
|-------|-------------------|
| **Pathway** | **510(k)** traditional or special if guidance allows — *pending predicate analysis* |
| **Device type themes** | Software-bearing medical electrical system accessory for perioperative process assistance; possible product codes adjacent to surgical sponge counting accessories / OR information systems — **RA to lock product code** |
| **Software** | Software as Medical Device functions for advisory analytics + firmware in ME system |
| **Level of concern / documentation** | Align to FDA guidance for device software functions + cybersecurity premarket |
| **AI/ML** | Locked models default; predetermined change control plan (PCCP) only if adaptive features marketed |
| **Clinical data** | Bench + HF summative + possibly silent observational / human factors; clinical study if residual risk/claims require |

### 2.1.1 Predicate strategy themes (illustrative, not final)

- OR RFID sponge management accessories (with careful **claim differentiation**: evidence/adjunct vs count authority)  
- Surgical workflow / checklist support software  
- ME system data management consoles  

**Differentiation claim discipline:** Do **not** claim superior autonomous count accuracy as primary; claim process visibility, multi-modal evidence, audit integrity, handover support.

### 2.1.2 Special 510(k) / De Novo contingency

- If no suitable predicate for combined multi-modal + AI advisory scope → De Novo consideration.  
- RA gate before Phase C verification freeze.

## 2.2 EU MDR 2017/745 — planning posture

| Topic | Planning position |
|-------|-------------------|
| **Rule** | Likely **Class IIa** (active device for diagnosis/monitoring of physiological processes is not primary; software influencing clinical decisions may be IIa under Rule 11) — **confirm with Rule 11 analysis** |
| **Rule 11 software** | Advisory software providing information for clinical decision support often Class IIa; higher if critical decisions without possibility of human check — our human-in-loop + non-count doctrine supports IIa argument not III |
| **Notified Body** | Required for IIa+ |
| **GSPR** | Annex I checklist traced to SRS/VER |
| **Clinical evaluation** | CER per MEDDEV/MDCG; equivalence carefully argued |
| **UDI** | EUDAMED registration |
| **Person Responsible for Regulatory Compliance** | Appoint |

## 2.3 Other markets (outline)

| Market | Notes |
|--------|-------|
| Canada | License per class; MDSAP attractive |
| UK | UKCA transition awareness |
| Australia | TGA |
| Japan | PMDA; language packs |
| India (local ops) | CDSCO pathway if marketed |

MDSAP audit strategy recommended for multi-market QMS efficiency.

---

# 3. QMS & STANDARDS ROADMAP

## 3.1 Core standards matrix

| Standard | Role | ORSP artifacts |
|----------|------|----------------|
| **ISO 13485** | QMS | Procedures; DHF; DMR; DHR; CAPA; PMS |
| **ISO 14971** | Risk | ORSP-RISK-001 + full worksheets |
| **IEC 62304** | Software lifecycle | ORSP-SW-ARCH-001; software plan; SOUP; problem resolution |
| **IEC 62366-1** | Usability | UEF; ORSP-UX-WF-001; VER HF |
| **IEC 60601-1** | Basic safety ME | Type test; safety dossier |
| **IEC 60601-1-2** | EMC | EMC test reports |
| **IEC 60601-1-6** | Usability collateral ME | Align with 62366 |
| **IEC 81001-5-1** | Health software cyber | ORSP-CYBER-001; secure lifecycle |
| **ISO 10993-1** | Biocompatibility | Material eval |
| **IEC 60529** | IP | IP test |
| **ISO 15223-1** | Symbols | Labels |
| **ISO 20417** | Information manufacturer | IFU set |
| **HL7 FHIR / v2** | Interop | ICD HOSP; not a conformity standard alone |
| **AAMI TIR57** | Cyber risk | Informative with 81001-5-1 |
| **UN38.3** | Battery transport | Certs |

## 3.2 Standards timeline (program phases)

```
Phase A Concept & design inputs     [SRS, RISK draft, intended use freeze]
Phase B Architecture freeze         [HW/AI/UX/SF/SW/ICD/DB/CYBER]
Phase C Detailed design & V&V       [VER execution, 60601 labs, HF summative]
Phase D Design transfer             [DMR, process val, suppliers]
Phase E Submission & audit          [510(k)/MDR TB]
Phase F Launch & PMS                [PMCF/PMS plans live]
```

---

# 4. SOFTWARE DOCUMENTATION LEVEL (FDA) / 62304 CLASS

| Element | Planning documentation depth |
|---------|------------------------------|
| Hazard analysis linkage | Full to RISK |
| Architecture | ORSP-SW-ARCH-001 |
| Requirements | SRS + software requirements derived |
| Detailed design | Subordinate DDS per SWI |
| Unit/integration/system test | VER protocols |
| Traceability | RTM |
| SOUP | Inventory + anomalies |
| Cyber | CYBER + SBOM + threat model |
| Unresolved anomalies | List at release |

62304 safety classes per SW-ARCH intent; finalize in software safety classification report.

---

# 5. AI/ML REGULATORY STRATEGY

| Topic | Position |
|-------|----------|
| Model type | Locked ensemble at release |
| PCCP | Only if hospital-site calibration of thresholds marketed as adaptive |
| Transparency | Model cards; limitations; non-count doctrine |
| Bias/language | Multilingual parity before claim (G14) |
| Change control | Any model swap = software change impact + possibly new 510(k)/NB assessment |
| Real-world performance | PMS metrics: false HIGH, nuisance alerts, use errors |

---

# 6. CYBERSECURITY REGULATORY STRATEGY

| Deliverable | Content |
|-------------|---------|
| Security risk management | Linked RISK + CYBER STRIDE |
| Architecture views | ORSP-CYBER-001 |
| SBOM | Each release |
| Update process | Secure boot/OTA described |
| Labeling | Cyber residual, update expectations |
| Postmarket | Vulnerability intake & bulletins |
| FDA cyber guidance checklist | Map controls |

---

# 7. CLINICAL / PERFORMANCE EVIDENCE STRATEGY

## 7.1 Nonclinical

- Bench fusion golden suites (VM-*)  
- Electrical/EMC/IP/env/battery  
- Software verification including NOCOUNT gate  
- Cyber testing + pen test  

## 7.2 Human factors

- Summative validation critical tasks (VER §9)  
- Knowledge probe: does not replace manual count  

## 7.3 Clinical

| Option | When |
|--------|------|
| Literature + bench + HF | If claims modest adjunct |
| Silent observational multi-site | Nuisance, coverage, workflow time |
| Prospective usability-in-use | If NB/FDA request |
| Avoid superiority count RCT | Unless claims change |

PMCF under MDR if CE marked.

---

# 8. TESTING PATHWAY (CONFORMITY)

```
Design verification (VER-001)
    ├─ Manufacturer lab (fusion, SW, cyber unit)
    ├─ Accredited 60601-1 / 1-2
    ├─ IP / env / package
    ├─ Biocompatibility labs
    ├─ Battery UN38.3
    ├─ HF summative lab
    └─ Pen test third party
Design validation
    ├─ Simulated OR
    └─ Limited clinical observational
Manufacturing process validation
Install IQ/OQ/PQ hospital
```

---

# 9. DHF MAPPING (DESIGN HISTORY FILE)

| DHF element | ORSP document / record |
|-------------|------------------------|
| Design plan | Program quality plan (QMS) |
| Design inputs | **ORSP-SRS-001**; intended use; standards list |
| Design outputs | HW-ARCH, AI-ARCH, UX, SF, ICD, SW-ARCH, DB, CYBER, drawings, code (controlled), IFU drafts |
| Design review records | Phase A–D minutes |
| Risk management | **ORSP-RISK-001** + worksheets |
| Verification | **ORSP-VER-001** + protocols + reports + RTM |
| Validation | HF reports; clinical eval; simulated use |
| Design transfer | Transfer checklist; DMR pointer |
| Software lifecycle | 62304 plan; SW-ARCH; SOUP; anomaly list |
| Usability eng file | UX-WF + HF protocols/results |
| Cybersecurity file | CYBER-001 + test + SBOM |
| Labeling | IFU, marks, UDI |
| Change history | CCB logs |

### 9.1 Architecture set index (DHF outputs)

| Doc ID | Title |
|--------|-------|
| ORSP-HW-ARCH-001 | Hardware architecture |
| ORSP-AI-ARCH-001 | Intelligence layer |
| ORSP-UX-WF-001 | Nurse workflow UX spec |
| ORSP-SF-001 | Sensor fusion & events |
| ORSP-SRS-001 | System requirements |
| ORSP-ICD-001 | Interface control |
| ORSP-SW-ARCH-001 | Software architecture |
| ORSP-DB-001 | Database architecture |
| ORSP-CYBER-001 | Cybersecurity architecture |
| ORSP-VER-001 | Verification strategy |
| ORSP-RISK-001 | Risk management file core |
| ORSP-REG-001 | This regulatory roadmap |

---

# 10. DMR MAPPING (DEVICE MASTER RECORD)

| DMR element | Content pointer |
|-------------|-----------------|
| Device specs | SRS subset + drawings + BOM |
| Production process | Work instructions; potting; cal fixtures |
| QA procedures | HIPT; AQL IP; release criteria |
| Packaging/labeling | Artwork; UDI; IFU version matrix |
| Installation | Install guide; IQ forms |
| Service | Service manual; FRU list; cal intervals |
| Software release package | Version set; SBOM; checksums; update package |
| Config packs | Protocol pack signing authority |
| BOM / AVL | Approved vendors |
| Traceability | Serial/UDI genealogy |

DHR per unit: serials, cal results, SW loaded versions, final BIST, release sign.

---

# 11. SUBMISSION STRATEGY

## 11.1 FDA 510(k) outline (sections mapping)

| 510(k) theme | ORSP evidence |
|--------------|---------------|
| Cover / indications | REG intended use |
| Predicate comparison | RA table claims vs predicate |
| Substantial equivalence | Tech characteristics + performance |
| Software documentation | 62304 + FDA software level package |
| Cybersecurity | CYBER + SBOM + updates |
| EMC/electrical | 60601 reports |
| Biocompatibility | 10993 |
| Sterilization/reprocessing | IFU + val |
| Human factors | Summative report |
| Performance bench | Fusion/AI/sensor |
| Labeling | IFU |
| Risk | 14971 summary |

**Pre-Sub (Q-Sub)** recommended on: classification/product code, predicate, AI claims boundaries, clinical data necessity, cyber.

## 11.2 EU MDR Technical Documentation (Annex II/III map)

| Annex theme | ORSP |
|-------------|------|
| Device description | ARCH + SRS |
| Manufacturing | DMR |
| GSPR checklist | Trace to SRS/VER |
| Benefit-risk | RISK-001 §8 |
| Risk management | RISK-001 |
| Product verification/validation | VER reports |
| Clinical evaluation | CER |
| PMS/PMCF plans | §13 |
| Labeling | IFU |
| SSCP (if IIa implantable N/A; for IIa software per guidance) | RA |

Notified Body selection early; structured dialogue on Rule 11.

## 11.3 Submission sequencing recommendation

1. QMS ISO 13485 certification (if not already)  
2. Freeze intended use + SRS Rev A/B  
3. FDA Pre-Sub  
4. Complete 60601 + HF + core VER  
5. 510(k) file  
6. Parallel MDR TD + NB application  
7. MDSAP if multi-market  

---

# 12. LABELING STRATEGY

Mandatory themes:

- Indications & limitations (not count-of-record)  
- Warnings: manual count remains required  
- Degraded mode meaning  
- MR Unsafe (default)  
- IP ratings; electrical ratings  
- Cyber update expectations  
- Reprocessing IFU for S1  
- Contraindications: do not use as sole RSI detector  

Languages per market; controlled translations.

---

# 13. POST-MARKET SURVEILLANCE

## 13.1 PMS plan elements

| Input | Use |
|-------|-----|
| Complaints / MDRs / vigilance | CAPA; RISK update |
| Service logs / HLT fleet | Reliability |
| Cyber vulns | Bulletins; patches |
| HF feedback / near misses | UX change |
| Nuisance alert rates | Threshold tuning under control |
| Seal/export failures | Integrity PMS |
| Count-skip association reports | **Critical** doctrine monitor |

## 13.2 PMCF (MDR)

Observational metrics: workflow time, open-item closure, handover completeness, user trust survey (with caution), adverse event context — **not** staff punitive scoring.

## 13.3 FDA postmarket

- Medical device reporting  
- Cyber coordination  
- Recall/field corrective action procedures  
- Periodic risk file review  

## 13.4 PMS metrics dashboard (examples)

| Metric | Threshold action |
|--------|------------------|
| Complaint: “thought it counted for me” | Immediate labeling/training CAPA |
| False HIGH fusion field rate | Engineering review |
| P0 suppress incident | S1 investigation |
| Critical CVE open >SLA | Escalation |
| Seal chain verify fail | Ship stop assess |

---

# 14. CHANGE CONTROL & REGULATORY IMPACT

| Change type | Likely regulatory impact |
|-------------|--------------------------|
| Cosmetic HMI non-critical | Letter to file |
| Fusion_policy weights within envelope | Letter + VER subset |
| New AI endpoint claim | Filing / NB assess |
| Enable legal counting | **New intended use — major submission** |
| Wireless stack major | Cyber + EMC retest ± filing |
| Material patient-contact | Bio + filing assess |
| New hospital integration only | Letter if no new claims |

SYS-020 enforced culturally and in QMS.

---

# 15. ECONOMIC OPERATOR / UDI / REGISTRATION

| Item | Action |
|------|--------|
| UDI-DI issuance | Issuing agency account |
| GUDID / EUDAMED | Registration workflow |
| Authorized representative EU | Appoint if needed |
| Importer/distributor agreements | Quality agreements |
| Device listing FDA | Post-clearance |

---

# 16. REGULATORY RISK REGISTER (PROGRAM)

| Risk | Mitigation |
|------|------------|
| Predicate mismatch → De Novo delay | Early Pre-Sub |
| Rule 11 Class III argument | Human-in-loop evidence; claim discipline |
| AI scrutiny | Locked models; strong HF; NOCOUNT |
| Cyber refuse | 81001-5-1 complete file |
| EMC fail RFID | Pre-scans; power profiles |
| Claim creep marketing | RA approval gate on all claims |

---

# 17. DELIVERABLE CHECKLIST TOWARDS FIRST SUBMISSION

- [ ] Intended use locked  
- [ ] SRS baseline approved  
- [ ] RISK overall residual signed  
- [ ] 62304 classes approved  
- [ ] 60601-1/-1-2 reports  
- [ ] IP/env/battery/bio  
- [ ] HF summative pass  
- [ ] Software VER + NOCOUNT gate  
- [ ] Cyber pen + SBOM  
- [ ] IFU/labels  
- [ ] CER / clinical evidence package  
- [ ] DHF index complete  
- [ ] DMR draft transfer-ready  
- [ ] Q-Sub minutes incorporated  
- [ ] PMS/PMCF plans  

---

# 18. TRACEABILITY: REGULATORY THEMES → ENGINEERING DOCS

| Theme | Documents |
|-------|-----------|
| Requirements | SRS-001 |
| Risk | RISK-001 |
| Verification | VER-001 |
| Software | SW-ARCH, ICD, DB |
| Cyber | CYBER-001 |
| Usability | UX-WF-001 |
| Sensing safety | SF-001, HW-ARCH |
| AI limits | AI-ARCH-001 |
| Interfaces hospital | ICD HOSP |

---

# 19. APPROVAL & GOVERNANCE

Regulatory Affairs owns external filings. Engineering owns design control evidence. Quality owns QMS integrity. Clinical owns clinical evaluation input. Executive owns go/no-go commercial claims.

---

# 20. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Head of Regulatory Affairs | | |
| Quality Management Representative | | |
| VP Engineering | | |
| Clinical / Medical Officer | | |
| Cybersecurity Lead | | |
| Risk Management Chair | | |

---

# 21. REVISION PLAN

| Rev | Trigger |
|-----|---------|
| B | Post FDA Pre-Sub outcomes |
| C | Classification lock + predicate final |
| D | Submission dossier freeze |

---

*End of ORSP-REG-001 Rev A — Regulatory Roadmap*  
*FDA 510(k) • EU MDR • IEC 60601/62304/62366 • ISO 13485/14971 • IEC 81001 • DHF/DMR/PMS*
