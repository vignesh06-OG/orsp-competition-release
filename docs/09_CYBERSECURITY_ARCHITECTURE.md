# OPERATING ROOM SAFETY PLATFORM
## CYBERSECURITY ARCHITECTURE
### IEC 81001-5-1 / FDA Premarket Cybersecurity Design Baseline

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-CYBER-001 |
| **Title** | Cybersecurity Architecture |
| **Revision** | A |
| **Status** | Released for Design Control |
| **Alignment** | IEC 81001-5-1; FDA guidance on cybersecurity for medical devices; AAMI TIR57; NIST CSF mapping informative; Zero Trust principles adapted to OT/medical edge |
| **Upstream** | ORSP-SRS-001 (CYB/NFR); ORSP-ICD-001; ORSP-SW-ARCH-001; ORSP-DB-001; ORSP-SF-001 |
| **Scope** | Secure boot, update, TPM, keys, certs, audit chain, encryption, threat model (STRIDE), SBOM, vulnerability management, OTA, Zero Trust |
| **Exclusions** | Cryptographic source code; exploit development; live penetration execution |

---

# 1. SECURITY OBJECTIVES & DOCTRINE

## 1.1 Objectives (CIA + Safety + Privacy)

| Objective | ORSP interpretation |
|-----------|---------------------|
| **Safety** | Cyber events shall not create hazardous false assurance, suppress P0 device hazards, or unlock forbidden AI outputs |
| **Integrity** | Evidence and audit chain authentic and tamper-evident |
| **Availability** | Core sensing + fail-open care continue under cyber attack where possible; secure failure modes defined |
| **Confidentiality** | PHI and credentials protected; defaults minimize data |
| **Accountability** | AuthN/Z and admin actions attributable |
| **Authenticity** | Devices and software provenance verifiable |

## 1.2 Non-negotiable security ↔ safety rules

1. Security controls shall **not** physically lock disposal/tray use.  
2. P0 hazards cannot be software-silenced by non-privileged actors.  
3. Safety Supervisor cannot be disabled without dual control + audit.  
4. Integrity fail → quarantine evidence (fail closed for trust).  
5. No deterministic legal count fields injectable via any API.  
6. Cloud off by default.  

## 1.3 Zero Trust principles (adapted)

| Principle | Implementation intent |
|-----------|----------------------|
| Never trust network location | Mutual auth device↔hub; TLS hospital |
| Authenticate explicitly | IdP + device certs + user roles |
| Least privilege | RBAC + scoped tokens |
| Assume breach | Segment, short-lived keys, tamper evidence, island mode |
| Verify explicitly | Signatures on EVT/FUS/CFG/FW |
| Continuous monitoring | SEC_EVENT stream, health, SBOM CVE watch |
| Micro-segmentation | Clinical VLAN guidance; no lateral admin by default |

---

# 2. SECURITY ARCHITECTURE OVERVIEW

```
                     ┌──────────────────────────────┐
                     │   HOSPITAL IdP / PKI / SIEM  │
                     └──────────────┬───────────────┘
                                    │ TLS
 ┌──────────────┐            ┌──────▼───────┐         ┌────────────┐
 │ SST/SWC      │  mutual    │  EDGE HUB    │  TLS    │ EHR/Archive│
 │ secure boot  │───────────►│  sec-agent   │────────►│            │
 │ TPM/SE keys  │  signed    │  TPM         │         └────────────┘
 │ NV evidence  │  sessions  │  audit chain │
 └──────────────┘            │  RBAC        │
                             └──────┬───────┘
                                    │ optional de-id
                             ┌──────▼───────┐
                             │ Vendor SOC   │
                             │ (contract)   │
                             └──────────────┘
```

---

# 3. ASSET INVENTORY (SECURITY RELEVANT)

| Asset | Sensitivity | Notes |
|-------|-------------|-------|
| Device private keys | Critical | SE/TPM |
| Hub TPM keys | Critical | |
| Evidence hash chain | High | Integrity |
| PHI case context | High | Confidentiality |
| Speech audio (if enabled) | High | Default off |
| Firmware images | High | Authenticity |
| Protocol/AI packs | High | Safety impact |
| User credentials/tokens | High | |
| SBOM | Med | Vuln mgmt |
| Telemetry de-id | Low–Med | |

---

# 4. TRUST BOUNDARIES

```
TB1 Device interior (MCU+SE)
TB2 Device ↔ Hub link (wired/wireless)
TB3 Hub interior processes (AI sandbox vs audit)
TB4 Hub ↔ Console HMI
TB5 Hub ↔ Hospital network
TB6 Hub ↔ Vendor cloud (optional)
TB7 Physical OR access (insider/visitor)
TB8 Supply chain / factory provision
TB9 Service technician tools
```

Controls escalate at each boundary crossing.

---

# 5. SECURE BOOT

## 5.1 Device (SST/SWC) secure boot chain

```
Immutable ROM root keys
    → Bootloader signature verify (slot A/B metadata)
        → Bootloader measures/loads Application FW
            → FW verifies config/policy signatures before clinical enable
                → Optional PCR extension if SE supports
```

| Requirement intent | Detail |
|--------------------|--------|
| Root of trust | HW unique / fused keys |
| Anti-rollback | Monotonic security version counter |
| Dual slot | A/B with confirmed boot |
| Failure mode | Boot last-known-good or safe service mode; LEDs fault; no unsigned clinical stream |
| Debug | Disabled/authenticated in production |

## 5.2 Hub secure boot

- UEFI secure boot or equivalent measured boot  
- TPM PCR bind for OS/bootloader  
- Full disk encryption keys unsealed only if PCR policy matches  
- kexec/unsigned kernel modules denied in production profile  

## 5.3 State diagram — boot

```
POWER → ROM → VERIFY_BL → VERIFY_FW → ATTEST_READY → JOIN_HUB → CLINICAL_ELIGIBLE
              └ FAIL → SAFE_SERVICE_MODE
```

---

# 6. TPM / SECURE ELEMENT

## 6.1 Roles

| Element | Location | Functions |
|---------|----------|-----------|
| Secure Element / TPM | Device | Device identity key, sign OBS, session ECDH, optional seal NV counters |
| TPM 2.0 class | Hub | Hub identity, seal DB volume keys, quote for attestation, random |

## 6.2 Key hierarchy (logical)

```
Manufacturer Root CA
  └── Device Intermediate CA
        └── Device Identity Cert (per UDI instance)
  └── Hub Intermediate CA
        └── Hub Identity Cert
Hospital/Enterprise CA (optional overlay)
  └── User/client certs, TLS inspection per hospital policy
Update Signing CA (offline HSM)
  └── FW/Pack signing keys (dual control)
Evidence Signing: device identity keys; hub evidence keys
```

## 6.3 Attestation

On join: device presents cert + optional quote; hub verifies chain + revocation list; issues short-lived session keys.

---

# 7. KEY MANAGEMENT

## 7.1 Key types

| Key | Lifetime | Storage | Rotation |
|-----|----------|---------|----------|
| Device identity | Device life | SE, non-export | Re-provision depot |
| Hub identity | Hub life | TPM | Re-provision |
| Session AEAD | Hours | RAM | Rekey ≤1 h wireless / 24 h wired or volume |
| DB volume DEK | Long | TPM sealed | On maintenance |
| Backup DEK | Long | split custody | Policy |
| Update signing | Years | Offline HSM | Ceremony |
| Hospital TLS | Cert lifetime | OS trust store | Auto/manual |

## 7.2 Generation

- Device keys generated in SE at manufacturing or first provision  
- Entropy from HW TRNG  
- No key gen in general-purpose logs  

## 7.3 Storage rules

- Private keys never in DB tables (ORSP-DB-001)  
- No private keys in firmware images  
- Memory zeroization on session end where feasible  

## 7.4 Revocation

- CRL/OCSP or pinned deny-list distributed via signed config  
- Compromised device → unpaired + cert revoke + SEC_EVENT  

---

# 8. CERTIFICATE ROTATION

| Cert class | Trigger | Procedure |
|------------|---------|-----------|
| Device identity | Compromise / policy years | Depot re-provision |
| Hub identity | Expiry − 90 d alert | Admin ceremony + reboot window |
| Session | Time/volume | Automatic rekey ICD |
| Hospital TLS trust anchors | Hospital PKI change | Admin import signed |
| Update signing | Scheduled / ceremony | Dual control offline |

**Monitoring:** CERTIFICATE_INVENTORY table; biomed alerts before `not_after`.

**Overlap:** New cert accepted N days before old expires (dual accept window).

---

# 9. SECURE FIRMWARE / SOFTWARE UPDATE & OTA

## 9.1 Package structure (logical)

```
Update Package
├─ manifest.json (version, hw compat, min_bl, criticality, rollback_allowed)
├─ manifest.sig (Update Signing CA)
├─ images[] (bootloader?, app, models?, packs?)
│    └─ hash sha256 + size + target_slot
└─ optional release notes hash
```

## 9.2 Channels

| Channel | Use | Extra control |
|---------|-----|---------------|
| USB/local | Biomed | Physical presence + role |
| Hospital server pull | Preferred enterprise | TLS + package sig |
| Vendor OTA cloud | Optional | Hospital enable; mutual TLS; still package sig |

**OTA principle:** Transport is untrusted; **signature is authoritative**.

## 9.3 Apply state machine

```
AVAILABLE → DOWNLOAD → VERIFY_SIG_HASH → STAGE_INACTIVE_SLOT →
 PRE_APPLY_QUIESCE → APPLY → CONFIRM_BOOT → MARK_SUCCESS → AUDIT
                              └ FAIL → ROLLBACK_SLOT → AUDIT_FAIL
```

Rules:
- No clinical case LIVE apply for critical updates (block start or wait seal)  
- Critical security patches: hospital window scheduling  
- Atomic slot switch  
- Anti-rollback security version  
- Models/packs update separate but same signing class  

## 9.4 OTA strategy

1. Manufacturer publishes SBOM + advisory  
2. Hospital pulls to internal mirror  
3. Pilot ring → fleet  
4. Health telemetry on success rates  
5. Kill-switch: revoke package hash via deny-list config  

---

# 10. ENCRYPTION ARCHITECTURE

## 10.1 Data in transit

| Path | Protection |
|------|------------|
| Device↔Hub wireless | Mutual auth + AES-GCM session (or equiv class) |
| Device↔Hub wired | Session AEAD preferred; physical risk residual |
| Hub↔HIS | TLS 1.2+ modern suites |
| Hub↔Console | Local TLS or OS IPC + lockdown |
| Hub↔Vendor | TLS + contract; default off |

## 10.2 Data at rest

| Data | Protection |
|------|------------|
| DB volumes | Full volume AES-XTS class sealed to TPM |
| Object media blobs | Server-side encrypt / app encrypt |
| Backups | Encrypt + dual control keys |
| Device NV evidence buffer | Flash encryption or signed+integrity; confidentiality best effort on device |

## 10.3 Field-level

PHI-rich JSON payloads optional app-level encrypt for archive exports.

## 10.4 Algorithms (class, not code)

- AEAD: AES-GCM or ChaCha20-Poly1305  
- Sign: ECDSA P-256/P-384 or Ed25519 class  
- Hash: SHA-256/384  
- Deprecated alg removal under crypto agility policy  

---

# 11. AUDIT CHAIN (CYBER VIEW)

```
Genesis (case_id, policy pins)
   → Segment0 = H(prev=0 || records)
   → Segment1 = H(prev || records)
   → Seal record = H(root || user auth meta)
```

| Property | Control |
|----------|---------|
| Authenticity | Device/hub signatures on records |
| Integrity | Hash chain + export signature |
| Non-repudiation (ops) | User auth on seal/override |
| Tamper detect | Physical switch + chain break fail export |
| Access audit | SEC_EVENT + AuditEvent FHIR |

Sealed cases: DB immutability triggers + chain freeze.

---

# 12. ACCESS CONTROL (RBAC)

| Role | Capabilities (summary) |
|------|------------------------|
| Circulator | Case ops, attest, ack, seal |
| Relief | Handover accept |
| Charge | Overrides incomplete, emergency governance |
| QI | Read sealed, legal hold, export |
| Biomed | BIST, cal, update stage, health |
| Admin | Config activate, pairing, IdP |
| SPD | Plate status limited |
| Service vendor | Time-limited hospital-approved |

Break-glass local accounts: strong password/smartcard, alarm to SIEM, expiry.

Session timeout configurable; sensing continues on lock.

---

# 13. THREAT MODEL

## 13.1 Method

- Asset- and STRIDE-oriented  
- Data flow aligned to ICD trust boundaries  
- Risk scored and linked to ISO 14971 file (ORSP-RISK-001) for patient harm paths  

## 13.2 STRIDE catalog (extract)

| ID | Threat | Boundary | STRIDE | Impact | Mitigations |
|----|--------|----------|--------|--------|-------------|
| T-01 | Spoofed disposal OBS | TB2 | S | False evidence | Device sig, join auth, seq |
| T-02 | Replay old OBS into new case | TB2 | S/T | Misleading audit | case_id, nonce, ts window, seq |
| T-03 | MITM wireless | TB2 | T | Inject/modify | Mutual auth AEAD |
| T-04 | Hub malware alters FUS κ | TB3 | T | False assurance | Secure boot, allow-list, measured boot, process isolation, chain still has raw OBS |
| T-05 | AI egress legal count | TB3 | T | Use error/harm | Supervisor deny-list, tests |
| T-06 | Suppress P0 hazard UI | TB3/4 | D | Missed hazard | Independent device LED; privilege; tests |
| T-07 | Ransomware encrypts DB | TB3 | D | Loss availability | Backups offline, restore drills, immutable export |
| T-08 | Stolen console session | TB4 | E/S | False attest | Timeout, re-auth seal, badge |
| T-09 | EHR poison context | TB5 | T | Wrong patient display | Confirm UX, stale flags, human confirm |
| T-10 | Export PHI to vendor | TB6 | I | Breach | Default off, DLP policy, contracts |
| T-11 | Malicious FW update | TB8/9 | T | Own device | Dual sig, secure boot, anti-rollback |
| T-12 | Insider deletes hazards | TB3 | T/R | Cover-up | Immutability, RBAC, chain |
| T-13 | Multipath RFID ghosts | Physical | S | Weak evidence | Fusion caps (not pure cyber) |
| T-14 | DoS flood bus | TB2/3 | D | Alert loss | QoS drop Q3, preserve Q0, rate limit |
| T-15 | Cert expiry outage | TB5 | D | Auth fail | Inventory alerts, overlap |
| T-16 | Supply chain bad SE | TB8 | S/T | Root compromise | Manufacturer controls, dual source policy |
| T-17 | Service port left open | TB9 | E | Remote own | Prod disable debug, port scan verify |
| T-18 | Speech PHI leak logs | TB3 | I | Privacy | Default no raw audio, redaction |
| T-19 | Time skew attack | TB5 | T | Timeline confuse | Plausibility checks, hub authority |
| T-20 | Privilege escalation HMI | TB4 | E | Admin acts | Hardened API, server-side authz |

## 13.3 Abuse cases (narrative)

1. Attacker with RF proximity injects tags → residual multipath risk accepted with κ caps + multi-modal.  
2. Malicious staff tries “safe to close” automation → blocked strings + supervisor.  
3. Nation-state alters hospital ADT → nurse confirmation gate residual.  

---

# 14. SBOM & SOFTWARE SUPPLY CHAIN

## 14.1 SBOM

- Produce SPDX or CycloneDX class SBOM each release  
- Include direct+transitive; SOUP versions  
- Store hash in DB SBOM_RELEASE + release vault  
- Customer availability under contract  

## 14.2 Supply chain controls

| Control | Intent |
|---------|--------|
| Signed builds | CI produces signed artifacts |
| Reproducible where feasible | Verify |
| Vendor risk assessment | Critical SOUP |
| License compliance | Legal |
| Provenance attestations | Build system |

---

# 15. VULNERABILITY MANAGEMENT

```
Monitor (NVD/ISACs/vendor) → Triage (CVSS + patient safety context)
 → Remediate (patch/mitigate/accept)
 → Verify → Release → Communicate (customer bulletins)
```

| Severity (safety-adjusted) | Target initial response |
|----------------------------|-------------------------|
| Critical exploitable remote + harm path | 24–72 h plan |
| High | 14–30 d |
| Medium | 90 d |
| Low | Next release train |

Coordinated vulnerability disclosure policy published.  
Field: signed config mitigations if code patch slow.

---

# 16. HARDENING BASELINE

| Area | Control |
|------|---------|
| OS | Minimal packages, unattended security updates channel hospital-controlled |
| Network | Deny-by-default firewall; documented ports only |
| USB | Disabled or allow-list update only |
| Accounts | No shared root daily use; sudo audit |
| Services | AI sandbox non-root |
| Crypto | Modern TLS profiles |
| Logging | Forward SEC_EVENT to hospital SIEM optional |
| Physical | Tamper switches, chassis screws controlled |

---

# 17. PRIVACY CONTROLS

- Minimize patient display tokens  
- Default no long-term raw AV  
- Training data governance separate  
- Export role separation  
- Regional retention config  
- DPIA/BAA support documentation  

---

# 18. DETECTION & RESPONSE

| Detection | Source |
|-----------|--------|
| Sig fail rate spike | SEC_EVENT |
| Seq gaps | INT |
| Tamper | HAZ/INT |
| Auth brute force | AUTH_EVENT |
| Unexpected admin | SEC_EVENT |
| Update fail loops | FW history |

**Response playbooks:** isolate room hub net, preserve export, replace FRU, revoke certs, forensic image.

Incident severity mapped to safety risk file if patient harm possible.

---

# 19. SECURITY TESTING STRATEGY (SUMMARY)

| Test | Cadence |
|------|---------|
| Static analysis / SAST | Each build |
| Dependency CVE scan | Each build |
| Fuzz parsers (HL7, frames) | Release |
| Interface abuse tests | Release |
| Penetration test | Major release / annual |
| Red team optional | Enterprise |
| Secure boot negative tests | Release |
| Update rollback tests | Release |

---

# 20. COMPLIANCE TRACEABILITY

| Control theme | SRS | Standards |
|---------------|-----|-----------|
| Secure boot/update | CYB-013, NFR-032 | 81001-5-1 |
| Signing evidence | CYB-002/003 | SF-001 |
| Encryption | CYB-010/011 | HIPAA/GDPR support |
| SBOM | CYB-016 | FDA cyber |
| Vuln mgmt | CYB-035 | PMS |
| RBAC | CYB-009 | 81001-5-1 |
| Default cloud off | CYB-020 | Privacy |

---

# 21. RESIDUAL CYBER RISKS (ACCEPTANCE INTENT)

| Residual | Why remains | Mitigate residual |
|----------|-------------|-------------------|
| Physical insider with presence | OR access reality | Audit, cameras hospital, dual control seal |
| RFID physical layer ghosts | Physics | Fusion multi-modal |
| Zero-day before patch | Industry | Segment, detect, respond |
| EHR incorrect data | External system | Human confirm |

Formal acceptance in ORSP-RISK-001 benefit-risk.

---

# 22. SECURITY MODE DIAGRAM

```
NORMAL_SECURE
   ├─ ENTER_UPDATE_QUIESCE
   ├─ ISLAND_SECURE (local auth break-glass)
   ├─ INCIDENT_LOCKDOWN (disable hosp egress, keep local care)
   └─ DECOMMISSION (key zeroize, crypto erase)
```

---

# 23. DECOMMISSION

1. Export final legal holds  
2. Crypto-erase volumes  
3. Zeroize TPM/SE where supported  
4. Revoke certs  
5. SEC_EVENT + certificate of destruction  

---

# 24. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Cybersecurity Architect | | |
| Software Architect | | |
| Clinical Safety | | |
| Regulatory | | |
| Quality | | |

---

*End of ORSP-CYBER-001 Rev A*  
*IEC 81001 / FDA cyber architecture • STRIDE • Zero Trust adapted • No implementation code*
