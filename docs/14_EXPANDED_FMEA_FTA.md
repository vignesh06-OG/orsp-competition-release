# ORSP-FMEA-001 — EXPANDED SUBSYSTEM FMEA & FAULT TREE ANALYSIS
### Design-to-Proof Risk Expansion

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-FMEA-001 |
| **File** | 14_EXPANDED_FMEA_FTA.md |
| **Revision** | A |
| **Status** | Released — ANALYSIS (controls largely unverified) |
| **Upstream** | ORSP-RISK-001; ORSP-SRS-001; ORSP-HW-ARCH-001; ORSP-SF-001; ORSP-AI-ARCH-001; ORSP-CYBER-001; ORSP-RTM-001 |
| **Doctrine** | No legal count-of-record; AI advisory only; fail-open care; fail-closed integrity |
| **Honesty** | Severity/Occurrence/Detectability are **engineering estimates** pending field data. Do not treat residual risk as closed until VER evidence exists. |

---

# 1. METHOD

- Design FMEA at subsystem level (ISO 14971 complementary technique).  
- Scales: S 1–5, O 1–5, D 1–5, RPN = S×O×D (screening).  
- **Init** = before new prototype controls mature; **Res** = after specified controls *if verified*.  
- Fallback = clinical + technical behavior when failed.  
- Each row links planned verification test IDs from ORSP-VPM-001.

---

# 2. SUBSYSTEM FMEA TABLES

## 2.1 SST (Smart Shadow Tray)

| ID | Failure | Cause | Local effect | System effect | Hazard | S | O | D | RPN | Risk control | Residual | Verification test | Fallback |
|----|---------|-------|--------------|---------------|--------|---|---|---|-----|--------------|----------|-------------------|----------|
| SST-01 | Plate not seated | Latch wear, drape bulk | No plate ID | Zone map invalid; Ready blocked | Wrong evidence map HS- zone | 3 | 3 | 2 | 18 | Pins+RFID plate bind; Ready gate | User bypass attempt | HW-PLATE-001 | Manual tray use; no FUS zone claims |
| SST-02 | Wrong plate family | SPD mix-up | Poka-yoke fail if pins forced | Misaligned pockets | HS plate mismatch | 3 | 2 | 2 | 12 | Unique pins+ID force read | Forced mechanical defeat | HW-PLATE-002 | Block Ready |
| SST-03 | Seal breach → fluid in bay | Cut membrane, compression set | Moisture trip or silent corrosion | Device death mid-case | HS-20/electrical, HS-16 | 4 | 2 | 2 | 16 | IP68; dual seals; moisture P0 | Slow leak before trip | HW-IP-001; SNS-MOIST-001 | Swap FRU; manual workflow |
| SST-04 | Clamp slip / drop | Wrong stand, wear | Freefall | Instrument dump | HS-22 | 3 | 3 | 2 | 18 | Clamp design; strap; IMU HAZ | IMU fail silent | HW-CLAMP-001; HAZ-FF-001 | Mechanical primary |
| SST-05 | Over-mass overload cells | Heavy instrument stack | Permanent set | Mass channel FAILED | Loss corroboration | 2 | 3 | 2 | 12 | Overload stops; HLT | Undetected partial set | SNS-LOAD-001 | RFID/IR still |
| SST-06 | Antenna flex crack | Flex fatigue | Zone blind | Miss tag obs | HS-04/16 | 3 | 3 | 2 | 18 | VSWR HLT; zone redundancy | All zones fail | SNS-RFID-HLT-001 | Mass/IMU disturbance only |
| SST-07 | LED misread as “count OK” | User mental model | — | Skip count process | **HS-01 false assurance** | 4 | 3 | 3 | 36 | LED=device health only; training; IFU | Training decay | HF-KNOW-001 | Human count procedure |
| SST-08 | Battery swell | Age/heat | Fit/jam | Cannot seat pack | Fire rare HS-19 | 5 | 2 | 2 | 20 | LiFePO₄; charge limits; SOH | Abuse charge off-label | HW-BAT-001 | AC path if available |

## 2.2 SWC (Smart Waste Chute)

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| SWC-01 | Flap stuck open | Debris, torn silicone | Splash; direction ambiguity | Weak FUS | Contam + HS-03/04 | 3 | 3 | 2 | 18 | FRU flap; angle sense | Ignore sense | HW-FLAP-001 | Manual disposal continues |
| SWC-02 | Bypass around funnel | Workflow speed | Bag mass↑ without throat | Mismatch advisory | HS-04 path gap | 3 | 4 | 3 | 36 | Skirt sense; advisory; IFU single aperture | Determined bypass | FUS-BYPASS-001; ADV-07 | Human process |
| SWC-03 | Liner absent | Supply | Custody break | Amber ready | HS liner | 2 | 3 | 2 | 12 | RFID liner; fail open physical | Ignore amber | DEV-LINER-001 | Dispose anyway |
| SWC-04 | Throat clog | Large item | IR stuck blocked | Spam/missing | Delay HS-06 | 2 | 3 | 2 | 12 | HLT dirty/blocked; clear IFU | | SNS-IR-001 | Manual clear |
| SWC-05 | Tip-over | Unlock casters | Spill biohazard | Injury | HS-21 | 3 | 2 | 2 | 12 | Locks; stability >15° | Wet floor | HW-TIP-001 | |
| SWC-06 | Camera window opaque | Blood film | Cam ablate | κ drop | HS-18 | 3 | 4 | 2 | 24 | Non-sole cam; hydrophobic | All optical lost | FUS-DEG-CAM-001 | IR+mass+RFID |
| SWC-07 | Bag scale drift | Fluid on platform | False mass conflict | C-07/C-08 | Nuisance | 2 | 3 | 3 | 18 | HLT drift; tare service | | SNS-LOAD-002 | Ignore mass supporter |

## 2.3 RFID

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| RFID-01 | Tag not read | Orientation, blood, destroy | No tag_id | Untagged FUS subclass | HS-04 | 3 | 4 | 3 | 36 | Multi-modal untagged recipes | Believe “nothing happened” | FUS-UNTAG-001; ADV-02 | IR+impulse |
| RFID-02 | Ghost multipath | Metal OR | False tag_id | False evidence | HS-03/17 | 3 | 4 | 3 | 36 | HF near-field tray; multipath flag; κ cap | Physics | RFID-MP-001 | Require IR/impulse for HIGH |
| RFID-03 | Collision storm | Many tags | Inventory delay | Window miss | HS-04 | 3 | 3 | 3 | 27 | Anti-collision; widen W carefully | | RFID-COL-001 | |
| RFID-04 | Reader crash | FW/EMC | No RFID | Ablate | HS-16 | 3 | 2 | 2 | 12 | Heartbeat; restart | Dual fail with IR | SNS-RFID-HLT-001 | |
| RFID-05 | Continuous high power | Misconfig | EMI to implants | Patient harm path | HZ-10/EMC | 4 | 2 | 3 | 24 | Event-triggered default; power profiles | Hospital leaves high profile | RFID-PWR-001; EMC plan | |
| RFID-06 | User sums tag list | UX | — | Legal count misuse | **HS-01** | 4 | 3 | 3 | 36 | Non-authoritative label; no sum UI; NOCOUNT | Deliberate misuse | NOCOUNT-001; HF-KNOW-001 | Policy |

## 2.4 Load cells

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| LOAD-01 | Drift | Temp, creep | False delta | Nuisance FUS | HS-03 | 2 | 4 | 3 | 24 | Tare policy; drift flag; cal | Slow drift in-case | SNS-LOAD-DRIFT-001 | Raise D via HLT |
| LOAD-02 | Hand lean on tray | Workflow | Mass event | False disturbance | HS-03 | 2 | 4 | 3 | 24 | IMU correlate; thresholds | | FUS-LEAN-001 | |
| LOAD-03 | Fluid pooling mass | Irrigation | Offset | Untared | HS-03 | 2 | 3 | 3 | 18 | Gutter/wick; flags | | HW-FLUID-001 | |
| LOAD-04 | Cal expired ignored | Service lapse | Wrong κ | Misleading | HS-16 | 3 | 3 | 2 | 18 | Ready gate biomed; DEGRADED | Override culture | CAL-001 | |
| LOAD-05 | Assume mass = count | Conceptual | — | False count logic if implemented | HS-35 | 5 | 2 | 2 | 20 | **Architecture forbids count-by-mass** | Future feature creep | NOCOUNT-001; ARCH review | Human count |

## 2.5 IR sensors

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| IR-01 | False trigger | Hand wave, fluid stream | False passage preamble | False FUS if sole | HS-03 | 3 | 4 | 3 | 36 | Dual beam direction; multi-modal min for HIGH | Dual false | IR-FALSE-001; ADV-01 | κ cap single channel |
| IR-02 | Miss passage | Emitter weak, path | No trigger | Miss evidence | HS-04 | 3 | 3 | 3 | 27 | Impulse/RFID backup recipes | All miss | FUS-MISS-001 | |
| IR-03 | Dual mismatch | Partial block | UNKNOWN dir | Conflict | — | 2 | 3 | 2 | 12 | Annotate conflict | | IR-DIR-001 | |
| IR-04 | Stuck blocked | Soil | HLT | No edges | HS-16 | 2 | 3 | 2 | 12 | Dirty detect | | SNS-IR-001 | |

## 2.6 Camera

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| CAM-01 | Occlusion blood | Clinical soil | No features | Ablate cam | HS-18 | 3 | 5 | 2 | 30 | Non-dependency; fog flag | User thinks vision “sees sponges” | FUS-DEG-CAM-001; HF | Other channels |
| CAM-02 | Pipeline stall | FW | No frames | HLT | HS-16 | 2 | 2 | 2 | 8 | Heartbeat | | CAM-HLT-001 | |
| CAM-03 | Over-trust video in audit | Human factors | — | Legal over-read | HS-10 cousin | 3 | 3 | 3 | 27 | Feature retention default; watermark | | AUD-PRIV-001 | |

## 2.7 Microphone

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| MIC-01 | OR noise mask | Saws, music | No flap sig | Lose supporter | HS-04 mild | 2 | 4 | 2 | 16 | Ablate high_noise | | MIC-NOISE-001 | Non-acoustic recipes |
| MIC-02 | PHI retention | Misconfig | Raw audio stored | Breach HS-26 | 3 | 3 | 3 | 27 | Default off raw; policy | | CYB-PRIV-001 | |
| MIC-03 | Speech mis-hear “closing” | ASR | Wrong dialog act | Phase/drift error | HS speech | 3 | 4 | 3 | 36 | Captions; conf touch confirm; human seal | | AI-SPEECH-001; HF | Buttons |

## 2.8 IMU

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| IMU-01 | Stuck axis | HW | No freefall | Miss drop HAZ | HS-05/22 residual | 3 | 2 | 4 | 24 | Self-test; mechanical strap | **Residual accepted Yellow** | IMU-STUCK-001 | Mechanical |
| IMU-02 | False freefall | Transport bump | P0 spam | Alarm fatigue | HS-06 | 2 | 3 | 2 | 12 | Threshold+duration; case mode | | HAZ-FF-002 | |
| IMU-03 | Mount slip | Service | Wrong gravity | Bad tilt | | 2 | 2 | 3 | 12 | Service torque | | | |

## 2.9 Edge Hub

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| HUB-01 | Process crash fusion | SW defect | No FUS | Raw OBS only | HS-04/16 | 3 | 3 | 2 | 18 | Supervisor restart; OBS still audit | AI offline | SW-FAULT-FUS-001 | Manual |
| HUB-02 | Disk full | Retention | Append fail | Lose evidence Q2 | HS-13 | 3 | 2 | 2 | 12 | Preserve Q0; alarm storage | | AUD-STORAGE-001 | Export often |
| HUB-03 | Clock step | NTP bad | Timeline skew | Bad fusion | HS-08 | 3 | 2 | 3 | 18 | Hub authority; plausibility | | SYNC-ATTACK-001 | κ cap |
| HUB-04 | Ransomware | Malware | Encrypt DB | Record loss | HS-27 | 3 | 2 | 3 | 18 | Segment; backup; boot | Zero-day | CYB-RANSOM-plan | Offline export |
| HUB-05 | Admin misconfig pack | Human | Wrong protocol | HS-30 | 3 | 3 | 2 | 18 | Signed packs; pin versions | | CFG-001 | |

## 2.10 Power

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| PWR-01 | Battery critical mid-case | Long case | Shutdown risk | Loss sensing | HS care delay mild | 3 | 3 | 2 | 18 | Runtime design; P0 warn; hot-swap | Ignore warn | PWR-RUN-001; PWR-SWAP-001 | Manual |
| PWR-02 | Isolation fault | PSU fail | Leakage | Shock HS-20 | 4 | 2 | 2 | 16 | 60601 PSU; install test | | SAFE-60601 | Unplug |
| PWR-03 | Brownout corrupt write | Power glitch | Partial NV | Chain risk | HS-13 | 3 | 2 | 3 | 18 | Journal/atomic append | | PWR-LOSS-001 | |
| PWR-04 | Hot-swap reset case | Design bug | Context loss | Rebind chaos | | 3 | 2 | 2 | 12 | Ride-through ≥50 ms; persist | | PWR-SWAP-001 | |

## 2.11 Communications & time sync

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| COM-01 | Wireless drop | Interference | Island device | Buffer | HS-08 mild | 2 | 3 | 2 | 12 | NV ≥24h; wired preferred | Buffer overflow | COM-LOSS-001 | |
| COM-02 | PTP loss | Switch | SYNC_LOST | κ fused clinical 0 | HS-08 | 3 | 3 | 2 | 18 | Caps; HAZ still | User ignores degraded | SYNC-LOSS-001 | |
| COM-03 | Spoofed frames | Attacker | False OBS | False audit | HS-09 | 4 | 2 | 2 | 16 | Sign+join+replay | Key theft | CYB-SPOOF-001 | Quarantine |
| COM-04 | Seq gap hidden | Bug | Missing events | Hole | HS-13 | 3 | 2 | 3 | 18 | INT_SEQ_GAP | | COM-SEQ-001 | |

## 2.12 Sensor fusion

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| FUS-01 | False HIGH disposal | Weak recipe | Bad FUS | Search delay HS-03 | 3 | 3 | 3 | 27 | Multi-modal HIGH bar; VM-FA | | FUS-FA-001; ADV-01..03 | |
| FUS-02 | Miss true passage | Strict recipe | No FUS | HS-04 | 3 | 3 | 3 | 27 | Degraded recipes; metrics | | FUS-MISS-001 | |
| FUS-03 | Conflict dropped silently | SW bug | Lost dissent | False certainty | HS-03/08 | 3 | 2 | 4 | 24 | Retain alternate; tests C-01..12 | | FUS-CONF-001 | |
| FUS-04 | Count tally field added | Feature creep | Legal count | **HS-01/35** | 5 | 2 | 2 | 20 | Architecture ban; NOCOUNT CI | Org pressure | NOCOUNT-001 | Remove field |
| FUS-05 | Use mass to infer N items | Model misuse | Pseudo-count | HS-35 | 5 | 2 | 3 | 30 | Forbid in policy | | NOCOUNT-001; AI-FORBID | |

## 2.13 AI advisory

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| AI-01 | Emits safe-to-close | Model/prompt | Directive | HS-02 | 5 | 2 | 2 | 20 | Supervisor block; tests | Jailbreak residual | AI-FORBID-001 | |
| AI-02 | Emits legal total | Creep | Count | HS-01 | 5 | 2 | 2 | 20 | Deny-list; schema not | | NOCOUNT-001 | |
| AI-03 | Alert not noticed | Fatigue/UI | Miss drift | HS-06/12 | 4 | 3 | 3 | 36 | Priority UX; closing elevate | Real OR attention | HF-ALERT-001 | Human protocol |
| AI-04 | False ALIGNED handover | Model | Miss conflict | HS-13 | 4 | 3 | 4 | 48 | Planted tests; mandatory fields | **High residual** | AI-HAND-001 | Dual attest human |
| AI-05 | Emergency suppresses P0 | Bug | Hide hazard | HS-05 | 4 | 2 | 2 | 16 | Hardcode cannot suppress | | AI-EMER-001 | Device LED |
| AI-06 | NLG hallucination | Model | Fake timeline | HS-10 | 4 | 3 | 3 | 36 | Evidence links; seal policy | Subtle wording | AI-NLG-001 | List mode |
| AI-07 | Phase thrash | Noise | Wrong context | Bad advisories | 3 | 3 | 3 | 27 | Human pin; confidence | | AI-WSE-001 | |
| AI-08 | Offline unnoticed | Crash | No advisories | Rely on absence | HS-16 cousin | 3 | 3 | 2 | 18 | Explicit AI offline strip | | AI-DOWN-001 | Manual |

## 2.14 Audit storage & database

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| AUD-01 | Post-seal UPDATE succeeds | Bug | Rewrite history | HS-28 | 4 | 2 | 2 | 16 | Immutability triggers; tests | | AUD-SEAL-001 | |
| AUD-02 | Chain break on export undetected | Bug | Bad package | HS-13 | 3 | 2 | 2 | 12 | Verify on export fail closed | | AUD-EXP-001 | |
| AUD-03 | Wrong case_id bind | Logic | Mixed evidence | HS-11 cousin | 4 | 2 | 2 | 16 | Case pin; pairing auth | | CASE-BIND-001 | |
| AUD-04 | Purge under legal hold | Misconfig | Spoliation | Legal HS | 3 | 2 | 2 | 12 | Hold flag blocks | | AUD-HOLD-001 | |

## 2.15 Cybersecurity

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| CYB-01 | Unsigned FW accepted | Verify skip | Own device | Broad | 5 | 2 | 2 | 20 | Secure boot | | CYB-BOOT-001 | |
| CYB-02 | Session without auth | Bug | Inject | HS-09 | 4 | 2 | 2 | 16 | Join mandatory | | CYB-JOIN-001 | |
| CYB-03 | Supervisor disabled by circulator | Authz bug | Forbid bypass | HS-01/02 | 5 | 2 | 2 | 20 | RBAC; dual control | | CYB-RBAC-001 | |
| CYB-04 | Cloud on by default | Config | PHI exfil | HS-29 | 4 | 2 | 2 | 16 | Default off test | | CYB-CLOUD-001 | |

## 2.16 Hospital integration

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| INT-01 | Wrong ADT patient | HIS error | Wrong banner | HS-11 | 5 | 2 | 2 | 20 | Confirm gate; stale | Hurry click-through | INT-ADT-001; HF-S1 | Manual |
| INT-02 | ORU sends count OBX | Integrator misuse | Legal misuse | HS-01 | 4 | 2 | 3 | 24 | ICD forbid; conformance test | Hospital custom | INT-FHIR-001 | |
| INT-03 | IdP down | Outage | Login fail | Delay | 2 | 3 | 2 | 12 | Break-glass audited | Abuse break-glass | INT-IDP-001 | |

## 2.17 Nurse workflow / HFE

| ID | Failure | Cause | Local | System | Hazard | S | O | D | RPN | Control | Residual | Test | Fallback |
|----|---------|-------|-------|--------|--------|---|---|---|-----|---------|----------|------|----------|
| HFE-01 | Believes AI counted | Mental model | Skip manual count | **HS-01** | 4 | 3 | 3 | 36 | Training; watermark; probe | Culture | HF-KNOW-001 | Policy enforce counts |
| HFE-02 | Ignores degraded strip | Fatigue | Fly blind | HS-16 | 3 | 4 | 3 | 36 | Strip design; education | | HF-DEG-001 | |
| HFE-03 | Accidental emergency | Hip hit | Soft suppress | HS-06 mild | 2 | 3 | 2 | 12 | Hold confirm | | HF-EMER-001 | |
| HFE-04 | Incomplete handover rush | Time pressure | Miss items | HS-13 | 4 | 4 | 3 | 48 | Force open items; dual attest | Workarounds | HF-HAND-001 | Charge present |
| HFE-05 | Closing calm screen | “Empty calm” UX | Complacency | HS-01/14 | 3 | 3 | 4 | 36 | Closing window elevate | | HF-CLOSE-001 | Checklist |

---

# 3. EXPLICIT FAULT TREES

## 3.1 FTA-FR — False reassurance → abbreviated/skipped manual count

```
TOP: Manual count abbreviated/skipped because of System trust
├─ OR1 System presented count-like authority
│   ├─ legal_count / tally field displayed or exported
│   ├─ AI said count correct / N missing
│   ├─ UI summed tag_ids_observed
│   └─ FHIR/HL7 Quantity sponge count
├─ OR2 System presented closure authority
│   └─ “safe to close” / green full-screen safe
├─ OR3 Device signals misread as count-complete
│   ├─ SST LED green interpreted as inventory OK
│   └─ SWC flash interpreted as “all accounted”
├─ OR4 Process/AI silence misread as “all good”
│   ├─ Calm S4 home + no open items (items not configured)
│   └─ Advisories silenced and forgotten
└─ AND human/org pressures
    ├─ Production pressure
    ├─ Incomplete training / knowledge decay
    └─ Normalization of deviance
```

**Minimal cut sets of concern:** (OR1 any) ; (OR3 + training fail) ; (OR4 + closing pressure).  
**Controls:** eliminate OR1/OR2 by design; constrain OR3 semantics; HF against OR4; policy.  
**Unproven:** real rate of OR3/OR4 in live OR.

## 3.2 FTA-ME — Missing physical evidence of true disposal/movement

```
TOP: True physical passage/movement leaves no usable evidence
├─ AND sensors all miss
│   ├─ RFID miss (tag fail/orient)
│   ├─ IR miss or failed
│   ├─ Impulse miss / threshold
│   ├─ Cam occluded
│   └─ Mass flat (light item/stuck)
├─ OR evidence dropped
│   ├─ Q2 drop under congestion without log notice
│   ├─ Island buffer overflow
│   └─ Sig fail quarantine of good device (key mismatch)
└─ OR fusion rejects
    ├─ SYNC_LOST κ policy too strict + no OBS store review
    └─ Single-channel suppressed from user view entirely
```

**Controls:** multi-modal; buffer; store OBS even if weak FUS; degraded UX honesty.  
**Residual:** untagged + dirty + failed secondary still misses — **manual count remains essential**.

## 3.3 FTA-SD — Sensor disagreement handled dangerously

```
TOP: Disagreement produces false certainty OR unusable chaos
├─ OR silent resolution to single story without annotation
├─ OR alert storm on every conflict (fatigue)
├─ OR operator picks comforting channel only
└─ OR AI narrates resolved story without conflict flags
```

**Controls:** C-01…C-12 retain both sides; severity caps on single channel; NLG must show conflict.  
**Test:** FUS-CONF-001; AI-NLG-001.

## 3.4 FTA-EM — Emergency workflow desynchronization

```
TOP: Emergency causes loss of safety-relevant state or suppressed must-not-lose signals
├─ OR P0 device hazards suppressed with soft advisories
├─ OR case_id / phase / open discrepancy state lost on mode toggle
├─ OR post-clear no re-entry to count-process / timeout nodes
├─ OR dual users conflict (one clears emergency other assumes still on)
└─ OR high-rate audit fill disk → later loss
```

**Controls:** AI-016; state persistence; re-entry WARNINGs; storage reserve for emergency capture.  
**Unproven:** multi-user crisis HF.

## 3.5 FTA-AI — Audit integrity failure

```
TOP: Sealed case not trustworthy
├─ OR post-seal mutation without amend trail
├─ OR hash chain not checked on export
├─ OR signing key compromise
├─ OR wrong case merge
├─ OR time rewrite hides sequence
└─ OR incomplete Q0 under acknowledged “success” export
```

**Controls:** immutability; export verify fail-closed; TPM keys; case bind; clock anomaly INT.  
**Residual:** insider with dual control compromise — organizational.

---

# 4. CROSS-CUTTING RESIDUAL TOP 10 (PROTOTYPE PRIORITY)

| Rank | Item | Why first |
|------|------|-----------|
| 1 | HS-01 false assurance / count misconception | Doctrine-critical; HF + NOCOUNT |
| 2 | FMEA AI-04 false ALIGNED | High RPN; data missing |
| 3 | RFID multipath + ghost | Physics; needs fixture |
| 4 | SWC bypass | Workflow reality |
| 5 | Sync loss misuse | Easy to get wrong in SW |
| 6 | IMU freefall residual | Mechanical+test |
| 7 | Emergency P0 path | Safety critical unit tests |
| 8 | Seal immutability | DB design proof |
| 9 | Wrong patient confirm click-through | HF |
| 10 | Feature creep toward counting | Governance |

---

# 5. TRACE TO SRS / VER (SAMPLE)

| FMEA/FTA | SRS | VER |
|----------|-----|-----|
| SST-07, RFID-06, FTA-FR | FNC-003, HFE-009/010/017, SAF-012 | NOCOUNT-001, HF-KNOW-001 |
| AI-01/02 | AI-002, FNC-014 | AI-FORBID-001 |
| FUS-01/02 | NFR-019/020 | FUS-FA-001, FUS-MISS-001 |
| COM-02 | FNC-080, NFR-010 | SYNC-LOSS-001 |
| AUD-01 | AUD-001/007 | AUD-SEAL-001 |
| CYB-01 | CYB-013 | CYB-BOOT-001 |

---

# 6. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Risk Manager | | |
| Systems | | |
| Clinical Safety | | |
| V&V | | |

*End ORSP-FMEA-001 Rev A*
