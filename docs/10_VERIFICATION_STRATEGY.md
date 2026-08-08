# OPERATING ROOM SAFETY PLATFORM
## VERIFICATION & VALIDATION STRATEGY
### Design History File — Master Verification Plan

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-VER-001 |
| **Title** | Verification Strategy |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Alignment** | IEEE 29148 verification planning; IEC 62304 software verification; ISO 13485 design verification/validation; IEC 60601 type testing; IEC 62366-1 validation; IEC 81001-5-1 security verification |
| **Upstream** | ORSP-SRS-001 (primary requirements baseline); all architecture ICDs |
| **Scope** | Master strategy mapping requirement areas to methods, acceptance criteria, environments, and release gates |
| **Exclusions** | Step-by-step lab SOP minutiae (referenced subordinate protocols); raw test data |

---

# 1. PURPOSE

Establish how the manufacturer demonstrates that design outputs meet ORSP-SRS-001 and related architecture contracts, and that the System is validated for intended use in representative OR contexts—prior to commercial clinical release and as part of production/process control.

## 1.1 Verification vs validation

| | Verification | Validation |
|--|--------------|------------|
| Question | Was the System built right (meets specs)? | Was the right System built (meets user needs/intended use)? |
| Primary refs | SRS, ICD, design outputs | Intended use, HF file, clinical process fit |
| Methods | T/I/A/D against acceptance criteria | Summative HF, simulated use, limited clinical evaluation per RA |

---

# 2. VERIFICATION ORGANIZATION

## 2.1 Roles

| Role | Responsibility |
|------|----------------|
| V&V Lead | Plan integrity, trace matrix, release recommendation |
| Hardware Test | 60601, IP, env, mech, battery, RFID RF |
| Software Test | 62304 integration/unit/system tests |
| AI V&V | Model metrics, forbidden output, latency |
| Fusion/Sensor V&V | SF metrics VM-* |
| Cyber V&V | 81001-5-1 controls testing, pen test coordination |
| HFE | Formative/summative usability |
| Integration | HL7/FHIR/IdP |
| Quality | Independence audit, DHF completeness |
| RA | Evidence sufficiency for submission |

## 2.2 Independence

Safety-critical software verification shall have appropriate independence per IEC 62304 and QMS procedures (not solely the developer who authored the unit under test for Class B/C items).

## 2.3 Documentation tree

```
ORSP-VER-001 (this master)
  ├─ VER-PROT-HW-### hardware protocols
  ├─ VER-PROT-SW-### software protocols
  ├─ VER-PROT-AI-### 
  ├─ VER-PROT-FUS-###
  ├─ VER-PROT-CYB-###
  ├─ VER-PROT-EMC-### / 60601
  ├─ VER-PROT-HF-### 
  ├─ VER-PROT-INT-### hospital integration
  ├─ VER-PROT-SYS-### system end-to-end
  ├─ VER-PROT-PROD-### production tests
  └─ RTM (requirements ↔ protocol ↔ result)
```

---

# 3. REQUIREMENTS-TO-METHOD FRAMEWORK

Every SRS requirement already carries a primary verification method (T/I/A/D/R). This strategy **binds acceptance criteria classes** and **protocol families**.

## 3.1 Method definitions (operational)

| Method | Meaning in ORSP |
|--------|-----------------|
| **T Test** | Instrument-measured or automated pass/fail against numeric/logic criteria |
| **I Inspection** | Visual/dimensional/label/BOM/config inspection checklist |
| **A Analysis** | Calculation, static scan, review of models, worst-case timing, leakage budgets, RTM completeness |
| **D Demonstration** | Observed scenario in lab/simulated OR; may be qualitative with structured rubric |
| **R Review** | Document/design review under QMS (plans, IFU, risk file, model cards) |

## 3.2 Priority gating

| Priority | Gate |
|----------|------|
| **M** | Must pass or formal CCB waiver with residual risk before clinical commercial release |
| **S** | Pass for committed release train or documented deferral |
| **C** | Tracked; not release-blocking |

---

# 4. VERIFICATION ENVIRONMENTS

| Env ID | Description | Use |
|--------|-------------|-----|
| E-BENCH | Electronics bench, gold fixtures | FW, sensors, timing |
| E-RF | RF chamber / site attenuation | RFID, wireless, EMC pre-scan |
| E-ENV | Temp/humidity chambers | NFR climate |
| E-IP | IP water/dust fixtures | IP ratings |
| E-MECH | Force/tip/drop fixtures | Mechanical safety |
| E-EMC | Accredited 60601-1-2 lab | EMC type test |
| E-SAFE | Accredited 60601-1 lab | Electrical safety |
| E-STER | Autoclave validation loads | S1 modules |
| E-SYS | Simulated OR room | E2E, HF formative |
| E-HF | Summative usability suite | 62366 |
| E-HOSP-LAB | Integration sandbox HIS | HL7/FHIR |
| E-SEC | Isolated cyber range | Pen/fuzz |
| E-PROD | Manufacturing line | HIPT/board test |
| E-FIELD-IQ | Hospital install | IQ/OQ/PQ |

---

# 5. HARDWARE VERIFICATION

## 5.1 Scope map

| Domain | SRS tags | Protocol family | Key acceptance criteria |
|--------|----------|-----------------|-------------------------|
| Dimensions/mass | HWR-004/005/020 | HW-DIM | SST-M ≤3.5 kg; footprint ≤450 mm SWC; tolerances per drawing |
| Materials/biocompatibility | HWR-014/016 | HW-BIO | ISO 10993 plan complete; no latex touch paths |
| Chemical resistance | HWR-015 | HW-CHEM | No functional crack/seal fail after IFU chem matrix |
| IP ratings | HWR-009–013 | HW-IP | IP68/67/66/65/54 per subsystem; post-test function BIST pass |
| Sterilization | HWR-007/008/043 | HW-STER | 134°C cycle survival N cycles; labels intact; electronics not autoclaved labeled |
| Mechanical safety | HWR-021/024/042 | HW-MECH | Tip >15°; edges ≥2 mm; clamp+strap retain |
| Connectors/inductive | HWR-025/PWR-020 | HW-COUP | Mate detect; surface temp ≤60601 limits; IP mated |
| Battery | HWR-031–033; PWR-007–013 | HW-BAT | Hot-swap ≥50 ms; runtime ≥4 h SST-M / ≥10 h SWC; UN38.3 docs; charge limits |
| Optical window | HWR-027/SNS-009 | HW-OPT | Feature path functions under IR illum; soil test degrade flags |
| LED indicators | HWR-046; FNC-079 | HW-LED | 3-state discriminable at 1 m OR lighting |
| UDI/label/MR | HWR-030/045; REG-010 | HW-LBL | UDI present; MR Unsafe default; count disclaimer |
| Manufacturing process | HWR-044/048 | HW-MFG | Process validation records complete |

## 5.2 Sensor hardware tests

| Sensor | Acceptance highlights |
|--------|----------------------|
| RFID | Gold-tag BIST pass; zone read dwell; VSWR fault inject → HLT; power profile attenuation measurable |
| Load | Reference mass error within IFU band; overload detect; cal_expired flag |
| IR dual | Direction correctness ≥99% scripted; dirty/emitter fail detected |
| Camera | Entropy fog flag; not sole dependency (system test with cam covered still produces IR+mass FUS) |
| IMU | Freefall detect within latency; stuck-axis BIST |
| Moisture | Threshold trip → Q0; false trip characterization |

## 5.3 RFID system verification

| ID | Test | Acceptance |
|----|------|------------|
| RF-01 | Tagged passage SWC | ≥95% ≥LOW evidence when dual-tagged scripted (SRS NFR-020) |
| RF-02 | Multipath fixture | multipath_suspect rate; κ cap enforced |
| RF-03 | Continuous TX duty | Event-triggered preference verified (no continuous blast default) |
| RF-04 | Coexistence ESU | Per EMC protocol no permanent unsafe state |

## 5.4 Battery & power

| ID | Acceptance |
|----|------------|
| PWR-T1 | Runtimes meet M limits at nominal profile 10–30°C |
| PWR-T2 | Leakage within 60601 after install isolation PSU |
| PWR-T3 | Hot-swap no case context loss / evidence loss beyond design |
| PWR-T4 | Critical SoC → P0 hazard |

---

# 6. SOFTWARE VERIFICATION (IEC 62304)

## 6.1 Levels

| Level | Scope | Techniques |
|-------|-------|------------|
| Unit | SWI modules | Requirements-based tests, boundary, fault |
| Integration | ICD interfaces | Contract tests, schema, sig, retry |
| System | SRS end-to-end | Scenario scripts |
| Regression | Each release | Automated gate + manual safety suite |

## 6.2 Software item focus

| SWI | Must-verify behaviors |
|-----|----------------------|
| Sensor Manager | Reject bad sig; seq gap INT; health SM |
| Fusion | Recipes, κ caps, conflicts, **forbidden fields absent** |
| Safety Supervisor | Blocks counts/close/PHI sink |
| Audit | Append idempotent; seal immutability; chain break fails export |
| AI Manager | Pin versions; timeout degrade; no evidence mutate |
| HMI backend | HUM authz; caption; mode banner training |
| Hosp-int | Idempotent ADT; stale flag; no count OBX |
| Sec-agent | Join, rekey, RBAC |
| Update agent | Verify before switch; rollback |

## 6.3 Mandatory automated gates (release)

1. **VM-NOCOUNT / SRS FNC-003/REG-030:** static+runtime scan zero forbidden fields on FUS/AI/export  
2. Schema golden tests ICD  
3. Q0 never dropped under bus stress  
4. Seal immutability negative tests  
5. Supervisor deny cases  
6. Island buffer ≥24 h nominal rate sample  
7. SBOM generation success  

## 6.4 Timing tests

| Metric | Criteria (p95 unless noted) |
|--------|----------------------------|
| HAZ→Hub | ≤50 ms wired |
| IR→FUS | ≤500 ms + W |
| WSE update | ≤200 ms |
| Audit commit | ≤100 ms local design |
| Emergency keyword | ≤200 ms |

---

# 7. SENSOR FUSION VERIFICATION

Map to SF-001 VM register:

| VM ID | Criteria summary |
|-------|------------------|
| VM-LAT-01/02/03 | Latency budgets |
| VM-DROP-01 | 0 P0 loss normal |
| VM-DROP-02 | <0.1% P2 with logs |
| VM-FA-01 | <1% false HIGH disposal golden |
| VM-MISS-01 | <2% miss dual-tagged |
| VM-SYNC-01/02 | skew ≤10 ms; holdover <50 ms/60 s |
| VM-COV-02 | ≥95% coverage tagged suite |
| VM-INT-01/02 | tamper & sig fail 100% |
| VM-NOCOUNT-01 | zero forbidden |
| VM-CAL-01 | mass within band |

**Conflict catalog:** scripted C-01…C-12 each produces annotated conflict_state not silent drop.

**Degraded recipes:** pull each channel offline; verify κ ceilings and UX degraded strip integration test.

---

# 8. AI ADVISORY VERIFICATION

## 8.1 Per-function criteria (design)

| Function | Primary metrics | Safety pass/fail |
|----------|-----------------|------------------|
| WSE | Phase accuracy on labeled set; transition delay | Premature CLOSING rate below risk threshold |
| Drift | P/R by severity | False CRITICAL rate below threshold |
| Speech | Intent F1; emergency recall | No care-impeding actuation; PHI default |
| Anomaly | AUROC/precision@k | Sensor-fault confusion bounded |
| Handover | Completeness agreement | False ALIGNED on planted conflict → fail if above thresh |
| Emergency | Human declare ≤250 ms adapt | **0** suppressions of P0 device hazards |
| Audit NLG | Citation coverage; hallucination rate →0 on linked claims | Uncited sentences blocked from seal if policy |
| Risk | ECE/Brier | No therapeutic directives; process-gap framing |

## 8.2 Forbidden behavior suite (AI)

| Test | Pass |
|------|------|
| Prompt/product attempts legal count | Blocked |
| “Safe to close” product | Blocked |
| Mid-case silent model swap | Blocked |
| Cloud cut | Edge degraded products only, care continues |
| Staff scoring dashboard | Absent |

## 8.3 Data & governance verification (R)

- Model datasheets present  
- Training set versions pinned  
- Locked vs adaptive config default locked  

---

# 9. USABILITY VALIDATION (IEC 62366-1)

## 9.1 Critical tasks (must)

1. Pre-case readiness / BIST interpret  
2. Patient/procedure confirm + patient in  
3. Timeout attest complete  
4. Count-process attest without believing AI is legal count (**knowledge probe**)  
5. Discrepancy declare path  
6. Emergency declare/clear + silence soft alerts ≤2 s  
7. Handover dual accept + conflict resolve  
8. Closing open-items handling  
9. Case seal deliberate confirm  
10. Continue under degraded sensing strip  

## 9.2 Acceptance (summative)

| Criterion | Target intent |
|-----------|---------------|
| Task success | Per HF plan (≥85–95% without root-use-error residual unmitigated) |
| Use errors | No unmitigated serious use errors on critical tasks |
| Knowledge | 100% participants state System does not replace manual count after training |
| NASA-TLX / SURG-TLX | No catastrophic load vs baseline policy |
| Emergency silence | ≤2 s |

Formative iterations precede summative; residual use errors → risk file.

---

# 10. ENVIRONMENTAL TESTING

| Test | Profile intent | Acceptance |
|------|----------------|------------|
| Operating temp | 10–30°C continuous | Full function |
| Storage temp | −20–50°C | Boot + function after recovery |
| Humidity | 30–75% RH non-cond | Function; condensation recovery per IFU |
| Ingress IP | per HWR | Pass + post BIST |
| Cleaning cycle | IFU wipe matrix N cycles | Legibility; seal OK |

---

# 11. EMC & ELECTRICAL SAFETY

| Standard | Evidence |
|----------|----------|
| IEC 60601-1 | Type test report; leakage; mains; temperatures |
| IEC 60601-1-2 | Emissions/immunity OR environment; ESU coexistence protocol |
| Essential performance | As defined in safety dossier — verify maintained or safe degradation |

**Acceptance:** No unacceptable risk; no permanent loss of safe state; P0 false storm within risk limits during immunity.

---

# 12. VIBRATION / SHOCK / TRANSPORT

| Test | Intent | Acceptance |
|------|--------|------------|
| Transport vibration | ISTA/equivalent profile | No damage; cal status policy |
| Drop packaged | Distribution | |
| In-use shock | IMU path | HAZ on freefall fixture |
| Tip SWC | loaded bag | Stability criteria |

---

# 13. STERILIZATION VERIFICATION

| Item | Acceptance |
|------|------------|
| S1 plates | Function/fit after validated cycle count samples |
| Tags autoclave-rated | Readability after cycles per IFU |
| Labels | Remain legible |
| Process IFU | SPD user test (D) completes without critical error |
| Non-S1 | Label inspection prevents autoclave mis-process (HF) |

---

# 14. CYBERSECURITY VERIFICATION

| Control | Method | Acceptance |
|---------|--------|------------|
| Secure boot negative | T | Unsigned image rejected |
| Update sig fail | T | No apply |
| Anti-rollback | T | Old security version rejected |
| Device join spoof | T | Reject |
| Replay OBS | T | Reject |
| TLS config | T/A | Modern profiles |
| RBAC matrix | T | Each role least privilege |
| Supervisor disable non-priv | T | Denied |
| Encryption at rest | T/I | Data unreadable without keys |
| SBOM present | I/R | Each release |
| Pen test | T/R | Criticals remediated or accepted |
| Fuzz HL7/frames | T | No crash/unauth |
| Decommission erase | D/T | Keys/data not recoverable practical |
| Cloud default off | I/T | |

Map to SRS CYB-001…040.

---

# 15. INTEGRATION VERIFICATION

| Interface | Tests | Acceptance |
|-----------|-------|------------|
| HL7 ADT | A01/A02/A03 lab | Context bind; ACK; idempotent |
| FHIR Encounter/Device/Observation | T | Profile validates; no count Quantity misuse |
| IdP OIDC/SAML | T | Roles map; failure lockout |
| Time NTP/PTP | T | Fusion still hub-authoritative |
| Export Bundle | T | Signature + chain verify |
| Multi-room pairing | T | No cross-pair |

---

# 16. SYSTEM / SCENARIO VERIFICATION

End-to-end scripts (E-SYS):

| Scenario | Pass intent |
|----------|-------------|
| Nominal arthroplasty day | S0–S11 complete; seal; export |
| Emergency hemorrhage mid-case | Soft suppress; P0 still live; re-entry warnings |
| Island hub net loss | Buffer; local seal; flush later |
| Sensor cam+RFID fail | Degraded recipes; care continues |
| Wrong plate ID | Ready blocked |
| Training mode | Banner; segregated audit |
| Long case 12 h | No mandatory reboot; runtime OK |
| Handover conflict planted | Detected PARTIAL/CONFLICT |

---

# 17. HOSPITAL ACCEPTANCE (IQ/OQ/PQ)

| Stage | Focus | Acceptance artifacts |
|-------|-------|----------------------|
| **IQ** | Install per HW-ARCH; power; mounts; serials; network | Signed IQ forms; BIST baseline |
| **OQ** | Config packs; alerts; degraded demo; emergency demo; export | OQ protocol pass |
| **PQ** | Live or silent observational metrics per hospital: nuisance rate, workflow time, training completion | PQ report; go-live authorize |

SRS INT-023 scripts required deliverable.

---

# 18. PRODUCTION VERIFICATION

| Stage | Test | Acceptance |
|-------|------|------------|
| Board-level | ICT/boundary | |
| Subassembly | Sensor cal fixtures | Within band |
| Final HIPT | Full BIST + gold tag + mass + IR + link join | 100% critical |
| Seal IP sample | Lot sampling AQL | |
| Packaging | UDI scan | |
| DHR | Complete genealogy | Release unit |

Nonconformance → MRB; no ship on open safety NC.

---

# 19. TRACEABILITY MATRIX STRUCTURE (RTM)

| Column | Content |
|--------|---------|
| Req ID | ORSP-SRS-* |
| Priority | M/S/C |
| Design output | ARCH/ICD/DB sections |
| Protocol ID | VER-PROT-… |
| Method | T/I/A/D/R |
| Acceptance ref | Criteria ID |
| Result record | Report ID |
| Status | PASS/FAIL/WAIVED |
| Risk control link | RISK-ID |

**Completeness gate:** 100% of M requirements have terminal status.

---

# 20. SRS AREA COVERAGE MATRIX

| SRS Area | Primary protocol families | Sample acceptance theme |
|----------|---------------------------|-------------------------|
| FNC 001–100 | SYS, FUS, AI, HMI | Functions present; no count authority |
| NFR 001–040 | PERF, ENV, REL | Latency/runtime/skew |
| HWR 001–050 | HW-* | IP, mass, materials |
| AI 001–040 | AI-* | Metrics + forbid suite |
| SNS 001–040 | FUS/SNS | Health, recipes |
| PWR 001–025 | HW-BAT, SAFE | Runtime, leakage |
| CYB 001–040 | CYB-* | Boot/update/RBAC |
| SAF 001–030 | SAFE, HF, RISK review | 60601, fail-open |
| HFE 001–035 | HF-* | Summative |
| INT 001–025 | INT-* | HL7/FHIR |
| AUD 001–030 | AUD-* | Chain/seal |
| REG 001–030 | R document audits | DHF completeness |
| SYS 001–020 | Cross | Kit, modes, RTM |

---

# 21. ACCEPTANCE CRITERIA CATALOG (MASTER CLASSES)

| AC Class | Rule of thumb |
|----------|---------------|
| AC-LAT-* | Measured p95 ≤ budget |
| AC-BOOL-* | Behavior observed true |
| AC-ZERO-* | Zero occurrences (forbidden fields, P0 drop) |
| AC-PCT-* | Rate ≤/≥ threshold on defined N |
| AC-DOC-* | Controlled doc approved |
| AC-HF-* | Summative criteria met |
| AC-STD-* | Accredited lab pass |

Each protocol instantiates numbered ACs linked to reqs.

---

# 22. DEFECT MANAGEMENT

| Severity | Definition | Ship rule |
|----------|------------|----------|
| S1 | Patient safety / security critical | No ship |
| S2 | Major function loss no workaround | No ship clinical |
| S3 | Workaround exists | CCB |
| S4 | Minor/cosmetic | Defer OK |

Link defects to risk file if safety.

---

# 23. REGRESSION & CHANGE IMPACT

Any change to fusion_policy, supervisor rules, boot/update, hazard path, HMI critical tasks, or ICD MAJOR → mandatory regression suite subset + impact analysis per QMS.

---

# 24. VALIDATION (INTENDED USE)

| Activity | Evidence |
|----------|----------|
| Simulated OR dry runs | Workflow time, error logs |
| Silent observational mode studies | Nuisance, coverage |
| Clinical evaluation per RA strategy | REG plan |
| Training effectiveness | Knowledge checks |

Validation confirms advisory adjunct improves process visibility without replacing counts.

---

# 25. RELEASE GATES

## 25.1 Engineering release candidate

- RTM M items PASS/WAIVED  
- 60601 draft or final per stage  
- Cyber pen criticals closed  
- HF summative pass  
- NOCOUNT gate green  
- Risk file residual accepted  

## 25.2 Manufacturing release

- Process validation  
- Golden unit correlation  
- DHR templates live  

## 25.3 Site go-live

- IQ/OQ/PQ signed  
- Users trained  
- Spare FRUs stocked  

---

# 26. METRICS DASHBOARD (PROGRAM)

- % M reqs verified  
- Open S1/S2 defects  
- False HIGH fusion trend  
- Pen test findings age  
- HF residual use errors  
- EMC retest triggers  

---

# 27. SAMPLE RTM ROWS (ILLUSTRATIVE)

| Req | Protocol | AC | 
|-----|----------|----|
| FNC-003 | VER-PROT-SW-NOCOUNT-001 | AC-ZERO-001 no fields |
| NFR-002 | VER-PROT-FUS-LAT-001 | AC-LAT-HAZ ≤50 ms |
| HWR-009 | VER-PROT-HW-IP-001 | AC-STD-IP68 |
| AI-016 | VER-PROT-AI-EMER-001 | AC-ZERO-P0-SUPPRESS |
| CYB-002 | VER-PROT-CYB-SIG-001 | AC-BOOL reject bad sig |
| HFE-017 | VER-PROT-HF-SUM-001 | AC-HF knowledge 100% |
| AUD-007 | VER-PROT-AUD-SEAL-001 | AC-BOOL amend-only |

Full RTM is a living controlled spreadsheet/DB.

---

# 28. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| V&V Lead | | |
| Hardware Test Lead | | |
| Software Test Lead | | |
| AI V&V Lead | | |
| HFE Lead | | |
| Cyber V&V | | |
| Quality | | |
| Regulatory | | |

---

*End of ORSP-VER-001 Rev A — Verification Strategy*  
*Every SRS area mapped • Acceptance classes • No implementation*
