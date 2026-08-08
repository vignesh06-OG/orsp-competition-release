# ORSP-SDD-001 — SOFTWARE DETAILED DESIGN
### Implementation-Ready Module Specification (No Production Code)

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-SDD-001 |
| **File** | 18_SOFTWARE_DETAILED_DESIGN.md |
| **Revision** | A |
| **Status** | Released for implementation planning — **code freeze until readiness gate** |
| **Upstream** | SW-ARCH-001; ICD-001; DB-001; SF-001; AI-ARCH; SRS; CYBER |
| **Exclusions** | Production source code; generated stubs OK only after IRD gate says start |

---

# 1. REPOSITORY STRUCTURE (TARGET)

```
/or-safety-platform
  /firmware
    /sst
    /swc
    /bootloader
    /common
  /drivers          # hub + shared device driver specs
  /hal
  /sensor           # sensor manager
  /event            # canonical event types, bus adapters
  /fusion
  /ai
    /supervisor
    /wse
    /drift
    /speech
    /anomaly
    /handover
    /emergency
    /risk
    /nlg
  /audit
  /security
  /database
  /hospital
  /api
  /hmi-backend
  /simulator        # ORSP-SIM-001
  /tests
    /unit
    /integration
    /adversarial
    /nocount
  /tools
    /scorer_eng
    /rf_fixtures
  /docs             # this design package
```

Versioning: monorepo semver channel `fw-sst/x.y.z`, `hub/x.y.z`, `fusion_policy/x.y.z` pinned per case.

---

# 2. GLOBAL DETERMINISTIC BOUNDARIES

| Boundary | Rule |
|----------|------|
| B1 | No module may implement legal count totals |
| B2 | Fusion does not call AI; AI does not write evidence hashes |
| B3 | Supervisor is mandatory on AI egress |
| B4 | Audit single-writer per case_id |
| B5 | Time: hub sync service is authority for ts_global |
| B6 | Config only via signed packages |
| B7 | Production builds: `sim_source` ignored/rejected from devices |
| B8 | Q0 path must not take AI locks |

---

# 3. EVENT LIFECYCLE (IMPLEMENTATION SM)

```
DEV_RX → CRC_OK → SIG_VERIFY → NORMALIZE → BUS_PUB
 → FUSION_WINDOW → FUS_EMIT → AUDIT_APPEND
 → AI_SUB → SUPERVISOR → ALERT/HMI
```

Quarantine branch on sig/schema/sync fail.

---

# 4. MODULE SPECIFICATIONS

## 4.1 `firmware/sst` & `firmware/swc`

| | |
|--|--|
| **Purpose** | Sample sensors; detect OBS/HAZ; sign; buffer; uplink |
| **Inputs** | HAL samples; commands DEV-002 |
| **Outputs** | DEV-001 events |
| **Deps** | hal, security_se, drivers |
| **Failure** | WDT reset; island NV; LED fault |
| **Tests** | unit detectors; HIL with fixtures; ADV island |
| **Reqs** | SNS-*, PWR-*, FNC-023/051/052, CYB device sign |

### State machine — appliance clinical link
`BOOT → ATTEST → SYNCING → READY → IN_CASE ⇄ ISLANDED → FAULT`

## 4.2 `firmware/bootloader`

| Purpose | Secure boot dual slot; anti-rollback |
| Outputs | Verified app jump |
| Failure | Safe service mode |
| Reqs | CYB boot/update |
| Tests | VER-CYB-BOOT-001 |

## 4.3 `drivers` / `hal`

| Purpose | Isolate HW |
| Rule | No clinical policy |
| Tests | Loopback; fault inject GPIO |

## 4.4 `sensor` (Sensor Manager)

| | |
|--|--|
| **Purpose** | Ingest DEV-EVT; verify; health SM; publish OBS/HAZ/HLT |
| **Inputs** | LNK frames |
| **Outputs** | bus `evt.obs|haz|hlt|int` |
| **Deps** | security, event, bus |
| **Failure** | Reject bad sig; mark OFFLINE |
| **Tests** | ICD contract; spoof; seq gap |
| **Reqs** | SNS-014…019; CYB-002 |

### Health SM
`UNKNOWN→HEALTHY⇄DEGRADED→FAILED→RECOVERING→HEALTHY`

## 4.5 `event`

| Purpose | Canonical types, serializers, QoS helpers, idempotent keys |
| Outputs | Shared libs for all services |
| Tests | Schema golden files |

## 4.6 `fusion`

| | |
|--|--|
| **Purpose** | SF-001 recipes; κ; conflicts; FUS emit |
| **Inputs** | OBS/HLT/sync_class/policy |
| **Outputs** | FUS-001 |
| **Deps** | event, cfg policy, bus |
| **Failure** | Crash → restart; OBS still audited raw |
| **Tests** | FUS-*; ADV-*; C-01…12; NOCOUNT |
| **Reqs** | FNC-015/016/082–087; NFR fusion |

### Fusion SM per hypothesis
`IDLE → OPEN_ON_TRIGGER → ACCUMULATE → SCORE → EMIT/CLOSE → GC`

## 4.7 `ai` + `ai/supervisor`

| | |
|--|--|
| **Purpose** | Orchestrate models; pin versions; supervise egress |
| **Inputs** | FUS/HAZ/HUM/ctx |
| **Outputs** | AI-002 products or BLOCKED |
| **Failure** | Degraded products / offline flag |
| **Tests** | AI-*; FORBID; EMER P0 |
| **Reqs** | AI-001…040; FNC-006…014 |

### Supervisor checks (ordered)
1 forbidden fields 2 close directives 3 model pin 4 PHI sink 5 rate limit

**First AI code after fusion stable:** supervisor + stub WSE (rule-based phase from HUM only) before ML.

## 4.8 `audit`

| Purpose | Append chain seal export |
| Inputs | all record types |
| Outputs | COMMIT chain_hash; packages |
| Failure | Alarm storage; never claim success on broken chain |
| Tests | AUD-* |
| Reqs | AUD-*; FNC-039 |

### SM
`OPEN → SEALED → HOLD`

## 4.9 `security`

| Purpose | Join, session keys, RBAC, update verify |
| Tests | CYB-* |
| Reqs | CYB-* |

## 4.10 `database`

| Purpose | Implement DB-001 mappings; migrations; immutability |
| Failure | Fail closed writes post-seal |
| Tests | migration; seal trigger |
| Note | SQL appears only at implementation phase |

## 4.11 `hospital`

| Purpose | HL7/FHIR/IdP/time adapters |
| Rule | Context only |
| Tests | INT-* |
| Reqs | INT-* |

## 4.12 `api` / `hmi-backend`

| Purpose | Clinical API; HUM; alerts feed |
| Tests | authz; HF scenarios harness |
| Reqs | HFE; FNC workflow |

## 4.13 `simulator`

| Purpose | ORSP-SIM-001 |
| Tests | SCN library emits valid ICD |

## 4.14 `tests/nocount`

| Purpose | CI gate forever |
| Acceptance | Zero forbidden egress |

---

# 5. IPC & THREADING (DETAIL)

| Process | Critical threads | Priority |
|---------|------------------|----------|
| sensor-mgr | rx, verify, health_timer | High |
| fusion-eng | window_timer, compute | High |
| audit-eng | append_worker single | High |
| alert-svc | p0_queue | Highest after haz |
| ai-manager | schedule | Normal capped |
| ai-runtime | infer workers | Low/Normal cgroup |
| hosp-int | mllp | Normal |
| sec-agent | rekey | High |

Deadlock rule: audit never waits on AI future.

---

# 6. STATE MACHINES (CASE MANAGER)

```
IDLE → CONTEXT_BOUND → LIVE ⇄ EMERGENCY
LIVE ⇄ HANDOVER_ACTIVE
LIVE → CLOSING → AUDIT_REVIEW → SEALED
LIVE → CANCELLED
flags: DEGRADED_SENSING, AI_OFFLINE, ISLAND
```

---

# 7. CONFIG & VERSION PINNING

On case start freeze:

- fusion_policy_id  
- protocol_pack_id  
- ai_model_set_id  
- sw_version_set  
- schema MAJOR set  

Mid-case update rejected for these pins.

---

# 8. LOGGING & REDACTION

| Logger | Default level prod |
|--------|--------------------|
| sec | INFO |
| clinical_meta | INFO |
| debug | OFF |
| perf | sampled |

Redact transcripts if policy.

---

# 9. FAILURE BEHAVIOR MATRIX (MODULE)

| Module down | User visible | Care |
|-------------|--------------|------|
| AI | AI offline strip | Full manual |
| Fusion | Degraded evidence | Full manual |
| Hospital | Stale/manual context | Full |
| Audit | Critical storage alarm | Care continues; fix ASAP |
| Sensor-mgr | No new OBS | Device local LED HAZ still |
| Bus | Safe fault | Device local |

---

# 10. IMPLEMENTATION ORDER (AFTER GATE)

See ORSP-IRD-001. Design order intent:

1. `event` + schemas + NOCOUNT tests  
2. `simulator` minimal emitter  
3. `sensor` verify path  
4. `fusion` core + conflicts  
5. `audit` chain  
6. `security` HMAC then SE  
7. `supervisor`  
8. rule-based WSE  
9. alert + minimal HMI backend  
10. hospital stubs  
11. ML models last  

---

# 11. DETAILED DESIGN ARTIFACTS STILL MISSING (HONEST)

- Bit-exact binary pack registry numbers  
- SQL migrations  
- Concrete OS image hardening baseline version  
- Speech model selection  
- Exact thread priorities numbers on chosen RTOS  
- Memory budgets per process  

Track in IRD blockers.

---

# 12. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Software Architect | | |
| Firmware Lead | | |
| Security Architect | | |
| Quality | | |

*End ORSP-SDD-001 Rev A — No production code*
