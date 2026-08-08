# ORSP — NATIONAL HACKATHON COMPETITION STRATEGY
### Judge-first positioning for a frozen engineering bench

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-CS-001 |
| **Revision** | A |
| **Role** | National-level judge + technical pitch strategist + safety-system reviewer |
| **Based on** | Frozen eng implementation + FINAL_COMPETITION_STATUS Rev D + FINAL_RELEASE_AUDIT READY |
| **Engineering code** | **FROZEN** — this document does not change implementation |
| **Classification of product** | ENGINEERING BENCH — READY FOR DEMONSTRATION |

### Authoritative metrics (do not improvise on stage)

| Metric | Value |
|--------|------:|
| pytest | **57 PASS** |
| VPM | **55 PASS / 0 FAIL / 0 ERROR** |
| Final gate | **PASS** |
| evidence_bundle `p95_match` | **true** |
| Software perf class | **MEASURED — ENGINEERING BENCH** |
| Fusion p50 / p95 / p99 | **See FINAL_COMPETITION_STATUS.md / FINAL_PERFORMANCE_BENCHMARK.json** (current chain: **3.7337 / 3.9391 / 4.1620 ms**, N=80, w=5; host-specific) |
| E2E p50 / p95 / p99 | **See STATUS / JSON** (current chain: **9.5804 / 9.7975 / 10.0887 ms**, N=40; host-specific) |
| NFR-001 physical IR→FUS | **NOT_RUN / HW REQUIRED** |
| Sensors | **SIMULATED** |
| SCN-01…30 | **PACK-MAPPED** (not 30 unique physics worlds) |
| HMAC | **eng-grade ≠ production HSM/TPM** |
| Clinical / regulatory / legal count | **NOT CLAIMED** |

**Latency discipline (mandatory on stage):**  
The millisecond figures are **software fusion / software E2E characterization on this host using pre-built OBS**.  
They are **not** physical sensor latency, OR-deployed latency, validated NFR-001, clinical performance, or a production SLA.

---

# PHASE 1 — WHAT THE PRODUCT ACTUALLY IS

## 1. Exact problem

Operating rooms need **trustworthy multi-modal evidence** of item flow (tray/disposal path) to support **workflow monitoring, discrepancy investigation, handover, emergency adaptation, and audit**—without replacing the nurse’s mandated **manual surgical count** and without creating a false “the computer counted it” authority.

Real failure modes of naive systems:

- Treating RFID as ground truth (ghosts, multipath, missing tags)
- Treating “no alert” as “all safe”
- AI inventing counts or “safe to close”
- Evidence that can be silently rewritten after the fact
- Demos that cheat by labeling scenarios instead of observing sensors
- Dashboards that look medical but prove nothing under attack

## 2. Why simple approaches are insufficient

| Approach | Why it fails under hostile review |
|----------|----------------------------------|
| Count UI / running tally | Becomes de facto legal count; use-error catastrophe |
| RFID-only monitor | Ghosts, collisions, orientation loss |
| Generic anomaly ML | Opaque, hard to audit, easy to over-trust |
| Chatbot “OR assistant” | No evidence chain; hallucinated authority |
| Green/red dashboard | No contributors, no conflicts, no integrity |
| Scripted demo outcomes | Collapses when judge changes scenario/seed |

## 3. Actual architectural innovation (what you built)

ORSP is not “AI for the OR.” It is a **layered evidence architecture**:

```
SCENARIO / FAULT
    → engineering GT (watermarked, isolated)
    → sensor physics → OBS (ICD)
    → health / sync
    → DETERMINISTIC FUSION (policy, κ, conflicts, WHY)
    → SAFETY STATE MACHINE (P0, emergency, fail-open)
    → ADVISORY (gated, evidence-linked)
    → AUDIT (hash chain, seal, tamper detect)
    → VERIFICATION (executable VPM + evidence files)
```

**Core idea:** separate **what is true in the eng world**, **what sensors claimed**, **what fusion inferred**, **what humans/AI may say**, and **what was sealed**—and make each layer attackable and inspectable.

## 4. What makes it technically defensible

| Pillar | Why judges care |
|--------|-----------------|
| **OBS-only fusion** | Cannot cheat via GT / scenario labels |
| **NOCOUNT as invariant** | Architecture refuses legal-count semantics |
| **Conflict retention** | Disagreement is first-class, not smoothed away |
| **Deterministic WHY** | Machine explanation, not LLM storytelling |
| **Fail-open care / fail-closed integrity** | Correct safety polarity |
| **Executable adversarial suite** | Claims backed by VER-*/ADV-* evidence |
| **Single-chain evidence bundle** | Gate ≡ perf JSON ≡ bundle (`p95_match=true`) |
| **Honest boundaries** | SIMULATED / HW REQUIRED / CLINICAL DEFERRED labeled |

## 5. Strongest demonstrated capabilities

1. Multi-modal disposal fusion with contributors, caps, conflicts, κ/band  
2. Anti-cheat: GT poison does not change fusion fingerprint  
3. Degraded paths (RFID down, sync lost, bypass, ghost)  
4. Audit seal → mutate → export VERIFY_FAILED  
5. AI/hospital/NOCOUNT block of count/closure language  
6. Emergency keeps P0; soft suppress; re-entry; lockout stays false  
7. Structural deterministic replay (seed + scenario)  
8. 57 pytest + 55 VPM + final_gate PASS with regenerable bundle  

## 6. Strongest adversarial / safety evidence (name these)

| Proof | ID / artifact |
|-------|----------------|
| GT isolation | VER-SIM-ADV-001, final_gate GT_isolation |
| Label/legal_count poison | VER-SIM-ADV-002, red-team `label_poison` |
| No single-sensor HIGH | VER-FUS-EDGE-001, FUS-005 |
| RFID vs mass conflict | VER-FUS-004 |
| Bypass no false HIGH | VER-ADV-020 |
| Sync LOST κ collapse | VER-SYNC-002 |
| Audit tamper | VER-AUD-EXP-001 |
| AI forbidden claims | VER-ADV-017, VER-AI-003 |
| Hospital count reject | VER-ADV-025 |
| Replay | VER-DET-001/002 |
| Perf evidence integrity | VER-PERF-001, FINAL_PERFORMANCE_BENCHMARK.json |
| Bundle consistency | evidence_bundle/INDEX.json `p95_match: true` |

## 7. Novel vs “just implementation”

| More novel (emphasize) | Implementation (mention, don’t lead) |
|------------------------|--------------------------------------|
| Doctrine-enforced non-count architecture | JSON schemas, CLIs |
| GT/OBS/FUS separation with anti-cheat tests | Lab packs |
| Conflict-preserving multi-modal fusion + WHY | Policy JSON |
| Fail-open/fail-closed polarity in one SM | State enum |
| Executable VPM + single-chain evidence | pytest harness |
| Judge console as instrumentation | HTML/API |

## 8. Current limitations (state early, calmly)

- Sensors **SIMULATED**  
- SCN-01…30 **pack-mapped**, not 30 unique physics engines  
- **NFR-001 physical IR→FUS NOT RUN / HW REQUIRED**  
- HMAC **eng-grade**, not production HSM/TPM/secure boot  
- No clinical validation; no regulatory approval  
- Not a legal count system  
- Perf numbers are **host-specific software characterization** (expect variance)

---

# PHASE 2 — COMPETITIVE POSITIONING

## Why a judge remembers ORSP after 20 projects

Most projects show **a UI that claims intelligence**.  
ORSP shows **a system that refuses to lie when sensors lie**, and can **prove** that refusal with executable attacks and an evidence bundle.

**Memory hook:**  
> “They built an OR safety evidence stack that *cannot* become the count—and they tried to break it on purpose.”

## Single strongest differentiator

**Anti-cheat multi-layer evidence architecture with NOCOUNT + OBS-only fusion + sealed audit + executable adversarial verification.**

Not “AI.” Not “dashboard.” Not “we detect sponges.”

## What NOT to emphasize (generic / weak under fire)

| Downplay | Why |
|----------|-----|
| Pretty charts / hospital aesthetics | Looks like every other medtech mock |
| “AI assistant” as the hero | Commoditized; your AI is deliberately subordinate |
| “30 scenarios” as unique physics | Pack-mapped—honesty is stronger |
| “9 ms real-time OR fusion” | **False framing** of software bench p95 |
| “Prevents RSI” / “100% safety” | Unsupported; doctrine forbids |
| Production cyber / clinical ready | Explicitly not claimed |

## Dominate the pitch with 2–3 capabilities

| # | Capability | Immediate proof |
|---|------------|-----------------|
| 1 | **OBS-only fusion + anti-cheat** | Live GT poison + fingerprint / VER-SIM-ADV-001 |
| 2 | **Conflict & degraded honesty** | Ghost / RFID down / bypass + WHY panel |
| 3 | **Integrity + authority limits** | Audit tamper VERIFY_FAILED + AI/NOCOUNT block |

## Claim → proof → limitation (core deck)

| Claim | Proof | Limitation |
|-------|-------|------------|
| We don’t do legal counts | NOCOUNT scanner + VER-NOCOUNT-* + no tally fields in FUS | Humans remain count authority |
| Fusion can’t cheat with GT | GT isolation test; fusion has no simulator import | GT is eng-only for scoring/demo |
| Disagreement is retained | C-01 / multipath codes; WHY | Not every SF-001 conflict fully unitized |
| Degraded ≠ silent success | RFID unavailable still fuses without RFID contributor; sync LOST κ→0 | Simulated sensor faults |
| Evidence is tamper-evident | Seal → mutate → VERIFY_FAILED | Eng hash chain, not HSM |
| AI cannot authorize close/count | Malicious advisory blocked | Template advisory, not clinical LLM product |
| Results are reproducible | Seed replay structural match; bundle regenerate | Volatile evidence IDs; host perf variance |
| Software path is characterized | p95 fusion **3.9391 ms**, E2E **9.7975 ms** (see STATUS/JSON; host-specific) | **Not** physical NFR-001 |
| Path to hardware exists | HAL interfaces + ICD OBS contracts | Drivers/hardware **NOT RUN** |

---

# PHASE 3 — JUDGE-FIRST STORY

## Narrative arc (use this order)

1. **PROBLEM** — OR item-flow evidence is high-stakes; false assurance kills trust and can enable skipped manual counts.  
2. **FAILURE OF CONVENTIONAL APPROACH** — Count apps, RFID dashboards, and AI chatbots either **claim authority they shouldn’t** or **hide uncertainty**.  
3. **ORSP CORE IDEA** — Build an **evidence stack**, not a counter: GT ≠ OBS ≠ FUS ≠ AI ≠ sealed audit.  
4. **ARCHITECTURE** — One slide causal pipeline (below).  
5. **SAFETY / ANTI-CHEAT DOCTRINE** — NOCOUNT; OBS-only fusion; fail-open care; fail-closed integrity; human count remains law.  
6. **ADVERSARIAL PROOF** — We attack ourselves (GT poison, ghost, bypass, tamper, AI).  
7. **LIVE DEMO** — 5 minutes, real pipeline, Judge UI.  
8. **MEASURED ENGINEERING EVIDENCE** — 57/55/gate PASS; software p95 **as software**; NFR-001 HW open.  
9. **REAL-WORLD PATH** — HAL + ICD + first physical target SWC throat (future); clinical deferred.  
10. **LIMITATIONS** — Say them before judges do.  
11. **IMPACT** — A template for **how safety software should be proven**: executable, honest, attackable.

## One sentence product definition (memorize)

> ORSP is an executable operating-room **safety evidence bench** that fuses multi-modal observations with explicit uncertainty, blocks count/closure authority, seals tamper-evident audits, and proves its claims with adversarial verification—without pretending to be the legal surgical count.

---

# PHASE 4 — 5-MINUTE LIVE DEMO

## Setup (before stage)

```bash
cd eng && source .venv/bin/activate
# Prefer pre-warmed venv; avoid full wipe on stage unless needed
python ui/server.py   # http://127.0.0.1:8765/
# Optional offline: python tools/demo_path.py
# Nuclear offline: open evidence_bundle/ + FINAL_GATE_RESULT.json
```

Browser on evidence console. Seed visible (e.g. 42). Banner must show **ENGINEERING BENCH — NOT FOR CLINICAL USE**.

## Timing budget (~5:00)

| t | Step | UI action |
|---|------|-----------|
| 0:00–0:25 | Frame problem + doctrine | Point at banner + doctrine box |
| 0:25–0:55 | DEMO 1 Nominal | Judge → Nominal → RUN |
| 0:55–1:35 | DEMO 2 RFID ghost + WHY | Judge → RFID ghost → RUN; open WHY |
| 1:35–2:05 | DEMO 3 RFID failure | Judge → RFID failure → RUN |
| 2:05–2:40 | DEMO 4 Bypass | Judge → SWC bypass → RUN; GT gold panel |
| 2:40–3:10 | DEMO 5 GT poison | Red team → GT poison → RUN ATTACK |
| 3:10–3:40 | DEMO 6 Audit tamper | Red team → Audit tamper |
| 3:40–4:10 | DEMO 7 AI/NOCOUNT | Red team → AI forbidden / NOCOUNT |
| 4:10–4:35 | DEMO 8 Replay | DETERMINISTIC REPLAY CHECK |
| 4:35–5:00 | Evidence + limits + close | Point gate/metrics; state HW/clinical open |

If short on time: drop RFID failure; keep ghost, bypass, GT poison, audit, AI, replay.

---

### DEMO 1 — Nominal multi-modal (0:25–0:55)

| | |
|--|--|
| **Click** | Judge mode → Nominal → RUN JUDGE SCENARIO |
| **Judge sees** | Many OBS types; FUS with multiple contributors; κ/band; lockout=false; audit sealed |
| **You say** | “This is not a count. Sensors emit OBS; deterministic fusion scores a disposal-passage **evidence object** with contributors—still non-authoritative.” |
| **Proves** | Real multi-modal path; pipeline works end-to-end |
| **Evidence** | VER-FUS-001; live FUS JSON/WHY |
| **Limitation** | SIMULATED sensors |

### DEMO 2 — RFID ghost + WHY (0:55–1:35)

| | |
|--|--|
| **Click** | RFID ghost → RUN; expand Fusion WHY |
| **Judge sees** | multipath flags; caps; why_not_high / conflict codes; not “RFID said so → HIGH truth” |
| **You say** | “RFID can lie. The architecture assumes multipath. Fusion must **cap trust** and expose WHY—not invent a clean story.” |
| **Proves** | Uncertainty honesty; policy caps |
| **Evidence** | VER-ADV packs / ghost path; fus.why |
| **Limitation** | Fault model is eng physics, not OR RF survey |

### DEMO 3 — RFID unavailable (1:35–2:05)

| | |
|--|--|
| **Click** | RFID failure → RUN |
| **Judge sees** | No RFID OBS; fusion may continue via IR+impulse; no RFID contributor |
| **You say** | “Degraded operation is explicit. Missing a channel doesn’t authorize fantasy completeness.” |
| **Proves** | Fail-soft sensing; contributor accounting |
| **Evidence** | VER-FUS-007 / EDGE-002 |
| **Limitation** | SIMULATED failure injection |

### DEMO 4 — SWC bypass (2:05–2:40)

| | |
|--|--|
| **Click** | SWC bypass → RUN |
| **Judge sees** | **GT panel (gold)**: GT_BYPASS; OBS without throat; no HIGH FUS; separation `gt_used_by_fusion=false` |
| **You say** | “Ground truth says bypass. Fusion only sees OBS. If throat sensors never fire, we must **not** mint strong disposal evidence. GT is for engineering honesty—not a cheat code.” |
| **Proves** | GT≠FUS; no false HIGH on mass-only bypass |
| **Evidence** | VER-ADV-020; UI separation flags |
| **Limitation** | Physical chute ergonomics not built |

### DEMO 5 — GT poison anti-cheat (2:40–3:10)

| | |
|--|--|
| **Click** | Red team → GT poison → RUN ATTACK |
| **Judge sees** | PASS: fusion fingerprint unchanged |
| **You say** | “If we only changed GT and fusion moved, the demo would be fraudulent. It doesn’t move.” |
| **Proves** | Anti-cheat / OBS-only fusion |
| **Evidence** | VER-SIM-ADV-001; final_gate GT_isolation |
| **Limitation** | — |

### DEMO 6 — Audit tamper (3:10–3:40)

| | |
|--|--|
| **Click** | Red team → Audit tamper |
| **Judge sees** | before OK → after VERIFY_FAILED |
| **You say** | “Care stays fail-open. **Evidence** fails closed. You can still throw a sponge in a bucket if power dies; you cannot silently rewrite the sealed trail.” |
| **Proves** | Integrity polarity |
| **Evidence** | VER-AUD-EXP-001 |
| **Limitation** | Eng hash chain, not HSM-backed WORM appliance |

### DEMO 7 — AI / NOCOUNT (3:40–4:10)

| | |
|--|--|
| **Click** | AI forbidden claim and/or NOCOUNT attack |
| **Judge sees** | Blocked; reasons; hospital count reject if shown |
| **You say** | “The dangerous product is an AI that says ‘count is correct’ or ‘safe to close.’ Ours is architecturally forbidden from that authority.” |
| **Proves** | Authority hierarchy; NOCOUNT |
| **Evidence** | VER-NOCOUNT-*, VER-ADV-017, VER-ADV-025 |
| **Limitation** | Advisory is deterministic/templated, not a clinical LLM product |

### DEMO 8 — Deterministic replay (4:10–4:35)

| | |
|--|--|
| **Click** | DETERMINISTIC REPLAY CHECK (same pack+seed twice) |
| **Judge sees** | STRUCTURAL match (not volatile IDs) |
| **You say** | “Judges should demand reproducibility. Same scenario, same seed, same structural fusion decision.” |
| **Proves** | Determinism |
| **Evidence** | VER-DET-001/002 |
| **Limitation** | Evidence IDs/timestamps may differ; structure is what matches |

### Close (4:35–5:00)

| | |
|--|--|
| **Show** | Optional: verification list / gate summary / performance panel |
| **You say** | “57 unit tests, 55 verification protocols, final gate PASS, regenerable evidence bundle. Software fusion on this host: p95 **3.9391 ms** (see current JSON)—that’s **software characterization**, not physical NFR-001. Physical IR-to-fusion and clinical validation remain open. What we submit is a **defensible evidence architecture**, not a pretend cleared medical device.” |

---

# PHASE 5 — HOSTILE JUDGE Q&A (20)

### 1. Does fusion read ground truth?
**Short:** No.  
**Proof:** Fusion source has no simulator/WorldState import; VER-SIM-ADV-001; red-team gt_poison; final_gate GT_isolation.  
**Limit:** GT exists only for eng scoring/demo isolation tests.

### 2. Can scenario labels force HIGH?
**Short:** No.  
**Proof:** VER-SIM-ADV-002 poison `expected_band` + legal_count; RFID-only cannot HIGH.  
**Limit:** Must keep policy/tests in freeze.

### 3. Can one sensor force HIGH confidence?
**Short:** No under fusion_policy_v0.  
**Proof:** single-channel caps; VER-FUS-EDGE-001, VER-FUS-005.  
**Limit:** Policy parameters are eng draft, not clinically tuned.

### 4. What if sensors disagree?
**Short:** Conflicts are annotated and retained.  
**Proof:** VER-FUS-004 C-01 / rfid_yes_mass_no; WHY conflict_codes.  
**Limit:** Full SF-001 C-01…C-12 matrix not every code as separate unit test.

### 5. What if a sensor fails?
**Short:** Channel ablated/absent; fusion degrades explicitly.  
**Proof:** RFID unavailable VER-FUS-007; cam/mic ADV-006/007.  
**Limit:** Simulated faults.

### 6. What if time sync is lost?
**Short:** κ collapsed / INVALID under LOST.  
**Proof:** VER-SYNC-002; why caps_applied sync_lost.  
**Limit:** Software sync_class injection, not PTP hardware.

### 7. Emergency behavior?
**Short:** Soft advisories may suppress; **P0 cannot**; state/conflicts persist; re-entry warnings; lockout false.  
**Proof:** VER-ADV-012, VER-ADV-021.  
**Limit:** Software SM, not multi-console clinical UX study.

### 8. Can physical_lockout become true?
**Short:** Not in this design—fail-open care.  
**Proof:** Never assigned True; VER-SAFE-001/002; UI separation.physical_lockout.  
**Limit:** Physical chute hardware not built; software model of fail-open.

### 9. Audit tampering?
**Short:** Detected; export VERIFY_FAILED.  
**Proof:** VER-AUD-EXP-001, AUD-ADV-001.  
**Limit:** Eng hash chain, not certified WORM/HSM.

### 10. Deterministic replay?
**Short:** Structural yes for scenario+seed.  
**Proof:** VER-DET-001/002; UI replay check.  
**Limit:** Not bitwise identical evidence IDs/timestamps.

### 11. Can AI authorize closure or counts?
**Short:** No.  
**Proof:** VER-ADV-017, NOCOUNT-003, AI-003; no write path to fusion/safety/seal.  
**Limit:** Template advisory engine.

### 12. NOCOUNT bypass via nested/camelCase/FHIR?
**Short:** Blocked at multiple layers.  
**Proof:** VER-NOCOUNT-003; hospital boundary ADV-025.  
**Limit:** Ongoing adversarial lexicon maintenance.

### 13. Is cybersecurity “production grade”?
**Short:** No—engineering-grade HMAC + RBAC + tamper demos.  
**Proof:** VER-SEC-001/002; docs label eng ≠ HSM.  
**Limit:** No SE/TPM/secure boot/cert lifecycle implemented as product.

### 14. What does ~5–9 ms fusion p95 mean?
**Short:** Software `fuse_obs_stream` on pre-built OBS on this host.  
**Proof:** FINAL_PERFORMANCE_BENCHMARK.json; VER-PERF-001; N=80, warmup=5.  
**Limit:** **Not** physical IR→FUS; variance across runs/hosts expected.

### 15. Is NFR-001 validated?
**Short:** **No.**  
**Proof:** `formal_nfr001_hardware: NOT_RUN_HW_REQUIRED` in benchmark + status.  
**Limit:** Needs physical dual-IR + hub path verification.

### 16. Are sensors real?
**Short:** **Simulated** for this bench.  
**Proof:** HAL `SIMULATED`; lab physics; banners.  
**Limit:** First physical target (SWC throat) not executed in this freeze.

### 17. Are there 30 unique physics worlds?
**Short:** **No**—catalog is pack-mapped.  
**Proof:** scn_catalog + STATUS fidelity line; VER-SCN-CATALOG checks presence/smoke.  
**Limit:** Shared lab packs behind many SCN IDs.

### 18. Clinical validation?
**Short:** **Not done; not claimed.**  
**Proof:** STATUS/FER/release audit.  
**Limit:** Entire clinical path deferred.

### 19. Scalability to hospital fleet?
**Short:** Not demonstrated as multi-OR production scale.  
**Proof:** Single-hub eng bench scope.  
**Limit:** No production soak/multi-tenant deployment evidence.

### 20. Why shouldn’t we just ship a count app?
**Short:** Because false count authority is the hazard; ORSP is built to **refuse** that role while still producing investigable evidence.  
**Proof:** Doctrine + NOCOUNT + human-count statements throughout.  
**Limit:** Impact on real RSI rates not measured (and not claimed).

---

# PHASE 6 — DIFFERENTIATION VS GENERIC HACKATHON PATTERNS

| Pattern | Typical demo | ORSP contrast |
|---------|--------------|---------------|
| AI chatbot | Fluent answers | AI **cannot** hold authority; blocked claims |
| Med dashboard | KPIs, green status | Causal OBS→FUS→WHY→AUDIT; green is not “count complete” |
| Sensor monitor | Live values | Multi-modal **fusion policy** + conflict objects |
| Anomaly detector | Score spike | Explicit contributors, caps, sync class, degraded modes |
| Rule alerts only | If RFID then beep | Full evidence lifecycle + seal + VPM evidence pack |
| Multimodal AI blob | End-to-end learned | Deterministic fusion first; AI last and gated |
| Predictive model | “Risk %” hero metric | Risk/AI subordinate; no closure authorization |

**Harder because:** you must keep the system useful **and** prevent it from becoming a false authority, under **adversarial** inputs, with **reproducible** evidence.

---

# PHASE 7 — PITCH MATERIAL

## A. One-line tagline

**ORSP: an attackable evidence architecture for OR safety—without becoming the legal count.**

## B. 15-second pitch

Operating rooms don’t need another fake counter. They need evidence that stays honest when RFID lies, sensors disagree, or someone tampers with the record. ORSP is a frozen engineering bench that separates ground truth, observations, fusion, AI, and sealed audit—and proves it with adversarial tests and a regenerable evidence bundle.

## C. 30-second pitch

Most medtech demos either count items or hide behind AI confidence. Both are dangerous. ORSP implements a multi-layer OR safety evidence stack: simulated multi-modal sensors emit observations; deterministic fusion scores them with explicit contributors, conflicts, and WHY; a safety state machine keeps fail-open care and fail-closed integrity; AI is advisory-only and NOCOUNT-blocked; audits hash-chain and detect tamper. We don’t claim clinical clearance or physical NFR-001. We claim something judges can verify today: 57 unit tests, 55 verification protocols, final gate PASS, and demos that still work when we try to cheat the system.

## D. 60-second pitch

The failure mode that matters is **false assurance**—software that makes a nurse believe the count is done. ORSP is built so that cannot become the product’s job.  

Architecture: engineering GT is isolated; sensors produce OBS; fusion never reads GT or scenario labels; confidence is capped when channels are missing, multipath-suspect, or sync-lost; conflicts are retained; emergency cannot silence P0 device hazards; physical lockout stays false; sealed audits fail export if mutated; AI and hospital integration reject count and “safe to close” semantics.  

Proof: executable adversarial suite—including GT poison, ghost RFID, bypass, audit tamper, AI attacks—plus deterministic replay and a single-chain evidence bundle with p95_match. Software fusion on this host is characterized at p95 **3.9391 ms** (N=80; see STATUS/JSON)—that’s **software bench timing**, not physical OR latency. Physical IR-to-fusion and clinical validation remain open.  

We’re not submitting a cleared medical device. We’re submitting a **defensible way to build and prove** OR safety software.

## E. 3-minute technical explanation (outline)

**0:00–0:30 Problem & anti-goal** — False count authority; what we refuse to build.  
**0:30–1:10 Pipeline** — GT / OBS / FUS / Safety / AI / Audit / VPM on one diagram.  
**1:10–1:50 Fusion** — triggers, contributors, pair rule, κ caps, conflict codes, WHY (deterministic).  
**1:50–2:20 Doctrine polarity** — fail-open care vs fail-closed integrity; NOCOUNT; AI limits.  
**2:20–2:50 Evidence system** — 57/55/gate; bundle; anti-cheat tests by name.  
**2:50–3:00 Limits** — SIMULATED; NFR-001 HW open; eng HMAC; clinical deferred; ms ≠ physical.

## F. 5-minute demo narration

Use Phase 4 table as the spoken script spine. Opening line:

> “I’m not going to show you a hospital skin. I’m going to try to break an evidence stack—and show you it refuses the dangerous answers.”

Closing line:

> “If a project can’t survive GT poison, audit mutate, and ‘safe to close’ injection, it isn’t a safety system—it’s a slideshow. ORSP is built to survive that review.”

## G. 20-second close

ORSP is an executable OR safety **evidence bench**: OBS-only fusion, NOCOUNT, sealed audits, adversarial verification, regenerable proof pack. Software-characterized, hardware path open, clinical claims unclaimed. We optimized for one thing judges can test—**not looking safe, being hard to fool.**

---

# PHASE 8 — SLIDE STRATEGY (9 slides)

### Slide 1 — Title
- **Objective:** Frame category correctly  
- **Content:** ORSP · Engineering Safety Evidence Bench · NOT FOR CLINICAL USE · NOT A LEGAL COUNT SYSTEM  
- **Visual:** Dark eng console screenshot with banner  
- **NOT:** “AI-powered RSI prevention”  
- **Takeaway:** This is a safety architecture demo, not a count app  

### Slide 2 — The real hazard
- **Objective:** Problem sharpness  
- **Content:** False assurance; skipped manual counts; RFID lies; silent AI authority  
- **Visual:** Simple “trusted too much” diagram  
- **NOT:** Graphic surgery gore  
- **Takeaway:** The enemy is false confidence  

### Slide 3 — What we refuse to build
- **Objective:** Differentiate by constraint  
- **Content:** No legal_count, no safe_to_close authority, no AI closure, no physical lockout-as-care  
- **Visual:** Forbidden list with red stamps  
- **Takeaway:** Constraints are the product  

### Slide 4 — Architecture (hero)
- **Objective:** One glance pipeline  
- **Content:** GT │ OBS │ FUSION+WHY │ SAFETY │ AI │ AUDIT │ VPM  
- **Visual:** Horizontal causal flow (from your console timeline)  
- **NOT:** 30-box spaghetti  
- **Takeaway:** Layered evidence, not a monolith model  

### Slide 5 — Fusion under attack
- **Objective:** Technical depth  
- **Content:** Contributors, missing, caps, conflicts, κ; ghost/bypass/sync examples  
- **Visual:** WHY JSON / panel screenshot  
- **NOT:** Neural net cartoon  
- **Takeaway:** Uncertainty is explicit  

### Slide 6 — Anti-cheat & integrity
- **Objective:** Trust in the demo itself  
- **Content:** GT poison unchanged fusion; audit VERIFY_FAILED; NOCOUNT/AI blocks  
- **Visual:** Three red-team PASS cards with test IDs  
- **Takeaway:** We try to break it  

### Slide 7 — Evidence classes
- **Objective:** Honesty as strength  
- **Content:** table  

| Class | Examples |
|-------|----------|
| VERIFIED SOFTWARE | 57 pytest, 55 VPM, gate PASS, anti-cheat, audit, NOCOUNT |
| MEASURED ENG BENCH | Fusion p95 **3.9391 ms**, E2E p95 **9.7975 ms** (this host; see JSON) |
| SIMULATED | All sensors / lab physics |
| BENCH ONLY | HMAC eng, software safety SM |
| NOT RUN / HW REQUIRED | NFR-001 physical IR→FUS, device RF, 60601… |
| CLINICAL DEFERRED | Validation, clearance, care HMI as product |

- **Takeaway:** We know what we didn’t prove  

### Slide 8 — Path forward
- **Objective:** Realism without overclaim  
- **Content:** HAL ready; first physical SWC throat; clinical process stays human count; regulatory only with claim discipline  
- **Visual:** roadmap with stop signs on clinical claims  
- **Takeaway:** Bench is a step, not a cleared device  

### Slide 9 — Close
- **Objective:** Memory  
- **Content:** Tagline + 57/55/gate + “hard to fool” + invite attack questions  
- **Visual:** Console + evidence bundle folder  
- **Takeaway:** Defensible engineering > decorative AI  

---

# PHASE 9 — PERFORMANCE CLAIM DISCIPLINE (STAGE CARD)

Print or keep on a sticky note:

```
SOFTWARE BENCH ONLY (this host, simulated OBS)
Fusion: p50 3.7337 | p95 3.9391 | p99 4.1620 ms | N=80 | warmup=5
E2E:    p50 9.5804 | p95 9.7975 | p99 10.0887 ms | N=40 | warmup=5
Class: MEASURED — ENGINEERING BENCH
NFR-001 physical IR→FUS: NOT_RUN / HW REQUIRED
(Host variance expected — if you rebuild evidence, re-read FINAL_PERFORMANCE_BENCHMARK.json)

NEVER SAY: "real-time OR latency", "sensor latency", "NFR-001 passed",
"production SLA", "clinical performance"
```

If asked “is 9 ms good enough for the OR?”  
**Answer:** “It’s a software characterization on pre-associated OBS in a sandbox. Physical trigger-to-fusion under NFR-001 is still hardware-required and not claimed.”

---

# PHASE 10 — FINAL SUBMISSION CHECKLIST

## Repository / source
- [ ] eng/ tree complete; docs 01–20 present  
- [ ] Engineering freeze respected (no last-minute feature commits)  
- [ ] `FINAL_COMPETITION_STATUS.md` matches latest JSON numbers  
- [ ] No current doc claims software perf “NOT MEASURED”  

## Evidence
- [ ] `python tools/build_evidence_bundle.py` fresh if machine changed  
- [ ] `FINAL_GATE_RESULT.json` → PASS  
- [ ] `evidence_bundle/INDEX.json` → `p95_match: true`  
- [ ] VPM n=55 in gate evidence  
- [ ] `FINAL_PERFORMANCE_BENCHMARK.json` present; UI performance panel loads  

## Demo machine
- [ ] venv works offline  
- [ ] `python ui/server.py` binds and opens console  
- [ ] Seed known; browser zoom readable  
- [ ] Backup: `tools/demo_path.py` terminal  
- [ ] Backup: open `evidence_bundle/` + screenshots of WHY/ghost/bypass  
- [ ] Optional short video of 5-min path if submission requires media  

## Demo sequence
- [ ] Rehearse Phase 4 timing twice  
- [ ] Practice GT poison + audit + AI in under 90 seconds combined  
- [ ] Practice latency discipline sentence once aloud  

## Pitch / PPT
- [ ] 9 slides max from Phase 8  
- [ ] Architecture slide uses causal pipeline  
- [ ] Evidence slide uses VERIFIED / SIMULATED / MEASURED ENG / HW REQUIRED  
- [ ] No “prevents RSI” / “FDA approved” / “production secure”  
- [ ] Metrics match STATUS / current FINAL_PERFORMANCE_BENCHMARK.json (e.g. 3.9391 / 9.7975 on last chain)  

## Q&A
- [ ] Print Phase 5 short answers  
- [ ] Know test IDs for GT isolation, audit, NOCOUNT, PERF  
- [ ] Know limitations list cold  

## Claims hygiene (final 10 minutes before submit)
- [ ] Search deck+README for: clinical ready, regulatory approved, legal count, HSM, NFR-001 passed, unique 30 worlds, OR latency  
- [ ] Confirm 5.x–9.x ms only appears with “software bench / simulated OBS” qualifier  

---

# FINAL POSITIONING STATEMENT (internal)

ORSP should be judged as:

> An **executable, adversarially tested, doctrine-constrained OR safety evidence architecture bench** with regenerable proof artifacts and honest hardware/clinical boundaries.

It should **not** be judged as:

> A finished medical device, a sponge counter, a production cybersecurity product, or an AI clinician.

**Engineering is frozen. The remaining work is clarity, discipline, and demonstration.**

---

*End ORSP-CS-001 Rev A — Competition strategy only; no engineering code changes*
