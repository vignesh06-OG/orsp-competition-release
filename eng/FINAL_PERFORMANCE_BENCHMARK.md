# FINAL PERFORMANCE BENCHMARK

**Label:** ENGINEERING BENCHMARK · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION GUARANTEE

**Classification:** MEASURED — ENGINEERING BENCH

Not a clinical performance claim. Not a regulatory claim. Not an OR-deployed device guarantee.

## Provenance

- **Date (UTC):** 2026-08-08T21:19:19Z
- **Software version:** `orsp-eng-0.3.0`
- **Fusion policy:** `fusion_policy_v0`
- **Git commit:** `unavailable`
- **Command:** `python tools/bench_performance.py`
- **Python:** `3.11.9`
- **OS:** `Windows 10 (AMD64)`
- **CPU:** `Intel64 Family 6 Model 183 Stepping 1, GenuineIntel`
- **Benchmark pass (eng validity+guards):** `True`
- **Formal NFR-001 hardware path:** `NOT_RUN_HW_REQUIRED`

## Methodology

- Timer: `time.perf_counter wall milliseconds`
- Warmup discarded per workload: **5**
- Percentiles: `linear_interpolation_sorted_samples`
- Stimuli: `orsp_simulator.lab.lab_emit real world physics → ICD OBS`
- Fusion: `orsp_fusion.engine.FusionEngine.fuse_obs_stream`
- Seed: **1**
- Cold single fusion sample (not in warm stats): **3.9305 ms**

### Excluded from stage timings

- UI/browser rendering
- physical IR/RFID hardware
- network stack to devices
- association window wait time (events pre-associated in OBS list)

## Results (milliseconds)

| Workload | Scenario | N | warmup | min | p50 | p95 | p99 | max | mean | stdev |
|----------|----------|--:|-------:|----:|----:|----:|----:|----:|-----:|------:|
| lab_emit_nominal | nominal | 40 | 5 | 5.1389 | 5.3178 | 5.4599 | 5.5078 | 5.5103 | 5.3112 | 0.0975 |
| fusion_nominal_stream | nominal | 80 | 5 | 3.6442 | 3.7337 | 3.9391 | 4.162 | 4.2 | 3.7659 | 0.1074 |
| fusion_rfid_ghost_stream | rfid_ghost | 40 | 5 | 3.9027 | 4.0449 | 4.233 | 4.4814 | 4.6131 | 4.0775 | 0.1273 |
| fusion_rapid_burst_stream | rapid_burst | 25 | 5 | 68.6679 | 70.4327 | 73.354 | 75.4743 | 76.0633 | 70.6734 | 1.5368 |
| safety_eval_after_fusion | — | 40 | 5 | 3.6499 | 3.7681 | 3.9641 | 4.0137 | 4.0242 | 3.7883 | 0.0863 |
| advisory_after_fusion | — | 40 | 5 | 3.71 | 3.8227 | 3.9859 | 4.1096 | 4.1855 | 3.8513 | 0.0938 |
| audit_append_seal_full_nominal | — | 20 | 5 | 3.9408 | 4.0988 | 4.2901 | 4.3097 | 4.3146 | 4.1141 | 0.1172 |
| e2e_lab_fusion_safety_advisory_audit | nominal | 40 | 5 | 9.3076 | 9.5804 | 9.7975 | 10.0887 | 10.2292 | 9.5819 | 0.1644 |
| replay_scn03 | SCN-03 | 20 | 5 | 9.1692 | 9.449 | 10.2135 | 12.0098 | 12.4589 | 9.6547 | 0.6783 |

## Headline measurements

- **Fusion nominal p50 / p95 / p99:** 3.7337 / **3.9391** / 4.162 ms (N=80)
- **Software E2E p50 / p95 / p99:** 9.5804 / **9.7975** / 10.0887 ms (N=40)

## Requirements trace (honest scope)

### ORSP-SRS-NFR-001

E2E dual-IR disposal trigger → fused Evidence Object ≤ 500 ms + association window (300 ms) at p95 under nominal load

- **Full ME hardware path:** `NOT_RUN_HW_REQUIRED`
- **Software fusion p95 (this host):** `3.9391 ms`
- **Within policy 500 ms software budget:** `True`
- **Within 10 ms compute design target:** `True`
- **Formal product pass/fail on bench alone:** `NOT_APPLICABLE_ON_SOFTWARE_BENCH_ALONE`

Software-only characterization on this host. Does not substitute for wired ME-system NFR-001 verification with physical IR trigger and association window timing.

### Formal product latency requirements

**No formal product latency requirement is claimed as PASSED for physical OR deployment on this software bench.**
NFR-001 remains a system requirement whose hardware-inclusive verification is **NOT RUN / HW REQUIRED**.
Software measurements are **characterization evidence** plus eng regression guards only.

## Regression guard (engineering only)

- Type: `intra_run_catastrophic_guard`
- Rule: `p95 <= max(50 * p50, 1000ms) for fusion_nominal and e2e`
- Pass: `True`
- Rationale: Relative guard against broken code paths / infinite loops on this host; not a product latency requirement.

## Validity checks

- p95 ≥ p50 all workloads: `True`
- p99 ≥ p95 all workloads: `True`
- min N: `20` (nontrivial ≥15: `True`)
- benchmark_pass: `True`

## Interpretation / limitations

- Sandbox/host-specific; noisy multi-tenant environments may widen variance.
- Association window wait is not included (OBS already time-stamped/windowed).
- Physical IR trigger → hub transport latency is **not** measured here.
- Do not market these numbers as clinical real-time performance.

## Reproduction

```bash
cd eng && source .venv/bin/activate
python tools/bench_performance.py --json FINAL_PERFORMANCE_BENCHMARK.json --md FINAL_PERFORMANCE_BENCHMARK.md
```

