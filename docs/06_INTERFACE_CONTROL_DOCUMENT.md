# OPERATING ROOM SAFETY PLATFORM
## INTERFACE CONTROL DOCUMENT (ICD)
### Design History File — Interface Baseline

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-ICD-001 |
| **Title** | Interface Control Document |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Classification** | Controlled Design Output / Supplier & Integration Baseline |
| **Style basis** | IEEE 29148 interface requirements practice; IHE-style transaction clarity; FHIR R4 mapping intent; HL7 v2 chapter alignment |
| **Upstream** | ORSP-SRS-001; ORSP-SF-001; ORSP-HW-ARCH-001; ORSP-AI-ARCH-001; ORSP-UX-WF-001 |
| **Scope** | Every logical/physical interface among hardware, firmware, edge software, AI advisory layer, audit engine, and hospital systems |
| **Exclusions** | Application source code; UI mockups; executable implementations |

---

# 1. PURPOSE AND CONVENTIONS

## 1.1 Purpose

Define **who talks to whom**, **what is said**, **when**, **how failures are handled**, and **how versions evolve**—so hardware, firmware, edge, AI, audit, and hospital IT can be developed and verified independently against a single contract.

## 1.2 Interface ID scheme

```
ORSP-IF-<DOMAIN>-<NNN>

DOMAIN:
  PHY  Physical / electrical / mechanical mate
  LNK  Link / transport
  DEV  Device ↔ Hub application payloads
  FUS  Fusion / evidence internal
  AI   Intelligence advisory
  AUD  Audit engine
  SEC  Security / key / update
  CFG  Configuration
  HOSP Hospital (HL7/FHIR/IdP/time)
  HMI  Human-machine (logical events only; no UI layout)
  SVC  Service / biomed diagnostics
```

## 1.3 Priority & QoS classes (normative)

| Class | Name | Ack | Retry | Max loss |
|-------|------|-----|-------|----------|
| Q0 | Critical hazard/integrity | Required | Until success or NV full | None intentional |
| Q1 | High clinical evidence | Required | Bounded exponential | Logged if drop |
| Q2 | Nominal evidence | Best-effort + buffer | Limited | <0.1% target |
| Q3 | Telemetry/heartbeat | Optional | Coalesce OK | Coalesce OK |

## 1.4 Versioning rules (all interfaces)

| Element | Rule |
|---------|------|
| `schema_id` | `ORSP.<IF>.v<MAJOR>` |
| MAJOR | Breaking field removal/meaning change |
| MINOR | Additive optional fields (in `schema_minor`) |
| Compatibility | Receivers shall ignore unknown optional fields; shall reject unsupported MAJOR |
| Negotiation | Hello/capabilities exchange before clinical streaming |
| Case pin | Active case pins schema MAJOR set at case start |

## 1.5 Common envelope (logical)

All application messages share:

| Field | Type | Notes |
|-------|------|-------|
| schema_id | string | |
| schema_minor | uint16 | |
| msg_id | ULID/UUID | |
| corr_id | ULID | optional request/response |
| case_id | string | empty if pre-case |
| source_id | string | device/service UDI instance |
| dest_id | string | |
| seq | uint64 | per source stream |
| ts_device_mono_ns | uint64 | |
| ts_global_ms | int64 | filled when synced |
| qos | Q0–Q3 | |
| payload_type | string | |
| payload | object/bytes | |
| sig | bytes | |
| key_id | string | |
| comp | none\|zstd | optional |
| enc | none\|aes-gcm-ref | optional ref to session |

**Forbidden everywhere:** `legal_count`, `running_tally`, `items_remaining`, `count_is_correct`, `safe_to_close` as System assertions.

---

# 2. INTERFACE CATALOG (MASTER)

| IF ID | Name | From → To | Transport |
|-------|------|-----------|-----------|
| ORSP-IF-PHY-001 | SST plate mechanical registration | Plate ↔ SST core | Pins/latches |
| ORSP-IF-PHY-002 | Mayo clamp / rail mount | SST ↔ stand | Mechanical |
| ORSP-IF-PHY-003 | SWC liner cradle mate | Liner ↔ SWC | Mechanical + RFID |
| ORSP-IF-PHY-004 | Medical circular / inductive coupler | Appliance ↔ cable/dock | Elec/inductive |
| ORSP-IF-PHY-005 | Battery pack blind-mate | Pack ↔ bay | Power+SMBus |
| ORSP-IF-LNK-001 | Appliance uplink wired | FW → Hub | Medical link / Eth |
| ORSP-IF-LNK-002 | Appliance uplink wireless | FW → Hub | AES-GCM session |
| ORSP-IF-LNK-003 | PTP / sync frames | Hub ↔ FW | Eth / link frames |
| ORSP-IF-LNK-004 | Hub internal event bus | Edge processes | IPC bus |
| ORSP-IF-DEV-001 | Device event uplink | FW → Sensor/Fusion | On LNK-001/002 |
| ORSP-IF-DEV-002 | Device command downlink | Hub → FW | On LNK |
| ORSP-IF-DEV-003 | Health/BIST | FW ↔ Hub/Biomed | On LNK |
| ORSP-IF-FUS-001 | Evidence Object publish | Fusion → Bus | LNK-004 |
| ORSP-IF-FUS-002 | Fusion policy load | CFG → Fusion | Secure load |
| ORSP-IF-AI-001 | Evidence subscribe | Bus → AI Manager | LNK-004 |
| ORSP-IF-AI-002 | Advisory products | AI → Bus/HMI/Audit | LNK-004 |
| ORSP-IF-AI-003 | Safety Supervisor inhibit | Supervisor → egress | Inline |
| ORSP-IF-AUD-001 | Append evidence | Producers → Audit Engine | API |
| ORSP-IF-AUD-002 | Seal / amend / export | HMI/Admin → Audit | API |
| ORSP-IF-AUD-003 | Timeline draft | AI M7 → Audit | API |
| ORSP-IF-SEC-001 | Device attestation / join | FW ↔ Sec Layer | LNK |
| ORSP-IF-SEC-002 | Firmware update package | Vendor → Device | Signed pkg |
| ORSP-IF-SEC-003 | Key/cert provision | Factory/Hospital → TPM | Controlled |
| ORSP-IF-CFG-001 | Protocol pack | Admin → CFG Manager | Signed |
| ORSP-IF-CFG-002 | Room/device config | Admin → CFG | Signed |
| ORSP-IF-HOSP-001 | HL7 v2 inbound ADT/ORM | HIS → Integration | MLLP/TLS |
| ORSP-IF-HOSP-002 | HL7 v2 outbound (opt) | Integration → HIS | MLLP/TLS |
| ORSP-IF-HOSP-003 | FHIR R4 REST | Integration ↔ EHR | HTTPS |
| ORSP-IF-HOSP-004 | IdP authentication | HMI → IdP | SAML/OIDC |
| ORSP-IF-HOSP-005 | Time (NTP/PTP facility) | Facility → Hub | NTP/PTP |
| ORSP-IF-HOSP-006 | FHIR Bundle export | Audit → Hospital archive | HTTPS/SFTP |
| ORSP-IF-HMI-001 | Human declaration events | HMI → Bus/Audit | API |
| ORSP-IF-HMI-002 | Alert presentment contract | Alert svc → HMI | API |
| ORSP-IF-SVC-001 | Biomed diagnostics | Service tool ↔ Hub/FW | Auth TLS/local |

---

# 3. PHYSICAL INTERFACES

## 3.1 ORSP-IF-PHY-001 — Plate registration

| Item | Spec |
|------|------|
| Mate | Locator pins unique per plate family; latch audible click |
| Identity | Plate RFID or sealed ID tag readable by core |
| Tolerance | ±0.5 mm antenna map registration |
| Error | Mismatch → not Ready; HLT plate mismatch Q1 |
| State | DETACHED → SEATED_UNVERIFIED → VERIFIED → READY |

## 3.2 ORSP-IF-PHY-004 — Power/data coupler

### Electrical (circular option)

| Pin class | Function |
|-----------|----------|
| PWR | Isolated 24 VDC + return |
| DATA | 100BASE-TX or equivalent differential pair |
| SYNC | Optional PPS / sync assist |
| PE | Protective earth if Class I path |
| SENSE | Mate detect |

### Inductive option

| Channel | Function |
|---------|----------|
| Power | Inductive 24 V-class regulated secondary |
| Data | IR or NFC short-range sealed |

**CRC/link:** link-layer FCS per transport (Section 5).

## 3.3 ORSP-IF-PHY-005 — Battery SMBus

| Item | Spec |
|------|------|
| Protocol | SMBus 1.1+ class fuel gauge |
| Fields | SoC, SoH, voltage, temp, cycle count |
| Fault | Overtemp → Q0 HAZ_BATTERY path |
| Hot-swap | Make-before-break or ≥50 ms ride-through |

---

# 4. LINK LAYER

## 4.1 ORSP-IF-LNK-001/002 — Framing

### Binary frame layout (logical bytes)

```
Offset  Size  Field
0       2     MAGIC 0xOR 0xSP (0x4F 0x53) 
2       1     VER_MAJOR
3       1     VER_MINOR
4       1     QOS | FLAGS
5       1     HDR_LEN
6       2     PAYLOAD_LEN (uint16 BE)
8       4     SRC_ID_HASH (first 32 bits of device id hash)
12      4     SEQ (uint32 wrapping; full seq in payload envelope)
16      8     MONO_NS_LSW or compressed time ref
24      N     HEADER_EXT (session_id, enc_iv_ref…)
24+N    M     PAYLOAD (CBOR/JSON/bin per content-type)
24+N+M  4     CRC32C (Castagnoli) over header+payload
24+N+M+4 K  AEAD tag if enc=1 (e.g., 16B AES-GCM)
```

### CRC strategy

| Layer | Algorithm | Covers | On fail |
|-------|-----------|--------|---------|
| Frame | CRC32C | Header+payload | Drop + link stat; request retransmit if Q0/Q1 |
| Payload object | SHA-256 | Canonical payload | Sig verify fail path |
| Store segment | SHA-256 chain | Append batch | Seal fail |

**Note:** CRC detects transit corruption; **signatures** provide authenticity (CYBER doc).

## 4.2 Timing — link

| Parameter | Wired | Wireless |
|-----------|-------|----------|
| Frame cadence burst | ≤1 ms spacing min | ≤5 ms |
| Heartbeat | 1 s | 1 s |
| Session rekey | ≤24 h or 1 GB | ≤1 h preferred |
| Max RTT nominal | 10 ms | 50 ms |

## 4.3 Retry logic — link

```
Q0: retry immediate, then 5ms, 10ms, 20ms… cap 1s; persist NV; never silent drop
Q1: exp backoff 10–500ms; max 30 tries or 10s; then NV + INT_DROP_LOG if still fail
Q2: exp backoff; max 10 tries; coalesce duplicates by msg_id
Q3: no retry; next heartbeat supersedes
```

## 4.4 ORSP-IF-LNK-003 — Sync

| Message | Period | Content |
|---------|--------|---------|
| SYNC_ANNOUNCE | ≤1 s | hub_time_ns, epoch_id, case_id |
| SYNC_FOLLOW_UP | with announce | precise t |
| DELAY_REQ/RESP | as needed | path delay |
| SYNC_STATUS | 1–5 s uplink | residual_ms, sync_class |

**Sync classes:** HARD ≤2 ms, NOMINAL ≤10 ms, SOFT ≤50 ms, DEGRADED ≤200 ms, LOST >200 ms (per SF-001).

## 4.5 ORSP-IF-LNK-004 — Internal event bus

| Property | Spec |
|----------|------|
| Model | Publish/subscribe topics |
| Ordering | Per-publisher seq |
| Durability | Q0/Q1 mirrored to audit append path |
| Backpressure | Drop Q3 → coalesce Q2 → never drop distinct Q0 |
| Topics (examples) | `evt.obs.*`, `evt.fus.*`, `evt.haz.*`, `evt.hum.*`, `evt.ai.*`, `evt.hlt.*`, `evt.int.*` |

---

# 5. DEVICE APPLICATION SCHEMAS (ORSP-IF-DEV-001)

## 5.1 JSON Schema — common device envelope (normative shape)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "ORSP.IF.DEV.EVT.v1",
  "type": "object",
  "required": ["schema_id","msg_id","device_id","seq","ts_device_mono_ns","qos","payload_type","payload","sig","key_id"],
  "properties": {
    "schema_id": {"const": "ORSP.IF.DEV.EVT.v1"},
    "schema_minor": {"type": "integer", "minimum": 0},
    "msg_id": {"type": "string", "minLength": 10},
    "device_id": {"type": "string"},
    "appliance_type": {"enum": ["SST_M","SST_B","SWC","HUB","OTHER"]},
    "case_id": {"type": "string"},
    "seq": {"type": "integer", "minimum": 0},
    "ts_device_mono_ns": {"type": "integer"},
    "ts_global_ms": {"type": "integer"},
    "sync_class": {"enum": ["HARD","NOMINAL","SOFT","DEGRADED","LOST","UNKNOWN"]},
    "qos": {"enum": ["Q0","Q1","Q2","Q3"]},
    "payload_type": {"type": "string"},
    "payload": {"type": "object"},
    "sig": {"type": "string", "contentEncoding": "base64"},
    "key_id": {"type": "string"}
  },
  "additionalProperties": true
}
```

## 5.2 payload_type catalog & payloads

### OBS_RFID_TAG

```json
{
  "tag_id": "string",
  "antenna_id": "string",
  "zone_id": "string",
  "rssi_dbm": "number",
  "phase_mrad": "number",
  "flags": ["multipath_suspect","collision_window","low_rssi"]
}
```

### OBS_MASS_DELTA

```json
{
  "array_id": "string",
  "delta_g": "number",
  "window_ms": "integer",
  "tare_id": "string",
  "flags": ["untared","drift_high","overload","cal_expired"]
}
```

### OBS_IR_PASSAGE

```json
{
  "direction": ["IN","OUT","UNKNOWN"],
  "dt_beams_ms": "number",
  "beam_quality": ["OK","DUAL_MISMATCH","AMBIENT_FLOOD","DIRTY"]
}
```

### OBS_IMPULSE / OBS_CAM_FEATURES / OBS_MIC_EVENT / OBS_IMU_SHOCK

Per SF-001 field sets; camera carries `feature_ref` not mandatory raw pixels.

### HAZ_MOISTURE / HAZ_IMU_FREEFALL / HAZ_BATTERY_CRITICAL

Q0; minimal fields + `location_id` / `peak_g` / `soc_pct`.

### HLT_HEARTBEAT

```json
{
  "channels": {
    "RFID_Z1": {"state": "HEALTHY", "metrics": {}},
    "IR0": {"state": "DEGRADED", "reason": "DIRTY"}
  },
  "battery": {"soc": 72, "soh": 91, "mode": "BATTERY"}
}
```

## 5.3 Binary packed form (optional high-rate)

When `content-type=application/orsp-bin-dev-v1`:

| Field | Size | Notes |
|-------|------|-------|
| type_id | u16 | enum registry |
| flags | u16 | |
| t_delta_ms | u16 | from session anchor |
| body | variable | fixed layouts per type_id |
| crc16 | u16 | body only if outer frame CRC present skip |

Registry maintained in CFG; unknown type_id → quarantine.

## 5.4 ORSP-IF-DEV-002 — Commands downlink

| command | qos | Allowed when | Effect |
|---------|-----|--------------|--------|
| RUN_BIST | Q1 | idle/biomed | Local BIST |
| SET_POWER_PROFILE | Q1 | audited | RFID power class |
| REQUEST_TARE | Q1 | policy | Mass tare |
| SET_CASE_EPOCH | Q1 | case start | Bind case_id/time |
| ENTER_SHIPPING | Q2 | service | Sleep |
| APPLY_UPDATE_SLOT | Q0 | authenticated | Swap fw slot after verify |
| REKEY_SESSION | Q1 | anytime | Session keys |

**Forbidden commands:** inject synthetic FUS; delete audit; set legal counts; disable safety supervisor; disable P0 hazards.

### Command JSON schema (shape)

```json
{
  "schema_id": "ORSP.IF.DEV.CMD.v1",
  "cmd_id": "ulid",
  "command": "RUN_BIST",
  "args": {},
  "issued_by": "user_or_service",
  "ts_global_ms": 0,
  "sig": "..."
}
```

### Response

```json
{
  "schema_id": "ORSP.IF.DEV.CMD_ACK.v1",
  "cmd_id": "ulid",
  "status": ["ACCEPTED","REJECTED","FAILED","BUSY"],
  "error_code": "string",
  "result": {}
}
```

## 5.5 Error handling — device

| error_code | Meaning | Host action |
|------------|---------|-------------|
| E_SIG | Bad signature | Quarantine, alert INT |
| E_SEQ | Gap | INT_SEQ_GAP, request resend window |
| E_SCHEMA | Unknown major | Disconnect clinical stream |
| E_SYNC | Sync lost | Cap fusion κ |
| E_BUSY | Command rejected busy | Retry later |
| E_DENIED | Authz | Audit security log |
| E_NV_FULL | Buffer full | Preserve Q0; drop Q3; alarm |

---

# 6. FUSION INTERFACES

## 6.1 ORSP-IF-FUS-001 — Evidence Object JSON schema

```json
{
  "$id": "ORSP.IF.FUS.EVIDENCE.v1",
  "type": "object",
  "required": ["schema_id","evidence_id","case_id","class","scope_id","ts_global_ms","confidence_kappa","confidence_band","conflict_state","contributors","sync_class","fusion_policy_id","severity_hint","sig"],
  "properties": {
    "schema_id": {"const": "ORSP.IF.FUS.EVIDENCE.v1"},
    "evidence_id": {"type": "string"},
    "case_id": {"type": "string"},
    "class": {"enum": [
      "FUS_DISPOSAL_PASSAGE","FUS_TRAY_DISTURBANCE","FUS_ZONE_TAG_OBSERVED",
      "FUS_LINER_PRESENCE","FUS_DROP_OR_IMPACT","FUS_STERILE_BOUNDARY_RISK_PATTERN"
    ]},
    "scope_id": {"type": "string"},
    "ts_global_ms": {"type": "integer"},
    "ts_case_ms": {"type": "integer"},
    "window_ms": {"type": "integer"},
    "confidence_kappa": {"type": "number", "minimum": 0, "maximum": 1},
    "confidence_band": {"enum": ["HIGH","MID","LOW","WEAK","INVALID"]},
    "conflict_state": {"enum": ["NONE","ANNOTATED_RESOLVED_PRIMARY","UNRESOLVED","CHANNEL_ABLATED_ASIDE","MULTIPATH_SUSPECT","SINGLE_CHANNEL_ONLY","HUMAN_SENSOR_DIVERGENCE"]},
    "conflict_codes": {"type": "array", "items": {"type": "string"}},
    "contributors": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["obs_msg_id","channel_id","payload_type"],
        "properties": {
          "obs_msg_id": {"type": "string"},
          "channel_id": {"type": "string"},
          "payload_type": {"type": "string"},
          "weight_applied": {"type": "number"},
          "quality_scalar": {"type": "number"},
          "ts_global_ms": {"type": "integer"}
        }
      }
    },
    "tag_ids_observed": {"type": "array", "items": {"type": "string"}, "description": "NON-AUTHORITATIVE"},
    "qualitative_flags": {"type": "array", "items": {"type": "string"}},
    "sync_class": {"type": "string"},
    "fusion_policy_id": {"type": "string"},
    "severity_hint": {"enum": ["OBSERVATION","ADVISORY","WARNING","CRITICAL","NONE"]},
    "human_labelable_summary": {"type": "string"},
    "sig": {"type": "string"}
  },
  "not": {
    "anyOf": [
      {"required": ["legal_count"]},
      {"required": ["running_tally"]},
      {"required": ["items_remaining"]}
    ]
  }
}
```

## 6.2 Timing — fusion publish

| Step | Budget |
|------|--------|
| Last contributor in window → FUS emit | ≤10 ms compute + bus |
| FUS → Audit APPEND ack desired | ≤100 ms local |
| FUS → AI subscribe delivery | ≤50 ms bus |

## 6.3 ORSP-IF-FUS-002 — Policy package

Signed bundle: `fusion_policy_id`, weights, windows W, κ caps, conflict rules version, compatible device firmware ranges.

---

# 7. AI ADVISORY INTERFACES

## 7.1 ORSP-IF-AI-001 — Subscription set

| Topic | Content |
|-------|---------|
| stream.evidence.fus | Evidence Objects |
| stream.evidence.haz | Hazards |
| stream.evidence.obs_raw | Optional thin OBS |
| stream.health | HLT |
| stream.human | HUM_* |
| stream.sync | sync_class |
| stream.ctx | case demographics |

**AI shall not write** mutated historical evidence.

## 7.2 ORSP-IF-AI-002 — Advisory product schema

```json
{
  "$id": "ORSP.IF.AI.ADVISORY.v1",
  "type": "object",
  "required": ["schema_id","advisory_id","case_id","producer","product_type","severity","ts_global_ms","model_version","payload","sig"],
  "properties": {
    "schema_id": {"const": "ORSP.IF.AI.ADVISORY.v1"},
    "advisory_id": {"type": "string"},
    "case_id": {"type": "string"},
    "producer": {"enum": ["WSE","DRIFT","SPEECH","ANOMALY","HANDOVER","EMERGENCY","AUDIT_NLG","RISK","SUPERVISOR"]},
    "product_type": {"type": "string"},
    "severity": {"enum": ["OBSERVATION","ADVISORY","WARNING","CRITICAL"]},
    "confidence": {"type": "number"},
    "evidence_refs": {"type": "array", "items": {"type": "string"}},
    "payload": {"type": "object"},
    "model_version": {"type": "string"},
    "suppressible": {"type": "boolean"},
    "message_key": {"type": "string"},
    "sig": {"type": "string"}
  }
}
```

### Producer payload excerpts (logical)

| Producer | payload fields (examples) |
|----------|---------------------------|
| WSE | primary_phase, quality, secondary_flags |
| DRIFT | drift_type, protocol_node, policy_version |
| SPEECH | dialog_act, asr_conf, speaker_role_posterior |
| ANOMALY | anomaly_type, score, contributing_channels |
| HANDOVER | completeness_score, conflicts[] |
| EMERGENCY | profile, adaptations[], source |
| RISK | endpoint_id, probability, calibration_band, horizon_minutes |
| AUDIT_NLG | timeline_entry_id, narrative, evidence_links |

## 7.3 ORSP-IF-AI-003 — Safety Supervisor

Inline gate on AI egress and on any HMI-bound message:

| Check | Action |
|-------|--------|
| Forbidden fields present | Block + SEC log |
| Close-cavity directive | Block |
| PHI to unauthorized sink | Block |
| Model not in case pin set | Block |
| Rate flood | Aggregate non-Q0 |

## 7.4 AI timing

Per AI-ARCH: WSE ≤200 ms; emergency keyword ≤200 ms; advisory path ~1 s; audit draft ≤60 s after patient out.

## 7.5 AI error handling

| Condition | Fallback interface behavior |
|-----------|----------------------------|
| Model timeout | emit quality=DEGRADED observation or suppress |
| Supervisor block | `AI_INHIBITED` security event |
| Cloud loss | edge-only products continue |
| Disagreement | UNKNOWN + human check product |

---

# 8. AUDIT ENGINE INTERFACES

## 8.1 ORSP-IF-AUD-001 — APPEND

**Request**

```json
{
  "schema_id": "ORSP.IF.AUD.APPEND.v1",
  "case_id": "...",
  "record_type": ["FUS","OBS","HAZ","HLT","HUM","AI","INT","SEC","NOTE"],
  "record": {},
  "qos": "Q0"
}
```

**Response**

```json
{
  "status": "COMMITTED",
  "offset": 12345,
  "chain_hash": "hex",
  "ts_commit_ms": 0
}
```

### Retry

Q0/Q1: retry until COMMITTED; idempotent on `msg_id`/`evidence_id`.

## 8.2 ORSP-IF-AUD-002 — lifecycle ops

| Op | Authz | Result |
|----|-------|--------|
| SEAL_CASE | Circulator/Charge | chain immutable; AMEND only |
| AMEND_NOTE | Authorized | append note |
| LEGAL_HOLD | QI/Admin | block purge |
| EXPORT | Authorized | package + sig |
| READ_RANGE | RBAC | stream records |

## 8.3 ORSP-IF-AUD-003 — timeline draft

AI M7 posts draft entries; humans edit via AMEND/edit log before seal.

## 8.4 Audit state diagram

```
OPEN ──append*──► OPEN
OPEN ──SEAL──► SEALED
SEALED ──AMEND_NOTE──► SEALED
SEALED ──LEGAL_HOLD──► SEALED_HOLD
OPEN/SEALED ──EXPORT──► (package artifact)
* Q0 never rejected due to AI state
```

---

# 9. HMI LOGICAL INTERFACES (NO UI LAYOUT)

## 9.1 ORSP-IF-HMI-001 — HUM declarations

| payload_type | qos | Fields |
|--------------|-----|--------|
| HUM_PHASE_PIN | Q1 | phase, user_id |
| HUM_TIMEOUT_COMPLETE | Q1 | user_id, sections[] |
| HUM_COUNT_PROCESS_START | Q1 | count_type |
| HUM_COUNT_PROCESS_ATTEST | Q1 | category, user_id, scrub_ack |
| HUM_COUNT_DISCREPANCY_DECLARE | Q0/Q1 | text (human), not AI numbers |
| HUM_EMERGENCY_DECLARE | Q0 | profile |
| HUM_EMERGENCY_CLEAR | Q0 | reason |
| HUM_HANDOVER_START/ACCEPT | Q1 | roles |
| HUM_CASE_SEAL | Q0 | user_id |
| HUM_CONCERN | Q1 | severity, text |
| HUM_ACK_ALERT | Q1 | alert_id, reason_code |

## 9.2 ORSP-IF-HMI-002 — Alert contract

```json
{
  "alert_id": "...",
  "clinical_severity": "WARNING",
  "qos": "Q1",
  "message_key": "drift.timeout_incomplete",
  "evidence_id_refs": ["..."],
  "requires_ack": true,
  "silenceable": false,
  "origin": "AI|FUS|HAZ|SYS"
}
```

---

# 10. SECURITY INTERFACES (SUMMARY; DETAIL IN ORSP-CYBER-001)

| IF | Purpose |
|----|---------|
| SEC-001 | Join: device cert, attestation quote, session keys |
| SEC-002 | Update: signed manifest, hash list, slot switch |
| SEC-003 | Provision: factory keys, hospital PKI import |

Update package binary layout (logical):

```
[MAGIC][MANIFEST_JSON_LEN][MANIFEST_JSON][SIG][BLOB_PARTS...]
MANIFEST: target_device_class, version, min_hw, hashes[], rollback_ok, critical_flag
```

---

# 11. CONFIGURATION INTERFACES

Signed JSON packages:

| Package | Contents |
|---------|----------|
| protocol_pack | graph nodes/edges, mandatory flags |
| room_config | room_id, appliance pairs, power profiles |
| alert_policy | rate limits within safe bounds |
| integration | HL7/FHIR endpoints, TLS trust |

Activation: verify sig → compatibility → stage → commit → audit SEC log.

---

# 12. HOSPITAL INTERFACES

## 12.1 ORSP-IF-HOSP-001 — HL7 v2 inbound

| Message | Trigger | Key segments |
|---------|---------|--------------|
| ADT^A01/A04 | Admit/register | PID, PV1, MRG |
| ADT^A02 | Transfer | PV1 location |
| ADT^A03 | Discharge | PV1 |
| ORM^O01 / OMI | Procedure order context | ORC, OBR |
| SIU (opt) | Scheduling | SCH, PID, PV1 |

**Transport:** MLLP over TLS.  
**Ack:** ACK^ application accept/reject.  
**Retry:** hospital engine responsibility; System idempotent on encounter_id.  
**Error:** bad PHI parse → quarantine message; manual context allowed.

### Field mapping (logical)

| HL7 | System ctx |
|-----|------------|
| PID-3 | patient_token (display policy applied) |
| PV1-19 | visit/encounter_id → case bind candidate |
| PV1-3 | room |
| OBR-4 / procedure codes | procedure_class |
| laterality (site-specific Z-segments or notes) | laterality |

## 12.2 ORSP-IF-HOSP-002 — HL7 v2 outbound (optional)

| Message | Use |
|---------|-----|
| ORU^R01 | Case seal notification / narrative pointer — **not count totals** |
| ADF/notification | Discrepancy declared by human (config) |

**Hard rule:** No OBX shall be coded as authoritative surgical item count from ORSP fusion.

## 12.3 ORSP-IF-HOSP-003/006 — FHIR R4

### Resources

| Resource | Use |
|----------|-----|
| Encounter | case bind |
| Patient | per minimize policy |
| Procedure | procedure context |
| Device | SST/SWC/Hub instances |
| DeviceMetric | channel metrics |
| Observation | workflow evidence & advisories (category survey/workflow) |
| DetectedIssue / Flag | optional drift/hazard pointers |
| AuditEvent | access, seal, security |
| Provenance | export/package |
| Bundle | export document |

### Observation coding discipline

- System code system: `https://orsp.example/fhir/CodeSystem/evidence-class` (manufacturer URI in real release)
- **valueCodeableConcept / valueString** for qualitative evidence  
- **Prohibit** valueInteger sponge totals from fusion as quantity counts-of-record  

### Example Observation mapping table

| ORSP class | FHIR Observation.code | value |
|------------|----------------------|-------|
| FUS_DISPOSAL_PASSAGE | evidence-disposal-passage | present + κ component |
| HAZ_MOISTURE | device-moisture-hazard | active |
| WSE phase | workflow-phase | phase code |
| DRIFT | protocol-drift | drift_type |
| HUM_COUNT_PROCESS_ATTEST | human-count-process-attest | category attested |

### FHIR export Bundle sections

1. Composition (case summary)  
2. Encounter + Devices  
3. Observations (evidence)  
4. AuditEvents  
5. Provenance + signature extension  

### REST timing

| Op | Timeout | Retry |
|----|---------|-------|
| GET Encounter | 5 s | 3× exp |
| POST Bundle export | 60 s | 2× manual/auto per policy |

## 12.4 ORSP-IF-HOSP-004 — IdP

| Protocol | Notes |
|----------|-------|
| OIDC | Preferred modern |
| SAML 2.0 | Enterprise common |
| LDAP bind | Legacy optional |
| Local break-glass | Audited offline accounts |

Tokens → role claims mapped to RBAC (Circulator, Charge, Biomed, QI, Admin, SPD).

## 12.5 ORSP-IF-HOSP-005 — Time

NTP client best-effort; PTP slave if fabric allows; Hub remains fusion authority.

---

# 13. SERVICE INTERFACE ORSP-IF-SVC-001

| Function | Auth | Content |
|----------|------|---------|
| Stream HLT | Biomed | channel states |
| Pull logs | Biomed | redacted |
| Run BIST | Biomed | results |
| Calibrate mass | Biomed | standards |
| Pair appliance | Admin | binding |
| Install certs | Admin | PKI |

---

# 14. GLOBAL STATE DIAGRAMS

## 14.1 Appliance clinical link

```
                    ┌──────────┐
         power-on → │  BOOT    │
                    └────┬─────┘
                         ▼
                    ┌──────────┐
                    │ATTEST/JOIN│◄──── rekey fail limited retries
                    └────┬─────┘
                         ▼
                    ┌──────────┐
              ┌────►│  SYNCING │
              │     └────┬─────┘
              │          ▼
              │     ┌──────────┐     LOST sync
              │     │  READY   │──────────────► DEGRADED_SYNC
              │     └────┬─────┘◄───────────────┘
              │          │ case epoch
              │          ▼
              │     ┌──────────┐
              │     │ IN_CASE  │── buffer island ──► ISLANDED ─► flush
              │     └────┬─────┘
              │          │ seal/end
              └──────────┘
                    FAULT/TAMPER → SAFE_FAULT (P0 on, clinical physical still usable)
```

## 14.2 Case lifecycle (hub)

```
PRE_CASE → CONTEXT_BOUND → LIVE → CLOSING → PATIENT_OUT → AUDIT_REVIEW → SEALED → (EXPORTED)
              │                └─ EMERGENCY flag parallel
              └─ CANCELLED
```

## 14.3 Alert lifecycle

```
RAISED → PRESENTED → ACKED → CLOSED
            │           └─ SNOOZED → PRESENTED
            └─ SUPERSEDED
Q0 device hazards: cannot SNOOZE to suppress permanently without biomed path
```

---

# 15. SEQUENCE DIAGRAMS (ASCII)

## 15.1 Disposal evidence path

```
SWC-FW          Hub-LNK        Fusion        Bus         AI        Audit       HMI
  |               |              |            |           |          |          |
  |--OBS_IR------>|              |            |           |          |          |
  |--OBS_RFID---->|              |            |           |          |          |
  |--OBS_IMP----->|              |            |           |          |          |
  |               |--OBS-------->|            |           |          |          |
  |               |              |--FUS------>|--FUS----->|          |          |
  |               |              |            |           |--adv---->|          |
  |               |              |            |--------------------->| APPEND   |
  |               |              |            |           |          |--ack     |
  |               |              |            |-------------------------------► alert?
```

## 15.2 Human timeout complete

```
HMI        Bus       AI-DRIFT     Audit
 |--HUM_TIMEOUT_COMPLETE-->|--->|            |
 |                         |    |--clear node|
 |                         |----------------> APPEND
 |◄--alert suppress--------|                 |
```

## 15.3 Hospital ADT bind

```
HIS--ADT^A01+TLS-->Integration--ctx.case-->CFG/CaseSvc-->HMI display
                         | reject/ACK
```

## 15.4 Firmware update

```
Admin --> SecLayer: signed package
SecLayer --> verify sig/hash/version policy
SecLayer --> Device: stage slot B
Device --> BIST
Device --> ACK ready
Admin --> SWITCH_SLOT
Device --> reboot slot B
Device --> JOIN attest new fw version
Audit <-- SEC update event
```

---

# 16. TIMING BUDGET ROLLUP

| Path | p95 target |
|------|------------|
| HAZ local → Hub presentment | ≤50 ms wired |
| IR → FUS | ≤500 ms + W |
| FUS → HMI alert map | ≤100 ms |
| HUM button → Audit commit | ≤100 ms |
| ADT to on-screen context | ≤3 s |
| Export Bundle build | ≤3 min full case |

---

# 17. ERROR HANDLING MATRIX (SYSTEM)

| Fault | Detect | Interface behavior | User-visible |
|-------|--------|--------------------|--------------|
| CRC fail | LNK | drop + retry Q0/Q1 | none unless persistent |
| Sig fail | SEC | quarantine INT | integrity alert |
| Schema major mismatch | LNK hello | refuse clinical start | setup blocked |
| Hub down | heartbeat | island NV buffer | degraded strip |
| EHR down | INT timeout | manual context | amber chart stale |
| AI down | health | no advisories | continue manual |
| Audit NV full | store | preserve Q0; alarm | critical storage |
| Clock step | sync | INT_CLOCK; κ cap | degraded evidence |

---

# 18. VERSIONING & COMPATIBILITY MATRIX (TEMPLATE)

| Component | iface MAJOR | Compatible peers |
|-----------|-------------|------------------|
| SST FW | DEV.EVT v1 | Hub ≥ x.y |
| SWC FW | DEV.EVT v1 | Hub ≥ x.y |
| Fusion | FUS.EVIDENCE v1 | AI ≥ a.b; Audit ≥ c.d |
| AI | AI.ADVISORY v1 | HMI ≥ e.f |
| Export | FHIR Bundle profile v1 | Hospital validator |

---

# 19. COMPLIANCE HOOKS

| Standard | ICD relevance |
|----------|---------------|
| IEC 62304 | Interface specs as software item boundaries |
| IEC 81001-5-1 | Sec interfaces, signing, update |
| HL7 v2 / FHIR | HOSP mappings |
| IEEE 1588 | LNK-003 |
| ORSP-SRS-001 | INT/FNC/CYB requirements |

---

# 20. TRACEABILITY TO SRS (SAMPLE)

| ICD | SRS |
|-----|-----|
| DEV-001 | FNC-015, SNS-019, NFR-008 |
| FUS-001 | FNC-002, FNC-003, FNC-016 |
| AI-002/003 | AI-001…AI-021, FNC-014 |
| AUD-* | AUD-*, FNC-039 |
| HOSP-* | INT-* |
| LNK-003 | FNC-080, NFR-010 |

---

# 21. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Systems / Interface Owner | | |
| Firmware Lead | | |
| Edge Software Lead | | |
| AI Lead | | |
| Integration Lead | | |
| Cybersecurity Lead | | |
| Quality | | |

---

*End of ORSP-ICD-001 Rev A — Interface Control Document*  
*No application code • JSON schemas as contracts • Binary layouts logical • CRC32C + signatures*
