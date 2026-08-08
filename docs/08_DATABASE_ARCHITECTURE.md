# OPERATING ROOM SAFETY PLATFORM
## DATABASE ARCHITECTURE SPECIFICATION
### Design History File — Data Persistence Baseline

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-DB-001 |
| **Title** | Relational Database Architecture |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Upstream** | ORSP-SRS-001; ORSP-ICD-001; ORSP-SW-ARCH-001; ORSP-SF-001; ORSP-AUD requirements |
| **Scope** | Logical relational model, ER diagrams, indexes, retention, FHIR export mapping |
| **Exclusions** | SQL DDL/DML scripts; vendor-specific stored procedure code; ORM code |

---

# 1. PURPOSE & PRINCIPLES

## 1.1 Purpose

Define the **logical relational data architecture** for the Edge Hub (and optional hospital archive mirror) supporting clinical evidence, AI advisories, configuration, maintenance, calibration, cybersecurity logs, and export—without enabling deterministic legal counting as a stored clinical authority.

## 1.2 Principles

| ID | Principle |
|----|-----------|
| DB-P1 | Append-first for clinical evidence; immutability after seal |
| DB-P2 | PHI minimization and field-level sensitivity tags |
| DB-P3 | Every clinical fact traceable to device/user and signature metadata |
| DB-P4 | No tables/columns named or used as legal count totals of record |
| DB-P5 | Referential integrity with soft-delete only for non-sealed config/users |
| DB-P6 | Encryption at rest assumed (keys outside DB per CYBER) |
| DB-P7 | Partition/retention by case and time for operational scale |
| DB-P8 | Export projections (FHIR) are views/mappings, not second truths |

## 1.3 Databases / catalogs (logical)

| Catalog | Content |
|---------|---------|
| `orsp_clinical` | cases, evidence, advisories, human events |
| `orsp_device` | assets, health, calibration, firmware history |
| `orsp_sec` | auth events, integrity, cyber logs |
| `orsp_cfg` | packs, room config versions |
| `orsp_ops` | maintenance, service tickets linkage |
| `orsp_archive` | optional export replicas |

May be one physical DB with schemas; split is logical.

---

# 2. ER OVERVIEW (ASCII)

```
                    ┌─────────────┐
                    │   ORG/SITE  │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐       ┌─────────────┐
                    │    ROOM     │───────│   DEVICE    │
                    └──────┬──────┘       └──────┬──────┘
                           │                     │
                    ┌──────▼──────┐       ┌──────▼──────┐
                    │    CASE     │───────│ DEVICE_CASE │
                    └──────┬──────┘       └─────────────┘
           ┌───────────────┼────────────────┬─────────────-────────┐
           │               │                │                      │
    ┌──────▼──────┐ ┌──────▼──────┐ ┌───────▼──────┐      ┌───────▼──────┐
    │ EVIDENCE_   │ │ HUMAN_EVENT │ │ AI_ADVISORY  │      │ ALERT_EVENT  │
    │ RECORD      │ │             │ │              │      │              │
    └──────┬──────┘ └─────────────┘ └──────┬───────┘      └──────────────┘
           │                               │
    ┌──────▼──────┐                 ┌──────▼──────┐
    │ EVIDENCE_   │                 │ AI_EVIDENCE │
    │ CONTRIBUTOR │                 │ LINK        │
    └─────────────┘                 └─────────────┘
           │
    ┌──────▼──────┐
    │ RAW_OBS_    │
    │ EVENT       │
    └─────────────┘

    CASE ─── CASE_SEAL ─── EXPORT_PACKAGE ─── FHIR_EXPORT_JOB
    CASE ─── AUDIT_CHAIN_SEGMENT
    USER_ACCOUNT ─── ROLE ─── AUTH_EVENT
    DEVICE ─── FIRMWARE_HISTORY ─── CALIBRATION_RECORD ─── MAINTENANCE_RECORD
    DEVICE ─── DEVICE_HEALTH_SAMPLE
    TAG_OBSERVATION (non-authoritative list entries) child of evidence/obs
```

---

# 3. CORE ENTITY DEFINITIONS

## 3.1 SITE / ROOM / DEVICE

### SITE
| Column | Type intent | Notes |
|--------|-------------|-------|
| site_id | PK UUID | |
| name | string | |
| timezone | string | |
| created_at | ts | |

### ROOM
| Column | Type intent | Notes |
|--------|-------------|-------|
| room_id | PK | |
| site_id | FK | |
| room_code | string | OR-3 |
| status | enum | |

### DEVICE
| Column | Type intent | Notes |
|--------|-------------|-------|
| device_id | PK | UDI instance |
| device_class | enum | SST_M,SST_B,SWC,HUB |
| serial_number | string | unique |
| room_id | FK null | current assignment |
| hw_bom_rev | string | |
| commissioned_at | ts | |
| status | enum | ACTIVE,SERVICE,RETIRED |
| public_key_id | string | current |

### DEVICE_CASE (association)
| device_id | case_id | role_in_case | paired_at |

## 3.2 USERS & ACCESS

### USER_ACCOUNT
| user_id PK | external_idp_sub | display_name | status | created_at |

### ROLE
| role_id | name | Circulator, Relief, Charge, Biomed, QI, Admin, SPD |

### USER_ROLE
| user_id | role_id | scope_site/room optional |

### AUTH_EVENT (also cyber)
| auth_event_id | user_id | event_type | ts | ip/source | success | detail_code |

## 3.3 CASE

### CASE
| Column | Type intent | Notes |
|--------|-------------|-------|
| case_id | PK | |
| room_id | FK | |
| encounter_external_id | string null | FHIR/HL7 |
| patient_token | string null | minimized |
| procedure_code | string null | |
| laterality | enum null | |
| mode | enum | LIVE,TRAINING,CANCELLED |
| state | enum | PRE_CASE…SEALED |
| t_case_start_global | ts | |
| t_patient_in | ts null | |
| t_patient_out | ts null | |
| emergency_active | bool | |
| degraded_sensing | bool | |
| fusion_policy_id | string | pinned |
| protocol_pack_id | string | pinned |
| ai_model_set_id | string | pinned |
| software_version_set | jsonb/text | pinned |
| legal_hold | bool | |
| created_by | FK user | |
| created_at | ts | |

**Prohibited columns:** sponge_total, instrument_total, running_tally, count_correct_bool as system authority.

### CASE_CONTEXT_SNAPSHOT
Historical demographics as received (for audit of what was shown).

### CASE_SEAL
| seal_id | case_id | sealed_by | sealed_at | chain_root_hash | user_sig_meta |

### CASE_AMENDMENT
| amend_id | case_id | author | ts | note | links_evidence_id null | sig_meta |

---

# 4. EVIDENCE & SENSOR TABLES

## 4.1 RAW_OBS_EVENT

Stores device observations (or references to cold object store).

| Column | Type intent | Notes |
|--------|-------------|-------|
| obs_id | PK | = msg_id |
| case_id | FK null | may pre-case |
| device_id | FK | |
| seq | uint | |
| payload_type | string | OBS_RFID_TAG… |
| ts_device_mono_ns | bigint | |
| ts_global_ms | bigint null | |
| sync_class | enum | |
| qos | enum | |
| payload_json | json | constrained |
| quality_flags | string[]/json | |
| sig_meta | json | key_id, alg, ok |
| chain_segment_id | FK null | when appended |
| ingested_at | ts | |

### Indexes
- (case_id, ts_global_ms)
- (device_id, seq) UNIQUE
- (payload_type, ts_global_ms)
- (case_id, payload_type)

## 4.2 TAG_OBSERVATION (non-authoritative)

| tag_obs_id | obs_id FK | tag_id | zone_id | rssi | multipath_suspect |

**Constraint note:** Application layer shall not sum these into legal totals for clinical sign-off fields.

## 4.3 EVIDENCE_RECORD (fused and durable clinical evidence)

| Column | Notes |
|--------|-------|
| evidence_id PK | |
| case_id FK | |
| class | FUS_* / HAZ_* persisted |
| scope_id | |
| ts_global_ms | |
| ts_case_ms | |
| window_ms | |
| confidence_kappa | 0–1 |
| confidence_band | |
| conflict_state | |
| conflict_codes | json |
| severity_hint | |
| summary_text | neutral |
| fusion_policy_id | |
| sync_class | |
| qualitative_flags | json |
| sig_meta | hub signature |
| chain_segment_id | |
| created_at | |

### EVIDENCE_CONTRIBUTOR
| evidence_id | obs_id | channel_id | weight | quality_scalar | ts_global_ms |

### EVIDENCE_TAG_LIST
| evidence_id | tag_id | **non-authoritative** |

## 4.4 SPEECH_EVENT

| speech_id | case_id | ts_global_ms | dialog_act | transcript_ephemeral_flag | asr_conf | nlu_conf | speaker_role_posteriors json | audio_raw_ref null | feature_ref | phi_risk_flag | model_version |

Default: transcript retained short-term; raw audio null.

## 4.5 RFID_EVENT (optional projection)

Materialized specialty view/table from RAW_OBS for performance:

| rfid_event_id | obs_id | case_id | tag_id | antenna_id | zone_id | rssi | ts_global_ms | flags |

---

# 5. AI & ALERT TABLES

## 5.1 AI_ADVISORY_EVENT

| advisory_id PK | case_id | producer | product_type | severity | confidence | payload_json | model_version | suppressible | message_key | supervisor_status | ts_global_ms | sig_meta |

supervisor_status: PASSED, BLOCKED, MODIFIED

## 5.2 AI_EVIDENCE_LINK
| advisory_id | evidence_id |

## 5.3 AI_MODEL_PIN
| case_id | producer | model_version | pinned_at |

## 5.4 ALERT_EVENT
| alert_id | case_id | clinical_severity | qos | origin | message_key | evidence_refs json | requires_ack | silenceable | state | raised_at | acked_by null | acked_at null | snooze_until null |

## 5.5 WORKFLOW_STATE_HISTORY
| wse_id | case_id | primary_phase | confidence | quality | secondary_flags | ts_global_ms | model_version |

## 5.6 PROTOCOL_DRIFT_EVENT
| drift_id | case_id | drift_type | node | severity | policy_version | payload | ts |

## 5.7 HANDOVER_SESSION
| handover_id | case_id | outgoing_user | incoming_user | started_at | completed_at | completeness | alignment | charge_override bool |

### HANDOVER_CONFLICT
| handover_id | topic | outgoing_claim | incoming_claim |

## 5.8 RISK_SCORE_SAMPLE
| risk_id | case_id | endpoint_id | probability | cal_low | cal_high | horizon_min | drivers json | ts | model_version |

---

# 6. HUMAN / HMI TABLES

## 6.1 HUMAN_EVENT
| hum_id | case_id | user_id | payload_type | payload_json | ts_global_ms | client_msg_id |

Includes count **process** attestations (category complete) — **not** numeric totals.

## 6.2 COUNT_PROCESS_SESSION
| session_id | case_id | count_type | started_by | started_at | ended_at | status |

### COUNT_PROCESS_ATTESTATION
| session_id | category | attested_by | scrub_ack_by null | ts | status | note |

**No quantity integer authority columns.**

## 6.3 DISCREPANCY_CASE
| disc_id | case_id | declared_by | description | status | opened_at | closed_at |

### DISCREPANCY_STEP
| disc_id | step_code | attested_by | ts | note |

## 6.4 CONCERN
| concern_id | case_id | user_id | severity | text | ts |

## 6.5 USER_OVERRIDE
| override_id | case_id | user_id | override_type | reason_code | free_text | ts | target_ref |

---

# 7. AUDIT CHAIN TABLES

## 7.1 AUDIT_CHAIN_SEGMENT
| segment_id PK | case_id | seq | prev_hash | segment_hash | record_count | created_at | sealed_snapshot bool |

## 7.2 AUDIT_CHAIN_ENTRY
| entry_id | segment_id | ordinal | record_type | record_pk | payload_hash | ts |

## 7.3 EXPORT_PACKAGE
| export_id | case_id | created_by | created_at | manifest_hash | package_uri | signature_meta | include_media_policy |

## 7.4 FHIR_EXPORT_JOB
| job_id | export_id | status | started_at | finished_at | error | bundle_hash |

## 7.5 TIMELINE_ENTRY
| timeline_id | case_id | ts | category | title | narrative | evidence_links json | origin AI/HUMAN | edit_state |

### TIMELINE_EDIT_LOG
| edit_id | timeline_id | editor | ts | before | after |

---

# 8. DEVICE HEALTH, CALIBRATION, FIRMWARE, MAINTENANCE

## 8.1 DEVICE_HEALTH_SAMPLE
| sample_id | device_id | ts | channel_id | state | metrics_json | case_id null |

## 8.2 CALIBRATION_RECORD
| cal_id | device_id | channel_id | cal_type | standards_used | results_json | performer | ts | valid_until | pass_fail |

## 8.3 FIRMWARE_HISTORY
| fw_hist_id | device_id | version | slot | applied_at | package_hash | applied_by | result | prev_version |

## 8.4 MAINTENANCE_RECORD
| maint_id | device_id | level L0–L4 | ts | technician | actions | parts_frus json | outcome | cmms_ref null |

## 8.5 FRU_ASSET
| fru_id | fru_type | serial | parent_device_id null | status | install_ts | cycle_count null |

## 8.6 BIST_RESULT
| bist_id | device_id | ts | overall | details_json | case_id null |

---

# 9. CYBERSECURITY LOG TABLES

## 9.1 SEC_EVENT
| sec_id | ts | class | severity | actor | device_id null | case_id null | detail_code | detail_json | chain_hash_ref null |

Classes: AUTH, SIG_FAIL, TAMPER, UPDATE, RBAC_DENY, REPLAY, CONFIG_CHANGE, EXFIL_BLOCK, KEY_ROTATION

## 9.2 INTEGRITY_EVENT
| int_id | ts | case_id null | device_id | type SEQ_GAP/CLOCK/TAMPER/SIG | payload |

## 9.3 SESSION_CRYPTO
| session_id | device_id | established_at | rekeyed_at | algo | key_id_local | ended_at | **no raw keys** |

## 9.4 CERTIFICATE_INVENTORY
| cert_id | subject | not_before | not_after | purpose | device_or_service | thumbprint |

## 9.5 SBOM_RELEASE
| sbom_id | software_version_set | created_at | uri_or_blob_hash | tool |

## 9.6 VULN_TICKET (ops)
| vuln_id | cve | component | severity | status | due_date | release_fix |

---

# 10. CONFIGURATION TABLES

## 10.1 CONFIG_PACKAGE
| pack_id | pack_type | version | hash | signer | received_at | status STAGED/ACTIVE/RETIRED |

## 10.2 CONFIG_ACTIVATION
| act_id | pack_id | activated_by | activated_at | room_id null | scope |

## 10.3 PROTOCOL_NODE_DIM (optional dimensional)
| node_id | pack_version | name | mandatory | severity_on_skip |

## 10.4 ROOM_APPLIANCE_BIND
| room_id | device_id | bound_at | bound_by |

---

# 11. HOSPITAL INTEGRATION TABLES

## 11.1 HL7_MESSAGE_LOG
| hl7_id | direction IN/OUT | message_type | ts | ack_status | correlation | payload_ref encrypted | error |

## 11.2 FHIR_RESOURCE_CACHE
| fhir_id | resource_type | external_id | last_seen | resource_hash | minimal_json |

## 11.3 INTEGRATION_ENDPOINT
| endpoint_id | type | url | cert_pin_ref | enabled |

---

# 12. INDEX STRATEGY (LOGICAL)

| Table | Index | Purpose |
|-------|-------|---------|
| CASE | state, room_id, t_case_start | ops lists |
| CASE | encounter_external_id | HIS bind |
| RAW_OBS_EVENT | (case_id, ts_global_ms) | timeline |
| RAW_OBS_EVENT | (device_id, seq) UNIQUE | gaps/idempotency |
| EVIDENCE_RECORD | (case_id, class, ts_global_ms) | query |
| EVIDENCE_CONTRIBUTOR | evidence_id | join |
| AI_ADVISORY_EVENT | (case_id, severity, ts) | open items |
| ALERT_EVENT | (case_id, state) | HMI |
| SPEECH_EVENT | (case_id, ts) | handover |
| SEC_EVENT | (ts, class) | SIEM export |
| DEVICE_HEALTH_SAMPLE | (device_id, ts desc) | latest health |
| CALIBRATION_RECORD | (device_id, valid_until) | compliance |
| FIRMWARE_HISTORY | (device_id, applied_at desc) | forensics |
| AUDIT_CHAIN_SEGMENT | (case_id, seq) UNIQUE | chain |
| TAG_OBSERVATION | (tag_id, ts) | investigation only |
| EXPORT_PACKAGE | case_id | retrieve |

**Partial indexes (intent):** open alerts where state<>CLOSED; unsealed cases.

---

# 13. INTEGRITY, IMMUTABILITY & TRIGGERS (BEHAVIORAL)

| Rule | Behavior |
|------|----------|
| Sealed case | Disallow UPDATE/DELETE on evidence/obs/ai/hum core tables for that case_id |
| Amendments | Only CASE_AMENDMENT / TIMELINE_EDIT_LOG append |
| Hash chain | Segment insert computes prev_hash continuity |
| Idempotent ingest | UNIQUE msg_id/obs_id rejects duplicates as success-no-op |
| Forbidden columns | Schema review gate; no legal_count columns |
| Key material | Never store private keys in DB |

---

# 14. PARTITIONING & STORAGE TIERS

| Tier | Content | Medium intent |
|------|---------|---------------|
| Hot | Active cases ±7 days | Local NVMe |
| Warm | Sealed ≤ retention primary | Local/SAN |
| Cold | Exports, media feature blobs | Object store refs |
| Quarantine | Sig-fail payloads | Isolated tablespace |

Partition CASE-related fact tables by range on t_case_start or case_id hash.

---

# 15. DATA RETENTION POLICY

| Data class | Default retention | Configurable | Purge rules |
|------------|-------------------|--------------|-------------|
| Active case hot | until seal + 30 d | yes | |
| Sealed evidence chain | 7–30 years per hospital legal | **yes required** | blocked if legal_hold |
| Raw audio | 0 d default (off) | yes | auto |
| Camera raw frames | 0–7 d features preferred | yes | |
| Speech transcripts | 30–90 d or until seal+N | yes | |
| Device health samples | 1–2 y | yes | downsample |
| SEC_EVENT | 3–7 y | yes | |
| HL7 raw | 30–180 d | yes | keep metadata longer |
| TRAINING mode data | 90 d separate | yes | never mix clinical legal |
| Calibration/maintenance | life of device + 2 y | | |
| Firmware history | life of device | | |
| Export packages | per hospital archive | | |

**Purge procedure:** authorized role → check legal_hold → cryptographic erase plan → SEC_EVENT log → optional tombstone row with hash of deleted content.

---

# 16. PHI / SENSITIVITY TAGS

| Tag | Examples | Controls |
|-----|----------|----------|
| PHI_DIRECT | patient_token expanded, names | encrypt, minimize display |
| PHI_INDIRECT | times+room+procedure combo | access RBAC |
| OPERATIONAL | device serials, κ, phases | |
| SECURITY | auth failures | SOC restricted |
| BIOMETRIC_VOICE | raw audio | default off |

Column-level tags documented in data dictionary companion.

---

# 17. FHIR EXPORT MAPPING

## 17.1 Bundle structure

| Bundle entry | Source tables |
|--------------|---------------|
| Composition | CASE, TIMELINE summary |
| Encounter | CASE + CONTEXT |
| Device | DEVICE + DEVICE_CASE |
| DeviceMetric | DEVICE_HEALTH_SAMPLE latest |
| Observation | EVIDENCE_RECORD, WSE, DRIFT, HUM attest (qualitative) |
| DetectedIssue | optional DRIFT/HAZ |
| AuditEvent | SEC_EVENT, CASE_SEAL, EXPORT |
| Provenance | EXPORT_PACKAGE |

## 17.2 Observation component patterns

| ORSP | FHIR |
|------|------|
| confidence_kappa | component code confidence |
| conflict_state | component |
| tag_ids_observed | extension or component strings **with display text NonAuthoritativeTagList** |
| phase | valueCodeableConcept |

## 17.3 Explicit non-mapping

| Not mapped as | Why |
|---------------|-----|
| legal sponge count Quantity | Forbidden doctrine |
| staff performance scores | Policy |

---

# 18. HL7 MAPPING TO TABLES

| HL7 inbound | Tables written |
|-------------|----------------|
| ADT | CASE_CONTEXT_SNAPSHOT, CASE.encounter_external_id |
| ORM/SIU | procedure fields on CASE |
| ACK failures | HL7_MESSAGE_LOG |

Outbound ORU pointer → EXPORT_PACKAGE reference, not counts.

---

# 19. BACKUP / HA (LOGICAL)

- Continuous WAL/ equivalent for clinical catalog  
- Point-in-time recovery goal ≤ 15 min RPO design  
- Sealed case export dual-written to hospital archive when configured  
- Backup encryption mandatory  
- Restore drill periodic per hospital IT  

---

# 20. DATA DICTIONARY GOVERNANCE

- Every table owned by a software item (SW-ARCH)  
- Schema changes require CCB if clinical/cyber  
- Migration versions recorded in SCHEMA_VERSION table  

### SCHEMA_VERSION
| version | applied_at | description | checksum |

---

# 21. ER DETAIL — EVIDENCE CLUSTER

```
CASE 1──* EVIDENCE_RECORD 1──* EVIDENCE_CONTRIBUTOR *──1 RAW_OBS_EVENT
              │ 1
              └──* EVIDENCE_TAG_LIST

CASE 1──* AI_ADVISORY_EVENT *──* EVIDENCE_RECORD (via AI_EVIDENCE_LINK)
CASE 1──* HUMAN_EVENT
CASE 1──* SPEECH_EVENT
CASE 1──* ALERT_EVENT
CASE 1──* AUDIT_CHAIN_SEGMENT 1──* AUDIT_CHAIN_ENTRY
```

---

# 22. VOLUME ESTIMATES (PLANNING)

| Stream | Order of magnitude / long case |
|--------|--------------------------------|
| RAW_OBS | 10^5–10^6 rows |
| EVIDENCE FUS | 10^3–10^4 |
| AI advisories | 10^2–10^3 |
| Health samples | 10^4 |
| Speech acts | 10^2–10^3 |

Sizing drives partition and cold offload of camera features.

---

# 23. COMPLIANCE TRACE

| Need | DB control |
|------|------------|
| SRS AUD-* | chain, seal, export tables |
| SRS FNC-003 | no count authority schema |
| SRS CYB encryption | at-rest + sec tables |
| IEC 62304 | schema as design output |
| GDPR/HIPAA | retention + minimize |

---

# 24. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Data Architect | | |
| Software Architect | | |
| Audit/QI Advisor | | |
| Cybersecurity | | |
| Quality | | |
| Clinical Advisor | | |

---

*End of ORSP-DB-001 Rev A — Database Architecture*  
*ER + schemas logical • No SQL implementation • No legal count tables*
