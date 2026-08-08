# ORSP-IRD-001 — IMPLEMENTATION READINESS REVIEW
### Design-to-Proof Gate

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-IRD-001 |
| **File** | 20_IMPLEMENTATION_READINESS_REVIEW.md |
| **Revision** | A |
| **Date** | 2026-08-08 |
| **Upstream** | ORSP-01…19 |
| **Gate question** | May production coding and clinical-facing prototype claims begin? |
| **Gate answer** | **NO for production clinical software.** **YES for limited engineering scaffolding after conditions in §6.** |

---

# 1. SCORING RUBRIC

| Score | Meaning |
|-------|---------|
| **READY** | Sufficient to proceed to the next named activity without unreasonable risk of wasteful rework |
| **PARTIAL** | Directionally sound; blocking gaps remain |
| **BLOCKED** | Must not proceed in this lane until listed blockers clear |

Honesty rule: architecture completeness ≠ proof readiness.

---

# 2. DIMENSION SCORES

| Dimension | Score | Rationale (blunt) |
|-----------|-------|-------------------|
| **Requirements** | PARTIAL | 505 SRS written; RTM exists; **175 weak risk links**; 0 verified; several budget-vs-shall ambiguities |
| **Hardware** | PARTIAL | Strong conceptual HW-ARCH; proto BOM exists; **no bench unit built**; IP/60601 untested; UHF choice open |
| **Firmware** | BLOCKED | SDD structure only; no HAL bring-up; link security model split HMAC vs SE unresolved |
| **Software (hub)** | BLOCKED | SW-ARCH/SDD only; no repo implementation; DB not migrated |
| **Sensor fusion** | PARTIAL | SF-001 rigorous on paper; **zero VM metrics measured**; independence assumption weak (red team) |
| **AI** | BLOCKED | No datasets, no models, no evaluation harness; handover residual RPN high; speech risk high |
| **Cybersecurity** | PARTIAL | CYBER-001 solid design; **no pen test, no secure boot image, no SBOM from real build** |
| **Database** | PARTIAL | Logical model good; **immutability unproven**; no retention ops runbooks tested |
| **Human factors** | PARTIAL | UX spec detailed; **no formative/summative executed**; misconception risk critical |
| **Verification** | BLOCKED | VPM written; **0 tests executed**; no lab, no fixtures, no signed records |
| **Risk** | PARTIAL | RISK+FMEA+FTA expanded; residuals explicitly Yellow; **control effectiveness unproven** |
| **Regulatory** | PARTIAL | Roadmap sane; **classification/predicate not locked**; Pre-Sub not done; no clinical claim freeze memo signed by sales |
| **Prototype feasibility** | READY | Bench proto can be built with catalog parts for $1.5–5.5k eng risk |
| **Demo feasibility** | PARTIAL | Eng demo of IR+mass passage **feasible soon**; clinical safety demo **not ethical/ready** |

---

# 3. CRITICAL BLOCKERS (MUST CLEAR)

| ID | Blocker | Blocks | Clearance evidence |
|----|---------|--------|-------------------|
| B1 | **Zero verification execution** | Any safety claim, pilot, 510(k) bench narrative | Signed VER-NOCOUNT/SAFE/FUS/ADV subset |
| B2 | **Essential performance undefined** for 60601 | Type test scheduling | RISK/REG freeze EP list |
| B3 | **Predicate/classification unlocked** | Tooling capital efficiency | FDA Pre-Sub minutes |
| B4 | **No hardware in loop** | Fusion truth | P1 throat IR+impulse+mass live |
| B5 | **UHF architecture decision open** | SWC identity path | Vendor pick or HF-only proto scope |
| B6 | **AI datasets absent** | Any ML advisory beyond rules | Data governance + seed set or **defer ML** |
| B7 | **HF knowledge probe not run** | Misconception residual | VER-HF-KNOW-001 |
| B8 | **Binary ICD packing not frozen** | FW interoperability | ICD Rev B freeze note |
| B9 | **Claim discipline unenforced operationally** | REG-001 sales risk | Signed claim whitelist |
| B10 | **Production code before NOCOUNT CI** | Doctrine | CI pipeline exists first |

---

# 4. HIGH-RISK UNKNOWNS

1. Real OR multipath statistics by room class  
2. Nuisance alert rate nurses will tolerate  
3. Bypass rate around chute in live workflow  
4. Whether watermarks change behavior at 03:00  
5. Handover false ALIGNED rate with real speech  
6. EMC with hospital’s existing sponge RFID  
7. SPD compliance with plate-only autoclave  
8. Hospital interface engine creativity with OBX  
9. Battery runtime with real RFID burst profiles  
10. Legal discoverability of AI prose in malpractice  

---

# 5. MISSING ENGINEERING DECISIONS

| Decision | Options | Needed before |
|----------|---------|---------------|
| D1 Proto link | USB-CDC JSON vs Ethernet | FW week 1 |
| D2 Crypto proto | HMAC-PSK vs SE ECDSA | Before spoof tests |
| D3 Cam placement | UVC hub vs appliance MIPI | Before optical recipes |
| D4 MCU family | STM32H7 vs other | PCB spin |
| D5 First market RFID band | US/EU | UHF purchase |
| D6 Default protocol pack content | nodes list | HF & drift |
| D7 Hard vs soft block on cal overdue | | Ready gate |
| D8 Speech in v1 | yes/no | Scope |
| D9 ML in v1 | **recommend NO** | Scope |
| D10 Hub SKU power | AC isol only for proto | Build |

---

# 6. MISSING TESTS / HW / DATA / SW

## 6.1 Missing tests (highest priority subset)

NOCOUNT-001, SAFE-001, SNS-IR-001, FUS-001/002/004, SYNC-002, ADV-001/002/004/009/012/013/015, AUD-SEAL-001, CYB-BOOT-001 (when boot exists), HF-KNOW-001

## 6.2 Missing hardware

- Throat dual-IR fixture  
- Load platform  
- Metal multipath plate  
- Gold-tag mount  
- E-stop 24 V bench  
- Optional UHF module  

## 6.3 Missing datasets

- Labeled phase timelines  
- Planted handover conflicts audio  
- OR noise corpus  
- Golden passage video for scorer  
- **If ML deferred:** still need scripted HUM timelines  

## 6.4 Missing software components

Everything. Priority scaffold: `event`, `simulator`, `sensor` stub, `fusion`, `audit`, `nocount CI`, eng API logger.

---

# 7. DECISIONS BEFORE CODING vs CAN WAIT

## 7.1 Required before **any** production-path coding

1. Accept IRD gate conditions (§8).  
2. Freeze: no legal count fields (already).  
3. Freeze Proto-1 scope: **rules not ML**.  
4. Freeze ICD JSON DEV-EVT subset for sim+FW.  
5. Create private eng repo with NOCOUNT CI harness empty-fail until tests exist.  
6. Name fusion_policy v0 parameters numerically (windows W, κ caps).  

## 7.2 Can safely wait until after first bench fusion

- Speech ML  
- Full FHIR  
- Autoclave plate PPSU  
- PoE hub  
- Multilingual  
- Cloud telemetry  
- Risk % endpoints  
- Camera sapphire  
- Boom mounts  

---

# 8. CONDITIONS TO START **ENGINEERING** CODING (NOT PRODUCT LAUNCH)

Engineering coding may begin **only if**:

1. Scope locked to **simulator + sensor ingest + fusion + audit + NOCOUNT tests + eng CLI** (no clinical HMI release).  
2. Claim whitelist signed: demos labeled bench-only.  
3. Fusion_policy v0 numeric file exists.  
4. Red team top paths acknowledged in risk file pointer.  
5. First hardware parallel path funded for IR throat (not software-only forever).  

**Still forbidden:** coding a count total; coding safe-to-close; coding HIS count OBX; coding staff scoring.

---

# 9. EXACT RECOMMENDED NEXT STEP (SINGLE)

**Build Proto-1 SWC throat (dual IR + impulse + bag mass) + Hub logger + minimal ICD emitter from firmware OR simulator, and run VER-FUS-001 + VER-NOCOUNT-001 + VER-SAFE-001 within 30 days.**

Do not staff a 10-person full-stack team yet.

---

# 10. FINAL OUTPUT REQUIREMENTS (A–J)

## A. Current architecture maturity

**High documentary maturity / near-zero empirical maturity.**  
Approx: Architecture 85%, Requirements 90% written, Proof 0–5%, Implementation 0%, Validation 0%.

## B. What is genuinely solved (on paper)

- Clear non-count safety doctrine and authority hierarchy  
- Separation of GT vs evidence (sim)  
- Multi-modal fusion philosophy with conflict annotation  
- Fail-open physical care vs fail-closed integrity  
- Interface identity map across subsystems  
- Regulatory posture that avoids autonomous count claims  
- Expandable risk/FMEA/FTA and adversarial test list  
- Bench-buildable proto path and BOM ranges  

## C. What is only theoretical

- κ calibration and false HIGH <1% in real OR  
- Nurse trust calibration and override behavior  
- Emergency cognitive benefit  
- Handover AI validation quality  
- EMC coexistence with installed base  
- Secure boot/update at production hardness  
- 24 h island buffer under real event storms  
- SPD life cycle of plates  
- FHIR hospital acceptance  

## D. What is unproven

- **Everything quantitative** in NFR latency/drop/sync/FA rates  
- Misconception mitigation effectiveness  
- Multipath controls  
- Seal immutability under adversarial DB access  
- Supervisor completeness against creative jailbreaks  
- Any AI model metric  
- Install IQ/OQ/PQ  

## E. What could fail in a real OR

- False reassurance → skipped manual counts (**worst**)  
- Chute bypass  
- Alert fatigue / strip blindness  
- Ghost RFID + correlated IR fluid  
- Wrong patient confirm click-through  
- HIS misuse as count-of-record  
- Crisis desync / suppressed re-entry  
- Device abandoned after nuisance  
- Sales over-claim → regulatory and patient harm  

## F. What MUST be prototyped first

1. **SWC sensing throat: dual IR + impulse + bag mass**  
2. Hub event logger + fusion v0  
3. NOCOUNT automated gate  
4. Fail-open unpowered chute check  
5. Basic conflict annotation under forced disagreement  
6. (Parallel) metal multipath RFID fixture if UHF in scope  

## G. What MUST NOT be built yet

- Clinical production HMI for hospital go-live  
- ML speech/risk/NLG in critical path  
- HIS deep write-back of “counts”  
- Autoclave-certified product enclosures as if finished device  
- Cloud fleet learning  
- Any feature that displays “sponges remaining”  
- Marketing website with RSI prevention guarantees  
- Multi-room mesh complexity  

## H. Exact point at which coding should begin

**When §8 conditions are met** — immediately after fusion_policy v0 numbers + claim whitelist + eng repo NOCOUNT harness skeleton are approved in a 1-hour gate meeting.  
Not before. Not contingent on full 505 PASS.

Coding start ≠ clinical validation start.

## I. Exact first software module to implement

**`event` (schemas + serializers) + `tests/nocount` harness + `simulator` ICD emitter (SCN-03/04 minimal) + `fusion` skeleton consuming sim.**  

Order inside first sprint:  
`event` → `nocount tests (fail until clean)` → `simulator emitter` → `fusion` → `audit` append-only log file (even before SQL).

## J. Exact first hardware subsystem to prototype

**SWC bench throat: dual modulated IR beams + throat impulse load + bag platform scale on a PVC/HDPE tube cart, fail-open, e-stopped 24 V bench power.**  

SST mayo RFID matrix is second. Hub is a Linux PC day one.

---

# 11. COVERAGE SNAPSHOT FROM RTM

| Metric | Value |
|--------|------:|
| SRS requirements | 505 |
| Verification PASS | 0 |
| Weak risk linkage | 175 |
| ICD IFs without tests | 34/34 |
| Production implementation | 0% |

---

# 12. GO / NO-GO

| Activity | Decision |
|----------|----------|
| Write more generic architecture docs | **NO-GO** |
| Eng scaffolding code per §8 | **CONDITIONAL GO** |
| ML AI development | **NO-GO** |
| Hospital pilot | **NO-GO** |
| Regulatory submission | **NO-GO** |
| Bench throat hardware build | **GO** |
| Adversarial test execution on sim | **GO** as soon as emitter exists |
| Clinical claims | **NO-GO** |

---

# 13. ENDORSEMENT

| Role | Vote READY/PARTIAL/BLOCKED overall | Signature | Date |
|------|--------------------------------------|-----------|------|
| Systems Engineering | PARTIAL | | |
| V&V | BLOCKED (proof) | | |
| Hardware | PARTIAL | | |
| Software | BLOCKED | | |
| Clinical Safety | BLOCKED for clinical use | | |
| Quality | PARTIAL (DHF growing, unproven) | | |
| Regulatory | PARTIAL | | |
| Program | **Hold production; start bench proof** | | |

---

*End ORSP-IRD-001 Rev A — Readiness gate*
