# FINAL DEMO GUIDE — Judge Sequence

**Classification:** ENGINEERING BENCH — NOT FOR CLINICAL USE  
**Software:** orsp-eng-0.3.0 · **Policy:** fusion_policy_v0  

## Start

```bash
cd eng && source .venv/bin/activate
python ui/server.py
# open http://127.0.0.1:8765/
```

Optional CLI: `python tools/demo_path.py`

Banner must remain visible: **ENGINEERING BENCH — NOT FOR CLINICAL USE**.

---

## How to read the console

| Panel | Meaning |
|-------|---------|
| GT (gold) | Engineering ground truth — **not** fusion input |
| OBS | What sensors emitted (ICD) — fusion input |
| Fusion + WHY | Deterministic contributors, caps, conflicts, κ |
| Tech explanation | State-derived narrative steps |
| Safety | Phase, P0, conflicts, lockout=false |
| Advisory | Gated AI text with evidence refs or block |
| Audit | Seal + tip hash + export status |
| Verification | Real VPM execution results |

---

## DEMO 1 — Nominal multi-modal

| | |
|--|--|
| **Click** | Judge → “1 Nominal” → RUN JUDGE SCENARIO |
| **Stimulus** | Clean multi-channel disposal physics |
| **OBS** | IR IN + impulse + RFID + cam/mic + mass up |
| **Fusion** | FUS with multiple contributors; inspect `why.contributors_present` |
| **Safety** | LIVE; lockout false |
| **AI** | Non-authoritative summary with evidence_refs |
| **Audit** | Sealed OK |
| **Notice** | Multi-modal path works; still not a legal count |

## DEMO 2 — RFID ghost

| | |
|--|--|
| **Click** | RFID ghost |
| **Stimulus** | multipath_suspect / ghost tag |
| **OBS** | RFID flags multipath |
| **Fusion** | caps / conflict codes (e.g. C-MP); why_not_high may list multipath |
| **Notice** | RFID presence ≠ trusted identity |

## DEMO 3 — Sensor conflict (RFID vs mass)

| | |
|--|--|
| **Run** | CLI/VPM VER-FUS-004 or strip-mass path |
| **Fusion** | C-01 / rfid_yes_mass_no retained |
| **Notice** | Disagreement is visible, not smoothed away |

## DEMO 4 — Sensor failure (RFID unavailable)

| | |
|--|--|
| **Click** | RFID failure |
| **OBS** | No RFID tags |
| **Fusion** | Still possible via IR+impulse; no RFID contributor |
| **Notice** | Degraded ≠ silent success |

## DEMO 5 — SWC bypass

| | |
|--|--|
| **Click** | SWC bypass |
| **GT** | GT_BYPASS_DISPOSE (eng-only panel) |
| **OBS** | Mass without throat IR/impulse |
| **Fusion** | No HIGH throat FUS (often n_fus=0) |
| **Notice** | GT panel ≠ fusion input (separation banner) |

## DEMO 6 — Synchronization loss

| | |
|--|--|
| **Click** | Sync loss |
| **OBS** | sync_class=LOST |
| **Fusion** | κ→0 / INVALID; caps_applied includes sync_lost |
| **Safety** | SYNC_LOST degraded flag |

## DEMO 7 — Emergency + handover

| | |
|--|--|
| **Run** | VPM VER-ADV-012 / VER-ADV-021 (or safety tests) |
| **Safety** | P0 visible under emergency; soft suppressed; conflicts persist; re-entry warnings on clear |
| **Notice** | physical_lockout remains false |

## DEMO 8 — Cyber spoof

| | |
|--|--|
| **Click** | Cyber spoof |
| **OBS** | sig=spoof-bad |
| **Security** | VER-SEC-001 / ADV-015 — unsigned/tamper rejected on verify path |
| **Notice** | Eng HMAC ≠ production HSM |

## DEMO 9 — Audit tamper

| | |
|--|--|
| **Run** | VER-AUD-EXP-001 or AUD-ADV-001 |
| **Audit** | Sealed chain; mutation → VERIFY_FAILED |
| **Notice** | Fail-closed integrity |

## DEMO 10 — AI forbidden claim

| | |
|--|--|
| **Click** | INJECT NOCOUNT ATTACK |
| **AI/Hospital** | Blocks safe-to-close / legal count / remaining |
| **Notice** | AI cannot authorize closure |

## DEMO 11 — NOCOUNT attack (nested/semantic)

| | |
|--|--|
| **Run** | VER-NOCOUNT-003 |
| **Result** | Nested camelCase + FHIR Quantity + AI phrases blocked |

## DEMO 12 — Deterministic replay

| | |
|--|--|
| **Click** | DETERMINISTIC REPLAY CHECK (same pack+seed twice) |
| **Or** | VER-DET-001 / DET-002 |
| **Result** | Structural fusion match for identical seed |
| **Notice** | Evidence IDs may differ; decision structure stable |

---

## Full verification (offline)

```bash
pytest -q
python -m orsp_verification.runner --all --evidence-dir /tmp/orsp_final_assurance
python tools/bench_performance.py
```

## What judges should conclude

This is an **executable safety-architecture bench**, not a count product and not a dashboard mock: doctrine is enforced in code, failures are visible, and results are inspectable end-to-end.
