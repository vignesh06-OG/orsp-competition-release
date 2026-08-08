# ORSP Implementation Gap Matrix
### Audit of repository vs ORSP-13 … ORSP-20 (+ frozen 01–12 doctrine)

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-GAP-001 |
| **Revision** | A |
| **Date** | 2026-08-08 |
| **Method** | Full tree inventory of `/home/user/or-safety-platform`; map modules to design-to-proof package; no destructive changes in this step |
| **Authority** | Docs 01–12 FROZEN; 13–20 design-to-proof; FMEA-001 & VPM-001 authoritative |
| **Honesty rule** | IMPLEMENTED only if code exists and tests executed; NOT RUN ≠ PASS |

---

# 1. REPOSITORY INVENTORY (CURRENT)

## 1.1 Documentation (complete on disk)

| Doc | Present |
|------|---------|
| 01–12 Architecture / SRS / ICD / … / REG | YES |
| 13 RTM | YES |
| 14 FMEA/FTA | YES |
| 15 VPM | YES |
| 16 PHW | YES |
| 17 SIM | YES |
| 18 SDD | YES |
| 19 Red Team | YES |
| 20 IRD | YES |

## 1.2 Engineering code (`eng/`)

| Path | Role | Status |
|------|------|--------|
| `event/orsp_event/forbidden.py` | NOCOUNT field/phrase scan | **IMPLEMENTED** + tested |
| `event/orsp_event/schemas.py` | DEV + FUS JSON Schema subset | **IMPLEMENTED** + tested |
| `event/orsp_event/builder.py` | Envelope builder | **IMPLEMENTED** + tested |
| `simulator/orsp_simulator/scenarios.py` | 3 scenarios | **PARTIAL** (3 of 30+ SCN) |
| `simulator/orsp_simulator/emitter.py` | OBS JSONL + separate GT | **IMPLEMENTED** + tested |
| `simulator/orsp_simulator/cli.py` | emit/list CLI | **IMPLEMENTED** |
| `configs/fusion_policy_v0.json` | Numeric policy draft | **IMPLEMENTED** (config only; unused by fusion code) |
| `tests/nocount/` | Doctrine tests | **IMPLEMENTED** (26 pytest green historically) |
| `tests/integration/` | Emitter tests | **IMPLEMENTED** |
| `fusion/` | Multi-modal fusion | **NOT IMPLEMENTED** |
| `audit/` | Hash chain / seal | **NOT IMPLEMENTED** |
| `safety/` / case SM | Fail-open/closed, emergency | **NOT IMPLEMENTED** |
| `verification/` runner | VPM executable runner | **NOT IMPLEMENTED** |
| `hal/` | Hardware abstraction | **NOT IMPLEMENTED** |
| `ai/` | Advisory layer | **NOT IMPLEMENTED** (correctly deferred) |
| `api/` / eng UI | Evidence console | **NOT IMPLEMENTED** |
| ADV-001…025 as tests | Adversarial suite | **NOT IMPLEMENTED** (only scn04 partial stress) |
| VER-* runner evidence | Signed pass/fail packages | **NOT RUN** (pytest ≠ VPM evidence package) |

**Last known test result (Phase 1 checkpoint):** 26 passed. Re-confirm after every phase.

---

# 2. LAYER SEPARATION CHECK

| Layer | Required | Present? | Notes |
|-------|----------|----------|-------|
| 1 GROUND TRUTH | Hidden eng world; never clinical egress | **PARTIAL** | GT JSONL separate + watermark; no full physics world model yet |
| 2 OBSERVATION | ICD DEV-EVT OBS_* | **YES** | Emitter produces validated OBS |
| 3 FUSION | Policy-driven FUS, conflicts retained | **NO** | Policy file only |
| 4 HUMAN/AI ADVISORY | Advisory only after foundation | **NO** | Correctly not started |

**Critical invariant holding today:** Fusion cannot cheat by reading GT (fusion does not exist yet). Emitter keeps GT off the device-event path.

---

# 3. PHASE GATE MAP (DIRECTIVE ORDER)

| Phase | Directive content | Gap status | Next action |
|-------|-------------------|------------|-------------|
| **P1** Event + NOCOUNT + harness | DONE | Checkpoint stable | Maintain; expand NOCOUNT semantic list continuously |
| **P2** Simulator world + OBS emitter | PARTIAL | 3 scenarios; no fault injectors matrix | Expand world model + SCN/ADV emitters **after** fusion starts OR in parallel thin slice |
| **P3** fusion_policy v0 + multi-modal + conflict/degraded | **MISSING** | Highest priority code | Implement `eng/fusion/` |
| **P4** Audit immutable chain | MISSING | | After fusion emits FUS |
| **P5** Safety SM fail-open/closed + emergency | MISSING | | After audit basics |
| **P6** Verification runner + evidence | MISSING | | Wire VPM IDs to pytest/runner |
| **P7** HAL / simulated devices | MISSING | | Behind same interfaces |
| **P8** AI advisory | MISSING / DEFERRED | | Only after P3–P5 stable |

---

# 4. GAP MATRIX BY ORSP-13…20

## 4.1 ORSP-RTM-001 (13)

| Expectation | Status |
|-------------|--------|
| Live RTM updated as code lands | **NOT IMPLEMENTED** as living eng artifact (doc only) |
| Req → module → test → evidence | **PARTIAL** manual in this matrix |
| Zero PASS inflation | **HELD** — no false PASS claims |

## 4.2 ORSP-FMEA-001 (14)

| Expectation | Status |
|-------------|--------|
| Subsystem failure modes drive tests | **PLANNED** — not yet encoded as fault injectors |
| FTA false reassurance / missing evidence / disagreement / emergency / audit | **DOC ONLY** — need executable demos |
| Fallback behaviors demonstrable | **NOT IMPLEMENTED** |

## 4.3 ORSP-VPM-001 (15)

| Test ID | Code? | Executed? | Result |
|---------|-------|-----------|--------|
| VER-NOCOUNT-001 | PARTIAL (pytest nocount) | YES (pytest) | PASS (unit) — not full VPM evidence package |
| VER-NOCOUNT-002 | PARTIAL (tag list test) | YES | PASS (unit) |
| VER-SAFE-001/002 | NO | NOT RUN | — |
| VER-FUS-001…008 | NO | NOT RUN | — |
| VER-SYNC-001/002 | NO | NOT RUN | — |
| VER-AUD-* | NO | NOT RUN | — |
| VER-ADV-001…025 | NO (scn04≈ADV-001 thin) | NOT RUN as VPM | — |
| VER-AI-*, VER-HF-*, VER-EMC-* | NO | NOT RUN | — |
| VER-SYS-*, VER-INT-*, VER-CYB-* | NO | NOT RUN | — |

## 4.4 ORSP-PHW-001 (16)

| Expectation | Status |
|-------------|--------|
| Bench BOM / MCU / sensors | **DOC ONLY** |
| Physical build | **NOT STARTED** |
| HAL interfaces for IR/RFID/load/… | **NOT IMPLEMENTED** |

## 4.5 ORSP-SIM-001 (17)

| Expectation | Status |
|-------------|--------|
| World model entities | **NOT IMPLEMENTED** (flat scenario dicts only) |
| Physics emulators (RFID multipath, drift, …) | **NOT IMPLEMENTED** |
| SCN-01…30 library | **3 scenarios only** |
| Deterministic seeds | **PARTIAL** (seed field unused for RNG) |
| Eng scorer offline | **NOT IMPLEMENTED** |
| GT never into SUT fusion API | **HELD** by architecture so far |

## 4.6 ORSP-SDD-001 (18)

| Module (SDD) | Status |
|--------------|--------|
| event | IMPLEMENTED (subset) |
| simulator | PARTIAL |
| fusion | NOT IMPLEMENTED |
| audit | NOT IMPLEMENTED |
| security | NOT IMPLEMENTED (eng-unsigned sig only) |
| sensor manager | NOT IMPLEMENTED |
| safety supervisor | NOT IMPLEMENTED |
| ai/* | NOT IMPLEMENTED |
| database | NOT IMPLEMENTED |
| hospital | NOT IMPLEMENTED |
| hmi-backend | NOT IMPLEMENTED |
| tests/nocount | IMPLEMENTED |
| verification runner | NOT IMPLEMENTED |

## 4.7 ORSP-RT-001 (19) Red team

| Attack theme | Mitigated in code? |
|--------------|-------------------|
| Count misconception / NOCOUNT | PARTIAL (scanner + tests) |
| HIS count OBX | NOT IMPLEMENTED |
| Silent disagreement | N/A until fusion |
| Bypass SWC | NOT IMPLEMENTED |
| Spoof/replay | NOT IMPLEMENTED |
| AI safe-to-close | N/A until AI |
| False calm UI | NO UI yet |

## 4.8 ORSP-IRD-001 (20)

| Gate | Status |
|------|--------|
| Eng coding conditional GO | **ACTIVE** — P1 done under gate |
| Clinical pilot | NO-GO (unchanged) |
| First HW = SWC throat | NOT STARTED |
| First SW = event→nocount→sim→fusion→audit | **at fusion gap** |

---

# 5. DOCTRINE COMPLIANCE (CODE SURFACE)

| Doctrine | Status | Evidence |
|----------|--------|----------|
| NOCOUNT invariant | **PARTIAL HOLD** | `forbidden.py` + tests; must expand to exports/UI/AI later |
| Advisory AI only | **N/A** (no AI) | Correct deferral |
| Fail-open care | **NOT DEMONSTRATED** | Need VER-SAFE + physical/sim flag |
| Fail-closed integrity | **NOT DEMONSTRATED** | Need audit seal/export verify |
| Human count authoritative | **HELD in docs + labels** | No count UX exists to violate yet |
| No false PASS | **HELD** | This matrix |
| Bench label | **HELD** | README / checkpoint |

---

# 6. FUSION REQUIREMENTS (P3 TARGET — NOT YET BUILT)

Must implement against `fusion_policy_v0.json` + SF-001/ICD:

| Capability | Required | Now |
|------------|----------|-----|
| Consume OBS only (never GT) | YES | — |
| Contributors: IR, impulse, RFID, mass, cam, mic, health, sync | YES | — |
| States: NORMAL/LOW/DEGRADED/CONFLICT/UNKNOWN/ABLATED/HAZARD patterns | YES | — |
| No HIGH on single-channel when policy forbids | YES | — |
| C-01…C-12 style conflict annotation retained | YES | — |
| RFID+mass disagreement visible | YES | — |
| IR-only → cap κ / SINGLE_CHANNEL | YES | policy numbers exist |
| SYNC_LOST → κ cap 0 fused clinical | YES | policy numbers exist |
| Raw OBS retained when FUS weak | YES | need store |
| NOCOUNT on FUS egress | YES | reuse forbidden.py |

---

# 7. PRIORITIZED BACKLOG (NO SCOPE REDUCTION)

### P0 — Next implementation slice (Phase 3 start)

1. `eng/fusion/` package: load policy, window associate, score, emit FUS  
2. Tests: VER-FUS-001, 004, 005, 007 analogs on sim JSONL  
3. CLI: `orsp-fuse --events in.jsonl --out fus.jsonl`  
4. Ensure GT path never imported by fusion module  

### P1 — Phase 2 completion (parallel or immediate after thin fusion)

5. World-model simulator core + fault injectors  
6. SCN/ADV scenario pack mapping VPM ADV-001…025  
7. Deterministic seed  

### P2 — Phase 4

8. `eng/audit/` append-only hash chain, seal, amend, export verify  
9. VER-AUD-SEAL-001, VER-AUD-EXP-001  

### P3 — Phase 5

10. Case/safety state machine: degraded, emergency, P0 never silenced  
11. VER-SAFE-*, VER-ADV-012/021  

### P4 — Phase 6

12. Verification runner emitting evidence JSON per VPM header fields  
13. Dashboard/CLI listing NOT RUN vs PASS/FAIL honestly  

### P5 — Phase 7–8

14. HAL interfaces + sim backends  
15. Eng evidence UI (not generic hospital dashboard)  
16. AI advisory last, evidence-linked only  

---

# 8. RISKS IF WE SKIP THE MATRIX ORDER

| Skip | Consequence |
|------|-------------|
| AI before fusion | Flashy demo, no evidence integrity — red-team fail |
| UI before fusion/audit | Fake confidence green screen |
| Mark ADV PASS without runner | Regulatory/engineering self-deception |
| Let fusion read GT | Invalidates entire proof story |

---

# 9. CONFLICTS WITH FROZEN DOCS

**None detected** that require CCB.  
Implementation is behind documentation (expected).  
No requirement was weakened to fit code.

Open engineering decisions still open (IRD): UHF vendor, crypto HMAC vs SE, cam placement — **do not block** pure software fusion on JSONL.

---

# 10. AUDIT CONCLUSION

| Question | Answer |
|----------|--------|
| Can we claim bench proof complete? | **NO** |
| Can we claim Phase 1 complete? | **YES** |
| Ready to implement fusion without redesign? | **YES** — policy + schemas + OBS stream exist |
| Destructive rewrite needed? | **NO** — extend `eng/` |
| Docs 01–12 touched? | **NO** |
| False PASSes in repo? | **NO** |

---

# 11. STOP POINT

This document is the **required pre-change audit**.  

**No fusion/audit/UI code was added in the audit step.**

**Recommended immediate next command:**  
`Continue Phase 3 — implement eng/fusion v0 + tests (VER-FUS-001/004/005/007) without reading GT.`

---

*End ORSP-GAP-001 Rev A*
