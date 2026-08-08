# OPERATING ROOM SAFETY PLATFORM
## SENSOR FUSION & EVENT PROCESSING ARCHITECTURE
### Design History File — Design Output / Architecture Specification

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-SF-001 |
| **Title** | Sensor Fusion & Event Processing Architecture |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Classification** | Controlled Design Output; Design History File (DHF) artifact |
| **Audience** | FDA reviewers; ISO 13485 design & development; IEC 62304 software safety class architects (behavioral/interface level only); IEC 60601 systems engineers; clinical engineering; cybersecurity (IEC 81001-5-1); risk management (ISO 14971) |
| **Author role** | Chief Hardware Systems Engineer / Systems Architect — Sensing & Evidence Path |
| **Upstream frozen inputs** | ORSP-HW-ARCH-001 Rev A; ORSP-AI-ARCH-001 Rev A; ORSP-UX-WF-001 Rev A |
| **Modification policy** | This document shall **not** alter upstream frozen documents. Conflicts → change control board (CCB). |
| **Scope** | Multi-modal event generation, time synchronization, fusion, confidence, conflict resolution, health monitoring, evidence integrity, interfaces, and validation metrics. |
| **Out of scope** | Application source code; UI layouts; AI model training procedures; deterministic legal counting algorithms; therapeutic control of surgical energy devices. |

---

# DOCUMENT CHANGE HISTORY

| Rev | Date | Description | Author |
|-----|------|-------------|--------|
| A | 2026-08-07 | Initial release — Sensor Fusion & Event Processing Architecture | Systems Engineering |

---

# 1. OVERALL SENSOR FUSION PHILOSOPHY

## 1.1 Mission of the Sensing Path

The sensing and fusion path exists to generate **time-ordered, multi-modal, integrity-protected clinical evidence** of physical activity around the sterile field and disposal pathway. Evidence supports:

- Workflow monitoring  
- Protocol drift detection (order/presence of process attestations and physical patterns)  
- Anomaly detection  
- Handover evidence review  
- Emergency audit capture  
- Risk features related to **process gaps**  
- Human-readable audit timelines  

Evidence does **not** replace nursing judgment, mandated manual counts, or the official hospital count record.

## 1.2 Evidence Generation Principle

```
 PHYSICAL WORLD
       │
       ▼
 SENSOR TRANSDUCTION  ──►  RAW SAMPLES / FRAMES / TAG REPORTS
       │
       ▼
 DETECTION  ──►  CANDIDATE PHYSICAL OCCURRENCES (channel-local)
       │
       ▼
 TIME SYNC + QUALITY GATING
       │
       ▼
 FUSION  ──►  CORROBORATED EVIDENCE OBJECTS (multi-channel)
       │
       ▼
 CONFIDENCE + CONFLICT ANNOTATION
       │
       ▼
 DOWNSTREAM CONSUMERS (intelligence layer, audit, human display contracts)
```

**Definition — Evidence Object:**  
A structured, immutable-after-seal record that asserts: *“At time T±ε, in location L, a physical occurrence of class C was supported by channel set S with confidence κ and conflict state χ.”*

Evidence Objects are **descriptive**, not **prescriptive**. They do not authorize cavity closure or declare legal count totals.

## 1.3 Deterministic vs Non-Deterministic Evidence

| Class | Definition | Examples in this system | Permitted use |
|-------|------------|-------------------------|---------------|
| **Deterministic evidence (channel-local)** | Repeatable transduction result under defined test conditions; binary or scalar from a single calibrated transducer path with pass/fail criteria | IR beam broken true/false; load cell ADC code within cal; IMU freefall flag; moisture tape conductivity above threshold; tag EPC string read at antenna N | Device hazard alarms; sensor health; hardware interlocks that are fail-open for care; integrity checks |
| **Corroborative / fused evidence (multi-modal)** | Probabilistic or multi-condition agreement that a real-world disposal, removal, shock, or zone occupancy pattern occurred | “Disposal passage” supported by IR + mass impulse + RFID within window; “tray disturbance” by mass + RFID churn | Workflow, anomaly, audit narrative inputs |
| **Interpretive intelligence (out of scope detail here; consumer)** | Models that infer phase, drift, risk | WSE phase, risk scores | Advisory only per ORSP-AI-ARCH-001 |
| **Legal deterministic counting** | Authoritative arithmetic of sponges/instruments/sharps for regulatory count | Manual nurse count; hospital count sheet; barcode tally systems designated by hospital as count-of-record | **FORBIDDEN as an output of this fusion architecture** |

### 1.3.1 Explicit prohibition — no legal counting

The fusion layer **shall not**:

1. Emit fields named or equivalent to `legal_count`, `sponge_total`, `running_tally`, `items_remaining`, `count_is_correct`.  
2. Maintain a fused integer inventory asserted as case truth for closure.  
3. Resolve multi-tag inventories into a sole-authority total for clinical sign-off.  
4. Suppress or auto-complete mandated human count-process steps based on fused events.  

The fusion layer **may**:

1. Emit **event occurrences** (e.g., `DISPOSAL_PASSAGE_EVIDENCE`, `ZONE_TAG_OBSERVED`, `MASS_DELTA_EVIDENCE`).  
2. Emit **qualitative rates** (e.g., high/medium/low zone churn) as observations.  
3. Emit **sets of tag IDs observed in a window** as raw evidence lists without summing to a clinical total.  
4. Support human review of “what sensors saw” during discrepancy procedures initiated by humans.

## 1.4 Design Tenets

| ID | Tenet |
|----|-------|
| SF-T1 | **Fail open for care** — fusion failure never physically blocks disposal or manual count. |
| SF-T2 | **Fail closed for integrity** — evidence that cannot be authenticated is marked untrusted, not silently presented as gold. |
| SF-T3 | **Multi-modal preference** — single-channel clinical advisories require higher thresholds than multi-channel corroborated events. |
| SF-T4 | **Time is a safety parameter** — unsynchronized data shall not be fused into high-confidence clinical evidence. |
| SF-T5 | **Health before inference** — unhealthy channels are ablated from fusion, not trusted at full weight. |
| SF-T6 | **Explainability** — every fused object cites contributing channel event IDs. |
| SF-T7 | **Separation of powers** — deterministic device hazards (moisture, freefall, battery) bypass probabilistic fusion delay. |
| SF-T8 | **No silent correction** — conflicts are retained, not averaged away without annotation. |

## 1.5 Relationship to Risk Management (ISO 14971)

Hazard themes controlled in part by this architecture:

- Misleading evidence leading to false assurance  
- Alert fatigue from un-fused nuisance detections  
- Loss of audit trail after adverse event  
- Desynchronized multi-sensor false stories  
- Tampered or replayed events  
- Operator belief that fused evidence equals legal count (use error — mitigated by labeling contracts and forbidden fields; residual risk accepted only with training & IFU)

Residual risks are accepted only with documented mitigations in the risk file; this document provides design controls for those mitigations.

---

# 2. EVENT SOURCES

## 2.1 Source registry

| Source ID | Transducer | Physical measurand | Primary appliance | Deterministic core? | Typical clinical evidence contribution |
|-----------|------------|--------------------|-------------------|---------------------|----------------------------------------|
| SRC-RFID | HF/UHF RFID reader + antenna | Tag ID presence, RSSI, phase, antenna zone | SST, SWC | Tag report deterministic at air interface; interpretation of “item state” is not legal count | Zone observation, liner ID, tagged passage |
| SRC-LOAD | Strain / load cell + ADC | Force/mass and deltas | SST array, SWC bag, SWC throat impulse | Calibrated mass within uncertainty is deterministic scalar | Disturbance, passage impulse, bag present weight band |
| SRC-IR | Dual IR break-beam | Beam occlusion order/direction | SWC throat | Beam state deterministic | Passage detect, direction |
| SRC-CAM | Global-shutter mono camera + IR illum | Optical scene embeddings / passage snapshot | SWC throat window | Image capture deterministic; content classification corroborative | Passage shape corroboration, occlusion quality |
| SRC-MIC | MEMS microphone + membrane | Acoustic energy / flap-drop signature embeddings | SWC, optional SST | SPL sample deterministic; class label corroborative | Flap event corroboration, noise floor |
| SRC-IMU | 6-axis IMU | Acceleration, angular rate, tilt, shock | SST, SWC base | Threshold freefall/shock deterministic hazard path | Drop, collision, transport, tip |
| SRC-ENV | Temp, RH, optional VOC; moisture tapes | Environment + ingress | All sealed bays | Moisture threshold = deterministic hazard | Storage envelope, seal breach, derating |

## 2.2 Source detailed specifications (behavioral)

### 2.2.1 SRC-RFID

**Outputs (logical):**  
`TagObservation` { tag_id, antenna_id, zone_id, rssi, phase_optional, inventory_session_id, ts_device }

**Operating modes:**  
- Event-triggered inventory (preferred)  
- Periodic heartbeat inventory of gold/reference tags only  
- Throat confined burst on IR preamble (SWC)  

**Quality flags:** multipath_suspect, collision_window, low_rssi, regulatory_power_derate, antenna_vswr_fault  

**Shall not:** accumulate tag_id lists into a field presented as remaining count.

### 2.2.2 SRC-LOAD

**Outputs:**  
`MassSample` { cell_id | array_id, force_n_or_mass_g, tare_id, ts_device }  
`MassDeltaEvidence` { delta_g, window_ms, baseline_stability, ts_device }  
`ImpulseEvidence` { peak, duration_ms, ts_device } (throat)

**Quality flags:** untared, drift_high, overload, thermal_comp_active, cal_expired  

**Calibration state** is part of health (Section 6).

### 2.2.3 SRC-IR

**Outputs:**  
`BeamState` { beam_id, blocked:bool, ts_device }  
`PassagePreamble` { direction: IN|OUT|UNKNOWN, dt_beams_ms, ts_device }

**Quality flags:** dual_mismatch, ambient_flood, dirty_lens_suspect, emitter_fault  

Dual beams vertically spaced (design ~40 mm per HW-ARCH) enable direction and reduce single-beam chatter.

### 2.2.4 SRC-CAM

**Outputs:**  
`SnapshotRef` { frame_id, ts_device, exposure, illuminator_on }  
`OpticalPassageFeatures` { embedding_id or feature_vector_ref, motion_blob_area, ts_device }  
**Default retention:** features + sparse snapshots on fused events; continuous video not required for core claims.

**Quality flags:** fog, low_light, washout, window_occluded, illuminator_fault  

### 2.2.5 SRC-MIC

**Outputs:**  
`AcousticEvent` { energy_envelope, signature_ref, ts_device }  
`NoiseFloor` { dbfs_or_spl_proxy, ts_device }

**Quality flags:** high_noise, wind_buffet, mic_fault  

### 2.2.6 SRC-IMU

**Outputs:**  
`ImuSample` (high rate internal)  
`ShockEvent` { peak_g, ts_device }  
`FreefallEvent` { duration_ms, ts_device } **hazard path**  
`TiltEvent` { degrees, sustained_ms, ts_device }

**Quality flags:** saturated, stuck_axis, cal_drift  

### 2.2.7 SRC-ENV

**Outputs:**  
`EnvSample` { temp_c, rh_pct, ts_device }  
`MoistureAlarm` { location_id, ts_device } **hazard path**  
`EnvelopeViolation` { param, limit, ts_device }

## 2.3 Logical event taxonomy (normalized)

All sources normalize into one of:

| Event family | Code prefix | Description |
|--------------|-------------|-------------|
| Observation | `OBS_*` | Channel saw something; not yet fused |
| Hazard | `HAZ_*` | Deterministic safety/device hazard |
| Health | `HLT_*` | Sensor/device health |
| Fusion | `FUS_*` | Multi-modal corroborated evidence object |
| Integrity | `INT_*` | Signing, tamper, sync loss |
| Human | `HUM_*` | Declarations from nurse station (not sensors; time-aligned) |

---

# 3. EVENT LIFECYCLE

## 3.1 State machine (normative)

```
                    ┌─────────────┐
                    │    IDLE     │
                    │ (armed,     │
                    │  healthy)   │
                    └──────┬──────┘
                           │ transducer activity / threshold cross
                           ▼
                    ┌─────────────┐
                    │  DETECTION  │  channel-local candidate
                    └──────┬──────┘
                           │ attach ts_device
                           ▼
                    ┌─────────────┐
                    │ TIMESTAMP   │  device clock capture
                    └──────┬──────┘
                           │ map to timeline domain
                           ▼
                    ┌─────────────┐
                    │SYNCHRONIZA- │  to hub master time;
                    │    TION     │  compute ts_utc / ts_case
                    └──────┬──────┘
                           │ quality gate (sync, health)
                           ▼
              ┌────────────┴────────────┐
              │ reject/hold             │ admit
              ▼                         ▼
       ┌─────────────┐           ┌─────────────┐
       │ QUARANTINE  │           │   FUSION    │  associate in windows
       │ (unsynced / │           └──────┬──────┘
       │  unhealthy) │                  │
       └─────────────┘                  ▼
                                 ┌─────────────┐
                                 │ CONFIDENCE  │  score + conflict state
                                 └──────┬──────┘
                                        │
                        ┌───────────────┼───────────────┐
                        ▼               ▼               ▼
                 ┌────────────┐  ┌────────────┐  ┌────────────┐
                 │   ALERT    │  │  EVIDENCE  │  │  CONSUMER  │
                 │  DISPATCH  │  │  STORAGE   │  │  BUS (AI / │
                 │ (priority) │  │  (WORM-ish)│  │   audit)   │
                 └────────────┘  └──────┬─────┘  └────────────┘
                                        │
                                        ▼
                                 ┌─────────────┐
                                 │   AUDIT     │
                                 │  TIMELINE   │
                                 │  BINDING    │
                                 └─────────────┘
```

## 3.2 Stage definitions

### 3.2.1 IDLE
Channels armed per profile (normal / emergency / low-power implant). Heartbeats flow. No candidate clinical evidence.

### 3.2.2 DETECTION
Local detector asserts a candidate:
- IR edge  
- Mass delta > adaptive threshold  
- RFID tag appearance/disappearance in zone vs prior dwell  
- Acoustic energy burst  
- IMU shock/freefall  
- Moisture conductivity  

Detection is **channel-local** and may be noisy.

### 3.2.3 TIMESTAMP
Each candidate receives:
- `ts_device` — monotonic device counter / RTC  
- `seq` — monotonic sequence per source  
- `clock_domain_id` — which oscillator domain  

### 3.2.4 SYNCHRONIZATION
Edge hub maps `ts_device` → `ts_global` using Section 4.  
If skew exceeds limits → event goes to **QUARANTINE** with `INT_SYNC_DEGRADED` or is admitted with hard cap on confidence (Section 8).

### 3.2.5 FUSION
Association of candidates into Evidence Objects using spatial scope + temporal windows + physics priors (Section 7).  
**No counting arithmetic as clinical output.**

### 3.2.6 CONFIDENCE
Compute κ ∈ [0,1], conflict vector χ, contributing IDs, ablation notes (Section 8–9).

### 3.2.7 ALERT
If severity mapping warrants, dispatch per priority matrix (Section 5).  
Hazard path may short-circuit fusion (SF-T7).

### 3.2.8 EVIDENCE STORAGE
Append-only store with integrity (Section 11). Retention per hospital policy.

### 3.2.9 AUDIT TIMELINE
Evidence Object IDs bind to audit timeline entries (consumer: M7). Fusion guarantees citation capability; narrative generation is not specified here.

## 3.3 Lifecycle timing annotations (targets)

| Transition | Nominal budget |
|------------|----------------|
| Detection → Timestamp | ≤ 1 ms device |
| Timestamp → Sync map at hub | ≤ 20 ms |
| Sync → Fusion window close | window-defined (50–500 ms typical classes) |
| Fusion → Confidence | ≤ 10 ms |
| Confidence → Alert bus | ≤ 50 ms |
| Confidence → Durable store ack | ≤ 100 ms local NV |

End-to-end advisory path remains consistent with ORSP-AI-ARCH-001 (~1 s class for soft advisories; faster for hazards).

---

# 4. TIME SYNCHRONIZATION

## 4.1 Clock architecture

```
                    ┌──────────────────────────────────────┐
                    │     HOSPITAL TIME REFERENCE (opt.)   │
                    │     NTP/PTP grandmaster / EHR time   │
                    └──────────────────┬───────────────────┘
                                       │ (best effort)
                                       ▼
                    ┌──────────────────────────────────────┐
                    │           EDGE HUB MASTER            │
                    │  • Primary: TCXO / OCXO disciplined  │
                    │  • PTP Ordinary/Boundary Clock       │
                    │  • Case epoch t_case_start           │
                    │  • Issues sync pulses / PTP follow   │
                    └───────────┬────────────┬─────────────┘
                                │            │
              wired preferred   │            │  wireless backup
                                ▼            ▼
                    ┌───────────────┐  ┌────────────────┐
                    │ SST CLOCK     │  │ SWC CLOCK      │
                    │ DOMAIN        │  │ DOMAIN         │
                    │ • local TCXO  │  │ • local TCXO   │
                    │ • PTP slave   │  │ • PTP slave    │
                    │   or PPS/     │  │   or PPS/      │
                    │   sync frame  │  │   sync frame   │
                    └───────────────┘  └────────────────┘
```

### 4.1.1 Time domains

| Domain | Symbol | Use |
|--------|--------|-----|
| Device monotonic | `ts_mono` | Interval measurement immune to step |
| Device wall estimate | `ts_device_utc_est` | Pre-sync |
| Hub global | `ts_global` | Fusion authority time |
| Case relative | `ts_case` | Audit readability (`ts_global - t_case_start`) |
| Hospital | `ts_hospital` | Best-effort label for EHR join; never sole fusion clock |

## 4.2 PTP profile (design intent)

- **IEEE 1588 / PTP** over Ethernet where wired docking or PoE fabric exists.  
- Profile target: telecom/hybrid or medical campus profile as facility allows; default **end-to-end delay mechanism**, peer-delay if switching fabric supports.  
- When PTP unavailable: **proprietary sync frames** over medical circular link at ≥ 1 Hz + free-run TCXO.  
- Wireless-only islands: BLE/Wi-Fi time transfer as **degraded** class with widened fusion windows and confidence caps.

## 4.3 Timestamp precision

| Location | Resolution | Accuracy target (synced steady state) |
|----------|------------|----------------------------------------|
| IR beam edge | 100 µs | ± 250 µs vs hub |
| Load impulse peak | 1 ms | ± 2 ms |
| RFID inventory report | 1 ms | ± 5 ms (air collision dependent) |
| Camera frame mid-exposure | 1 ms | ± 2 ms + exposure/2 annotated |
| Mic event peak | 1 ms | ± 3 ms |
| IMU freefall | 1 ms | ± 2 ms |
| Hub stamped human button | 1 ms | ± 1 ms (local) |

## 4.4 Maximum allowed skew

| Sync class | Max \|ts_device_mapped − ts_global\| | Fusion policy |
|------------|--------------------------------------|---------------|
| **SYNC_HARD** | ≤ 2 ms | Full confidence ceiling allowed |
| **SYNC_NOMINAL** | ≤ 10 ms | Normal multi-modal fusion |
| **SYNC_SOFT** | ≤ 50 ms | Confidence ceiling κ ≤ 0.70; widen windows |
| **SYNC_DEGRADED** | ≤ 200 ms | κ ≤ 0.40; ADVISORY max from fusion; hazards still live |
| **SYNC_LOST** | > 200 ms or no sync > 5 s | No new high/critical **fused clinical advisories**; quarantine candidates; deterministic HAZ_* still fire locally |

Skew is continuously estimated via sync residuals and gold-tag round-trip where applicable.

## 4.5 Latency budget (sensing path)

```
 t0  Physical occurrence
 t1  Transducer + local detect          ≤ 5 ms   (IR/IMU)
                                        ≤ 50 ms  (RFID inventory burst complete)
                                        ≤ 20 ms  (mass filtered delta)
 t2  Enqueue + link to hub              ≤ 20 ms wired; ≤ 50 ms wireless nominal
 t3  Sync map                           ≤ 5 ms
 t4  Fusion window                      +W (class dependent)
 t5  Confidence + sign                  ≤ 15 ms
 t6  Alert/notify                       ≤ 50 ms
 -----------------------------------------------
 Hazard short-path (IMU freefall, moisture):
 t0 → local HAZ assert                  ≤ 20 ms
 t0 → hub CRITICAL                      ≤ 50 ms wired
```

### 4.5.1 Fusion window classes (W)

| Evidence class | Association window W | Notes |
|----------------|----------------------|-------|
| SWC disposal passage | 200–500 ms | IR preamble opens window |
| SST zone tag dwell change | 300–1000 ms | Anti-collision settle |
| SST mass disturbance | 100–300 ms | |
| Drop/shock | 50–100 ms | |
| Liner bind | 1–3 s | Human paced |
| Emergency high-rate audit pack | sliding 100 ms microbatches | Storage density ↑ |

---

# 5. EVENT PRIORITY MATRIX

## 5.1 Priority levels

| Priority | Name | Delivery | Loss tolerance | Fusion dependency | Examples |
|----------|------|----------|----------------|-------------------|----------|
| **P0** | Critical | Immediate, pre-empt, durable ack | No loss; local buffer + retry until ack or case end | Often **bypasses** probabilistic fusion | `HAZ_MOISTURE`, `HAZ_FREEFALL`, `HAZ_BATTERY_CRITICAL`, `INT_TAMPER`, sync lost during sealed case if policy, seal-integrity faults |
| **P1** | High | Near real-time ≤ 100 ms hub dispatch after confidence | Rare loss only under extreme congestion; never drop without `INT_DROP_LOG` | Prefer fused; single-channel high only if deterministic | Dual-IR passage with direction error storm, SWC bag absent during active case, plate ID mismatch, CRITICAL protocol sensor pattern gates |
| **P2** | Medium | ≤ 500 ms–1 s | Best-effort with buffer | Fused evidence default | `FUS_DISPOSAL_PASSAGE`, `FUS_TRAY_DISTURBANCE`, quality degradations |
| **P3** | Low | ≤ 5 s aggregated | Coalesce allowed | Optional fusion | Env samples, noise floor, RSSI stats, gold-tag heartbeats, cal diagnostics |

## 5.2 Congestion and pre-emption rules

1. P0 always pre-empts P2/P3 processing quanta.  
2. Under bus congestion: coalesce P3; compress P2 feature payloads; **never coalesce distinct P0**.  
3. Emergency profile (from intelligence/human): increase P1/P2 storage rate; still no legal counts.  
4. Alert fan-out respects clinical alarm philosophy contracts (ORSP-UX-WF-001) but priority here is **transport/processing** priority, not color tokens.

## 5.3 Priority assignment authority

| Assigner | May set |
|----------|---------|
| Device local detector | P0 hazards, P3 heartbeats |
| Fusion engine | P1–P3 fused classes per catalog |
| Safety supervisor (AI doc) | May **upgrade** severity display; may not erase P0 evidence |
| Human | May acknowledge alerts; may not delete P0 store records |

---

# 6. SENSOR HEALTH MONITORING

## 6.1 Health state model (per channel)

```
  UNKNOWN ──► HEALTHY ──► DEGRADED ──► FAILED
                 │            │           │
                 └──── RECOVERING ◄───────┘
```

| State | Meaning | Fusion weight multiplier |
|-------|---------|--------------------------|
| UNKNOWN | Pre-BIST or unreported | 0 |
| HEALTHY | Within all gates | 1.0 |
| DEGRADED | Partial capability | 0.3–0.7 (parameterized) |
| FAILED | Unusable | 0 (ablate) |
| RECOVERING | Post-fault monitoring window | ≤ 0.5 until stable dwell |

## 6.2 Heartbeat

| Channel | Heartbeat content | Period | Missed beats → |
|---------|-------------------|--------|----------------|
| RFID | Gold-tag read OR VSWR/self-test tone | 5–10 s | DEGRADED after 2; FAILED after 5 |
| Load | Noise floor variance + bridge sense | 2–5 s | DEGRADED/FAILED |
| IR | Emitter pulse echo / ambient baseline | 2 s | FAILED if no echo |
| Camera | Black-level + illuminator current + entropy | 5 s | DEGRADED fog/low entropy |
| Mic | Bias voltage + noise floor | 5 s | FAILED |
| IMU | Who-am-I + self-test bit | 2 s | FAILED |
| Env/moisture | Resistance band | 1–2 s | P0 if wet |
| Appliance link | Seq gap + link RTT | 1 s | SYNC/health impact |

Heartbeats are P3 unless transition to FAILED/DEGRADED triggers P1 `HLT_*`.

## 6.3 Sensor offline behavior

When FAILED/OFFLINE:

1. Emit `HLT_OFFLINE` with channel_id, last_good_ts, reason.  
2. Ablate channel from fusion weights.  
3. Widen windows or require alternate corroboration sets (Section 7.4 degraded recipes).  
4. Raise UX degraded strip contract (content owned by UX doc).  
5. Continue physical care pathway.

## 6.4 Recovery

1. Automatic BIST pass N consecutive periods.  
2. Enter RECOVERING for dwell time Td (default 60 s).  
3. Optional functional challenge: gold-tag, 100 g mass standard prompt for biomed (not nurse mid-case).  
4. Promote to HEALTHY; emit `HLT_RECOVERED`.  
5. Mid-case recovery shall not retro-rewrite sealed evidence; only forward capability.

## 6.5 Calibration

| Sensor | Cal type | Interval target | In-case policy |
|--------|----------|-----------------|----------------|
| Load cells | Multi-point mass standards | L1 weekly verify; L2 quarterly full | Tare allowed; full cal not mid-sterile |
| IR | Factory geometry; dirty-window baseline | Continuous baseline adapt limited | Wipe throat per IFU |
| Camera | Flat field / illumination check | Quarterly | Auto exposure only |
| RFID | Gold-tag RSSI band + antenna map | Daily BIST; quarterly suite | Power profile change audited |
| IMU | Factory; bias on still | Boot | Stillness detect |
| Env | Reference probe annual | — | — |
| Moisture | Continuity of tape circuit | Continuous | Replace bay if tripped wet |

`cal_expired` forces DEGRADED on mass path and caps related κ.

## 6.6 Diagnostics catalog (extract)

| Code | Meaning | Nurse-relevant? | Biomed |
|------|---------|-----------------|--------|
| HLT_RFID_VSWR | Antenna mismatch | Degraded strip | Yes |
| HLT_MASS_DRIFT | Tare unstable | Degraded | Yes |
| HLT_IR_DIRTY | Ambient/echo anomaly | Wipe prompt | Yes |
| HLT_CAM_FOG | Low entropy / humidity | Degraded vision channel | Yes |
| HLT_MIC_SAT | Acoustic clipped | Ignore mic | Yes |
| HLT_IMU_STUCK | Constant output | Hazard path weak | Yes |
| HLT_MOISTURE | Ingress | CRITICAL device | Yes immediate |
| HLT_SYNC_SOFT | Skew elevated | Degraded evidence | Yes |
| HLT_LINK_GAP | Sequence discontinuity | Possible drop | Yes |

---

# 7. EVIDENCE FUSION LOGIC

## 7.1 Purpose and limits

Fusion answers: **“Did a physical occurrence of class C likely happen, and what supports that claim?”**  
Fusion does **not** answer: **“How many legal countable items remain?”**

## 7.2 Spatial scopes

| Scope ID | Geometry | Sources eligible |
|----------|----------|------------------|
| SCP-SST-ZONE-n | Tray antenna/load quadrant n | RFID zone n, load cells mapped, IMU tray |
| SCP-SST-GLOBAL | Entire tray | All SST |
| SCP-SWC-THROAT | Chute sensing throat | IR, RFID tunnel, cam, mic, impulse load |
| SCP-SWC-BAG | Liner cradle + bag scale | Bag RFID, bag mass, lid hall |
| SCP-ROOM | Coarse | BLE/IMU transport between devices |

Fusion association **requires identical scope** or explicit hierarchical roll-up rules (throat events may link to bag mass within delayed window).

## 7.3 Core fusion pattern — Corroboration sets

An Evidence Object of class C is opened when a **trigger channel** fires, then populated by **supporters** inside window W and scope S.

### 7.3.1 Class: `FUS_DISPOSAL_PASSAGE` (SWC)

**Trigger (any one):**  
- Dual-IR `PassagePreamble` with consistent direction IN-to-bag  
- OR throat impulse above threshold  

**Supporters:**  
- UHF/HF tag observations in tunnel during W  
- Optical passage features above quality  
- Acoustic flap signature  
- Subsequent bag mass increase within W2 (0.5–2 s)  

**Minimum recipes for confidence tiers:** see Section 8.

**Explicit non-output:** number of sponges legally disposed this case.

### 7.3.2 Class: `FUS_TRAY_DISTURBANCE` (SST)

**Trigger:** Mass delta cluster OR multi-zone RFID churn rate cross.  
**Supporters:** IMU micro-shock, additional zones, human phase context (consumer).  
**Output:** qualitative disturbance evidence + optional list of tag_ids observed changing dwell — **list ≠ count authority**.

### 7.3.3 Class: `FUS_ZONE_TAG_OBSERVED`

**Trigger:** Stable tag read in zone for dwell ≥ Dmin.  
**Supporters:** load consistent with presence optional.  
**Output:** observation of tag_id in zone_id — not inventory completeness claim.

### 7.3.4 Class: `FUS_LINER_PRESENCE`

**Trigger:** Liner RFID.  
**Supporters:** bag mass in empty-liner band, lid state.  

### 7.3.5 Class: `FUS_DROP_OR_IMPACT`

**Trigger:** IMU freefall/shock P0/P1.  
**Supporters:** mass spike, acoustic bang.  
**Hazard path asserts even if supporters absent.**

### 7.3.6 Class: `FUS_STERILE_BOUNDARY_RISK_PATTERN` (observation only)

Patterns of churn inconsistent with idle closing phase — **feature for consumers**, not a diagnosis of contamination.

## 7.4 Degraded fusion recipes (normative examples)

| Available channels | Disposal passage policy |
|--------------------|-------------------------|
| IR + RFID + mass + cam + mic | Full recipe; κ ceiling 0.95 |
| IR + RFID + mass | κ ceiling 0.90 |
| IR + mass (no RFID) | κ ceiling 0.75; flag untagged_or_unreadable |
| RFID + mass (IR failed) | κ ceiling 0.65; conflict watch |
| IR only | κ ceiling 0.45; ADVISORY max; label single_channel |
| Cam only | κ ceiling 0.40; often suppress alert; store observation |
| All throat failed | No FUS_DISPOSAL_PASSAGE; bag mass deltas alone → weak OBS only |

## 7.5 Association algorithm (conceptual — not code)

1. Maintain per-scope time-indexed buffers of OBS_*.  
2. On trigger, open Hypothesis H(C, S, t0).  
3. Gather supporters with |t − t0| ≤ W and compatible physics (e.g., direction).  
4. Compute support bitmask + quality-weighted score.  
5. Apply conflict rules (Section 9).  
6. Emit FUS_* or demote to OBS_* only.  
7. Close hypothesis at W or on terminal supporter (bag mass settle).  
8. Never increment a clinical integer tally field.

## 7.6 Human declarations in the timeline

`HUM_*` events (count process started/attested, timeout complete) are **time-aligned peers**, not sensor fusion inputs that create fake mass/RFID. Fusion may note temporal proximity for audit (“disposal evidence during declared count process”) without validating numeric correctness.

---

# 8. CONFIDENCE SCORING

## 8.1 Confidence definition

κ ∈ [0.00, 1.00] = estimated reliability that the **Evidence Object’s class and time/scope labeling** are correct, conditioned on channel health and sync class.

κ is **not** probability of retained item and **not** count accuracy.

## 8.2 Score composition (design model)

```
κ = κ_cap_sync
    × κ_cap_health
    × clamp( w_trigger + Σ (w_i × q_i × c_i) − p_conflict , 0, 1)
```

| Symbol | Meaning |
|--------|---------|
| κ_cap_sync | 1.0 / 0.85 / 0.70 / 0.40 / 0 per SYNC class (Section 4.4) |
| κ_cap_health | min health multipliers of contributors |
| w_trigger | weight of triggering channel |
| w_i | modality weight for supporter i |
| q_i | quality flag scalar 0–1 |
| c_i | consistency with physics prior 0–1 |
| p_conflict | penalty from Section 9 |

### 8.2.1 Example modality base weights (disposal passage)

| Modality | w |
|----------|---|
| Dual-IR consistent direction | 0.35 |
| Throat impulse | 0.20 |
| RFID tunnel tag(s) any | 0.25 |
| Optical features | 0.15 |
| Acoustic flap | 0.10 |
| Bag mass up | 0.15 |

(Weights are design defaults; locked under change control; site calibration may scale q_i not clinical tallies.)

## 8.3 Confidence bands → downstream policy

| Band | κ range | Default max severity from fusion alone | Storage |
|------|---------|----------------------------------------|---------|
| HIGH | ≥ 0.80 | WARNING eligible (per catalog) | Full |
| MID | 0.50–0.79 | ADVISORY | Full |
| LOW | 0.30–0.49 | OBSERVATION / soft advisory | Full |
| WEAK | < 0.30 | Store only / suppress user alert | Full with flag |
| INVALID | null | No clinical fusion alert | Quarantine store |

P0 hazards ignore this table.

## 8.4 Conflict handling in the score

Conflicts **do not delete evidence**. They:

1. Increment p_conflict  
2. Set `conflict_state` enum  
3. Retain all channel claims in `contributors[]`  
4. Optionally split into dual hypotheses if bimodal  

## 8.5 Calibration of confidence

- Bench: scripted passages with/without tags, soil on window, multipath fixtures.  
- Target: among HIGH band events, human-reviewed true physical passage ≥ 95% on golden scripts.  
- False HIGH rate monitored (Section 12).  
- Recalibration under design change control — not silent per-case learning of tallies.

---

# 9. CONFLICT RESOLUTION

## 9.1 Principles

1. **Record both sides** — winner is labeled `primary_hypothesis`; loser retained as `alternate`.  
2. **Deterministic hazards win display urgency** but do not fabricate RFID.  
3. **Prefer mechanisms with lower spoofability for P1** when sync is HARD.  
4. **No conflict resolution path emits a legal count.**  
5. **Ambiguity is a first-class outcome** (`conflict_state = UNRESOLVED`).

## 9.2 Conflict catalog (normative patterns)

### C-01 RFID yes / Mass no (SST zone)

| | |
|--|--|
| **Pattern** | Tag stable in zone; load cells show no mass consistent with object class prior |
| **Possible causes** | Tag alone (loose tag), multipath ghost, mass path DEGRADED, very light object below residual noise |
| **Resolution** | Prefer `OBS_ZONE_TAG_OBSERVED` with `conflict_mass_absent`; κ capped MID unless multipath_suspect then WEAK |
| **Alert** | Usually none; ADVISORY if closing phase consumer requests evidence review |
| **Shall not** | Conclude “item missing from world count” |

### C-02 Mass yes / RFID no (SST)

| | |
|--|--|
| **Pattern** | Mass delta without tag change |
| **Causes** | Untagged item, tag failure, hand pressure, fluid pooling, lean on tray |
| **Resolution** | `FUS_TRAY_DISTURBANCE` or `OBS_MASS_DELTA` with `untagged_or_unreadable`; IMU check for lean/shock |
| **Alert** | ADVISORY if high magnitude + closing window consumer |

### C-03 Camera yes / RFID no (SWC)

| | |
|--|--|
| **Pattern** | Optical passage features without tag |
| **Causes** | Untagged sponge/soft good, tag destroyed, UHF miss, non-item shadow |
| **Resolution** | If IR also yes → `FUS_DISPOSAL_PASSAGE` untagged subclass κ MID; if IR no → WEAK optical-only |
| **Alert** | ADVISORY untagged passage evidence — not “count off by one” |

### C-04 RFID yes / Camera no (SWC)

| | |
|--|--|
| **Causes** | Fogged window, tag-only inventory bleed from multipath, item outside optical FOV |
| **Resolution** | Trust RFID+IR over camera; mark cam DEGRADED contribution q→0; do not penalize unfairly if HLT_CAM_FOG |

### C-05 IR yes / Everything else missing

| | |
|--|--|
| **Causes** | Hand wave, fluid stream, insect, dirty single beam chatter, true untagged passage with failed secondaries |
| **Resolution** | Require dual-beam direction consistency; else demote chatter. Single-channel IR passage κ WEAK–LOW; dual-IR only → LOW–MID; store heavily for audit |
| **Alert** | Suppress user alert unless dual-IR repeated bursts (tamper/misuse ADVISORY) |

### C-06 IR no / RFID yes in tunnel

| | |
|--|--|
| **Causes** | Multipath read outside physical throat, slow inventory while item static near antenna, IR failed |
| **Resolution** | Without IR/impulse, classify `OBS_RFID_TUNNEL` not FUS_DISPOSAL_PASSAGE; κ low if IR healthy (true conflict) vs IR failed (ablate IR) |

### C-07 Bag mass up / No throat events

| | |
|--|--|
| **Causes** | Bypass around chute, liner swap, someone placed weight, scale drift |
| **Resolution** | `OBS_BAG_MASS_DELTA` + possible ADVISORY disposal_path_mismatch if case active; correlate lid/capacitive skirt |
| **Shall not** | Auto-add to disposal passage count |

### C-08 Throat events / Bag mass flat

| | |
|--|--|
| **Causes** | Bag full jammed, scale fail, item stuck in flap, very light item |
| **Resolution** | Keep FUS_DISPOSAL_PASSAGE with conflict_bag_mass; HLT check scale; ADVISORY |

### C-09 Direction conflict (beam order OUT vs expected IN)

| | |
|--|--|
| **Resolution** | Label direction UNKNOWN/OUT; reduce κ; possible flap bounce; do not invert into legal removal-from-patient claims |

### C-10 IMU freefall / No mass change

| | |
|--|--|
| **Resolution** | HAZ_FREEFALL still P0; mass absence does not cancel hazard |

### C-11 Multi-tag simultaneous tunnel reads

| | |
|--|--|
| **Resolution** | Emit one FUS_DISPOSAL_PASSAGE with `tag_ids[]` list observation; **do not** emit “disposed_n = len(tags)” as legal total; multipath may inflate list — flag collision_window |

### C-12 Human COUNT_COMPLETE_DECLARED / Sensor chaos high

| | |
|--|--|
| **Resolution** | No automatic reject of human declaration. Attach evidence snapshot for handover/audit. Consumer may ADVISORY “high disturbance during declaration.” |

## 9.3 Conflict state enum

```
NONE
ANNOTATED_RESOLVED_PRIMARY
UNRESOLVED
CHANNEL_ABLATED_ASIDE
MULTIPATH_SUSPECT
SINGLE_CHANNEL_ONLY
HUMAN_SENSOR_DIVERGENCE
```

## 9.4 Resolution authority hierarchy

1. P0 deterministic hazard truth (device state)  
2. Dual independent physical channels agreement (e.g., IR + impulse)  
3. RFID identity claims when multipath low  
4. Optical/acoustic soft supporters  
5. Unresolved ambiguity retained  

Humans may acknowledge alerts; humans do not rewrite raw contributor samples.

---

# 10. SENSOR FAILURE MODES

For each source: failure → detection → fallback → residual capability.

## 10.1 RFID

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Antenna open/short | VSWR/HLT | Ablate zones; use mass/IMU/IR | Zone ID loss |
| Reader crash | Heartbeat miss | Restart path; buffer gap INT | Temporary OBS loss |
| Multipath ghosts | RSSI/phase instability, collision flags | Raise multipath_suspect; cap κ | Identity uncertainty |
| Regional interference | Empty inventories + low RSSI stats | Power profile / HF preference on tray | Reduced tag evidence |
| Tag destroyed/unreadable | N/A direct | Untagged recipes | Passage without ID |
| Gold-tag missing | Heartbeat fail | Declare DEGRADED even if air OK | Trust ↓ |

## 10.2 Load cell

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Overload/permanent set | Rail detect, residual offset | Channel FAILED; mechanical stop inspection | No mass corroboration |
| Drift/temperature | Baseline wander | More frequent tare prompts (non-sterile ops); DEGRADED | Weak deltas |
| Fluid in cell | Noise + moisture | FAILED | — |
| Wiring intermittent | Seq dropouts | DEGRADED | Intermittent |

## 10.3 IR break-beam

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Emitter dead | No echo | RFID+impulse+cam recipes | Weaker triggers |
| Dirty/blocked stuck | Persistent blocked | HLT_IR_DIRTY; ignore edges | — |
| Ambient flood | High photocurrent | Threshold adapt limited; DEGRADED | Nuisance ↓ via dual beam |
| Dual mismatch | Logic | UNKNOWN direction; κ↓ | Partial |

## 10.4 Camera

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Fog/condense | Entropy/RH link | Ablate optical weight | Other channels |
| Illuminator fail | Current sense | DEGRADED low light | Weak optical |
| Window opaque soil | Entropy + mean level | Wipe IFU; ablate | — |
| Pipeline stall | Heartbeat | Restart; gap log | — |

## 10.5 Microphone

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Saturated noise | Floor metrics | Ablate mic | Silent corroboration loss |
| Membrane water | Bias fault | FAILED | — |
| Loose mount | Odd signatures | DEGRADED | — |

## 10.6 IMU

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Stuck axis | Self-test | FAILED hazard path weak — elevate reliance on mechanical inspection | Loss of freefall detect → residual risk IFU |
| Saturating noise | Stats | DEGRADED | |
| Mount slip | Gravity vector odd | DEGRADED tilt | |

**Note:** IMU freefall failure is a **residual safety risk** for equipment dump detection; mitigated by mechanical design (clamps) per HW-ARCH, not by fusion alone.

## 10.7 Environmental / moisture

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| Moisture true wet | Continuity | P0; take electronics out of service path | Device may shut sensing; care continues manual |
| Moisture false positive | Implausible env | Biomed confirm; secondary tape | Nuisance downtime |
| Temp sensor fail | Out of range | Envelope monitoring loss | |

## 10.8 Cross-device link failure

| Failure | Detect | Fallback | Residual |
|---------|--------|----------|----------|
| SST offline from hub | Heartbeat | Local NV buffer ≥ 24 h events; LED local | Hub fusion incomplete until sync drain |
| Hub down | Devices island | Local hazards still LED/haptic; no cross-fusion | Manual workflow full |

## 10.9 Residual capability matrix (summary)

| If lost → | Still can evidence |
|-----------|-------------------|
| RFID | Passage kinematics (IR/mass/cam), disturbances, hazards |
| Mass | RFID observations, IR passages, hazards |
| IR | RFID+impulse passages (reduced κ), bag mass |
| Camera | Full non-optical recipes |
| Mic | All non-acoustic |
| IMU | Non-impact evidence; **weak drop detect** |
| Env | Sensing until moisture forces outage |

---

# 11. CYBERSECURITY — EVENT INTEGRITY

(Aligned with IEC 81001-5-1 design intent; hospital deployment under BAA/security plan.)

## 11.1 Threat themes

- Spoofed disposal events  
- Replay of old evidence mid-case  
- Tampering with audit store post-hoc  
- Man-in-the-middle on wireless sensor bridge  
- Unauthorized model/consumer injection of fake FUS_*  
- Insider alteration of timestamps  

## 11.2 Event signing

| Object | Signed by | Algorithm class (design) | Covers |
|--------|-----------|--------------------------|--------|
| Channel OBS at device | Device private key (secure element) | Asymmetric (e.g., ECDSA P-256 class) or HMAC with device-unique key in SE | payload hash, seq, ts_device, device_id |
| FUS at hub | Hub signing key | Same class | contributors IDs, κ, χ, ts_global, policy_version |
| Store segment | Hub + chained hash | Hash chain (SHA-256 class) | append-only log segments |
| Export package | Hospital/org seal key | Detached signature | full export |

**Rules:**  
- Unsigned events from unknown devices → reject.  
- Signature fail → `INT_SIG_FAIL` P0/P1; quarantine.  
- Keys provisioned at manufacturing; rotation under change control.

## 11.3 Tamper evidence

- Break-glass physical seals on electronics bays → hall/switch `INT_TAMPER` P0.  
- Moisture as physical tamper/ingress cousin.  
- Seq gaps → `INT_SEQ_GAP` with count of missing.  
- Clock step-back attempts → `INT_CLOCK_ANOMALY`.  
- Case seal: after nurse seal, evidence log becomes **immutable** (WORM semantics or cryptographic seal); amendments only as appended signed notes, never in-place edit.

## 11.4 Audit integrity properties

| Property | Mechanism |
|----------|-----------|
| Authenticity | Device/hub signatures |
| Integrity | Hash chain per case |
| Non-repudiation (operational) | User auth on HUM_* and seal acts (hospital IdP) |
| Availability | Local NV buffer; redundant export |
| Confidentiality | Encryption at rest for PHI-adjacent packages; TLS class in transit |
| Replay defense | case_id + seq + ts window + nonce session |
| Version binding | firmware_id, fusion_policy_id, model_pin refs stored |

## 11.5 Privacy

- Camera: prefer features; raw frames limited retention.  
- Mic: embeddings / event features preferred over raw audio in long-term store (policy).  
- Tag IDs may be operational identifiers; treat per hospital data classification.

## 11.6 What security shall not do

- Encrypt in a way that prevents offline forensic export under legal hold with dual control.  
- Allow cloud modification of case hash chain without detection.  
- Use security controls to lock out emergency clinical workflow.

---

# 12. VALIDATION METRICS

## 12.1 Metric register (design verification / V&V)

| ID | Metric | Definition | Target (design goal) | Method |
|----|--------|------------|----------------------|--------|
| VM-LAT-01 | Hazard path latency | t0 freefall/moisture → hub P0 assert | ≤ 50 ms wired p95 | Bench fault inject |
| VM-LAT-02 | Disposal fusion latency | IR trigger → FUS emit | ≤ 500 ms + W p95 | Scripted passages |
| VM-LAT-03 | End-to-end advisory | FUS → consumer bus | ≤ 100 ms p95 | Bus timestamps |
| VM-DROP-01 | Dropped P0 rate | Lost P0 / generated P0 | 0 in normal; 0 with ack retry until full buffer | Soak + pull cable tests |
| VM-DROP-02 | Dropped P2 rate | Under load | < 0.1% with INT_DROP_LOG for each | Storm tests |
| VM-FA-01 | False HIGH disposal | HIGH κ FUS without physical passage | < 1% on golden suite; track in OR silent mode | Video-coded ground truth |
| VM-FA-02 | Nuisance alert rate | User-facing alerts / hour nominal intra-op | Clinically accepted threshold per HF study (ref UX) | Summative HF |
| VM-MISS-01 | Missed dual-tagged scripted passage | No FUS when IR+tag truth | < 2% | Bench |
| VM-SYNC-01 | Steady-state skew | \|device−hub\| | ≤ 10 ms p95 wired PTP | Scope/PTP monitor |
| VM-SYNC-02 | Holdover 60 s disconnect | Skew growth | Still < 50 ms with TCXO | |
| VM-COV-01 | Channel coverage | Fraction case time HEALTHY per channel | ≥ 98% excluding known wipe periods | Fleet logs |
| VM-COV-02 | Fusion coverage | Disposal physical truths with ≥ LOW evidence | ≥ 95% tagged suite | |
| VM-INT-01 | Tamper detect | Seal open | 100% detect in test | |
| VM-INT-02 | Sig fail reject | Mutated payload | 100% quarantine | |
| VM-CAL-01 | Mass uncertainty | vs standard | Within IFU error band | |
| VM-NOCOUNT-01 | Forbidden field audit | Static/dynamic scan of outputs for legal count fields | **Zero occurrences** | Design review + test harness assertions at interface |

## 12.2 Ground truth methods

- High-speed video of chute  
- Scripted RFID tag kits  
- Calibrated masses  
- PTP reference sniffer  
- Human-coded OR silent observation (IRB/quality as required)  

## 12.3 Pass/fail for release

Release of fusion_policy_id requires: VM-NOCOUNT-01 pass, VM-LAT-01 pass, VM-SYNC-01 pass, VM-INT-02 pass, false alert within HF-accepted band or risk file justification.

---

# 13. INTERFACES

## 13.1 Context diagram

```
 [SST DEVICE]     [SWC DEVICE]     [NURSE STATION I/O]
      │                │                   │
      │ signed OBS     │ signed OBS        │ HUM_* 
      └────────────┬───┴───────────────────┘
                   ▼
            ┌─────────────┐
            │  EDGE HUB   │
            │  Sync+Fusion│
            │  Store+Sign │
            └──────┬──────┘
         ┌─────────┼─────────┬──────────────┐
         ▼         ▼         ▼              ▼
   [AI CONSUMERS] [ALERT] [AUDIT EXPORT] [BIOMED DIAG]
   per AI-ARCH    BUS     PACKAGE        PORT
```

## 13.2 Interface list

| IF ID | Name | From → To | Section |
|-------|------|-----------|---------|
| IF-HW-EVT | Device event uplink | Appliance → Hub | 16.1 |
| IF-HW-SYNC | Time sync | Hub ↔ Appliance | 16.2 |
| IF-HW-HLT | Health/diag | Appliance ↔ Hub / Biomed | 16.3 |
| IF-EDGE-FUS | Fused evidence | Hub fusion → internal bus | 16.4 |
| IF-EDGE-AI | Evidence to intelligence | Hub → AI consumers | 16.5 |
| IF-EDGE-ALT | Alert dispatch | Hub → Alert contract | 16.6 |
| IF-AUD-STORE | Evidence storage | Fusion → Store | 16.7 |
| IF-AUD-EXP | Audit export | Store → Hospital/QI | 16.8 |
| IF-CLD-TLM | Telemetry (optional) | Hub → Cloud enclave | 16.9 |
| IF-HOSP-DEMOG | Case context in | EHR/HL7/FHIR → Hub | 16.10 |

---

# 14. ENGINEERING DIAGRAMS (ASCII)

## 14.1 Fusion window — disposal passage

```
Time ──────────────────────────────────────────────────────────►

IR beam0 ────┐ blocked
IR beam1 ────────┐ blocked     direction OK
             ├──────── W = 300 ms ────────┤
RFID     ........[tag reports].............
Impulse  ..........│peak│..................
Cam      ..........[feat]..................
Mic      ...........~~flap~~...............
Bag mass ......................╱ rise ──
             ▲
             trigger opens hypothesis
                                        ▲
                                        emit FUS_DISPOSAL_PASSAGE
                                        κ=0.88 conflict=NONE
```

## 14.2 Priority pre-emption

```
P3 env ~~~~....~~~~....~~~~....
P2 fus  ----##------##--------
P1 high   **** (pre-empts P2 build)
P0 haz              ███ (immediate)
CPU       [p3][p2][P0][p1][p2]...
```

## 14.3 Sync classes vs κ cap

```
Skew ms:  0----2----10----50----200----►
Class:    HARD NOMINAL SOFT DEGRADED LOST
κ_cap:    1.00  1.00   0.70  0.40    0 (fused clinical)
HAZ P0:   always eligible
```

## 14.4 Hash chain seal

```
[Genesis case_id] → [Seg0 hash] → [Seg1 hash] → ... → [Seal record + nurse sig]
                         │
                         └── each seg contains signed FUS/OBS/HUM/HAZ batch
```

## 14.5 Ablation on failure

```
Before: IR(1.0)+RFID(1.0)+MASS(1.0)+CAM(1.0)
CAM FAILED → weights CAM(0)
Recipe switches to IR+RFID+MASS ceiling κ 0.90
UX degraded strip ON
```

---

# 15. NORMATIVE & INFORMATIVE REFERENCES

| Standard / Framework | Relevance to this document |
|----------------------|----------------------------|
| **IEC 60601-1** | ME equipment basic safety; electrical isolation affecting sensor appliances; essential performance discussion for sensing that supports safety claims |
| **IEC 60601-1-2** | EMC — RFID/IMU/load immunity; emissions from readers; desense as performance degradation |
| **IEC 60601-1-6 / IEC 62366-1** | Usability of degraded mode & alert contracts fed by fusion priorities |
| **IEC 62304** | Software safety classification of fusion/alerting software items (architecture-level interfaces here; implementation elsewhere) |
| **ISO 14971** | Risk management for misleading evidence, lost events, sync failure, use error (count confusion) |
| **ISO 13485** | Design control, DHF, change control for fusion_policy_id |
| **IEC 81001-5-1** | Health software cybersecurity — signing, secure update, logging |
| **IEC 60529** | IP ratings of sensor housings (HW-ARCH) impacting moisture HLT |
| **AAMI TIR57 / FDA premarket cyber guidance** | Threat modeling alignment |
| **IEEE 1588 (PTP)** | Time sync architecture |
| **HL7 v2** | ADT/ORU-style case and status feeds (facility-dependent) for case context |
| **HL7 FHIR** | R4/R5 resources for Device, DeviceMetric, Observation, AuditEvent, Encounter — export/mapping targets |
| **IHE PCD profiles (informative)** | Device reporting patterns |
| **AORN guidelines (informative clinical)** | Count procedures remain human; system is adjunct evidence |
| **ORSP-HW-ARCH-001** | Physical sensors, IP, mounting, power |
| **ORSP-AI-ARCH-001** | Consumers of FUS_*; no deterministic counting doctrine |
| **ORSP-UX-WF-001** | Alert presentation contracts; forbidden copy |

### 15.1 Essential performance (statement of intent)

For IEC 60601 essential performance analysis, the manufacturer shall decide which sensing functions are essential. **Design intent:** loss of fused disposal evidence is **not** automatic essential performance if manual count and care continue; loss of **electrical safety** and uncontrolled **hazard mis-signaling** are. Final essential performance is a risk-file decision, not solely this document.

---

# 16. COMPLETE INTERFACE SPECIFICATION

Normative logical contracts. Encoding (CBOR/protobuf/JSON) is an implementation choice under IEC 62304 documentation elsewhere — **not specified as code here**.

## 16.1 IF-HW-EVT — Device Event Uplink

**Direction:** SST/SWC → Edge Hub  
**Transport class:** Wired medical link primary; wireless secondary encrypted  
**Priority marking:** P0–P3 on each message  

### 16.1.1 Common envelope

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| schema_id | string | yes | e.g., `ORSP.HW.EVT.v1` |
| device_id | string | yes | UDI-linked device instance |
| appliance_type | enum | yes | SST_M \| SST_B \| SWC \| OTHER |
| msg_id | ulid/uuid | yes | Unique per message |
| seq | uint64 | yes | Monotonic per device |
| ts_device_mono_ns | uint64 | yes | Monotonic nanoseconds |
| ts_device_utc_est | int64 ms | no | If known |
| clock_domain_id | string | yes | |
| sync_class_device_est | enum | no | Device estimate |
| priority | enum | yes | P0\|P1\|P2\|P3 |
| payload_type | enum | yes | See below |
| payload | object | yes | |
| health_snapshot_ref | string | no | |
| sig | bytes | yes | Detached/attached signature |
| key_id | string | yes | |

### 16.1.2 payload_type catalog (device → hub)

| payload_type | Priority typical | Key fields |
|--------------|------------------|------------|
| OBS_RFID_TAG | P2 | tag_id, antenna_id, zone_id, rssi, phase, flags[] |
| OBS_MASS_SAMPLE | P3 | cell_id, mass_g, tare_id, flags[] |
| OBS_MASS_DELTA | P2 | delta_g, window_ms, flags[] |
| OBS_IMPULSE | P1/P2 | peak, duration_ms |
| OBS_IR_BEAM | P2 | beam_id, blocked |
| OBS_IR_PASSAGE | P1/P2 | direction, dt_beams_ms |
| OBS_CAM_FEATURES | P2 | feature_ref, qual_flags[] |
| OBS_CAM_SNAPSHOT_META | P3 | frame_id, exposure_us |
| OBS_MIC_EVENT | P2/P3 | signature_ref, energy |
| OBS_IMU_SHOCK | P1 | peak_g |
| HAZ_IMU_FREEFALL | P0 | duration_ms |
| HAZ_MOISTURE | P0 | location_id |
| HAZ_BATTERY_CRITICAL | P0 | soe_pct |
| HLT_HEARTBEAT | P3 | channel_states{} |
| HLT_STATE_CHANGE | P1 | channel_id, from, to, reason |
| INT_SEQ_GAP_NOTICE | P1 | expected_seq, got_seq |
| INT_TAMPER | P0 | sensor_id |

### 16.1.3 QoS

- P0: ack required; retry with backoff; local store until ack or capacity.  
- Buffer capacity design goal ≥ 24 h at nominal P2/P3 rates.  
- Backpressure: drop P3 first with INT_DROP_LOG generated locally and later flushed.

---

## 16.2 IF-HW-SYNC — Time Synchronization

**Direction:** bidirectional Hub ↔ Appliance  

| Message | Direction | Period | Fields |
|---------|-----------|--------|--------|
| SYNC_ANNOUNCE | Hub→Dev | ≤ 1 s | hub_time_ns, case_id, epoch_id, ptp_state |
| SYNC_FOLLOW_UP | Hub→Dev | with announce | precise timestamps |
| SYNC_DELAY_REQ/RESP | bi | as PTP | path delay |
| SYNC_STATUS | Dev→Hub | 1–5 s | residual_ms, sync_class, free_run_ns |
| CASE_EPOCH_SET | Hub→Dev | on case start | t_case_start, case_id |

**Fail behavior:** devices enter free-run; report SYNC_DEGRADED/LOST; fusion caps apply.

---

## 16.3 IF-HW-HLT — Health & Diagnostics

**Direction:** Appliance → Hub (telemetry); Hub/Biomed → Appliance (commands limited)

### 16.3.1 Telemetry

| Field group | Contents |
|-------------|----------|
| channel_id | RFID_Z1, LOAD_A, IR0, CAM0, … |
| state | UNKNOWN/HEALTHY/DEGRADED/FAILED/RECOVERING |
| cal_state | VALID/EXPIRED/UNKNOWN |
| metrics | VSWR, noise, entropy, battery_soh, moisture_ohm |
| last_bist | ts, result |

### 16.3.2 Commands (biomed / controlled)

| Command | When allowed | Effect |
|---------|--------------|--------|
| RUN_BIST | Idle or biomed mode | Local test |
| SET_POWER_PROFILE | Case with audit | RFID power class |
| REQUEST_TARE | Non-sterile ops policy | Mass baseline |
| ENTER_SHIPPING | Service | Sensors sleep |

**Forbidden commands:** any that inject synthetic clinical FUS evidence; any that zero audit logs.

---

## 16.4 IF-EDGE-FUS — Fused Evidence Object (internal)

**Producer:** Fusion engine  
**Consumers:** Store, Alert mapper, AI adapters  

### 16.4.1 Evidence Object schema

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| schema_id | string | yes | `ORSP.FUS.EVIDENCE.v1` |
| evidence_id | ulid | yes | |
| case_id | string | yes | |
| class | enum | yes | FUS_DISPOSAL_PASSAGE, FUS_TRAY_DISTURBANCE, FUS_ZONE_TAG_OBSERVED, FUS_LINER_PRESENCE, FUS_DROP_OR_IMPACT, FUS_STERILE_BOUNDARY_RISK_PATTERN, … |
| scope_id | string | yes | SCP-* |
| ts_global | int64 ms | yes | Authority time |
| ts_case_ms | int64 | yes | |
| window_ms | int | yes | Association window used |
| confidence_kappa | float | yes | 0–1 |
| confidence_band | enum | yes | HIGH\|MID\|LOW\|WEAK\|INVALID |
| conflict_state | enum | yes | Section 9.3 |
| conflict_codes | string[] | no | C-01… |
| contributors | array | yes | See below |
| alternate_hypotheses | array | no | |
| tag_ids_observed | string[] | no | **Explicitly non-authoritative list** |
| qualitative_flags | string[] | no | untagged_or_unreadable, multipath_suspect, single_channel, … |
| sync_class | enum | yes | At fusion time |
| fusion_policy_id | string | yes | Version pin |
| firmware_set_id | string | yes | |
| severity_hint | enum | yes | OBSERVATION\|ADVISORY\|WARNING\|CRITICAL\|NONE |
| human_labelable_summary | string | yes | Neutral, non-count, non-blame |
| sig | bytes | yes | Hub signature |
| **FORBIDDEN_FIELDS** | — | — | `legal_count*`, `running_tally`, `items_remaining`, `count_delta_authority` |

### 16.4.2 contributors[] element

| Field | Type | Description |
|-------|------|-------------|
| obs_msg_id | string | Link to IF-HW-EVT |
| channel_id | string | |
| payload_type | string | |
| weight_applied | float | |
| quality_scalar | float | |
| ts_global | int64 | |

---

## 16.5 IF-EDGE-AI — Evidence to Intelligence Layer

**Direction:** Hub → AI consumers (ORSP-AI-ARCH-001)  
**Contract principle:** AI receives Evidence Objects + OBS streams + HLT + HUM; AI returns interpretive products **without writing back mutated evidence**.

| Stream | Content | QoS |
|--------|---------|-----|
| stream.evidence.fus | FUS objects | P1/P2 ordered |
| stream.evidence.haz | HAZ objects | P0 |
| stream.evidence.obs_raw | optional thin OBS | P2/P3 configurable |
| stream.health | HLT | P1 on change |
| stream.human | HUM declarations | P1 |
| stream.sync | sync_class case-wide | P1 on change |

**AI write path allowed:** only to alert recommendation bus and audit narrative drafts — **not** to alter contributor hashes or κ historical records.  
**AI write path forbidden:** injection of legal counts into evidence store.

---

## 16.6 IF-EDGE-ALT — Alert Dispatch Contract

**Direction:** Hub alert mapper → presentation hosts (console, LED bridges)

| Field | Type | Description |
|-------|------|-------------|
| alert_id | string | |
| priority | P0–P3 | Transport |
| clinical_severity | OBSERVATION\|ADVISORY\|WARNING\|CRITICAL | Per AI/UX doctrine |
| evidence_id_refs | string[] | Mandatory if from fusion |
| code | string | Stable machine code |
| message_key | string | i18n key; copy deck owned by UX |
| requires_ack | bool | |
| silenceable | bool | false for device P0 hazards |
| ts_global | int64 | |

LED bridge may consume reduced subset (color grade only).

---

## 16.7 IF-AUD-STORE — Evidence Storage API (logical)

**Operations (behavioral):**

| Op | Semantics |
|----|-----------|
| APPEND | Add signed object; returns offset + chain hash |
| READ_RANGE | By ts or seq for case_id |
| GET_CHAIN_HEAD | Current hash |
| SEAL_CASE | Nurse/auth role; freezes chain; further APPEND only as AMEND type |
| AMEND_NOTE | Signed note linking prior evidence_id; no delete |
| LEGAL_HOLD | Flag retention |

**Durability:** power-loss safe commit for P0/P1 before ack upstream where feasible.

---

## 16.8 IF-AUD-EXP — Audit Export Package

**Direction:** Hub → Hospital QI / EHR archive / vendor enclave (policy)

### 16.8.1 Package contents

| Part | Description |
|------|-------------|
| Manifest | case_id, versions, hash root, export_ts, exporter_id |
| Evidence chain | All FUS/OBS/HAZ/HUM/HLT/INT |
| Device health summary | |
| Sync quality report | |
| Signature block | |
| FHIR mapping layer (optional) | See 16.8.2 |
| HL7 v2 wrapper (optional) | Facility dependent |

### 16.8.2 FHIR mapping (informative targets)

| ORSP concept | FHIR resource (intent) |
|--------------|------------------------|
| Device instance | Device |
| Channel metric | DeviceMetric |
| FUS / OBS | Observation (code system ORSP-owned; **category: survey/workflow evidence**, not lab count) |
| HAZ moisture/freefall | Observation critical or Flag/DetectedIssue per hospital |
| Case | Encounter |
| Seal / access | AuditEvent |
| Export provenance | Provenance |

**FHIR Observation.value** shall not carry legal sponge integers from fusion. Qualitative codes and references only.

### 16.8.3 HL7 v2 (informative)

- ADT^A01/A02/A03 style for patient in/out context inbound.  
- ORU/REF optional outbound notifications of case seal — facility configuration.  
- No ORU segment shall be labeled as authoritative surgical count total from this system.

---

## 16.9 IF-CLD-TLM — Optional Cloud Telemetry

**Direction:** Hub → vendor secure enclave  
**Allowed:** de-identified performance metrics (latencies, κ histograms, HLT rates, false alert labels from QI).  
**Forbidden by default:** full PHI evidence chain unless hospital contract + legal.  
**Control:** local enable flag; signed policy.

---

## 16.10 IF-HOSP-DEMOG — Case Context Inbound

**Direction:** EHR/Integration engine → Hub  

| Field | Source examples | Use |
|-------|-----------------|-----|
| case_id / encounter_id | FHIR Encounter / HL7 PV1 | Bind evidence |
| procedure codes | FHIR Procedure / HL7 | Consumer priors only |
| laterality | | UX + AI; not fusion physics |
| implant/MRI flags | | RFID power profile |
| scheduled times | | |
| patient display policy token | | Minimize PHI at edge |

Stale context → flag `ctx_stale`; fusion continues without depending on demographics.

---

## 16.11 IF-HUM — Human Declaration Ingress (companion)

Though not a sensor, required for lifecycle alignment:

| Declaration | priority | Fields |
|-------------|----------|--------|
| HUM_PHASE_PIN | P1 | phase, user_id, ts |
| HUM_TIMEOUT_COMPLETE | P1 | user_id |
| HUM_COUNT_PROCESS_START | P1 | count_type |
| HUM_COUNT_PROCESS_ATTEST | P1 | category, user_id, scrub_ack |
| HUM_COUNT_DISCREPANCY_DECLARE | P0/P1 | human description (**no AI numbers**) |
| HUM_EMERGENCY_DECLARE | P0 | profile |
| HUM_HANDOVER_* | P1 | roles |
| HUM_CASE_SEAL | P0 | user_id, auth |

---

## 16.12 Interface non-functional requirements (summary)

| NFR | Requirement |
|-----|-------------|
| Ordering | Per-device seq order preserved to store |
| Clock | Section 4 skew classes enforced before HIGH κ |
| Security | Section 11 signing mandatory on EVT and FUS |
| Privacy | Minimize raw AV retention |
| Availability | Island mode buffer |
| Traceability | fusion_policy_id on every FUS |
| Safety | Forbidden legal count fields enforced at IF-EDGE-FUS and export validators (VM-NOCOUNT-01) |
| EMC | Operation under IEC 60601-1-2 test plan without permanent P0 false storms beyond risk file |

---

## 16.13 Conformance checklist (release gate)

- [ ] All device uplink messages signed and schema-validated  
- [ ] PTP or approved backup sync characterized  
- [ ] Fusion policy version pinned and change-controlled  
- [ ] Conflict catalog C-01…C-12 implemented as annotations  
- [ ] P0 hazard bypass path tested  
- [ ] Degraded recipes verified  
- [ ] Hash chain seal + amend-only tested  
- [ ] FHIR/HL7 export reviewed for **no legal count misuse**  
- [ ] VM-NOCOUNT-01 automated interface scan green  
- [ ] Risk file updated for residual IMU freefall miss and multipath RFID  
- [ ] Traceability matrix to IEC 62304 software items (external doc) complete  
- [ ] Usability of degraded strip validated per IEC 62366-1 plan  

---

# 17. TRACEABILITY TO FROZEN DOCUMENTS (READ-ONLY)

| This doc topic | Frozen source |
|----------------|---------------|
| Sensor hardware existence | ORSP-HW-ARCH-001 §4 |
| No deterministic counting | ORSP-AI-ARCH-001 §0; ORSP-UX-WF-001 CL9 / S5 |
| Alert severity language | ORSP-AI-ARCH-001; ORSP-UX-WF-001 §0.3, §3.3 |
| Emergency high-rate capture | ORSP-AI-ARCH-001 M6 |
| Audit timeline binding | ORSP-AI-ARCH-001 M7 |
| Install power/mount affecting sync wiring | ORSP-HW-ARCH-001 §9–10 |

No requirement herein modifies those documents.

---

# 18. OPEN ITEMS / FUTURE CCB CANDIDATES

1. Facility-specific PTP grandmaster availability survey template.  
2. Final essential performance claim set for 60601 technical file.  
3. Optical feature retention duration default by jurisdiction.  
4. Dual-vendor RFID inlay compatibility matrix expansion.  
5. Quantitative HF acceptance number for VM-FA-02 per site type.

---

# 19. DOCUMENT ENDORSEMENT BLOCK

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Systems Architect — Sensing & Evidence | | | |
| Chief Hardware Systems Engineer | | | |
| Software Safety Architect (IEC 62304) | | | |
| Cybersecurity Lead (IEC 81001-5-1) | | | |
| Risk Manager (ISO 14971) | | | |
| Clinical / Nursing Advisor | | | |
| Quality Assurance (ISO 13485 / DHF) | | | |
| Regulatory Affairs | | | |

---

# 20. APPROVAL STATEMENT

This specification defines the architecture for sensor fusion and event processing for the OR Safety Platform. It is suitable for use as a Design History File design output input to detailed design, verification protocol generation, and risk control option analysis. Implementation shall comply with the forbidden-output rules regarding legal counting and with the interface contracts in Section 16.

---

*End of ORSP-SF-001 Rev A — Sensor Fusion & Event Processing Architecture*  
*ASCII diagrams only • No application code • No UI • No deterministic legal counting*
