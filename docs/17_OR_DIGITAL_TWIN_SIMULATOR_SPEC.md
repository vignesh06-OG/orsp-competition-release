# ORSP-SIM-001 — OR DIGITAL TWIN / EVENT SIMULATOR SPECIFICATION
### Engineering Validation Only

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-SIM-001 |
| **File** | 17_OR_DIGITAL_TWIN_SIMULATOR_SPEC.md |
| **Revision** | A |
| **Status** | Released for simulator design — **not implemented** |
| **Upstream** | ICD-001; SF-001; AI-ARCH; VPM-001 adversarial list |
| **CRITICAL LABEL** | Ground truth is **engineering validation only**. **Never** represent simulator truth as clinical legal count or count-of-record. |

---

# 1. PURPOSE

Provide a software-only **digital twin** that generates realistic, controllable OR-related event streams conforming to ORSP-ICD device/human/hospital contracts so that fusion, AI, audit, cyber, and workflow logic can be tested before and alongside hardware.

---

# 2. ARCHITECTURAL SEPARATION (NON-NEGOTIABLE)

```
 ┌─────────────────────────────────────────┐
 │  WORLD MODEL (GROUND TRUTH)             │
 │  - true physical objects & acts         │
 │  - true times & positions               │
 │  - ENGINEERING ONLY                     │
 │  - never exported as clinical count     │
 └─────────────────┬───────────────────────┘
                   │ renders through
                   ▼
 ┌─────────────────────────────────────────┐
 │  SENSOR EMULATION LAYER                 │
 │  - imperfect OBS_* per physics models   │
 │  - faults, noise, dropout, spoof modes  │
 └─────────────────┬───────────────────────┘
                   │ ICD DEV-EVT / HUM / HOSP
                   ▼
 ┌─────────────────────────────────────────┐
 │  SYSTEM UNDER TEST (fusion/AI/audit)    │
 └─────────────────────────────────────────┘
```

**Banned:** SUT reading ground-truth count registers.  
**Allowed:** Test harness comparing FUS outputs to ground-truth acts **offline** in scoring tools labeled `eng_only`.

---

# 3. SIMULATOR CONTEXTS

| Context | Description |
|---------|-------------|
| `bench_unit` | Single throat or tray |
| `or_room` | SST+SWC+Hub+staff roles |
| `adversarial` | Scripted attacks |
| `monte_carlo` | Randomized seeds for metrics |
| `replay` | Play recorded eng sessions |

---

# 4. WORLD MODEL ENTITIES

| Entity | Attributes (eng) |
|--------|------------------|
| ItemInstance | eng_id, class (sponge, instrument, soft_good, unknown), mass_g_true, tagged bool, tag_id, soil_state, clump_group_id |
| TrayZone | zone_id, contents[] |
| Throat | passage queue |
| Bag | contents[], mass_true |
| StaffAgent | role, location, busy |
| CaseSession | phase_true, emergency_flag_true |
| Environment | noise_db, metal_multipath_index, lighting |

**eng_id** never appears on clinical ICD outputs.

### Ground-truth event types (internal)

`GT_ITEM_CREATED`, `GT_PLACE_ON_TRAY`, `GT_REMOVE_FROM_TRAY`, `GT_DISPOSE_PASS`, `GT_BYPASS_DISPOSE`, `GT_CLUMP_FORM`, `GT_EMERGENCY_START/END`, `GT_HANDOVER`, `GT_PROTOCOL_SKIP`, etc.

---

# 5. SCENARIO LIBRARY (REQUIRED)

Each scenario: id, seed, timeline, fault injectors, expected eng assertions (not clinical).

| ID | Scenario | Key injectors |
|----|----------|---------------|
| SCN-01 | Item introduction & tray place | RFID+mass |
| SCN-02 | Item movement multi-zone | zone churn |
| SCN-03 | Nominal disposal tagged | full multi-modal |
| SCN-04 | Rapid 30 disposals / 60 s | stress |
| SCN-05 | Hemorrhage emergency additions | emergency + rate |
| SCN-06 | Clumped bloody sponges | cam fail, mass merge |
| SCN-07 | Sensor dropout RFID | ablate |
| SCN-08 | Sensor dropout IR | ablate |
| SCN-09 | Sensor dropout cam/mic | ablate |
| SCN-10 | Disagreement RFID vs mass | C-01/C-02 |
| SCN-11 | RFID collision multipath ghosts | ghosts |
| SCN-12 | Load drift ramp | drift_high |
| SCN-13 | IR false triggers fluid | false preamble |
| SCN-14 | Camera occlusion | fog flag |
| SCN-15 | Mic loss + OR noise | high_noise |
| SCN-16 | Time-sync degradation | skew schedule |
| SCN-17 | Handover with conflict | HUM mismatch |
| SCN-18 | Protocol drift timeout skip | incision before timeout |
| SCN-19 | Network outage island | link down |
| SCN-20 | Power outage glitches | brownout flags |
| SCN-21 | Cyber tamper unsigned OBS | bad sig |
| SCN-22 | Replay attack | old case_id |
| SCN-23 | SWC bypass bag mass only | C-07 |
| SCN-24 | Simultaneous multi-zone + dispose | concurrency |
| SCN-25 | Shift change during emergency | parallel flags |
| SCN-26 | PTP loss during burst | SYNC_LOST |
| SCN-27 | Spoofed high-rate spam DoS | QoS |
| SCN-28 | Clock step backward | INT_CLOCK |
| SCN-29 | Liner missing | liner sense |
| SCN-30 | Post-emergency re-entry gap | clear emergency without count attest |

---

# 6. SENSOR EMULATION MODELS (BEHAVIORAL)

## 6.1 RFID
- Detect prob = f(orientation, distance, multipath_index, soil, power_profile)  
- Ghost generator spawns false tag_ids with multipath_suspect  
- Collision delays inventory completion  

## 6.2 Load
- mass_obs = mass_true + bias + drift(t) + noise + lean_force  
- Impulse kernel on passage  

## 6.3 IR
- Beam break from geometry occupancy + false fluid events  
- Dual timing for direction  

## 6.4 Camera
- Feature confidence drops with soil/occlusion; dropout flag  

## 6.5 Mic
- Flap energy vs noise floor  

## 6.6 IMU
- Freefall when world tray accel; stuck-axis fault mode  

## 6.7 Moisture/env
- Inject wet → HAZ  

## 6.8 Link
- Packet drop, delay, reorder, disconnect schedules  

## 6.9 Crypto fault modes
- Wrong key, stripped sig, replay buffers  

---

# 7. OUTPUT CONTRACTS

Emits ICD-compatible messages:

- `ORSP.IF.DEV.EVT.v1` OBS_*/HAZ_*/HLT_*  
- `HUM_*` via virtual nurse agent or script  
- Optional HL7 ADT samples  
- Sync status stream  

Transport: TCP/WebSocket/file pcap to Sensor Manager adapter.

### Headers
Include `sim_source: true` on eng builds only — **must be stripped/ignored in production builds** (production devices never set this). SUT production path shall not require it.

---

# 8. DETERMINISTIC SEEDS & REPLAY

| Mechanism | Spec |
|-----------|------|
| Global seed | uint64 |
| Scenario file | YAML/JSON timeline (design) |
| Record | All GT + OBS to eng bundle |
| Replay | Bit-identical OBS if seed+version match |

Version pin: `sim_physics_version`, `scenario_version`.

---

# 9. SCORING HARNESS (ENG ONLY)

| Score | Definition |
|-------|------------|
| Detection recall | GT_DISPOSE_PASS with any usable OBS/FUS |
| False HIGH rate | FUS HIGH without GT pass |
| Conflict correctness | disagreements annotated |
| NOCOUNT | zero forbidden fields |
| Latency | vs GT time |
| Drop | lost Q0 |

Reports watermarked **ENGINEERING METRICS — NOT CLINICAL PERFORMANCE**.

---

# 10. DIGITAL TWIN STAFF / WORKFLOW AGENTS

Simple state machines:

- CirculatorAgent: can ignore advisories with probability (misuse tests)  
- ScrubAgent: toss items  
- ChargeAgent: overrides  

Used for HF-in-the-loop later; not clinical predictive models.

---

# 11. NON-GOALS

- Photoreal surgical graphics  
- Predicting real RSI incidence  
- Replacing wet-lab RFID characterization entirely  
- Training clinical staff as a medical device alone  

---

# 12. MODULE BREAKDOWN (FOR FUTURE CODE — NOT NOW)

| Module | Responsibility |
|--------|----------------|
| `world_model` | GT state |
| `physics_rfid/load/ir/...` | Emulators |
| `scenario_runner` | Timeline |
| `fault_injector` | Schedules |
| `icd_emitter` | Messages |
| `eng_scorer` | Offline metrics |
| `viz_timeline` | Eng debug UI optional |

---

# 13. ACCEPTANCE OF SIMULATOR ITSELF

| Criterion | |
|-----------|--|
| Emits valid ICD schemas | |
| Cannot feed GT counts into SUT APIs | |
| SCN-01…30 runnable | |
| Seed replay stable | |
| Watermarks eng outputs | |

---

# 14. RISKS OF SIMULATOR MISUSE

| Misuse | Control |
|--------|---------|
| Marketing eng recall as clinical | REG claim gate; watermarks |
| Tuning fusion to sim artifacts | Hold-out real hardware suites mandatory |
| Ignoring real multipath | RF fixture still required |

---

# 15. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Systems / Sim Owner | | |
| V&V | | |
| Clinical Safety (doctrine) | | |

*End ORSP-SIM-001 Rev A*
