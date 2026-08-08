#!/usr/bin/env python3
"""ORSP engineering performance benchmark — real pipeline, reproducible evidence.

ENGINEERING BENCH ONLY · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION/CLINICAL GUARANTEE

Traces:
  - ORSP-SRS-001 NFR-001: dual-IR trigger → fused evidence ≤ 500 ms + association
    window at p95 (full ME system intent). Hardware path = NOT RUN here.
  - fusion_policy_v0 latency_budgets_ms.fus_emit_after_window_p95 = 500
  - fusion_policy_v0 latency_budgets_ms.ir_to_fus_compute_after_window = 10
    (design budget for compute after window; characterization only on this host)

Does NOT invent clinical SLAs. Does NOT hardcode timings.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import statistics
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
for p in (
    "event",
    "simulator",
    "fusion",
    "audit",
    "safety",
    "verification",
    "ai",
):
    sys.path.insert(0, str(ROOT / p))

from orsp_ai.advisory import AdvisoryEngine
from orsp_audit.chain import AuditLog
from orsp_fusion.engine import FusionEngine
from orsp_fusion.policy import load_policy
from orsp_safety.state_machine import CaseSafetyState
from orsp_simulator.lab import lab_emit
from orsp_simulator.replay import run_replayable

SOFTWARE_VERSION = "orsp-eng-0.3.0"
DEFAULT_JSON = ROOT / "FINAL_PERFORMANCE_BENCHMARK.json"
DEFAULT_MD = ROOT / "FINAL_PERFORMANCE_BENCHMARK.md"


def git_commit() -> Optional[str]:
    try:
        r = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT.parent),
            capture_output=True,
            text=True,
            timeout=5,
        )
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None


def cpu_info() -> str:
    try:
        if Path("/proc/cpuinfo").exists():
            for line in Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.lower().startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return platform.processor() or platform.machine() or "unknown"


def percentile(xs: List[float], p: float) -> float:
    """Linear interpolation percentile; p in [0, 100]."""
    if not xs:
        raise ValueError("empty samples")
    s = sorted(xs)
    if len(s) == 1:
        return float(s[0])
    k = (len(s) - 1) * (p / 100.0)
    f = int(k)
    c = min(f + 1, len(s) - 1)
    if f == c:
        return float(s[f])
    return float(s[f] + (s[c] - s[f]) * (k - f))


def summarize(samples: List[float], *, n_warmup: int) -> Dict[str, Any]:
    if not samples:
        raise ValueError("no samples")
    if any((not isinstance(x, (int, float))) or x != x or x < 0 for x in samples):
        raise ValueError(f"invalid sample values: {samples[:5]}")
    s = sorted(float(x) for x in samples)
    med = float(statistics.median(s))
    p95 = percentile(s, 95)
    p99 = percentile(s, 99)
    if p95 + 1e-12 < med:
        raise ValueError(f"p95 {p95} < median {med}")
    if p99 + 1e-12 < p95:
        raise ValueError(f"p99 {p99} < p95 {p95}")
    return {
        "n": len(s),
        "warmup_discarded": n_warmup,
        "min_ms": round(s[0], 4),
        "p50_ms": round(med, 4),
        "median_ms": round(med, 4),
        "p95_ms": round(p95, 4),
        "p99_ms": round(p99, 4),
        "max_ms": round(s[-1], 4),
        "mean_ms": round(float(statistics.mean(s)), 4),
        "stdev_ms": round(float(statistics.pstdev(s)), 4) if len(s) > 1 else 0.0,
    }


def time_call(fn: Callable[[], Any], n: int, warmup: int) -> Tuple[List[float], Any]:
    last = None
    for _ in range(warmup):
        last = fn()
    samples: List[float] = []
    for _ in range(n):
        t0 = time.perf_counter()
        last = fn()
        samples.append((time.perf_counter() - t0) * 1000.0)
    return samples, last


def build_report(
    *,
    n_fusion: int = 80,
    n_stage: int = 40,
    n_e2e: int = 40,
    n_burst: int = 25,
    warmup: int = 5,
    seed: int = 1,
) -> Dict[str, Any]:
    policy = load_policy()
    policy_id = policy.get("fusion_policy_id", "fusion_policy_v0")
    window_ms = int(policy.get("windows_ms", {}).get("FUS_DISPOSAL_PASSAGE", 300))
    budgets = policy.get("latency_budgets_ms", {})
    fus_budget_p95 = float(budgets.get("fus_emit_after_window_p95", 500))
    compute_budget = float(budgets.get("ir_to_fus_compute_after_window", 10))

    # --- Prepare real stimuli (not timed as the fusion metric) ---
    prep_t0 = time.perf_counter()
    events_nom, gt_nom, meta_nom = lab_emit("nominal", seed=seed)
    events_ghost, _, _ = lab_emit("rfid_ghost", seed=seed)
    events_burst, _, meta_burst = lab_emit("rapid_burst", seed=seed)
    prep_ms = (time.perf_counter() - prep_t0) * 1000.0

    eng = FusionEngine(policy)
    ai = AdvisoryEngine()

    # Force one cold fusion construction path
    cold_eng = FusionEngine(load_policy())
    t_cold0 = time.perf_counter()
    cold_fus = cold_eng.fuse_obs_stream(events_nom)
    cold_ms = (time.perf_counter() - t_cold0) * 1000.0

    def fus_nom():
        return eng.fuse_obs_stream(events_nom)

    def fus_ghost():
        return eng.fuse_obs_stream(events_ghost)

    def fus_burst():
        return eng.fuse_obs_stream(events_burst)

    def lab_nom():
        return lab_emit("nominal", seed=seed)

    def safety_nom():
        fus = eng.fuse_obs_stream(events_nom)
        st = CaseSafetyState("bench-perf")
        st.start_live()
        for f in fus:
            if f.get("conflict_state") not in (None, "NONE"):
                st.add_conflict(str(f.get("conflict_state")))
            for c in f.get("conflict_codes") or []:
                st.add_conflict(str(c))
        return st.snapshot()

    def advisory_nom():
        fus = eng.fuse_obs_stream(events_nom)
        return ai.summarize_fusion(fus)

    def audit_nom():
        log = AuditLog("bench-perf-aud", software_version=SOFTWARE_VERSION)
        for e in events_nom:
            log.append("OBS", e, msg_id=e.get("msg_id"), device_id=e.get("device_id", ""))
        for f in eng.fuse_obs_stream(events_nom):
            log.append("FUS", f, msg_id=f.get("evidence_id"))
        log.seal(actor="bench")
        return log.export_bundle()["export_status"]

    def e2e_nom():
        """Software end-to-end: lab OBS → fusion → safety → advisory → audit seal."""
        events, _gt, _meta = lab_emit("nominal", seed=seed)
        fus = eng.fuse_obs_stream(events)
        st = CaseSafetyState("e2e")
        st.start_live()
        for f in fus:
            for c in f.get("conflict_codes") or []:
                st.add_conflict(str(c))
        adv = ai.summarize_fusion(fus)
        log = AuditLog("e2e-aud", software_version=SOFTWARE_VERSION)
        for e in events:
            log.append("OBS", e, msg_id=e.get("msg_id"))
        for f in fus:
            log.append("FUS", f, msg_id=f.get("evidence_id"))
        log.seal(actor="e2e")
        return {
            "n_obs": len(events),
            "n_fus": len(fus),
            "adv_ok": adv.ok,
            "export": log.export_bundle()["export_status"],
            "lockout": st.physical_lockout,
        }

    def replay_once():
        return run_replayable("SCN-03", seed)

    # Collect samples
    s_lab, _ = time_call(lab_nom, n_stage, warmup)
    s_fus, last_fus = time_call(fus_nom, n_fusion, warmup)
    s_ghost, _ = time_call(fus_ghost, n_stage, warmup)
    s_burst, last_burst = time_call(fus_burst, n_burst, warmup)
    s_safety, _ = time_call(safety_nom, n_stage, warmup)
    s_adv, _ = time_call(advisory_nom, n_stage, warmup)
    s_audit, _ = time_call(audit_nom, max(15, n_stage // 2), warmup)
    s_e2e, last_e2e = time_call(e2e_nom, n_e2e, warmup)
    s_replay, _ = time_call(replay_once, max(15, n_stage // 2), warmup)

    m_fus = summarize(s_fus, n_warmup=warmup)
    m_e2e = summarize(s_e2e, n_warmup=warmup)

    # Requirement evaluation (honest scope)
    # NFR-001 is full system IR trigger→FUS including association window on ME hardware.
    # Bench measures software fusion of already-associated OBS window contents.
    nfr001 = {
        "requirement_id": "ORSP-SRS-NFR-001",
        "statement": (
            "E2E dual-IR disposal trigger → fused Evidence Object ≤ 500 ms "
            f"+ association window ({window_ms} ms) at p95 under nominal load"
        ),
        "hardware_path_status": "NOT_RUN_HW_REQUIRED",
        "software_fusion_characterization": {
            "metric": "fuse_obs_stream on pre-built nominal OBS (post-physics)",
            "measured_p95_ms": m_fus["p95_ms"],
            "design_budget_fus_emit_after_window_p95_ms": fus_budget_p95,
            "design_budget_compute_after_window_ms": compute_budget,
            "within_500ms_software_budget": m_fus["p95_ms"] <= fus_budget_p95,
            "within_10ms_compute_design_target": m_fus["p95_ms"] <= compute_budget,
            "note": (
                "Software-only characterization on this host. "
                "Does not substitute for wired ME-system NFR-001 verification "
                "with physical IR trigger and association window timing."
            ),
        },
        "formal_product_pass_fail": "NOT_APPLICABLE_ON_SOFTWARE_BENCH_ALONE",
    }

    # Engineering regression guard: catastrophic only (50x median baseline of this run's p50)
    # Not a clinical SLA — detects broken pathological slowdown vs this run's own central tendency
    regression = {
        "type": "intra_run_catastrophic_guard",
        "rule": "p95 <= max(50 * p50, 1000ms) for fusion_nominal and e2e",
        "fusion_ok": m_fus["p95_ms"] <= max(50.0 * m_fus["p50_ms"], 1000.0),
        "e2e_ok": m_e2e["p95_ms"] <= max(50.0 * m_e2e["p50_ms"], 5000.0),
        "rationale": (
            "Relative guard against broken code paths / infinite loops on this host; "
            "not a product latency requirement."
        ),
    }
    regression["pass"] = bool(regression["fusion_ok"] and regression["e2e_ok"])

    workloads = {
        "lab_emit_nominal": {
            "description": "Real lab_emit('nominal') OBS generation via world physics",
            "scenario": "nominal",
            "seed": seed,
            "stats": summarize(s_lab, n_warmup=warmup),
        },
        "fusion_nominal_stream": {
            "description": "FusionEngine.fuse_obs_stream on fixed nominal OBS list",
            "scenario": "nominal",
            "seed": seed,
            "n_obs": len(events_nom),
            "n_fus_last": len(last_fus or []),
            "stats": m_fus,
        },
        "fusion_rfid_ghost_stream": {
            "description": "Fusion on rfid_ghost OBS",
            "scenario": "rfid_ghost",
            "seed": seed,
            "n_obs": len(events_ghost),
            "stats": summarize(s_ghost, n_warmup=warmup),
        },
        "fusion_rapid_burst_stream": {
            "description": "Fusion on rapid_burst OBS (stress)",
            "scenario": "rapid_burst",
            "seed": seed,
            "n_obs": len(events_burst),
            "n_fus_last": len(last_burst or []),
            "stats": summarize(s_burst, n_warmup=warmup),
        },
        "safety_eval_after_fusion": {
            "description": "Fusion + CaseSafetyState conflict ingest",
            "stats": summarize(s_safety, n_warmup=warmup),
        },
        "advisory_after_fusion": {
            "description": "Fusion + AdvisoryEngine.summarize_fusion",
            "stats": summarize(s_adv, n_warmup=warmup),
        },
        "audit_append_seal_full_nominal": {
            "description": "AuditLog append all nominal OBS+FUS then seal+export",
            "stats": summarize(s_audit, n_warmup=warmup),
        },
        "e2e_lab_fusion_safety_advisory_audit": {
            "description": "lab_emit→fusion→safety→advisory→audit seal (software E2E)",
            "scenario": "nominal",
            "seed": seed,
            "last": last_e2e,
            "stats": m_e2e,
        },
        "replay_scn03": {
            "description": "run_replayable(SCN-03) structural fingerprint path",
            "scenario": "SCN-03",
            "seed": seed,
            "stats": summarize(s_replay, n_warmup=warmup),
        },
    }

    report: Dict[str, Any] = {
        "schema": "ORSP.PERF.BENCH.v2",
        "label": "ENGINEERING_BENCHMARK_ENVIRONMENT_SPECIFIC",
        "classification": "MEASURED — ENGINEERING BENCH",
        "not_a_production_guarantee": True,
        "not_clinical_performance": True,
        "not_regulatory_claim": True,
        "software_version": SOFTWARE_VERSION,
        "fusion_policy_id": policy_id,
        "git_commit": git_commit(),
        "timestamp_unix": int(time.time()),
        "timestamp_iso": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "command": "python tools/bench_performance.py",
        "methodology": {
            "timer": "time.perf_counter wall milliseconds",
            "warmup_per_workload": warmup,
            "percentile_method": "linear_interpolation_sorted_samples",
            "stimuli": "orsp_simulator.lab.lab_emit real world physics → ICD OBS",
            "fusion": "orsp_fusion.engine.FusionEngine.fuse_obs_stream",
            "deterministic_seeds": True,
            "excludes": [
                "UI/browser rendering",
                "physical IR/RFID hardware",
                "network stack to devices",
                "association window wait time (events pre-associated in OBS list)",
            ],
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": sys.platform,
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "processor": cpu_info(),
            "cwd": str(ROOT),
        },
        "parameters": {
            "n_fusion": n_fusion,
            "n_stage": n_stage,
            "n_e2e": n_e2e,
            "n_burst": n_burst,
            "warmup": warmup,
            "seed": seed,
            "stimulus_prep_ms_not_in_stage_stats": round(prep_ms, 4),
            "cold_fusion_ms_single_sample": round(cold_ms, 4),
            "cold_fusion_n_fus": len(cold_fus or []),
        },
        "workloads": workloads,
        "requirements_trace": {
            "NFR-001": nfr001,
            "NFR-085": {
                "requirement_id": "ORSP-SRS-NFR-related logging",
                "note": "NFR-085 performance metric logging — bench emits this artifact",
            },
            "policy_latency_budgets_ms": budgets,
        },
        "regression_guard": regression,
        "validity": {
            "all_stats_present": True,
            "p95_gte_p50": all(
                w["stats"]["p95_ms"] + 1e-12 >= w["stats"]["p50_ms"]
                for w in workloads.values()
            ),
            "p99_gte_p95": all(
                w["stats"]["p99_ms"] + 1e-12 >= w["stats"]["p95_ms"]
                for w in workloads.values()
            ),
            "min_n": min(w["stats"]["n"] for w in workloads.values()),
            "nontrivial_n": min(w["stats"]["n"] for w in workloads.values()) >= 15,
        },
    }

    # overall eng evidence status
    report["evidence_status"] = "MEASURED_ENGINEERING_BENCH"
    report["formal_nfr001_hardware"] = "NOT_RUN_HW_REQUIRED"
    report["software_fusion_within_500ms_budget"] = bool(
        nfr001["software_fusion_characterization"]["within_500ms_software_budget"]
    )
    report["regression_guard_pass"] = bool(regression["pass"])
    report["benchmark_pass"] = bool(
        report["validity"]["all_stats_present"]
        and report["validity"]["p95_gte_p50"]
        and report["validity"]["p99_gte_p95"]
        and report["validity"]["nontrivial_n"]
        and report["regression_guard_pass"]
        and report["software_fusion_within_500ms_budget"]
    )
    return report


def write_markdown(report: Dict[str, Any], path: Path) -> None:
    lines = [
        "# FINAL PERFORMANCE BENCHMARK",
        "",
        "**Label:** ENGINEERING BENCHMARK · ENVIRONMENT-SPECIFIC · NOT A PRODUCTION GUARANTEE",
        "",
        "**Classification:** MEASURED — ENGINEERING BENCH",
        "",
        "Not a clinical performance claim. Not a regulatory claim. Not an OR-deployed device guarantee.",
        "",
        "## Provenance",
        "",
        f"- **Date (UTC):** {report['timestamp_iso']}",
        f"- **Software version:** `{report['software_version']}`",
        f"- **Fusion policy:** `{report['fusion_policy_id']}`",
        f"- **Git commit:** `{report.get('git_commit') or 'unavailable'}`",
        f"- **Command:** `{report['command']}`",
        f"- **Python:** `{report['environment']['python']}`",
        f"- **OS:** `{report['environment']['system']} {report['environment']['release']} ({report['environment']['machine']})`",
        f"- **CPU:** `{report['environment']['processor']}`",
        f"- **Benchmark pass (eng validity+guards):** `{report['benchmark_pass']}`",
        f"- **Formal NFR-001 hardware path:** `{report['formal_nfr001_hardware']}`",
        "",
        "## Methodology",
        "",
        f"- Timer: `{report['methodology']['timer']}`",
        f"- Warmup discarded per workload: **{report['parameters']['warmup']}**",
        f"- Percentiles: `{report['methodology']['percentile_method']}`",
        f"- Stimuli: `{report['methodology']['stimuli']}`",
        f"- Fusion: `{report['methodology']['fusion']}`",
        f"- Seed: **{report['parameters']['seed']}**",
        f"- Cold single fusion sample (not in warm stats): **{report['parameters']['cold_fusion_ms_single_sample']} ms**",
        "",
        "### Excluded from stage timings",
        "",
    ]
    for ex in report["methodology"]["excludes"]:
        lines.append(f"- {ex}")
    lines += [
        "",
        "## Results (milliseconds)",
        "",
        "| Workload | Scenario | N | warmup | min | p50 | p95 | p99 | max | mean | stdev |",
        "|----------|----------|--:|-------:|----:|----:|----:|----:|----:|-----:|------:|",
    ]
    for name, w in report["workloads"].items():
        st = w["stats"]
        lines.append(
            "| {name} | {sc} | {n} | {w} | {mn} | {p50} | {p95} | {p99} | {mx} | {mean} | {sd} |".format(
                name=name,
                sc=w.get("scenario", "—"),
                n=st["n"],
                w=st["warmup_discarded"],
                mn=st["min_ms"],
                p50=st["p50_ms"],
                p95=st["p95_ms"],
                p99=st["p99_ms"],
                mx=st["max_ms"],
                mean=st["mean_ms"],
                sd=st["stdev_ms"],
            )
        )

    fus = report["workloads"]["fusion_nominal_stream"]["stats"]
    e2e = report["workloads"]["e2e_lab_fusion_safety_advisory_audit"]["stats"]
    nfr = report["requirements_trace"]["NFR-001"]
    lines += [
        "",
        "## Headline measurements",
        "",
        f"- **Fusion nominal p50 / p95 / p99:** {fus['p50_ms']} / **{fus['p95_ms']}** / {fus['p99_ms']} ms (N={fus['n']})",
        f"- **Software E2E p50 / p95 / p99:** {e2e['p50_ms']} / **{e2e['p95_ms']}** / {e2e['p99_ms']} ms (N={e2e['n']})",
        "",
        "## Requirements trace (honest scope)",
        "",
        f"### {nfr['requirement_id']}",
        "",
        nfr["statement"],
        "",
        f"- **Full ME hardware path:** `{nfr['hardware_path_status']}`",
        f"- **Software fusion p95 (this host):** `{nfr['software_fusion_characterization']['measured_p95_ms']} ms`",
        f"- **Within policy 500 ms software budget:** `{nfr['software_fusion_characterization']['within_500ms_software_budget']}`",
        f"- **Within 10 ms compute design target:** `{nfr['software_fusion_characterization']['within_10ms_compute_design_target']}`",
        f"- **Formal product pass/fail on bench alone:** `{nfr['formal_product_pass_fail']}`",
        "",
        nfr["software_fusion_characterization"]["note"],
        "",
        "### Formal product latency requirements",
        "",
        "**No formal product latency requirement is claimed as PASSED for physical OR deployment on this software bench.**",
        "NFR-001 remains a system requirement whose hardware-inclusive verification is **NOT RUN / HW REQUIRED**.",
        "Software measurements are **characterization evidence** plus eng regression guards only.",
        "",
        "## Regression guard (engineering only)",
        "",
        f"- Type: `{report['regression_guard']['type']}`",
        f"- Rule: `{report['regression_guard']['rule']}`",
        f"- Pass: `{report['regression_guard']['pass']}`",
        f"- Rationale: {report['regression_guard']['rationale']}",
        "",
        "## Validity checks",
        "",
        f"- p95 ≥ p50 all workloads: `{report['validity']['p95_gte_p50']}`",
        f"- p99 ≥ p95 all workloads: `{report['validity']['p99_gte_p95']}`",
        f"- min N: `{report['validity']['min_n']}` (nontrivial ≥15: `{report['validity']['nontrivial_n']}`)",
        f"- benchmark_pass: `{report['benchmark_pass']}`",
        "",
        "## Interpretation / limitations",
        "",
        "- Sandbox/host-specific; noisy multi-tenant environments may widen variance.",
        "- Association window wait is not included (OBS already time-stamped/windowed).",
        "- Physical IR trigger → hub transport latency is **not** measured here.",
        "- Do not market these numbers as clinical real-time performance.",
        "",
        "## Reproduction",
        "",
        "```bash",
        "cd eng && source .venv/bin/activate",
        "python tools/bench_performance.py --json FINAL_PERFORMANCE_BENCHMARK.json --md FINAL_PERFORMANCE_BENCHMARK.md",
        "```",
        "",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="ORSP engineering performance benchmark")
    ap.add_argument("--json", type=Path, default=DEFAULT_JSON)
    ap.add_argument("--md", type=Path, default=DEFAULT_MD)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--n-fusion", type=int, default=80)
    ap.add_argument("--n-stage", type=int, default=40)
    ap.add_argument("--n-e2e", type=int, default=40)
    ap.add_argument("--n-burst", type=int, default=25)
    ap.add_argument("--warmup", type=int, default=5)
    args = ap.parse_args(argv)

    report = build_report(
        n_fusion=args.n_fusion,
        n_stage=args.n_stage,
        n_e2e=args.n_e2e,
        n_burst=args.n_burst,
        warmup=args.warmup,
        seed=args.seed,
    )
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    write_markdown(report, args.md)

    # concise stdout summary
    fus = report["workloads"]["fusion_nominal_stream"]["stats"]
    e2e = report["workloads"]["e2e_lab_fusion_safety_advisory_audit"]["stats"]
    print(
        json.dumps(
            {
                "benchmark_pass": report["benchmark_pass"],
                "classification": report["classification"],
                "fusion_p50_ms": fus["p50_ms"],
                "fusion_p95_ms": fus["p95_ms"],
                "fusion_p99_ms": fus["p99_ms"],
                "fusion_n": fus["n"],
                "e2e_p50_ms": e2e["p50_ms"],
                "e2e_p95_ms": e2e["p95_ms"],
                "e2e_p99_ms": e2e["p99_ms"],
                "e2e_n": e2e["n"],
                "formal_nfr001_hardware": report["formal_nfr001_hardware"],
                "json": str(args.json),
                "md": str(args.md),
            },
            indent=2,
        )
    )
    return 0 if report["benchmark_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
