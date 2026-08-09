# FINAL PERFORMANCE BENCHMARK

**Label:** ENGINEERING BENCHMARK · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION GUARANTEE

**Classification:** MEASURED — ENGINEERING BENCH

Not a clinical performance claim. Not a regulatory claim. Not an OR-deployed device guarantee.

## Provenance

- **Date (UTC):** 2026-08-09T09:22:10Z
- **Software version:** `orsp-eng-0.3.0`
- **Fusion policy:** `fusion_policy_v0`
- **Git commit:** `c89c2196ff5a043e9d37c3049cc77a1f35693bcd`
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
- Cold single fusion sample (not in warm stats): **4.0296 ms**

### Excluded from stage timings

- UI/browser rendering
- physical IR/RFID hardware
- network stack to devices
- association window wait time (events pre-associated in OBS list)

## Results (milliseconds)

| Workload | Scenario | N | warmup | min | p50 | p95 | p99 | max | mean | stdev |
|----------|----------|--:|-------:|----:|----:|----:|----:|----:|-----:|------:|
| lab_emit_nominal | nominal | 40 | 5 | 5.2075 | 5.3961 | 5.8678 | 6.1043 | 6.1062 | 5.452 | 0.2082 |
| fusion_nominal_stream | nominal | 80 | 5 | 3.7337 | 3.8623 | 4.2424 | 4.3122 | 4.3277 | 3.9071 | 0.148 |
| fusion_rfid_ghost_stream | rfid_ghost | 40 | 5 | 3.9728 | 4.0847 | 4.3454 | 4.3928 | 4.3964 | 4.1224 | 0.1257 |
| fusion_rapid_burst_stream | rapid_burst | 25 | 5 | 70.1728 | 70.8614 | 72.1229 | 74.2561 | 74.9033 | 71.1391 | 0.9253 |
| safety_eval_after_fusion | — | 40 | 5 | 3.7061 | 3.8177 | 4.0866 | 4.3438 | 4.3766 | 3.8695 | 0.1457 |
| advisory_after_fusion | — | 40 | 5 | 3.7533 | 3.847 | 4.2231 | 4.2589 | 4.2592 | 3.9042 | 0.1351 |
| audit_append_seal_full_nominal | — | 20 | 5 | 4.0308 | 4.1597 | 4.4224 | 4.4296 | 4.4314 | 4.1992 | 0.1377 |
| e2e_lab_fusion_safety_advisory_audit | nominal | 40 | 5 | 9.3981 | 9.748 | 10.122 | 10.2868 | 10.3724 | 9.7786 | 0.2036 |
| replay_scn03 | SCN-03 | 20 | 5 | 9.3087 | 9.6032 | 10.0132 | 10.9778 | 11.219 | 9.655 | 0.3917 |

## Headline measurements

- **Fusion nominal p50 / p95 / p99:** 3.8623 / **4.2424** / 4.3122 ms (N=80)
- **Software E2E p50 / p95 / p99:** 9.748 / **10.122** / 10.2868 ms (N=40)

## Requirements trace (honest scope)

### ORSP-SRS-NFR-001

E2E dual-IR disposal trigger → fused Evidence Object ≤ 500 ms + association window (300 ms) at p95 under nominal load

- **Full ME hardware path:** `NOT_RUN_HW_REQUIRED`
- **Software fusion p95 (this host):** `4.2424 ms`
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

