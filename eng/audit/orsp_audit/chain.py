"""Tamper-evident append-only audit chain.

Engineering prototype — not a certified HSM-backed store.
"""

from __future__ import annotations

import hashlib
import json
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional


class AuditError(Exception):
    pass


def _canonical(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass
class AuditLog:
    case_id: str
    software_version: str = "orsp-eng-0.2.0"
    fusion_policy_id: str = "fusion_policy_v0"
    path: Optional[Path] = None
    _records: List[Dict[str, Any]] = field(default_factory=list)
    _sealed: bool = False
    _seal_meta: Optional[Dict[str, Any]] = None
    _seen_msg_ids: set = field(default_factory=set)

    def __post_init__(self) -> None:
        # genesis
        gen = {
            "seq": 0,
            "record_type": "GENESIS",
            "case_id": self.case_id,
            "ts_global_ms": int(time.time() * 1000),
            "software_version": self.software_version,
            "fusion_policy_id": self.fusion_policy_id,
            "prev_hash": "0" * 64,
        }
        body = {k: v for k, v in gen.items() if k != "entry_hash"}
        gen["entry_hash"] = _sha256_hex(_canonical(body) + b"|prev:" + gen["prev_hash"].encode())
        self._records.append(gen)

    @property
    def sealed(self) -> bool:
        return self._sealed

    def append(
        self,
        record_type: str,
        payload: Dict[str, Any],
        *,
        msg_id: Optional[str] = None,
        actor: str = "system",
        device_id: str = "",
        schema_version: str = "v1",
    ) -> Dict[str, Any]:
        if self._sealed and record_type not in {"AMENDMENT", "EXPORT_META"}:
            raise AuditError("case sealed: only AMENDMENT/EXPORT_META allowed")

        mid = msg_id or payload.get("msg_id") or payload.get("evidence_id")
        if mid:
            if mid in self._seen_msg_ids:
                # idempotent: return existing
                for r in self._records:
                    if r.get("msg_id") == mid:
                        return r
            self._seen_msg_ids.add(mid)

        prev = self._records[-1]["entry_hash"]
        seq = len(self._records)
        rec: Dict[str, Any] = {
            "seq": seq,
            "record_type": record_type,
            "case_id": self.case_id,
            "ts_global_ms": int(time.time() * 1000),
            "actor": actor,
            "device_id": device_id,
            "msg_id": mid,
            "schema_version": schema_version,
            "software_version": self.software_version,
            "fusion_policy_id": self.fusion_policy_id,
            "payload": payload,
            "prev_hash": prev,
        }
        body = {k: v for k, v in rec.items() if k != "entry_hash"}
        rec["entry_hash"] = _sha256_hex(_canonical(body) + b"|prev:" + prev.encode())
        self._records.append(rec)
        if self.path:
            self._persist()
        return rec

    def seal(self, actor: str = "eng-operator") -> Dict[str, Any]:
        if self._sealed:
            raise AuditError("already sealed")
        tip = self._records[-1]["entry_hash"]
        meta = {
            "seal_id": uuid.uuid4().hex,
            "actor": actor,
            "tip_hash": tip,
            "n_records": len(self._records),
            "ts_global_ms": int(time.time() * 1000),
        }
        self.append("SEAL", meta, actor=actor)
        self._sealed = True
        self._seal_meta = meta
        return meta

    def amend(self, note: str, actor: str, ref_seq: Optional[int] = None) -> Dict[str, Any]:
        if not self._sealed:
            raise AuditError("amendments only after seal")
        return self.append(
            "AMENDMENT",
            {"note": note, "ref_seq": ref_seq},
            actor=actor,
        )

    def verify_chain(self) -> Dict[str, Any]:
        if not self._records:
            return {"ok": False, "error": "empty"}
        if self._records[0]["record_type"] != "GENESIS":
            return {"ok": False, "error": "missing genesis"}
        for i, rec in enumerate(self._records):
            prev = "0" * 64 if i == 0 else self._records[i - 1]["entry_hash"]
            if rec.get("prev_hash") != prev:
                return {"ok": False, "error": f"prev_hash mismatch at seq={rec.get('seq')}", "seq": i}
            body = {k: v for k, v in rec.items() if k != "entry_hash"}
            expect = _sha256_hex(_canonical(body) + b"|prev:" + prev.encode())
            if rec.get("entry_hash") != expect:
                return {"ok": False, "error": f"entry_hash mismatch at seq={rec.get('seq')}", "seq": i}
        return {
            "ok": True,
            "tip_hash": self._records[-1]["entry_hash"],
            "n_records": len(self._records),
            "sealed": self._sealed,
        }

    def attempt_mutate_for_test(self, seq: int, field: str, value: Any) -> None:
        """Test helper: corrupt in-memory record (simulates tamper)."""
        if seq < 0 or seq >= len(self._records):
            raise AuditError("bad seq")
        self._records[seq][field] = value

    def export_bundle(self) -> Dict[str, Any]:
        v = self.verify_chain()
        bundle = {
            "case_id": self.case_id,
            "software_version": self.software_version,
            "fusion_policy_id": self.fusion_policy_id,
            "sealed": self._sealed,
            "seal_meta": self._seal_meta,
            "records": list(self._records),
            "verification": v,
            "label": "ENGINEERING_AUDIT_EXPORT_NOT_CLINICAL_COUNT_RECORD",
        }
        if not v.get("ok"):
            bundle["export_status"] = "VERIFY_FAILED"
        else:
            bundle["export_status"] = "OK"
            bundle["bundle_hash"] = _sha256_hex(_canonical({"records": self._records}))
        return bundle

    def _persist(self) -> None:
        assert self.path is not None
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(
                {
                    "case_id": self.case_id,
                    "sealed": self._sealed,
                    "seal_meta": self._seal_meta,
                    "records": self._records,
                },
                f,
                indent=2,
                sort_keys=True,
            )
