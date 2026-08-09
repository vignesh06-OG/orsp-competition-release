# FINAL PERFORMANCE BENCHMARK

**Label:** ENGINEERING BENCHMARK · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION GUARANTEE

**Classification:** MEASURED — ENGINEERING BENCH

Not a clinical performance claim. Not a regulatory claim. Not an OR-deployed device guarantee.

## Provenance

- **Date (UTC):** 2026-08-09T09:28:46Z
- **Software version:** `orsp-eng-0.3.0`
- **Fusion policy:** `fusion_policy_v0`
- **Git commit:** `c87f836382a30173f6259361331ab4b6403c8ae6`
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
- Cold single fusion sample (not in warm stats): **3.805 ms**

### Excluded from stage timings

- UI/browser rendering
- physical IR/RFID hardware
- network stack to devices
- association window wait time (events pre-associated in OBS list)

## Results (milliseconds)

| Workload | Scenario | N | warmup | min | p50 | p95 | p99 | max | mean | stdev |
|----------|----------|--:|-------:|----:|----:|----:|----:|----:|-----:|------:|
| lab_emit_nominal | nominal | 40 | 5 | 5.2284 | 5.3529 | 5.7671 | 6.299 | 6.6185 | 5.4247 | 0.2503 |
| fusion_nominal_stream | nominal | 80 | 5 | 3.7281 | 3.8346 | 4.0789 | 4.3668 | 4.4516 | 3.881 | 0.1344 |
| fusion_rfid_ghost_stream | rfid_ghost | 40 | 5 | 4.0089 | 4.2254 | 4.5718 | 4.7361 | 4.75 | 4.2561 | 0.1839 |
| fusion_rapid_burst_stream | rapid_burst | 25 | 5 | 69.5135 | 71.0055 | 73.3607 | 76.781 | 77.7505 | 71.1086 | 1.6155 |
| safety_eval_after_fusion | — | 40 | 5 | 3.6858 | 3.7918 | 4.0577 | 4.341 | 4.4858 | 3.8522 | 0.1505 |
| advisory_after_fusion | — | 40 | 5 | 3.7288 | 3.863 | 4.2238 | 4.2569 | 4.2755 | 3.8934 | 0.1413 |
| audit_append_seal_full_nominal | — | 20 | 5 | 3.9837 | 4.1103 | 4.5172 | 4.7386 | 4.794 | 4.192 | 0.215 |
| e2e_lab_fusion_safety_advisory_audit | nominal | 40 | 5 | 9.4221 | 9.7808 | 10.1598 | 10.2047 | 10.205 | 9.7729 | 0.2064 |
| replay_scn03 | SCN-03 | 20 | 5 | 9.167 | 9.4141 | 9.7675 | 9.9853 | 10.0398 | 9.4652 | 0.1967 |

## Headline measurements

- **Fusion nominal p50 / p95 / p99:** 3.8346 / **4.0789** / 4.3668 ms (N=80)
- **Software E2E p50 / p95 / p99:** 9.7808 / **10.1598** / 10.2047 ms (N=40)

## Requirements trace (honest scope)

### ORSP-SRS-NFR-001

E2E dual-IR disposal trigger → fused Evidence Object ≤ 500 ms + association window (300 ms) at p95 under nominal load

- **Full ME hardware path:** `NOT_RUN_HW_REQUIRED`
- **Software fusion p95 (this host):** `4.0789 ms`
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

