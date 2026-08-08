"""CLI: fuse device-event JSONL -> FUS JSONL (OBS only)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from .engine import fuse_events


def _read_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def _write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, separators=(",", ":"), sort_keys=True))
            f.write("\n")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="ORSP fusion v0 (bench) — OBS only, never GT")
    p.add_argument("--events", "-e", type=Path, required=True, help="input device JSONL")
    p.add_argument("--out", "-o", type=Path, required=True, help="output FUS JSONL")
    p.add_argument("--policy", type=Path, default=None)
    args = p.parse_args(argv)

    events = _read_jsonl(args.events)
    # hard strip any GT if mixed file
    events = [
        e
        for e in events
        if e.get("schema_id") == "ORSP.IF.DEV.EVT.v1"
        and not str(e.get("payload_type", "")).startswith("GT_")
    ]
    try:
        fus = fuse_events(events, str(args.policy) if args.policy else None)
    except ValueError as ex:
        print(f"fusion error: {ex}", file=sys.stderr)
        return 3
    _write_jsonl(args.out, fus)
    print(
        json.dumps(
            {
                "n_obs_in": len(events),
                "n_fus_out": len(fus),
                "out": str(args.out),
                "label": "ENGINEERING_FUSION_NOT_CLINICAL_COUNT",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
