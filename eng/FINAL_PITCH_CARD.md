# ORSP — FINAL PITCH CARD

**Metrics source:** `FINAL_COMPETITION_STATUS.md` / `FINAL_PERFORMANCE_BENCHMARK.json` on the demo machine.  
**Current verified chain (UTC 2026-08-08T21:19:19Z):** fusion p50/p95/p99 **3.7337 / 3.9391 / 4.1620 ms** (N=80, warmup=5); E2E p50/p95/p99 **9.5804 / 9.7975 / 10.0887 ms** (N=40); pytest **57**; VPM **55**; gate **PASS**; p95_match **true**.

**Latency discipline:** These ms values are **software bench characterization on simulated OBS**—not physical sensor, OR-deployed, or NFR-001 hardware latency. Host variance is expected; if you rebuild evidence, re-read the JSON.

---

## 15 seconds

Operating rooms don’t need another fake sponge counter. They need evidence that stays honest when RFID lies or someone tampers with the record. ORSP is an engineering safety bench that separates ground truth from observations, fuses with explicit uncertainty, blocks count and closure authority, and proves it with adversarial tests and a regenerable evidence pack.

## 30 seconds

Most demos either count items or hide behind AI confidence—both create false assurance. ORSP implements a layered evidence stack: simulated multi-modal sensors emit OBS; deterministic fusion scores them with contributors, conflicts, and WHY; safety stays fail-open for care and fail-closed for integrity; AI is advisory-only and NOCOUNT-blocked; audits hash-chain and fail export if mutated. We attack ourselves live—GT poison, RFID ghost, bypass, audit tamper, forbidden AI claims. We don’t claim clinical clearance or physical NFR-001. We claim something judges can re-run: 57 unit tests, 55 verification protocols, final gate PASS, evidence bundle consistency.

## 60 seconds

The hazard isn’t missing a dashboard—it’s software that makes people believe the count is done. ORSP is built so that cannot become the product’s job.  

Ground truth is isolated. Fusion consumes observations only—never GT, never scenario labels. Confidence is capped on single-channel, multipath, and sync-lost conditions. Conflicts are retained. Emergency cannot silence P0 hazards; physical lockout stays false. Sealed audits detect tampering. AI and hospital integration reject “safe to close” and legal-count payloads.  

Proof is executable: anti-cheat GT isolation, ghost and bypass with deterministic WHY, audit VERIFY_FAILED after mutate, AI/NOCOUNT blocks, structural replay, and a single-chain evidence bundle with p95_match. Software fusion on this host is characterized at p95 **3.9391 ms** (N=80, warmup=5) in the current benchmark JSON—that is **software bench timing on simulated OBS**, not physical OR latency. Physical IR-to-fusion remains hardware-required and unclaimed. Clinical validation is deferred.  

We’re submitting a defensible way to build and prove OR safety software—not a pretend cleared medical device.

## 20-second close

ORSP is an attackable OR safety evidence bench: OBS-only fusion, NOCOUNT, sealed audits, adversarial verification, regenerable proof. Software-characterized, hardware path open, clinical claims unclaimed. We optimized for one thing judges can test—**not looking safe, being hard to fool.**

---

## FORBIDDEN ON STAGE

```
real-time OR / physical / sensor latency as if = bench ms
NFR-001 passed/validated
clinical ready / FDA / regulatory approved
prevents RSI / 100% safe
production HSM / production-grade cyber
30 unique physics worlds
AI counted it / system says safe to close / legal count complete
```
