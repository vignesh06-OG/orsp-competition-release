# FINAL PERFORMANCE BENCHMARK

**Label:** ENGINEERING BENCHMARK · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION GUARANTEE

**Classification:** MEASURED — ENGINEERING BENCH

Not a clinical performance claim. Not a regulatory claim. Not an OR-deployed device guarantee.

## Provenance

- **Date (UTC):** 2026-08-09T09:17:47Z
- **Software version:** `orsp-eng-0.3.0`
- **Fusion policy:** `fusion_policy_v0`
- **Git commit:** `fbb9f93fdce8c9c93464a6ac72e84f6427dd3efc`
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
- Cold single fusion sample (not in warm stats): **4.0031 ms**

### Excluded from stage timings

- UI/browser rendering
- physical IR/RFID hardware
- network stack to devices
- association window wait time (events pre-associated in OBS list)

## Results (milliseconds)

| Workload | Scenario | N | warmup | min | p50 | p95 | p99 | max | mean | stdev |
|----------|----------|--:|-------:|----:|----:|----:|----:|----:|-----:|------:|
| lab_emit_nominal | nominal | 40 | 5 | 5.3063 | 5.4933 | 5.8088 | 5.939 | 5.9972 | 5.5047 | 0.1637 |
| fusion_nominal_stream | nominal | 80 | 5 | 3.7993 | 3.9231 | 4.7457 | 5.6862 | 6.309 | 4.0264 | 0.3823 |
| fusion_rfid_ghost_stream | rfid_ghost | 40 | 5 | 4.0234 | 4.148 | 4.3304 | 4.857 | 5.1477 | 4.171 | 0.1798 |
| fusion_rapid_burst_stream | rapid_burst | 25 | 5 | 69.8963 | 71.6866 | 74.8741 | 76.6668 | 77.1302 | 71.949 | 1.5506 |
| safety_eval_after_fusion | — | 40 | 5 | 3.7427 | 3.8765 | 4.2347 | 4.3272 | 4.3651 | 3.9319 | 0.1492 |
| advisory_after_fusion | — | 40 | 5 | 3.7994 | 3.9474 | 4.2258 | 4.3945 | 4.3966 | 3.9962 | 0.1487 |
| audit_append_seal_full_nominal | — | 20 | 5 | 4.1827 | 4.3592 | 4.8399 | 5.0266 | 5.0733 | 4.423 | 0.2373 |
| e2e_lab_fusion_safety_advisory_audit | nominal | 40 | 5 | 9.667 | 10.0334 | 10.568 | 12.2732 | 13.0718 | 10.1619 | 0.5424 |
| replay_scn03 | SCN-03 | 20 | 5 | 9.567 | 9.7704 | 10.1152 | 10.1814 | 10.1979 | 9.7939 | 0.1672 |

## Headline measurements

- **Fusion nominal p50 / p95 / p99:** 3.9231 / **4.7457** / 5.6862 ms (N=80)
- **Software E2E p50 / p95 / p99:** 10.0334 / **10.568** / 12.2732 ms (N=40)

## Requirements trace (honest scope)

### ORSP-SRS-NFR-001

E2E dual-IR disposal trigger → fused Evidence Object ≤ 500 ms + association window (300 ms) at p95 under nominal load

- **Full ME hardware path:** `NOT_RUN_HW_REQUIRED`
- **Software fusion p95 (this host):** `4.7457 ms`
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

