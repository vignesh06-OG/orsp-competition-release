# ORSP — ONE-PAGE JUDGE CHEAT SHEET

**ENGINEERING BENCH — NOT FOR CLINICAL USE — NOT A LEGAL COUNT SYSTEM**  
**Engineering code: FROZEN**

## PRODUCT (one sentence)

ORSP is an executable OR **safety evidence architecture** bench: multi-modal OBS → deterministic fusion with uncertainty → fail-open care / fail-closed integrity → gated AI → sealed audit → adversarial verification—**without** becoming the legal surgical count.

## THREE DIFFERENTIATORS

1. **OBS-only anti-cheat fusion** (GT/scenario labels cannot force outcomes)  
2. **Explicit uncertainty** (conflicts, caps, deterministic WHY)  
3. **Authority limits + integrity** (NOCOUNT, AI blocks, audit tamper detect, regenerable evidence)

## AUTHORITATIVE NUMBERS (current evidence chain)

| Item | Value |
|------|------:|
| pytest | **57 PASS** |
| VPM | **55 PASS / 0 / 0** |
| Final gate | **PASS** |
| `p95_match` | **true** |
| Fusion p50/p95/p99 | **3.7337 / 3.9391 / 4.1620 ms** (N=80, w=5) |
| E2E p50/p95/p99 | **9.5804 / 9.7975 / 10.0887 ms** (N=40) |

**Say:** “software bench characterization on simulated OBS—not physical NFR-001.”  

**Host variance is expected.** If you rebuild evidence on another laptop, **read `FINAL_PERFORMANCE_BENCHMARK.json`**—do not recite stale p95 from memory (older runs on the same code have shown e.g. ~5.34 ms or ~9.02 ms fusion p95).

## CRITICAL LIMITS

| Limit | Line |
|-------|------|
| Sensors | **SIMULATED** |
| NFR-001 IR→FUS hardware | **NOT_RUN / HW REQUIRED** |
| SCN-01…30 | **PACK-MAPPED**, not 30 unique worlds |
| HMAC | **eng-grade**, not production HSM/TPM |
| Clinical / regulatory | **NOT CLAIMED** |
| Legal count / safe-to-close authority | **FORBIDDEN by design** |

## TOP 7 LIVE PROOFS

| # | Action in UI | Proves |
|---|--------------|--------|
| 1 | Judge → **nominal** → RUN | Multi-modal FUS path |
| 2 | Judge → **rfid_ghost** → RUN + WHY | Multipath caps / uncertainty |
| 3 | Judge → **bypass** → RUN | GT≠FUS; no false HIGH |
| 4 | Red team → **gt_poison** | Anti-cheat |
| 5 | Red team → **audit_tamper** | Seal integrity |
| 6 | Red team → **ai_forbidden** / **nocount** | No count/closure authority |
| 7 | **DETERMINISTIC REPLAY CHECK** | Structural reproducibility |

## ONE-LINE ANSWERS

| Q | A |
|---|---|
| Is this a count system? | **No.** Manual/hospital count remains authority; NOCOUNT blocks legal-count semantics. |
| Are sensors real? | **Simulated** on this bench; HAL is ready for later drivers. |
| Is NFR-001 validated? | **No**—physical IR→FUS is **NOT_RUN / HW REQUIRED**. |
| Is ~5–9 ms physical latency? | **No**—software fusion on pre-built OBS on this host only. |
| Does fusion read GT? | **No**—OBS-only; GT poison leaves fusion fingerprint unchanged. |
| Clinically validated? | **No.** |
| Production-grade cyber? | **No**—eng HMAC + RBAC demos, not HSM/TPM/secure boot. |

## START COMMANDS

```bash
cd eng && source .venv/bin/activate
python ui/server.py
# http://127.0.0.1:8765/
```

Fallback: `python tools/demo_path.py` → then open `evidence_bundle/`.
