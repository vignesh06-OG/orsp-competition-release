# ORSP-RTM-001 — REQUIREMENTS TRACEABILITY MATRIX

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-RTM-001 |
| **Title** | Requirements Traceability Matrix (Design-to-Proof) |
| **Revision** | A |
| **Status** | Released — GAP-OPEN (verification not executed) |
| **Upstream** | ORSP-SRS-001 (505 reqs); ARCH 01–12 |
| **Method** | Full enumeration of SRS IDs with design-time trace links; status reflects **honest engineering state** |
| **Doctrine** | No legal count-of-record; AI advisory only; fail-open care; fail-closed integrity |

> **Honesty notice:** At RTM Rev A, design outputs exist but **laboratory verification has not been executed**. Status values are therefore not PASS. Gaps are listed in §3–§4 without concealment.

---

# 1. COLUMN DEFINITIONS

| Column | Meaning |
|--------|---------|
| Req ID | ORSP-SRS-* |
| Pri | M/S/C (from SRS; dual priorities take first token) |
| Architecture | Design output sections |
| Interface | ICD IF IDs |
| Risk/Hazard | RISK-001 HS/HZ |
| Control | Primary control theme |
| Ver Method | T/I/A/D/R from SRS |
| Protocol ID | Planned VER-PROT family (ORSP-VER-001 / MASTER) |
| Validation | HF/clinical/observational evidence class planned |
| Component | SWI / HW subsystem |
| Status | See §2 |

## 2. STATUS ENUM (normative for this RTM)

| Status | Meaning |
|--------|---------|
| DESIGNED_UNVERIFIED | Design text exists; no signed test record |
| PARTIALLY_TRACED | Weak/missing risk or IF link (see gaps) |
| DOCUMENTED_ONLY | Process/reg requirement; no product test |
| BLOCKED | Cannot verify until dependency exists |
| PASS / FAIL | **Not used in Rev A** — no execution yet |

---

# 3. MASTER TRACE MATRIX

| Req ID | Pri | Architecture | Interface | Risk/Hazard | Control theme | Ver Method | Protocol ID | Validation evidence | Component | Status |
|--------|-----|--------------|-----------|-------------|---------------|------------|-------------|---------------------|-----------|--------|
| ORSP-SRS-FNC-001 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-002 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-003 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-01,HS-02,HS-35,HZ-01 | functional + doctrine gates | A, T (interface sc | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-004 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-005 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-006 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-007 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-008 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-009 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-010 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-08,HZ-04 | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-011 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-012 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-013 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A, R | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-014 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-01,HS-02,HS-35,HZ-01 | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-015 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-016 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-017 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-01,HS-02,HS-35,HZ-01 | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-018 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-019 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-03,HS-04,HS-08,HS-16 | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-020 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-021 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-022 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-023 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-024 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-025 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-026 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-027 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-028 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-029 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-03,HS-04,HS-08,HS-16 | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-030 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | I, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-031 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-032 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-033 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-034 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-035 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-036 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-037 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-038 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-039 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-040 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-041 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-042 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-043 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-044 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-045 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-046 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-047 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-048 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-049 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | I, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-050 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-051 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-052 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-053 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-054 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-055 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | I, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-056 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-057 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-058 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-059 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-060 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-061 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-062 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-063 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-064 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-065 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-066 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-067 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-068 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-01,HS-02,HS-35,HZ-01 | functional + doctrine gates | I, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-FNC-069 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-070 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-071 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-072 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-073 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-074 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-075 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-076 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | R, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-077 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-078 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-079 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | I, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-080 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-081 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-082 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-083 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-084 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-085 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, A | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-086 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-087 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-088 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-089 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-090 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-091 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-092 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-093 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T, D | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-094 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-095 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-096 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-097 | S | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-098 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | I, T | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-099 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | WEAK_LINK—needs RISK expand | functional + doctrine gates | R, I | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | PARTIALLY_TRACED |
| ORSP-SRS-FNC-100 | M | AI-ARCH; SF-001; UX-WF; HW-ARCH; SW-ARCH | DEV-001,FUS-001,AI-002,HMI-0 | HS-08,HZ-04 | functional + doctrine gates | D, R | VER-PROT-SYS-FNC-001 | System scenarios + HF where user | case-mgr; fusion; ai-mgr; hm | DESIGNED_UNVERIFIED |
| ORSP-SRS-NFR-001 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | HS-08,HZ-04 | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | DESIGNED_UNVERIFIED |
| ORSP-SRS-NFR-002 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | HS-08,HZ-04 | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | DESIGNED_UNVERIFIED |
| ORSP-SRS-NFR-003 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-004 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-005 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-006 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-007 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T, A | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-008 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-009 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-010 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | HS-08,HZ-04 | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | DESIGNED_UNVERIFIED |
| ORSP-SRS-NFR-011 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | HS-08,HZ-04 | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | DESIGNED_UNVERIFIED |
| ORSP-SRS-NFR-012 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-013 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-014 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | A, T (reliability  | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-015 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | D, A | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-016 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-017 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-018 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-019 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-020 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-021 | C | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | A (fleet) | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-022 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-023 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | I, A, T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-024 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T, A | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-025 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | I | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-026 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-027 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | D (HF) | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-028 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | I, A | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-029 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-030 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | D | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-031 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T, D | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-032 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-033 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-034 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | I, T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-035 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-036 | C | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-037 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-038 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-039 | M | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | T, D | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-NFR-040 | S | SF-001; SW-ARCH; HW-ARCH; CYBER | LNK-001/003,FUS-001,DEV-001 | WEAK_LINK—needs RISK expand | perf/env design budgets | D | VER-PROT-PERF-NFR-001 | System validation scenario subse | bus; fusion; sync; hub-os | PARTIALLY_TRACED |
| ORSP-SRS-HWR-001 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-002 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-003 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-004 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-005 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-006 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, A, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-007 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-008 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-009 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-010 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-011 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-012 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-013 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-014 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | A, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-015 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-016 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, A | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-017 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-018 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-019 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-020 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-021 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-022 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-023 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-024 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-025 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-026 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, A | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-027 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-028 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | D, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-029 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-030 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-031 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-032 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, A | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-033 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | R, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-034 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-035 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-036 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-037 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-038 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-039 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-040 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-041 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-042 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-043 | S | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | T, A | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-044 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | R, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-045 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, R | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-046 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-047 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, T | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-048 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | R, I | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-049 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | I, D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-HWR-050 | M | HW-ARCH | PHY-001..005 | HS-19,HS-20,HS-21,HS-22 | inherent HW safety/IP | D | VER-PROT-HW-001 | System validation scenario subse | SST/SWC/Hub mechanical-elect | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-001 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, T, D | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-002 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | A, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-003 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, I | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-004 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-005 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, A | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-006 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-007 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | A, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-008 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-009 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-010 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-011 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-012 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, A | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-013 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-014 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | D, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-015 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-016 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-017 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, A | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-018 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-019 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, I | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-020 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, T, I | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-021 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, A | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-022 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-023 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, I | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-024 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-025 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | I, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-026 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-027 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-028 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-029 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-030 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, R | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-031 | S | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-032 | S | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-033 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-034 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, D | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-035 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-036 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, I | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-037 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-038 | S | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T, A | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-039 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | T | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-AI-040 | M | AI-ARCH; SW-ARCH AI Manager; ICD AI | AI-001/002/003 | HS-01,HS-02,HS-10,HS-06 | supervisor + advisory limits | R, D | VER-PROT-AI-001 | Model metrics + forbid suite + H | ai-runtime; supervisor | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-001 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T, I | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-002 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-003 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T, A | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-004 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-005 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-006 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-007 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-008 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-009 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T, A | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-010 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-011 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-012 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-013 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-014 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-015 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-016 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-017 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-018 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T, I | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-019 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-020 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | A, T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-021 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | I, T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-022 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-023 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-024 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-025 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-026 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-027 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-028 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-029 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-030 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-031 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-032 | S | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-033 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-034 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-035 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-036 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-037 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-038 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-039 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | R, T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-SNS-040 | M | HW-ARCH §4; SF-001; ICD DEV | DEV-001,DEV-003,FUS-001 | HS-03,HS-04,HS-08,HS-16 | multi-modal + health ablate | T | VER-PROT-SNS-FUS-001 | System validation scenario subse | sensor-mgr; device-fw | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-001 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T, A | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-002 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-003 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-004 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-005 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-006 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-007 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-008 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-009 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-010 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | D, T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-011 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-012 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-013 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T, A | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-014 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-015 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | I, T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-016 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | I, R | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-017 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-018 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | I, A | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-019 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-020 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-021 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-022 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-023 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-024 | S | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-PWR-025 | M | HW-ARCH §10; ICD PHY-004/005 | PHY-004,PHY-005,DEV-003 | HS-19,HS-20,HS-21,HS-22 | 60601 isolation + battery pr | A, T | VER-PROT-HW-BAT-001 | System validation scenario subse | pwr-mgmt-fw; battery-pack | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-001 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-002 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, A | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-003 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-004 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-005 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-006 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-007 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-008 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-009 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-010 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, A | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-011 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-012 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, A | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-013 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-014 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | I | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-015 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, I | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-016 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-017 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-018 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-019 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-020 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | I, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-021 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-022 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-023 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-024 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-025 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-026 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-027 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-028 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R, D | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-029 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-030 | S | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, A | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-031 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-032 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | I, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-033 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | D, T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-034 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-035 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-036 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, A | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-037 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-038 | S | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-039 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | T, R | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-CYB-040 | M | CYBER-001; ICD SEC; SW-ARCH SEC | SEC-001/002/003,LNK-002 | HS-09,HS-27,HS-28,HS-29 | boot/sign/RBAC/encrypt | R, I | VER-PROT-CYB-001 | Pen test + secure lifecycle audi | sec-agent; bootloader | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-001 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-002 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | D, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-003 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-004 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T, A | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-005 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-006 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, A | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-007 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-008 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-009 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | I, R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-010 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | D, R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-011 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, D | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-012 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | D, T, R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-013 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | A, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-014 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, D, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-015 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T, I | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-016 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-017 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | A, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-018 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-019 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | A, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-020 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, D | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-021 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-022 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-023 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-024 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-025 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-026 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-027 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-028 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | I, D | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-029 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | A, T | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-SAF-030 | M | RISK-001; HW-ARCH; AI-ARCH; SF-001 | HMI-002,DEV HAZ,AI-003 | HS-05,HS-07,HS-20,HZ-03 | fail-open/closed + 14971 con | T, R | VER-PROT-SAFE-001 | Risk residual + HF + type tests | supervisor; haz-path; labeli | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-001 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D, R | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-002 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-003 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-004 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-005 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D, R | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-006 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-007 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-008 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-009 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-010 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | A, T | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-011 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-012 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-013 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | T | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-014 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | R, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-015 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-016 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-017 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D, R | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-018 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-019 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D, T | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-020 | C | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-021 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | A, R | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-022 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-023 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-024 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-025 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-026 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | T | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-027 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | R, I | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-028 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-029 | C | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-030 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | T | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-031 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | I, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-032 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | T, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-033 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-034 | M | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | R, D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-HFE-035 | S | UX-WF-001; VER HF | HMI-001/002 | HS-01,HS-06,HS-18,HZ-01 | 62366 info for safety + UX | D | VER-PROT-HF-001 | Summative HF + knowledge probe | hmi-app | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-001 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-002 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-003 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-004 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-005 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | A, T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-006 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | A, T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-007 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-008 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-009 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | R | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-010 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05,HS-08,HZ-04 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-011 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | D | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-012 | C | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-013 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-014 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | R | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-015 | S | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-016 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-017 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-018 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | I | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-019 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-020 | C | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-021 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | R | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-022 | S | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-023 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | R, D | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-024 | S | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-INT-025 | M | ICD HOSP; SW-ARCH HOSP; DB | HOSP-001..006 | HS-11,HZ-05 | confirm gates + no count OBX | T | VER-PROT-INT-001 | System validation scenario subse | hosp-int | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-001 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-002 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T, I | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-003 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-004 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-005 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-006 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | I, T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-007 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-008 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-009 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-010 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-011 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | I | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-012 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | I | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-013 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-014 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | I, T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-015 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | I | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-016 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-017 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-018 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-019 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-020 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-021 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-022 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-023 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-024 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-025 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-026 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-027 | S | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-028 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-029 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-AUD-030 | M | SF-001 audit; DB-001; ICD AUD; SW-ARCH A | AUD-001/002/003,HOSP-006 | HS-10,HS-13,HS-28,HZ-13 | hash chain + immutability | T | VER-PROT-AUD-001 | System validation scenario subse | audit-eng; db | DESIGNED_UNVERIFIED |
| ORSP-SRS-REG-001 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-002 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-003 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-004 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-005 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-006 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-007 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | T, R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-008 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, T | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-009 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | I, R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-010 | M | REG-001; QMS | — (process) | HS-08,HZ-04 | QMS/RA process control | I, R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-011 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, T | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-012 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, T | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-013 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-014 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-015 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-016 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-017 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-018 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-019 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, I | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-020 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, D | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-021 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | I | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-022 | S | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-023 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R, T | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-024 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-025 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-026 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-027 | S | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | T | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-028 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-029 | M | REG-001; QMS | — (process) | WEAK_LINK—needs RISK expand | QMS/RA process control | R | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-REG-030 | M | REG-001; QMS | — (process) | HS-01,HS-02,HS-35,HZ-01 | QMS/RA process control | T, A | VER-PROT-DOC-R-001 | DHF/RA review | qms-process | DOCUMENTED_ONLY |
| ORSP-SRS-SYS-001 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R, D | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-002 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | I, R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-003 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-004 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-005 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-006 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | I, D | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-007 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | D | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-008 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | T | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-009 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-010 | M | All ARCH; SRS | multiple | HS-08,HZ-04 | system integration governanc | T | VER-PROT-SYS-001 | System validation scenario subse | system-integration | DESIGNED_UNVERIFIED |
| ORSP-SRS-SYS-011 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | T, R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-012 | S | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | T | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-013 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-014 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | T, D | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-015 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | T | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-016 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | I | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-017 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-018 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | I | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-019 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |
| ORSP-SRS-SYS-020 | M | All ARCH; SRS | multiple | WEAK_LINK—needs RISK expand | system integration governanc | R | VER-PROT-SYS-001 | System validation scenario subse | system-integration | PARTIALLY_TRACED |

---

# 4. QUANTIFIED COVERAGE SUMMARY

| Metric | Value |
|--------|------:|
| Total SRS requirements enumerated | 505 |
| Priority M (approx first-token) | 423 |
| Priority S (approx) | 76 |
| Priority C / other (approx) | 6 |
| With architecture pointer | 505 (100% area-level) |
| With interface pointer | 475 area-level; REG process N/A |
| With explicit HS/HZ linkage (strong) | 330 |
| Weak/generic risk linkage | 175 |
| With planned protocol family | 505 (100% planned) |
| With executed verification PASS | **0** |
| With validation evidence complete | **0** |
| Implementation components coded (prod) | **0** (by directive) |

## 4.1 Coverage by area

| Area | N | Arch | IF | Risk strong | Protocol planned | Executed PASS |
|------|--:|:----:|:--:|:-----------:|:----------------:|:-------------:|
| FNC | 100 | Y | Y | 8/100 | Y | 0 |
| NFR | 40 | Y | Y | 4/40 | Y | 0 |
| HWR | 50 | Y | Y | 50/50 | Y | 0 |
| AI | 40 | Y | Y | 40/40 | Y | 0 |
| SNS | 40 | Y | Y | 40/40 | Y | 0 |
| PWR | 25 | Y | Y | 25/25 | Y | 0 |
| CYB | 40 | Y | Y | 40/40 | Y | 0 |
| SAF | 30 | Y | Y | 30/30 | Y | 0 |
| HFE | 35 | Y | Y | 35/35 | Y | 0 |
| INT | 25 | Y | Y | 25/25 | Y | 0 |
| AUD | 30 | Y | Y | 30/30 | Y | 0 |
| REG | 30 | Y | N/A | 2/30 | Y | 0 |
| SYS | 20 | Y | Y | 1/20 | Y | 0 |

## 4.2 Design-time vs proof-time

| Layer | % complete (honest) |
|-------|---------------------|
| Requirements written | 100% (505) |
| Architecture allocated | ~95% (area-level; not line-level design freeze) |
| Interface contracted | ~90% (ICD logical; binary packing TBD in places) |
| Risk linked strong | ~65% |
| Verification planned | 100% family-level |
| Verification executed | **0%** |
| Validation executed | **0%** |
| Production implementation | **0%** |

---

# 5. GAP REGISTER (EXPLICIT — DO NOT HIDE)

## 5.1 Orphan requirements (no strong hazard linkage)

Requirements whose RTM risk column is WEAK_LINK or only generic process hazard. **These are not unneeded; they are under-linked in RISK-001 Rev A.**

| Req ID | Gap | Required action |
|--------|-----|-----------------|
| ORSP-SRS-FNC-001 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-002 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-004 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-005 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-006 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-007 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-008 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-009 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-011 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-012 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-013 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-015 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-016 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-018 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-020 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-021 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-022 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-023 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-024 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-025 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-026 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-027 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-028 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-030 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-031 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-032 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-033 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-034 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-035 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-036 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-037 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-038 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-039 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-040 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-041 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-042 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-043 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-044 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-045 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-046 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-047 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-048 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-049 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-050 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-051 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-052 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-053 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-054 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-055 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-056 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-057 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-058 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-059 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-060 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-061 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-062 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-063 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-064 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-065 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-066 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-067 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-069 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-070 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-071 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-072 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-073 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-074 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-075 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-076 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-077 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-078 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-079 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-080 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-081 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-082 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-083 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-084 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-085 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-086 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| ORSP-SRS-FNC-087 | No dedicated HS/HZ in RISK-001 | Expand RISK FMEA or map to existing HS in RTM Rev B |
| … | 95 additional | See generator list in appendix |

**Count weak-risk linkage: 175**

## 5.2 Orphan risks (hazards with thin SRS control trace)

| Risk/Hazard | Issue | Action |
|-------------|-------|--------|
| HZ-10 EMC disturbance | Controls exist (SAF/NFR) but few reqs uniquely tagged EMC coexistence with third-party RFID ecosystems | Add SRS or VER cases for multi-vendor RFID |
| HZ-16 Autoclave misprocess | Relies on labeling/HFE; limited SPD usability protocol ID | Add VER-PROT-SPD-001 |
| HZ-17 MRI | Label only; no technical interlock | Accept residual or add detect-and-warn if feasible |
| HS-16 channel silent death | Heartbeat specified; **field false-negative rate unknown** | Prototype soak + fault inject |
| HS-17 multipath ghosts | Physics residual; no hospital metal-layout characterization data | RF survey protocol in install |
| FMEA-016 false ALIGNED handover | High residual RPN; model/data absent | Dataset + planted-conflict tests before AI claim |
| Cyber T-13 multipath (CYBER) | Not purely cyber | Keep in fusion VER not only cyber pen test |

## 5.3 Unverified requirements

**All 505 requirements are unverified at Rev A.** Status DESIGNED_UNVERIFIED or DOCUMENTED_ONLY. No PASS records exist.

## 5.4 Requirements without risk linkage

See §5.1 (175 weak). Additionally REG-* are process risks managed under QMS not HS patient-harm rows — acceptable if QMS risk file links them separately (currently **missing dedicated QMS process FMEA reference**).

## 5.5 Risks without controls

| Item | Notes |
|------|-------|
| None fully uncontrolled Red in RISK-001 tables | But several Yellow residuals lack **quantitative** control effectiveness evidence |
| Effectiveness of watermark against count misconception | Control exists; **unproven** until HF summative |
| Emergency re-entry warning compliance | Specified; behavior under real crisis **unknown** |

## 5.6 Controls without verification

| Control | Specified in | Missing verification artifact |
|---------|--------------|------------------------------|
| NOCOUNT supervisor deny-list | AI-ARCH, SRS FNC-003 | VER-PROT-SW-NOCOUNT-001 not executed |
| Sync κ caps | SF-001 | VM-SYNC / fault inject not run |
| Seal immutability | DB/AUD | VER-PROT-AUD-SEAL-001 not run |
| Secure boot reject unsigned | CYBER | VER-PROT-CYB-BOOT-001 not run |
| Dual-IR direction | HW/SF | Bench protocol not run |
| Hot-swap ride-through | HW/PWR | Scope capture not run |
| HF knowledge probe | UX/HFE | Summative not scheduled/executed |
| Fail-open chute when unpowered | HW | Demo not recorded |

## 5.7 Interface requirements without test coverage

| IF ID | Coverage state |
|-------|----------------|
| ORSP-IF-AI-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-AI-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-AI-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-AUD-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-AUD-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-AUD-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-CFG-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-CFG-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-DEV-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-DEV-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-DEV-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-FUS-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-FUS-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HMI-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HMI-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-004 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-005 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-HOSP-006 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-LNK-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-LNK-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-LNK-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-LNK-004 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-PHY-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-PHY-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-PHY-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-PHY-004 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-PHY-005 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-SEC-001 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-SEC-002 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-SEC-003 | Contract defined; **0** interoperability tests executed |
| ORSP-IF-SVC-001 | Contract defined; **0** interoperability tests executed |

## 5.8 Contradictory requirements / tensions

| ID | Tension | Resolution posture |
|----|---------|-------------------|
| CCB-T1 | NFR wants low nuisance alerts vs SAF wants high sensitivity on closing gaps | Alert philosophy must be HF-validated; not both max simultaneously |
| CCB-T2 | CYB session timeouts vs continuous OR case without re-auth friction | SRS allows sensing continue on lock — ensure seal/attest still re-auth |
| CCB-T3 | Cloud-off default vs fleet learning language in AI-ARCH | Default locked models; any learning is separate regulated feature |
| CCB-T4 | Detailed RFID identity lists vs non-count doctrine | Lists allowed as non-authoritative; UX must not sum |
| CCB-T5 | Fail-open disposal vs liner-absent WARNING | Physical path open; digital ready state amber — OK if HF clear |
| CCB-T6 | SRS essential performance TBD vs 60601 testing need | REG/RISK must freeze EP before type test — **BLOCKER** |

## 5.9 Ambiguous requirements

| Req / topic | Ambiguity | Action |
|-------------|-----------|--------|
| Multiple “design budget” power/mass NFR/HWR | Budget vs hard shall mixed | CCB: mark budget vs normative |
| “Hospital-configurable” limits | Bounds for safe config not numerically closed | Publish safe config envelope |
| Speech language packs S | Which languages in first market undefined | REG market lock |
| Risk endpoints enabled set | Which endpoints on by default undefined | Clinical safety default profile |
| PoE vs AC Hub SKU | Dual path underspecified for prototype | Prototype chooses AC isolation PSU |
| Binary packed DEV format | Optional; CRC16 vs outer CRC32C overlap | ICD Rev B freeze for FW |

## 5.10 Impossible-to-test or currently untestable requirements

| Item | Why untestable now | Path |
|------|-------------------|------|
| MTBF ≥50,000 h (NFR-014) | Needs years or reliability modeling only | Analysis + accelerated life; cannot fully T before launch |
| Fleet HEALTHY ≥98% (NFR-021 C) | Needs fleet | Post-market |
| True OR multipath with all metal configs | Infinite configurations | Representative worst-case fixtures + install RF survey |
| Emergency real hemorrhage behavior | Ethical/practical | Simulation + in-situ drills not live harm |
| Zero RSI attribution | Not a claim; cannot prove 100% prevention | **Do not test as claim**; doctrine forbids |
| Predicate substantial equivalence | RA/legal | REG process not lab T |
| MR Unsafe adequacy | Label claim unless Conditional testing | Keep Unsafe unless program funds MR eval |

## 5.11 Implementation component gaps

All SWI from SW-ARCH are **unbuilt** (production). Simulator and tests also unbuilt. See ORSP-IRD-001 readiness review.

---

# 6. CRITICAL TRACE CHAINS (DOCTRINE)

| Doctrine | Req | Arch | IF | Risk | VER |
|----------|-----|------|----|-----|-----|
| No legal count | FNC-003, REG-030, SYS-020 | AI §0, SF §1.3, UX S5 | FUS-001 not[], AI-003 | HS-01, HS-02, HS-35 | VER-PROT-SW-NOCOUNT-001 |
| No close auth | AI-002, FNC-014 | Supervisor | AI-003 | HS-02 | VER-PROT-AI-FORBID-001 |
| Fail open care | SAF-002, FNC-068, HWR-050 | HW mechanical | PHY chute | HS-07 | VER-PROT-SAFE-OPEN-001 |
| Fail closed integrity | SAF-003, CYB-023 | CYBER sign/chain | DEV sig, AUD | HS-09, HS-28 | VER-PROT-CYB-SIG-001, AUD-SEAL |
| P0 never silenced | AI-016, SAF-007 | SF P0 path | HAZ Q0 | HS-05 | VER-PROT-AI-EMER-001 |

---

# 7. RTM MAINTENANCE RULES

1. No requirement status → PASS without signed protocol record ID.  
2. Architecture edits create CCB issue against frozen docs; update RTM links in Rev B+.  
3. New hazards must map ≥1 control req and ≥1 VER protocol.  
4. NOCOUNT chain reviewed every software release.  

# 8. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Systems Engineering | | |
| V&V Lead | | |
| Risk Manager | | |
| Quality | | |

*End of ORSP-RTM-001 Rev A*

<!-- weak_risk_count=175 total=505 -->