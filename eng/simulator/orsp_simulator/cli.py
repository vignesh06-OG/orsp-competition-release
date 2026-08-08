"""CLI: orsp-emit / python -m orsp_simulator."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .emitter import run_emit
from .scenarios import SCENARIOS


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="orsp-emit",
        description=(
            "ORSP engineering ICD event emitter (bench only). "
            "Ground truth is written separately and is NOT a clinical count."
        ),
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="list scenarios")
    p_emit = sub.add_parser("emit", help="emit scenario to JSONL")
    p_emit.add_argument(
        "--scenario",
        "-s",
        required=True,
        help=f"one of: {', '.join(sorted(SCENARIOS))}",
    )
    p_emit.add_argument(
        "--out",
        "-o",
        type=Path,
        required=True,
        help="output JSONL path for device events",
    )
    p_emit.add_argument(
        "--gt-out",
        type=Path,
        default=None,
        help="optional GT JSONL path (default: alongside --out)",
    )

    p_lab = sub.add_parser("lab", help="emit from world-model fault pack")
    p_lab.add_argument("--pack", "-p", required=True, help="fault pack name")
    p_lab.add_argument("--out", "-o", type=Path, required=True)
    p_lab.add_argument("--gt-out", type=Path, default=None)
    p_lab.add_argument("--seed", type=int, default=1)
    p_lab.add_argument("--n-items", type=int, default=1)

    p_list_lab = sub.add_parser("list-lab", help="list lab fault packs")

    args = parser.parse_args(argv)

    if args.cmd == "list":
        for name in sorted(SCENARIOS):
            print(name)
        return 0

    if args.cmd == "list-lab":
        from .lab import FAULT_PACKS

        for name in sorted(list(FAULT_PACKS) + ["rapid_burst"]):
            print(name)
        return 0

    if args.cmd == "lab":
        from .lab import lab_emit
        from .emitter import write_jsonl

        try:
            events, gt, meta = lab_emit(
                args.pack, seed=args.seed, n_items=args.n_items
            )
        except KeyError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        write_jsonl(args.out, events)
        gt_path = args.gt_out or args.out.with_suffix(".gt.jsonl")
        write_jsonl(gt_path, gt)
        print(json.dumps({**meta, "events_path": str(args.out), "gt_path": str(gt_path)}, indent=2, default=str))
        return 0

    if args.cmd == "emit":
        try:
            summary = run_emit(args.scenario, args.out, args.gt_out)
        except KeyError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        except ValueError as e:
            print(f"validation error: {e}", file=sys.stderr)
            return 3
        print(json.dumps(summary, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
