# OPERATING ROOM SAFETY PLATFORM
## SOFTWARE ARCHITECTURE SPECIFICATION
### Design History File — IEC 62304 Architecture Description

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-SW-ARCH-001 |
| **Title** | Software Architecture Specification |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Classification** | IEC 62304 Software Architecture / Design Output |
| **Upstream** | ORSP-SRS-001; ORSP-ICD-001; ORSP-SF-001; ORSP-AI-ARCH-001; ORSP-UX-WF-001; ORSP-HW-ARCH-001 |
| **Scope** | Complete software architecture: drivers through hospital integration |
| **Exclusions** | Source code; programming language tutorials; UI pixel layouts |

---

# 1. PURPOSE & SOFTWARE SAFETY CLASSIFICATION (INTENT)

## 1.1 Purpose

Describe static structure, dynamic behavior, deployment, concurrency, and IPC for all software items realizing ORSP-SRS-001—sufficient for detailed design and hazard analysis.

## 1.2 Safety classification strategy (design intent)

| Software System / Item (logical) | Class intent | Rationale |
|----------------------------------|--------------|-----------|
| P0 hazard detect & presentment path | **C** (or B with strong justification) | Failure could contribute to hazardous false silence on device hazard |
| Safety Supervisor inhibit | **C/B** | Prevents forbidden dangerous outputs |
| Fusion confidence / evidence | **B** | Misleading evidence risk; not direct energy control |
| AI advisory models | **B** | Advisory; mitigated by supervisor + labeling |
| Audit chain | **B** | Integrity of records |
| HMI workflow | **B** | Use-error contribution |
| Hospital integration | **A/B** | Context only; fusion independent |
| Pure cosmetics/telemetry | **A** | No injury contribution |

Final class per item is locked in the IEC 62304 software plan / risk file.

## 1.3 Architectural drivers

1. Fail open for care; fail closed for integrity  
2. No deterministic legal counting  
3. Edge autonomy without cloud  
4. Deterministic time + signed evidence  
5. Strict AI egress gating  
6. Certifiable modularity (62304 items)  
7. Hospital IT friendliness (HL7/FHIR)  
8. Serviceability and FRU swap without full reimage where possible  

---

# 2. SYSTEM SOFTWARE CONTEXT

```
 [SST MCU FW]     [SWC MCU FW]      [Optional BLE anchors]
      │                │                     │
      └──────────┬─────┴─────────────────────┘
                 │ ICD LNK/DEV
                 ▼
         ┌───────────────┐
         │  EDGE HUB OS  │
         │  Software Sys │
         └───────┬───────┘
     ┌───────────┼────────────┬─────────────┐
     ▼           ▼            ▼             ▼
  Console     Biomed       Hospital      Cloud telemetry
  HMI App     Service      HIS/EHR       (optional, off default)
```

---

# 3. LAYERED VIEW

```
┌─────────────────────────────────────────────────────────────┐
│ L7  HMI App │ Hospital Integration │ Biomed Service UI      │
├─────────────────────────────────────────────────────────────┤
│ L6  API Layer (REST/gRPC-local/IPC facades)                 │
├─────────────────────────────────────────────────────────────┤
│ L5  AI Manager │ Audit Engine │ Workflow/Alert Services     │
├─────────────────────────────────────────────────────────────┤
│ L4  Fusion Engine │ Sensor Manager │ Config Manager         │
├─────────────────────────────────────────────────────────────┤
│ L3  Event Bus │ Security Layer │ Logging │ DB Layer         │
├─────────────────────────────────────────────────────────────┤
│ L2  HAL (hub) │ Network │ Storage │ TPM services            │
├─────────────────────────────────────────────────────────────┤
│ L1  OS / Hypervisor (if used) / Containers                  │
└─────────────────────────────────────────────────────────────┘

Appliance FW stack (separate 62304 system):
┌──────────────────────────────────────────┐
│ App: detect, health, sign, buffer        │
│ Middleware: sync slave, session crypto   │
│ HAL: RFID, ADC, IR, CAM, IMU, PWR, LED   │
│ Drivers + Boot/ROM + Secure boot         │
└──────────────────────────────────────────┘
```

---

# 4. SOFTWARE ITEM BREAKDOWN (IEC 62304)

| ID | Software Item | Responsibility |
|----|---------------|----------------|
| SWI-BOOT-DEV | Device bootloader | Secure boot, slot select |
| SWI-FW-SST | SST application FW | Sense, sign, uplink |
| SWI-FW-SWC | SWC application FW | Sense, sign, uplink |
| SWI-HAL-HUB | Hub HAL | Eth, TPM, GPIO, storage |
| SWI-DRV-* | Drivers | NIC, TPM, SSD, audio, GPU opt |
| SWI-SENS-MGR | Sensor Manager | Ingest, validate, health rollup |
| SWI-FUS | Fusion Engine | Association, κ, conflicts |
| SWI-BUS | Event Bus | Pub/sub, QoS |
| SWI-AI-MGR | AI Manager | Model lifecycle, inference orchestration |
| SWI-AI-SUP | Safety Supervisor | Inhibit forbidden outputs |
| SWI-AI-* | Model runtimes | WSE, drift, speech, etc. |
| SWI-AUD | Audit Engine | Chain, seal, export |
| SWI-ALERT | Alert Service | Priority, rate limit, HMI feed |
| SWI-CASE | Case/Session Manager | case_id, modes, pins |
| SWI-CFG | Configuration Manager | Signed packs |
| SWI-SEC | Security Layer | Keys, attest, update, RBAC hooks |
| SWI-API | API Layer | Facades for HMI/integration |
| SWI-DB | Database Layer | Persistence mapping |
| SWI-HOSP | Hospital Integration | HL7/FHIR/IdP/time |
| SWI-HMI | HMI Application | Workflow screens logical control |
| SWI-LOG | Logging Service | Structured logs, redaction |
| SWI-UPD | Update Agent | OTA/USB staged update |
| SWI-SVC | Biomed diagnostics | Service APIs |

---

# 5. COMPONENT SPECIFICATIONS

## 5.1 Drivers (Hub)

| Driver domain | Owns | Notes |
|---------------|------|-------|
| Network | NICs, PTP hardware timestamping if present | |
| Storage | NVMe/eMMC, SMART health | |
| TPM/HSM | PCR quote, sealed keys | |
| Audio in | Room mics via interface | |
| Display/input | Console | |
| Watchdog | HW WDT kick | |
| GPU/NPU (opt) | AI accel | optional SOUP |

## 5.2 HAL (Hub & Device)

**Device HAL exports:** RFID inventory, ADC mass samples, IR edges, camera frames/features, IMU events, env/moisture, LED, battery gauge, coupler link.  
**Hub HAL exports:** time, secure storage, crypto, network, host ports disabled in production profile.

Rules: HAL is free of clinical policy; no counting logic; no AI.

## 5.3 Sensor Manager

- Accepts ICD DEV-001 messages  
- Verifies CRC (link) already done; verifies signature via Security Layer  
- Normalizes to internal OBS canonical  
- Maintains channel health state machine  
- Publishes `evt.obs.*`, `evt.hlt.*`, `evt.haz.*`  
- Applies island buffer drain ordering by seq  
- **Does not fuse** and **does not count**

## 5.4 Fusion Engine

- Implements SF-001 recipes  
- Inputs OBS/HAZ/HLT/sync_class  
- Outputs Evidence Objects FUS-001  
- Pins `fusion_policy_id` per case  
- Ablates FAILED channels  
- Emits conflicts C-01…C-12 annotations  
- Forbidden field validator on egress  

## 5.5 AI Manager

- Subscribes evidence streams  
- Schedules inference isolation (process/container sandbox)  
- Pins model versions per case  
- Collects products AI-002  
- Routes through Safety Supervisor  
- Handles timeouts → degraded products  
- Loads protocol packs via CFG  

### Submodules

| Module | Model |
|--------|-------|
| AI-WSE | workflow state |
| AI-DRIFT | protocol drift |
| AI-SPEECH | ASR/NLU pipeline |
| AI-ANOM | anomaly |
| AI-HAND | handover validation |
| AI-EMER | emergency adaptation |
| AI-RISK | risk endpoints |
| AI-NLG | audit narrative draft |

## 5.6 Safety Supervisor

- Policy engine + deny list  
- Blocks legal counts, close directives, PHI sinks  
- Rate-limits advisory floods  
- Cannot be disabled without Admin+breakglass audited  

## 5.7 Audit Engine

- APPEND idempotent  
- Hash chain per case  
- SEAL/AMEND/EXPORT/HOLD  
- Binds AI timeline drafts  
- Encryption at rest via DB/Security  

## 5.8 Event Bus

- Topics + QoS from ICD  
- At-least-once for Q0/Q1 with idempotent consumers  
- Backpressure policy  
- Schema registry validation optional hook  

## 5.9 API Layer

| API surface | Consumers | Style (logical) |
|-------------|-----------|-----------------|
| Clinical API | HMI | local authenticated |
| Integration API | HOSP | TLS |
| Service API | Biomed | TLS/local |
| Internal API | services | IPC |

No public internet required for core.

## 5.10 Database Layer

- Relational store per ORSP-DB-001 logical schema  
- Mapping only here: repositories for case, evidence, users, config, cyber logs  
- Migrations versioned; sealed cases immutable tables/partitions  

## 5.11 Security Layer

- Device join/attest  
- Session keys  
- RBAC decisions  
- Secure update verify  
- Secrets only in TPM-sealed storage  
- See ORSP-CYBER-001  

## 5.12 Configuration Manager

- Verifies signed packs  
- Stages/commits  
- Supplies protocol graph, alert policy bounds, room pairing  
- Emits config version to case pin  

## 5.13 Hospital Integration Layer

- HL7 v2 MLLP client/server adapters  
- FHIR client/server subset  
- IdP (OIDC/SAML)  
- NTP/PTP facility  
- Maps to case context; never drives fusion physics  

## 5.14 Logging

| Log class | Content | PHI |
|-----------|---------|-----|
| SEC | auth, sig fail, update | minimal |
| OPS | starts, modes | low |
| CLIN_META | phase changes ids | controlled |
| DEBUG | detail | disabled production default |
| PERF | latency histograms | none |

Redaction filters mandatory on export of OPS/DEBUG.

## 5.15 HMI Application (logical)

- Implements UX state routing S0–S11 as application states  
- Issues HUM_* events  
- Renders alert contract  
- No local legal counting calculator  

---

# 6. PROCESS ARCHITECTURE (EDGE HUB)

```
┌─────────────────────────────────────────────────────────┐
│                     EDGE HUB HOST                        │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ sec-agent  │  │ bus-broker │  │ db-engine        │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ sensor-mgr │  │ fusion-eng │  │ audit-eng        │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ ai-manager │  │ ai-runtime │  │ supervisor       │  │
│  │            │  │ (sandbox)  │  │ (co-located/AI)  │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ alert-svc  │  │ case-mgr   │  │ cfg-mgr          │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ hosp-int   │  │ api-gw     │  │ hmi-backend      │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
│  ┌────────────┐  ┌────────────┐                        │
│  │ log-svc    │  │ update-agt │                        │
│  └────────────┘  └────────────┘                        │
└─────────────────────────────────────────────────────────┘
```

**Device MCUs:** single or dual-bank application process + bootloader process (logical).

**Isolation:** AI runtime separate process/user/cgroup; file permissions deny raw key access; optional container.

---

# 7. THREAD MODEL (LOGICAL)

## 7.1 Device FW threads/tasks

| Task | Priority | Role |
|------|----------|------|
| T_HAZ | Highest | moisture/freefall/battery |
| T_SENSE | High | IR/IMU/ADC sample |
| T_RFID | High | inventory bursts |
| T_LINK | High | TX/RX frames |
| T_SYNC | Med | PTP/slave |
| T_HLT | Med | heartbeat |
| T_BUF | Med | NV buffer |
| T_BG | Low | LED, housekeeping |

## 7.2 Hub process threads (typical)

| Process | Threads (logical) |
|---------|-------------------|
| bus-broker | IO, route, persist mirror |
| sensor-mgr | ingest workers, health timer |
| fusion-eng | window timers, compute pool (bounded) |
| ai-manager | schedule, result collect |
| ai-runtime | inference workers (capped) |
| audit-eng | append single-writer per case, export workers |
| alert-svc | priority queues |
| hosp-int | MLLP reader, FHIR client pool |
| hmi-backend | session, request handlers |
| sec-agent | attest, rekey, RBAC cache |

**Priority inheritance:** HAZ path preempts AI batch.

**Deadlock avoidance:** no lock order from AI → audit → fusion; audit append never waits on AI.

---

# 8. IPC

| Mechanism (class) | Use |
|-------------------|-----|
| Local pub/sub bus | Primary event fabric |
| Request/reply RPC over bus | Commands, API internal |
| Shared memory ring (opt) | High-rate camera features |
| Unix domain / localhost TLS | API-GW to HMI |
| Secure element I2C/SPI | TPM |
| Device link frames | FW ↔ Hub |

**Serialization:** CBOR preferred on wire constrained; JSON at hospital edge; both schema_id versioned.

**Idempotency keys:** msg_id / evidence_id / advisory_id / cmd_id.

---

# 9. DATA FLOW (END-TO-END)

```
Transducer → Driver/HAL → FW detect → sign → LNK
 → Sensor Manager verify → OBS bus
 → Fusion → FUS bus → Audit APPEND
                ↓
              AI Manager → Supervisor → Advisory bus
                ↓                      ↓
              Audit AI refs          Alert → HMI
HMI HUM → bus → Case/AI/Audit
HIS → Hosp-Int → Case context → HMI
```

---

# 10. UML-STYLE DIAGRAMS (ASCII)

## 10.1 Component diagram

```
+-----------+    +--------------+    +------------+
| FW-SST    |    | FW-SWC       |    | IdP/HIS    |
+-----+-----+    +------+-------+    +-----+------+
      |                 |                  |
      +--------+--------+                  |
               | DEV/LNK                   | HL7/FHIR
               v                           v
        +--------------+            +-------------+
        | Sensor Mgr   |            | Hosp-Int    |
        +------+-------+            +------+------+
               |                           |
               v                           v
        +--------------+            +-------------+
        | Fusion Engine|<---CFG-----| Cfg Manager |
        +------+-------+            +-------------+
               |
      +--------+---------+
      v                  v
+-----------+     +-------------+
| Event Bus |-----| Audit Engine|
+-----+-----+     +-------------+
      |
      +------+--------+--------+
      v      v        v        v
  AI-Mgr  Alert   Case-Mgr   API-GW
      |                      |
  Supervisor                HMI
```

## 10.2 Deployment diagram

```
[OR Room]
  (Mayo)SST-FW node
  (Floor)SWC-FW node
  (Wall/Boom) EDGE HUB node
       - db volume encrypted
       - TPM
       - console panel
  (Optional) near-edge GPU appliance (same hospital DMZ)
[Hospital DC]
  EHR, IdP, Archive
[Vendor enclave optional]
  de-identified telemetry only if enabled
```

## 10.3 Case start sequence

```
HMI -> API: select_case/login
API -> SEC: authz
API -> CASE: create/bind
CASE -> CFG: pin packs/models
CASE -> FUS: pin fusion_policy
CASE -> DEV: SET_CASE_EPOCH
DEV -> SYNC: status
SENS -> FUS: stream
HMI -> BUS: HUM patient_in
```

## 10.4 Hazard sequence

```
FW T_HAZ -> LNK Q0 HAZ
SENS -> BUS evt.haz
ALERT -> HMI critical
AUD <- APPEND haz
(AI optional annotate; cannot suppress)
```

## 10.5 Seal sequence

```
HMI -> AUD: SEAL request
AUD -> SEC: authz + user sig
AUD -> chain freeze
AUD -> CASE mode SEALED
AI models remain pinned in package metadata
```

## 10.6 State diagram — Case Manager

```
IDLE -> CONTEXT -> LIVE -> EMERGENCY -> LIVE
LIVE -> HANDOVER_ACTIVE -> LIVE
LIVE -> CLOSING -> AUDIT_REVIEW -> SEALED
LIVE -> CANCELLED
Any LIVE -> DEGRADED_SENSING flag
```

## 10.7 State diagram — AI Manager

```
INIT -> MODELS_LOADED -> CASE_PINNED -> RUNNING
RUNNING -> DEGRADED (timeouts)
RUNNING -> BLOCKED_OUTPUT (supervisor)
RUNNING -> STOPPED (case end)
```

---

# 11. MODES

| Mode | Software behavior |
|------|-------------------|
| NORMAL | Full stack |
| DEGRADED_SENSING | Fusion recipes ablate; strip flag |
| ISLAND | Hosp-int down; buffer on; local seal OK |
| EMERGENCY | Alert policy soft suppress; AI emer profile |
| TRAINING | Banner; separate audit partition/flag |
| BIOMED | Commands unlocked subset |
| UPDATE | Quiesce clinical start; allow apply |
| SAFE_FAULT | Hazards on; advisories limited |

---

# 12. FAULT HANDLING & WATCHDOGS

- Process supervisor restarts crashed non-essential services  
- Fusion crash: OBS still audit-appendable raw; FUS degraded  
- AI crash: supervisor shows AI offline; care continues  
- Audit crash: Q0 enter NV fallback path / safe mode alarm  
- Bus crash: critical path local HAZ LED remains device-side  
- Device WDT reset: re-join; seq continuity via NV  

---

# 13. SOUP / EXTERNAL COMPONENTS (CLASSES)

| SOUP class | Examples (illustrative) | Control |
|------------|-------------------------|---------|
| OS kernel | Linux RT/patched | CVE monitor |
| TLS stack | OpenSSL/equivalent | pin version |
| DB engine | PostgreSQL/SQLite class | pin |
| HL7 libraries | parser | fuzz test |
| Speech ASR engine | vendor model runtime | datasheet |
| Container runtime | optional | harden |

Full SOUP list in cybersecurity SBOM (ORSP-CYBER-001).

---

# 14. PERFORMANCE BUDGETS (SOFTWARE)

| Path | Budget |
|------|--------|
| Ingest+verify OBS | ≤20 ms |
| Fusion compute | ≤10 ms after window |
| Supervisor | ≤5 ms |
| Audit commit local | ≤50–100 ms |
| HMI poll/push alert | ≤50 ms after alert svc |
| AI WSE | ≤200 ms |

Thread CPU isolation: AI batch nice/cgroup capped to protect fusion/audit.

---

# 15. SECURITY ARCHITECTURE TOUCHPOINTS

- All DEV messages sig-verified before Sensor Manager accept  
- API-GW mutual auth local; hospital TLS  
- DB encryption keys sealed  
- Update agent verifies before slot switch  
- Logging redaction  
Detail: ORSP-CYBER-001  

---

# 16. MAPPING TO UX SCREENS (LOGICAL CONTROL ONLY)

| UX | Primary software collaborators |
|----|--------------------------------|
| S0 | CFG, SEC, SENS health, CASE |
| S1 | HOSP, CASE, HMI |
| S2 | DEV binds, SENS, CASE |
| S3 | AI-SPEECH, AI-DRIFT, HUM |
| S4 | ALERT, AI-WSE, FUS feed |
| S5 | HUM count process, FUS evidence mirror API |
| S6 | AI-EMER, ALERT policy |
| S7 | AI-HAND, HUM |
| S8–S9 | CASE phase, ALERT open items |
| S10 | SENS readiness |
| S11 | AUD, AI-NLG |

---

# 17. NON-FUNCTIONS REALIZED IN ARCHITECTURE

| NFR theme | Architecture mechanism |
|-----------|------------------------|
| No cloud dependency | Edge processes complete |
| Latency | Priority tasks + bus QoS |
| Integrity | Audit single-writer chain |
| Privacy | redaction + defaults |
| Extensibility | schema_id + packs |

---

# 18. DETAILED DESIGN CONSTRAINTS (NON-CODE)

1. No clinical integer tally service exists in any SWI.  
2. Fusion and AI are separate items; AI cannot write contributor hashes.  
3. Supervisor on all externalized AI products.  
4. Single writer audit append per case_id.  
5. Time authority centralized in Hub sync service.  
6. Config only via signed packages.  
7. Production builds strip debug interfaces.  

---

# 19. VERIFICATION HOOKS

Architecture verified by: interface tests (ICD), fault injection (process kill), timing tests, forbidden-field egress tests, island mode tests, HF scenarios with HMI backend stubs.

---

# 20. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Software Architect | | |
| Firmware Architect | | |
| AI Software Lead | | |
| Cybersecurity Architect | | |
| 62304 Safety Officer | | |
| Quality | | |

---

*End of ORSP-SW-ARCH-001 Rev A — Software Architecture*  
*No programming • UML/sequence/deployment as ASCII • IEC 62304 itemized*
