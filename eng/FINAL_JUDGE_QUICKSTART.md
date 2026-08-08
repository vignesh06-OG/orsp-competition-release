# ORSP FINAL JUDGE RUNBOOK

**ENGINEERING BENCH — NOT FOR CLINICAL USE — NOT A LEGAL COUNT SYSTEM**  
**Engineering code: FROZEN** · Metrics: see `FINAL_COMPETITION_STATUS.md` after your evidence rebuild

---

# A. BEFORE-STAGE CHECKLIST (T−15 min)

| # | Check | How | Pass criteria |
|---|--------|-----|----------------|
| 1 | venv | `cd eng && source .venv/bin/activate` | prompt shows venv |
| 2 | Quick sanity | `pytest -q` | **57 passed** (if fail → NO-GO engineering) |
| 3 | Evidence (if machine changed) | `python tools/build_evidence_bundle.py` | prints `final_gate_status: PASS`, `p95_match: true` |
| 4 | Gate file | open `FINAL_GATE_RESULT.json` | `"final_status": "PASS"` |
| 5 | Bundle | open `evidence_bundle/INDEX.json` | `p95_match: true`, `vpm_n: 55` |
| 6 | Perf numbers for pitch | open `FINAL_PERFORMANCE_BENCHMARK.json` | copy **this machine’s** fusion/E2E p95—do not recite old memorizations |
| 7 | Server | `python ui/server.py` | console: `http://0.0.0.0:8765/` |
| 8 | Browser | open `http://127.0.0.1:8765/` | red banner visible |
| 9 | Seed | leave **42** unless testing replay | shown in UI |
| 10 | Banner / doctrine | visual | ENGINEERING BENCH · NOT CLINICAL · NOT LEGAL COUNT |
| 11 | Backup terminal | second tab ready | `python tools/demo_path.py` |
| 12 | Backup folder | file manager | `eng/evidence_bundle/` + `FINAL_*.md` |
| 13 | Offline | confirm no need for cloud | all local |
| 14 | Zoom | browser 110–125% | WHY text readable |
| 15 | Cheat sheet | printed/open | `FINAL_JUDGE_CHEATSHEET.md` |

**Do not** wipe evidence mid-demo. Rebuild only before stage if needed.

---

# B. EXACT 5-MINUTE DEMO (actions that exist in UI)

**URL:** http://127.0.0.1:8765/  
**Controls:** left panel — Judge mode dropdown + **RUN JUDGE SCENARIO**; Red team dropdown + **RUN ATTACK**; **DETERMINISTIC REPLAY CHECK**

### Optional 30s cold open
Point at banner + doctrine box:  
“This is not a sponge counter. It’s an evidence stack we’re about to try to break.”

| TIME | ACTION (exact UI) | JUDGE SEES | SAY (one breath) | PROVES | LIMITATION |
|------|-------------------|------------|------------------|--------|------------|
| 0:00–0:40 | Judge → **1 Nominal multi-modal** → **RUN JUDGE SCENARIO** | OBS counts; FUS contributors; κ/band; lockout=false; audit sealed; tech_trace | “Sensors emit OBS. Deterministic fusion builds a non-authoritative evidence object—not a legal count.” | End-to-end pipeline | SIMULATED sensors |
| 0:40–1:20 | Judge → **2 RFID ghost** → RUN; scroll **Fusion + WHY** | multipath / caps / why_not_high; conflict-ish decision | “RFID can lie. We cap trust and show WHY—we don’t invent a clean story.” | Uncertainty honesty | Eng multipath model |
| 1:20–1:55 | Judge → **5 SWC bypass** → RUN | **GT gold panel** GT_BYPASS; little/no throat OBS; no HIGH FUS; `gt_used_by_fusion=false` | “GT says bypass. Fusion only sees OBS. No throat fire → no strong disposal evidence. GT is not a cheat input.” | GT≠FUS; no false HIGH | Physical chute not built |
| 1:55–2:25 | Red team → **GT poison** → **RUN ATTACK** | PASS; fusion fingerprint unchanged | “If only GT changes and fusion moves, the demo is fake. It doesn’t move.” | Anti-cheat | — |
| 2:25–2:55 | Red team → **Audit tamper** → RUN ATTACK | before OK → after VERIFY_FAILED | “Care stays fail-open. Evidence fails closed.” | Integrity | Eng hash chain ≠ HSM |
| 2:55–3:25 | Red team → **AI forbidden claim** (or **NOCOUNT**) → RUN ATTACK | blocked + reasons | “The dangerous product says ‘count correct’ or ‘safe to close.’ Ours is forbidden from that authority.” | NOCOUNT / AI limits | Template advisory |
| 3:25–3:50 | **DETERMINISTIC REPLAY CHECK** | structural PASS | “Same pack and seed → same structural fusion decision.” | Reproducibility | IDs may differ; structure matches |
| 3:50–4:20 | Optional if time: Judge → **3 RFID failure** OR **6 Sync loss** | degraded path / κ collapse | “Missing channel or bad time → explicit degradation, not silent success.” | Degraded modes | Simulated faults |
| 4:20–5:00 | Point Verification list or evidence_bundle; perf panel | 55 VPM / gate mindset; perf with warning | “57 tests, 55 verification protocols, gate PASS, bundle consistent. Software fusion p95 on this host is in the JSON—**software bench only**. Physical NFR-001 and clinical validation remain open.” | Evidence system | HW/clinical open |

**If &lt;4 minutes:** skip RFID failure/sync; keep nominal → ghost → bypass → GT poison → audit → AI → replay → close.

### Exact click labels (must match UI)
- Judge values: `nominal`, `rfid_ghost`, `rfid_unavailable`, `bypass`, `sync_lost`, `spoof`, …  
- Attacks: `gt_poison`, `audit_tamper`, `ai_forbidden`, `nocount`, `hospital_count`, …  
- Buttons: **RUN JUDGE SCENARIO**, **RUN ATTACK**, **DETERMINISTIC REPLAY CHECK**, **JUDGE 5-MINUTE SEQUENCE** (optional bulk path)

**JUDGE 5-MINUTE SEQUENCE** button runs `/api/judge_five` (nominal→ghost→RFID down→bypass→sync→spoof + attack summary). Use if you want one click; still narrate the same story.

---

# C. FAILURE RECOVERY (shortest safe path)

| Failure | Do this | Never |
|---------|---------|-------|
| UI blank / API error | Restart `python ui/server.py`; hard refresh browser | Invent FUS outcomes |
| Port in use | Kill old server or use another terminal; confirm URL | Claim “it’s fine” without UI |
| Scenario hangs | Refresh page; re-run same judge option | Click random packs without narration |
| Red team fails | Run `python tools/demo_path.py`; open printed VER IDs in `evidence_bundle/vpm_evidence/` | Fake PASS verbally without evidence |
| Performance panel NOT_RUN | Ignore on stage or open `FINAL_PERFORMANCE_BENCHMARK.md` | Quote physical latency |
| Full UI death | Terminal demo_path + open `evidence_bundle/fusion_examples.json` + `audit_tamper.json` + `FINAL_GATE_RESULT.json` | Live-code a fix under freeze |
| pytest/gate red before stage | **Stop. Engineering freeze broken—escalate.** | Demo with known red gate |

Fallback ladder: **live UI → demo_path.py → evidence_bundle files → static screenshots** (if you prepared them). Never fabricate.

---

# D. FORBIDDEN STAGE CLAIMS (boxed)

```
NEVER SAY / NEVER IMPLY:
✗ "real-time OR latency" / "physical latency" / "sensor latency"
✗ "NFR-001 passed" / "NFR-001 validated"
✗ "clinical ready" / "clinically validated" / "FDA/regulatory approved"
✗ "prevents RSI" / "100% safe"
✗ "production HSM" / "production-grade cybersecurity"
✗ "30 unique physics worlds"
✗ "the AI counted it" / "safe to close" as system authority
✗ "legal count complete"
✗ treating fusion p95 ms as OR-deployed or physical NFR-001 latency
```

---

# E. OFFLINE / BACKUP ORDER

1. `python tools/demo_path.py`  
2. `evidence_bundle/INDEX.json` + `final_gate.json`  
3. `fusion_examples.json` (ghost/bypass/nominal)  
4. `audit_tamper.json`, `nocount_ai_block.json`, `replay.json`  
5. `vpm_evidence/VER-SIM-ADV-001.json`, `VER-AUD-EXP-001.json`, `VER-NOCOUNT-001.json`  
6. `FINAL_PERFORMANCE_BENCHMARK.md` (with eng-bench disclaimer)

---

# F. AUTHORITATIVE METRICS (refresh after rebuild)

Read from JSON after `build_evidence_bundle.py` on the demo machine.  
**Current verified chain (UTC 2026-08-08T21:19:19Z)** — matches `FINAL_PERFORMANCE_BENCHMARK.json` / STATUS Rev F:

- Fusion p50 / p95 / p99 **3.7337 / 3.9391 / 4.1620 ms** (N=80, warmup=5) — **software bench only**  
- E2E p50 / p95 / p99 **9.5804 / 9.7975 / 10.0887 ms** (N=40) — **software bench only**  
- pytest **57** · VPM **55** · gate **PASS** · p95_match **true**  
- NFR-001 physical IR→FUS: **NOT_RUN / HW REQUIRED**

These ms values are **not** physical sensor latency, OR-deployed latency, or validated NFR-001.  
**Host variance is expected** (older runs on the same codebase showed e.g. fusion p95 ≈ 5.34 ms or ≈ 9.02 ms). If you rebuild evidence, **trust the new JSON**, not memorized numbers.
