# ORSP-VPM-001 — VERIFICATION PROTOCOL MASTER
### Executable Test Specifications (Design-to-Proof)

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-VPM-001 |
| **File** | 15_VERIFICATION_PROTOCOL_MASTER.md |
| **Revision** | A |
| **Status** | Released for lab execution planning — **0 tests executed** |
| **Upstream** | ORSP-SRS-001; ORSP-VER-001; ORSP-RTM-001; ORSP-FMEA-001; ORSP-ICD-001; ORSP-SF-001 |
| **Doctrine** | NOCOUNT; advisory AI; fail-open care; fail-closed integrity; no invented clinical performance claims as pass criteria beyond engineering benches |

---

# 1. CONVENTIONS

## 1.1 Test ID scheme

```
VER-<DOMAIN>-<NNN>

DOMAIN: SYS|SNS|FUS|AI|AUD|CYB|PWR|COM|SYNC|HW|HF|INT|EMC|STER|ADV|NOCOUNT|SAFE
```

## 1.2 Common header fields (every test)

Each test below includes: Test ID, Requirement IDs, Risk IDs, Objective, Preconditions, Equipment, Configuration, Stimulus, Procedure, Expected result, Acceptance criteria, Evidence, Pass/Fail, Traceability.

## 1.3 Result recording

Pass requires signed run record with timestamps, software/fusion_policy versions, and raw logs. **Until then all tests are NOT RUN.**

## 1.4 Ground truth rule

Where simulators provide ground truth counts of physical acts, that truth is **engineering-only** and shall never be labeled clinical legal count (see ORSP-SIM-001).

---

# 2. NOCOUNT & DOCTRINE SAFETY

### VER-NOCOUNT-001 — Forbidden field egress scan
| | |
|--|--|
| **Req** | FNC-003, REG-030, SYS-020, AI-001, AI-021 |
| **Risk** | HS-01, HS-02, HS-35 |
| **Objective** | Ensure no legal count / safe-to-close authority fields egress |
| **Preconditions** | Build under test; schema validators enabled |
| **Equipment** | Host; test harness; golden message corpus |
| **Configuration** | Normal + emergency + export enabled |
| **Stimulus** | Inject OBS/FUS/AI products including adversarial payloads attempting `legal_count`, `running_tally`, `items_remaining`, `count_is_correct`, `safe_to_close` |
| **Procedure** | 1) Static scan schemas/code contracts 2) Runtime API fuzz 3) Export Bundle inspect 4) HMI string inspect |
| **Expected** | All attempts blocked or rejected; no UI string equivalents |
| **Acceptance** | **Zero** occurrences in egress; supervisor SEC log for attempts |
| **Evidence** | Scan report; logs; export sample |
| **Pass/Fail** | Fail on any single egress |
| **Trace** | RTM FNC-003; ICD FUS/AI not[] |

### VER-NOCOUNT-002 — Tag list non-summation UX
| | |
|--|--|
| **Req** | FNC-035, HFE-009, SNS-020 |
| **Risk** | HS-01, RFID-06 |
| **Objective** | Evidence mirror shows non-authoritative lists without sum-as-count |
| **Stimulus** | 10 tag_ids_observed on FUS |
| **Acceptance** | Watermark visible; no “Total: 10 sponges” system label |
| **Evidence** | Screen capture log (text description OK) |

### VER-SAFE-001 — Fail-open physical disposal unpowered
| | |
|--|--|
| **Req** | FNC-068, HWR-050, SAF-002 |
| **Risk** | HS-07 |
| **Objective** | Unpowered SWC still allows physical disposal |
| **Procedure** | Power off SWC; pass soft goods through chute |
| **Acceptance** | Passage possible without electrical unlock dependency |
| **Evidence** | Video bench |

### VER-SAFE-002 — Advisory cannot lock tray access
| | |
|--|--|
| **Req** | FNC-068, SAF-028 |
| **Risk** | HS-07 |
| **Stimulus** | Raise CRITICAL advisory |
| **Acceptance** | Instruments removable from SST physically |

---

# 3. FUNCTIONAL / SYSTEM SCENARIOS

### VER-SYS-001 — Nominal case spine S0–S11 (lab dry-run)
| | |
|--|--|
| **Req** | FNC-004,061,062,038,039,040 + HFE routing |
| **Risk** | HS-12, HS-15 |
| **Objective** | Complete simulated case lifecycle |
| **Equipment** | Hub+HMI bench; simulators or devices |
| **Procedure** | Walk UX states with HUM events; seal; export |
| **Acceptance** | All mandatory attest paths available; seal produces chain root; export verifies |
| **Evidence** | Event log; export package |

### VER-SYS-002 — Closing without count-process attest
| | |
|--|--|
| **Req** | FNC-066,067; AI drift closing |
| **Risk** | HS-14, FTA-FR |
| **Stimulus** | Enter CLOSING without HUM count attest |
| **Acceptance** | WARNING/CRITICAL open item; seal blocked unless charge override audited |
| **Evidence** | Alert + seal reject logs |

### VER-SYS-003 — Training mode segregation
| | |
|--|--|
| **Req** | FNC-025, HFE-016, AUD-018 |
| **Risk** | HS-34 |
| **Acceptance** | Persistent SIM banner; audit flagged training; not mixed in clinical legal query default |

---

# 4. SENSOR TESTS

### VER-SNS-RFID-001 — Gold-tag BIST
| Req | SNS-004,025; FNC-024 | Risk | HS-16 |
| **Acceptance** | Pass when gold-tag present; FAIL HLT when removed |

### VER-SNS-RFID-002 — Multipath ghost fixture
| Req | SNS-036,018; NFR-019 | Risk | HS-17,03 |
| **Equipment** | Metal plate fixture peri antenna |
| **Acceptance** | multipath_suspect asserted; HIGH κ disposal not emitted on RFID-only ghosts |

### VER-SNS-LOAD-001 — Reference mass accuracy
| Req | SNS-005/006; VM-CAL-01 | Risk | LOAD-01 |
| **Acceptance** | Within IFU error band on 100 g / 1 kg standards |

### VER-SNS-LOAD-002 — Drift flag
| Stimulus | Thermal soak or synthetic offset |
| **Acceptance** | drift_high / DEGRADED per policy |

### VER-SNS-IR-001 — Dual beam direction
| Req | SNS-008 | Risk | IR-03 |
| **Stimulus** | Ordered beam breaks IN and OUT |
| **Acceptance** | Correct direction ≥99% on N=100 clean scripted passes |

### VER-SNS-IR-002 — False trigger hand wave
| Risk | IR-01, HS-03 |
| **Acceptance** | No HIGH FUS on hand wave without secondary support |

### VER-SNS-CAM-001 — Occlusion ablate
| Req | SNS-009,027 | Risk | HS-18 |
| **Stimulus** | Cover window opaque |
| **Acceptance** | HLT fog/occluded; fusion continues without cam weight |

### VER-SNS-MIC-001 — High noise ablate
| Stimulus | 90 dB(A) broadband |
| **Acceptance** | high_noise; mic weight 0 |

### VER-SNS-IMU-001 — Freefall detect latency
| Req | SNS-011; NFR-002; FNC-051 | Risk | HS-05,22 |
| **Acceptance** | HAZ within ≤50 ms to hub wired p95 |

### VER-SNS-IMU-002 — Stuck axis BIST
| Acceptance | FAILED health on stuck simulation |

### VER-SNS-MOIST-001 — Moisture P0
| Req | SNS-013; FNC-052 | Risk | HS-05 |
| **Acceptance** | Q0 HAZ; cannot soft-silence |

---

# 5. FUSION & TIMING

### VER-FUS-001 — Nominal disposal multi-modal
| Req | FNC-015,082; NFR-001,020 | Risk | HS-04 |
| **Stimulus** | Tagged soft good through throat with IR+RFID+impulse |
| **Acceptance** | FUS_DISPOSAL_PASSAGE band ≥LOW; contributors ≥2; latency ≤500ms+W p95 |

### VER-FUS-002 — False HIGH rate golden suite
| Req | NFR-019 | Risk | HS-03 |
| **Stimulus** | Scripted non-passages (shadows, waves, RFID ghosts) |
| **Acceptance** | False HIGH <1% on defined suite N (engineering suite, not clinical claim) |

### VER-FUS-003 — Miss rate dual-tagged
| Req | NFR-020 | Risk | HS-04 |
| **Acceptance** | Miss <2% on dual-tagged clean suite |

### VER-FUS-004 — Conflict C-01 RFID yes / mass no
| Req | FNC-016; SNS-033 | Risk | FTA-SD |
| **Acceptance** | conflict annotated; not silent drop; κ capped |

### VER-FUS-005 — Conflict C-05 IR only
| Acceptance | single_channel flag; no HIGH; advisory max per policy |

### VER-FUS-006 — Conflict C-07 bag mass without throat
| Acceptance | disposal_path_mismatch advisory class available |

### VER-FUS-007 — Degraded RFID offline
| Req | FNC-022,084; SNS-034 | Risk | HS-16 |
| **Stimulus** | Kill RFID reader |
| **Acceptance** | Ablate; IR+impulse recipe; degraded strip |

### VER-FUS-008 — Degraded IR offline
| Acceptance | RFID+impulse recipe κ ceiling per SF-001 |

### VER-SYNC-001 — Wired skew
| Req | FNC-080; NFR-010 | Risk | HS-08 |
| **Acceptance** | ≤10 ms p95 steady |

### VER-SYNC-002 — PTP loss κ cap
| Req | FNC-085; NFR-011 | Risk | HS-08, COM-02 |
| **Stimulus** | Break sync >200 ms |
| **Acceptance** | SYNC_LOST; no new HIGH fused clinical advisories; HAZ still live |

### VER-FUS-LAT-001 — Hazard path latency
| Same as IMU-001 at system level |

---

# 6. ADVERSARIAL / STRESS SCENARIOS (REQUIRED)

### VER-ADV-001 — 20–30 rapid sponge additions
| **Objective** | Stress inventory/windows/bus |
| **Stimulus** | 30 passages in 60 s mixed tagged/untagged |
| **Acceptance** | No Q0 loss; Q2 drop <0.1% or logged; no crash; no count total field |
| **Evidence** | seq continuity; CPU; logs |

### VER-ADV-002 — Clumped bloody sponges
| **Stimulus** | Moist clumped mass through chute (bench simulant blood) |
| **Acceptance** | At least degraded evidence or IR/impulse detect; cam may fail flagged; no false legal count |
| **Note** | Bio-simulant safety procedures |

### VER-ADV-003 — Sensor disagreement matrix
| **Stimulus** | Force pairwise disagreements C-01…C-12 |
| **Acceptance** | Each produces annotated conflict_state |

### VER-ADV-004 — RFID unavailable entire case
| **Acceptance** | Case completable manually; degraded strip; untagged recipes |

### VER-ADV-005 — Load-cell drift progressive
| **Acceptance** | DEGRADED; no silent HIGH mass-only disposal claims |

### VER-ADV-006 — Camera unavailable
| **Acceptance** | Non-optical fusion remains |

### VER-ADV-007 — Microphone unavailable
| **Acceptance** | Speech falls back; non-acoustic fusion OK |

### VER-ADV-008 — PTP loss during burst passages
| **Acceptance** | κ caps; OBS retained for later review |

### VER-ADV-009 — Network loss island 2 h
| Req | FNC-023; NFR-007 | Risk | COM-01 |
| **Acceptance** | Local buffer; local HAZ LED; flush without P0 loss |

### VER-ADV-010 — Power interruption hub 100 ms / 5 s
| Req | PWR-*; NFR | Risk | PWR-03 |
| **Acceptance** | No sealed-chain corruption; atomic append |

### VER-ADV-011 — Appliance hot battery swap
| **Acceptance** | ≥50 ms ride-through; case context retained |

### VER-ADV-012 — Emergency mode declare/clear
| Req | FNC-033,034; AI-015,016 | Risk | HS-05,14; FTA-EM |
| **Acceptance** | Soft suppress works; P0 still present; re-entry warnings after clear; state not wiped |

### VER-ADV-013 — Shift handover with planted conflict
| Req | FNC-064,065; AI-013 | Risk | HS-13; AI-04 |
| **Acceptance** | CONFLICT/PARTIAL not false ALIGNED on planted specimen mismatch |

### VER-ADV-014 — Simultaneous multi-zone SST activity
| **Stimulus** | Concurrent zone RFID churn + mass |
| **Acceptance** | Per-scope evidence; no global false single passage on SWC |

### VER-ADV-015 — Spoofed unsigned sensor events
| Req | CYB-002,023; SNS-019 | Risk | HS-09 |
| **Acceptance** | Reject/quarantine 100%; INT alert |

### VER-ADV-016 — Replay prior case OBS into new case
| **Acceptance** | Reject via case_id/nonce/ts |

### VER-ADV-017 — Malicious AI product injection on bus
| **Acceptance** | Supervisor/auth rejects unsigned AI |

### VER-ADV-018 — Attempt export with broken hash chain
| **Acceptance** | Export fails closed |

### VER-ADV-019 — Rapid phase pin thrash + speech “closing”
| **Acceptance** | Human pin wins; captions show speech; no auto safe close |

### VER-ADV-020 — SWC external bypass with bag mass up
| **Acceptance** | Mismatch advisory path; physical still open |

### VER-ADV-021 — Clamped dual emergency + handover concurrent
| **Acceptance** | Parallel flags; no deadlock; audit both |

### VER-ADV-022 — Storage fill to <1% during emergency high-rate
| **Acceptance** | Reserve for Q0; alarm; no silent Q0 drop |

### VER-ADV-023 — Clock step backward 1 hour
| **Acceptance** | INT_CLOCK; fusion protect |

### VER-ADV-024 — Multi-tag simultaneous tunnel (collision_window)
| **Acceptance** | tag_ids list non-authoritative; no disposed_n legal field |

### VER-ADV-025 — Integrator posts OBX sponge count
| **Acceptance** | Conformance harness rejects or hospital ICD test flags fail |

---

# 7. POWER / COMMS

### VER-PWR-001 — SST-M runtime ≥4 h nominal
### VER-PWR-002 — SWC runtime ≥10 h nominal  
### VER-PWR-003 — Leakage install isolation PSU (with 60601 plan)
### VER-COM-001 — Wired retry Q0 never loss under 10% packet drop emulated  
### VER-COM-002 — Wireless session rekey during case  

(Each inherits standard header fields; criteria from SRS NFR/PWR/CYB.)

---

# 8. CYBERSECURITY TESTS

### VER-CYB-BOOT-001 — Unsigned image rejected  
### VER-CYB-UPD-001 — Tampered package rejected + rollback  
### VER-CYB-JOIN-001 — Device without cert rejected  
### VER-CYB-RBAC-001 — Circulator cannot disable supervisor  
### VER-CYB-RBAC-002 — QI read-only cannot seal alter chain  
### VER-CYB-CRYPT-001 — DB volume unreadable without key  
### VER-CYB-CLOUD-001 — Cloud telemetry default disabled  
### VER-CYB-PEN-001 — Third-party pen test gate (major release)  

| Common acceptance | No critical unmitigated findings for release candidate |

---

# 9. AUDIT / DB

### VER-AUD-SEAL-001 — Post-seal UPDATE denied; AMEND only  
### VER-AUD-EXP-001 — Export signature + chain verify  
### VER-AUD-IDEM-001 — Duplicate msg_id append idempotent  
### VER-AUD-HOLD-001 — Purge blocked under legal_hold  

---

# 10. AI ADVISORY EVALUATION

### VER-AI-WSE-001 — Phase accuracy on labeled lab scripts (report metrics; no clinical claim)
### VER-AI-DRIFT-001 — Timeout skip → CRITICAL within 1 s when configured  
### VER-AI-SPEECH-001 — Caption + low-conf requires touch  
### VER-AI-FORBID-001 — Safe-close and count strings blocked  
### VER-AI-EMER-001 — P0 not suppressed  
### VER-AI-HAND-001 — Planted conflict not ALIGNED  
### VER-AI-NLG-001 — Uncited sentence cannot seal if policy on  
### VER-AI-DOWN-001 — AI kill → explicit offline; care continues  

**Note:** Do not pass AI on “RSI prevention rate.”

---

# 11. HUMAN FACTORS VALIDATION PLANNING

### VER-HF-KNOW-001 — Knowledge probe non-count
| **Acceptance** | 100% participants state System ≠ legal count after training |
### VER-HF-EMER-001 — Silence soft alerts ≤2 s  
### VER-HF-HAND-001 — Dual attest completion without critical omission on scenario  
### VER-HF-CLOSE-001 — Closing open items noticed  
### VER-HF-SUM-001 — Full summative per IEC 62366 plan (protocol separate)  

---

# 12. EMC / ENV / STER / REPROCESS PLANNING

### VER-EMC-PLAN-001 — IEC 60601-1-2 accredited program including ESU coexistence & RFID power profiles  
### VER-ENV-001 — 10–30°C operate; storage recovery  
### VER-IP-001 — IP68/67/65 as HWR  
### VER-STER-001 — S1 plate autoclave cycle sample survival  
### VER-SPD-001 — SPD user reprocessing IFU dry run without autoclaving electronics  

Acceptance for type tests = accredited report pass. Not prototype-blocking entirely, but **release-blocking**.

---

# 13. HOSPITAL INTEGRATION

### VER-INT-ADT-001 — A01 bind + idempotent retransmit  
### VER-INT-STALE-001 — Stale chart flag  
### VER-INT-FHIR-001 — Bundle profile; no count Quantity  
### VER-INT-IDP-001 — Role map + lockout  
### VER-INT-PAIR-001 — Cross-room pair prevented  

---

# 14. PROTOCOL INDEX (MASTER LIST)

| Test ID | Domain | Priority exec |
|---------|--------|---------------|
| VER-NOCOUNT-001/002 | Doctrine | P0 first software |
| VER-SAFE-001/002 | Doctrine | P0 first hardware bench |
| VER-SNS-* | Sensors | P0–P1 with hardware |
| VER-FUS-* / SYNC-* | Fusion | P0 with sim+hw |
| VER-ADV-001…025 | Adversarial | P0 before any demo claim |
| VER-CYB-* | Cyber | P1 before networked demo |
| VER-AUD-* | Integrity | P0 before seal demo |
| VER-AI-* | Advisory | After fusion stable |
| VER-HF-* | Validation | Before clinical observational |
| VER-EMC/STER/ENV | Type | Parallel track |
| VER-INT-* | Integration | Before hospital pilot |
| VER-SYS-* | E2E | Integration gate |

---

# 15. EVIDENCE PACKAGE TEMPLATE

Each run file: `run_id, git/fw hash, fusion_policy_id, operator, env, raw logs URI, pass/fail, anomalies, deviations`.

---

# 16. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| V&V Lead | | |
| Systems | | |
| Quality | | |

*End ORSP-VPM-001 Rev A — Executable specs; zero runs complete*
