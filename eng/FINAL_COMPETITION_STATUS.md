# ORSP FINAL COMPETITION STATUS

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-FCS-001 |
| **Revision** | F (presenter metric refresh — docs only) |
| **Authoritative** | YES — prefer over older checkpoints and older p95 quotes |
| **Software** | orsp-eng-0.3.0 |
| **Policy** | fusion_policy_v0 |
| **Benchmark / gate timestamp (UTC)** | 2026-08-08T21:19:19Z |
| **Classification** | **ENGINEERING BENCH — READY FOR DEMONSTRATION** |
| **Engineering code** | **FROZEN** |

## Current verified numbers (this machine, this evidence chain)

| Metric | Value |
|--------|------:|
| pytest | **57 PASS** |
| VPM n / PASS | **55 / 55** |
| VPM FAIL / ERROR | **0 / 0** |
| Final gate | **PASS** |
| Bundle `p95_match` | **true** |
| Software perf class | **MEASURED — ENGINEERING BENCH** |
| Fusion p50 / p95 / p99 (ms) | **3.7337 / 3.9391 / 4.1620** (N=80, warmup=5) |
| E2E p50 / p95 / p99 (ms) | **9.5804 / 9.7975 / 10.0887** (N=40) |
| NFR-001 physical IR→FUS | **NOT_RUN / HW REQUIRED** |
| SCN-01…30 | **PACK-MAPPED** (not 30 unique physics worlds) |
| Sensors | **SIMULATED** |
| HMAC | **eng-grade ≠ production HSM/TPM** |
| Clinical / regulatory / legal count | **NOT CLAIMED** |

### Latency claim discipline

These millisecond figures are **software fusion / software E2E characterization** on this host using **pre-built simulated OBS**.  
They are **not** physical sensor latency, OR-deployed latency, validated NFR-001, clinical performance, or a production SLA.

**Host variance is expected.** Always cite numbers from the current `FINAL_PERFORMANCE_BENCHMARK.json` after your machine’s evidence rebuild—not from memory of an older run (e.g. prior runs on the same codebase showed fusion p95 ≈ 5.34 ms or ≈ 9.02 ms).

Source artifacts: `FINAL_PERFORMANCE_BENCHMARK.json`, `FINAL_GATE_RESULT.json`, `evidence_bundle/INDEX.json` (`p95_match=true`).

## Doctrine (immutable)

- Not a legal count system  
- AI non-authoritative  
- Fusion OBS-only / no GT  
- Fail-open care (`physical_lockout=false`)  
- Fail-closed audit integrity  
- NOT FOR CLINICAL USE  

## Reproduce (single chain)

```bash
cd eng && source .venv/bin/activate
rm -rf evidence_bundle /tmp/orsp_final_assurance /tmp/orsp_final_competition
pytest -q
python tools/build_evidence_bundle.py
# Confirm INDEX.json p95_match=true and gate PASS
python ui/server.py   # http://127.0.0.1:8765/
```

Presenter docs: `FINAL_JUDGE_QUICKSTART.md`, `FINAL_JUDGE_CHEATSHEET.md`, `FINAL_PITCH_CARD.md`, `FINAL_COMPETITION_GO_NO_GO.md`, `COMPETITION_STRATEGY.md`.
