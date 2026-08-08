"""Disposal-passage fusion engine — deterministic, OBS-only.

Implements fusion_policy_v0 disposal rules + conflict annotations.
Does not import simulator ground truth.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from orsp_event.forbidden import assert_no_forbidden_fields
from orsp_event.schemas import validate_fus_evidence

from .policy import band_for_kappa, load_policy, sync_cap

TRIGGER_TYPES = frozenset({"OBS_IR_PASSAGE", "OBS_IMPULSE"})
SUPPORT_TYPES = frozenset(
    {
        "OBS_IR_PASSAGE",
        "OBS_IMPULSE",
        "OBS_RFID_TAG",
        "OBS_CAM_FEATURES",
        "OBS_MIC_EVENT",
        "OBS_MASS_DELTA",
    }
)


def _uid(prefix: str = "ev") -> str:
    return prefix + uuid.uuid4().hex[:16]


@dataclass
class ChannelHealth:
    """Optional health multipliers 0..1; missing => 1.0."""

    multipliers: Dict[str, float] = field(default_factory=dict)

    def q(self, channel_key: str) -> float:
        return float(self.multipliers.get(channel_key, 1.0))


class FusionEngine:
    def __init__(self, policy: Optional[Dict[str, Any]] = None):
        self.policy = policy or load_policy()
        self.policy_id = self.policy["fusion_policy_id"]
        self._dp = self.policy["disposal_passage"]
        self._window_ms = int(self.policy["windows_ms"]["FUS_DISPOSAL_PASSAGE"])
        self._bag_follow_ms = int(self.policy["windows_ms"].get("BAG_MASS_FOLLOW_MS", 1500))

    def fuse_obs_stream(
        self,
        events: Sequence[Dict[str, Any]],
        *,
        health: Optional[ChannelHealth] = None,
        default_sync_class: str = "NOMINAL",
    ) -> List[Dict[str, Any]]:
        """Process time-ordered device events; return FUS evidence list.

        Never accepts or reads ground-truth records.
        """
        health = health or ChannelHealth()
        # Reject GT leakage by schema markers
        cleaned: List[Dict[str, Any]] = []
        for e in events:
            if e.get("label") == "ENGINEERING_GROUND_TRUTH_NOT_CLINICAL_COUNT":
                continue
            if e.get("act_type", "").startswith("GT_"):
                continue
            if e.get("schema_id") != "ORSP.IF.DEV.EVT.v1":
                continue
            pt = e.get("payload_type", "")
            if pt.startswith("GT_"):
                continue
            cleaned.append(e)

        cleaned = sorted(
            cleaned,
            key=lambda e: (e.get("ts_global_ms") or 0, e.get("seq") or 0),
        )

        results: List[Dict[str, Any]] = []
        used_msg_ids: Set[str] = set()

        i = 0
        while i < len(cleaned):
            e = cleaned[i]
            pt = e.get("payload_type")
            if pt not in TRIGGER_TYPES:
                i += 1
                continue
            if e.get("msg_id") in used_msg_ids:
                i += 1
                continue

            t0 = int(e.get("ts_global_ms") or 0)
            window_end = t0 + self._window_ms
            bag_end = t0 + self._bag_follow_ms

            window_events: List[Dict[str, Any]] = []
            j = i
            while j < len(cleaned):
                ej = cleaned[j]
                tj = int(ej.get("ts_global_ms") or 0)
                if tj < t0:
                    j += 1
                    continue
                ptj = ej.get("payload_type")
                if tj <= window_end and ptj in SUPPORT_TYPES:
                    window_events.append(ej)
                elif tj <= bag_end and ptj == "OBS_MASS_DELTA":
                    window_events.append(ej)
                elif tj > bag_end:
                    break
                j += 1

            fus = self._score_disposal_window(
                window_events,
                t0=t0,
                health=health,
                default_sync_class=default_sync_class,
            )
            if fus is not None:
                for we in window_events:
                    mid = we.get("msg_id")
                    if mid:
                        used_msg_ids.add(mid)
                results.append(fus)
                # advance past trigger cluster roughly
                i = max(i + 1, j - len(window_events) + 1)
            else:
                i += 1

        return results

    def _score_disposal_window(
        self,
        window_events: Sequence[Dict[str, Any]],
        *,
        t0: int,
        health: ChannelHealth,
        default_sync_class: str,
    ) -> Optional[Dict[str, Any]]:
        if not window_events:
            return None

        weights = self._dp["weights"]
        high_req = self._dp["high_requires"]

        # Aggregate by modality presence
        has_ir = False
        ir_dual_ok = False
        has_impulse = False
        has_rfid = False
        has_cam = False
        has_mic = False
        has_mass_up = False
        mass_down_or_flat = False
        tag_ids: List[str] = []
        contributors: List[Dict[str, Any]] = []
        sync_classes: List[str] = []
        multipath = False
        case_id = ""
        qualitative: List[str] = []
        conflict_codes: List[str] = []

        raw_score = 0.0
        modality_keys: Set[str] = set()

        for e in window_events:
            case_id = case_id or e.get("case_id") or ""
            sc = e.get("sync_class") or default_sync_class
            sync_classes.append(sc)
            pt = e["payload_type"]
            payload = e.get("payload") or {}
            msg_id = e.get("msg_id") or _uid("obs")
            ch = pt
            q = health.q(pt)

            if q <= 0:
                qualitative.append(f"ablated:{pt}")
                continue

            w_applied = 0.0
            if pt == "OBS_IR_PASSAGE":
                has_ir = True
                bq = payload.get("beam_quality", "OK")
                direction = payload.get("direction", "UNKNOWN")
                if bq == "OK" and direction == "IN":
                    ir_dual_ok = True
                    w_applied = weights.get("OBS_IR_PASSAGE_dual_ok", 0.35) * q
                    modality_keys.add("IR")
                elif bq == "OK":
                    w_applied = 0.15 * q
                    modality_keys.add("IR")
                    qualitative.append("ir_direction_uncertain")
                else:
                    qualitative.append("ir_quality_degraded")
            elif pt == "OBS_IMPULSE":
                has_impulse = True
                w_applied = weights.get("OBS_IMPULSE", 0.2) * q
                modality_keys.add("IMPULSE")
            elif pt == "OBS_RFID_TAG":
                has_rfid = True
                flags = payload.get("flags") or []
                if "multipath_suspect" in flags:
                    multipath = True
                    q *= 0.4
                    qualitative.append("multipath_suspect")
                tid = payload.get("tag_id")
                if tid and tid not in tag_ids:
                    tag_ids.append(str(tid))
                w_applied = weights.get("OBS_RFID_TAG", 0.25) * q
                modality_keys.add("RFID")
            elif pt == "OBS_CAM_FEATURES":
                has_cam = True
                conf = float(payload.get("confidence", 0.5))
                w_applied = weights.get("OBS_CAM_FEATURES", 0.15) * q * conf
                modality_keys.add("CAM")
            elif pt == "OBS_MIC_EVENT":
                has_mic = True
                w_applied = weights.get("OBS_MIC_EVENT", 0.1) * q
                modality_keys.add("MIC")
            elif pt == "OBS_MASS_DELTA":
                delta = float(payload.get("delta_g") or 0.0)
                if delta > 1.0:
                    has_mass_up = True
                    w_applied = weights.get("OBS_BAG_MASS_UP", 0.15) * q
                    modality_keys.add("MASS")
                elif delta < -1.0:
                    mass_down_or_flat = True
                    qualitative.append("mass_delta_negative")
                else:
                    mass_down_or_flat = True
                    qualitative.append("mass_delta_flat")

            if w_applied > 0:
                raw_score += w_applied
                ts_c = e.get("ts_global_ms")
                if ts_c is None:
                    ts_c = t0
                try:
                    ts_c = int(ts_c)
                except (TypeError, ValueError):
                    ts_c = int(t0)
                contributors.append(
                    {
                        "obs_msg_id": msg_id,
                        "channel_id": ch,
                        "payload_type": pt,
                        "weight_applied": round(w_applied, 4),
                        "quality_scalar": round(q, 4),
                        "ts_global_ms": ts_c,
                    }
                )

        if not contributors:
            return None

        # Must have a trigger modality in contributors
        trigger_ok = any(
            c["payload_type"] in TRIGGER_TYPES for c in contributors
        )
        if not trigger_ok:
            return None

        # Conflicts (SF-001 catalog subset)
        conflict_state = "NONE"
        if has_rfid and not has_mass_up and mass_down_or_flat:
            conflict_codes.append("C-01")
            conflict_state = "UNRESOLVED"
            qualitative.append("rfid_yes_mass_no")
        if has_mass_up and not has_rfid and not has_ir and not has_impulse:
            conflict_codes.append("C-07")
            conflict_state = "UNRESOLVED"
            qualitative.append("bag_mass_without_throat")
        if has_ir and not has_rfid and not has_impulse and not has_mass_up and not has_cam and not has_mic:
            conflict_codes.append("C-05")
            conflict_state = "SINGLE_CHANNEL_ONLY"
            qualitative.append("ir_only")
        if has_rfid and multipath:
            conflict_codes.append("C-11" if len(tag_ids) > 1 else "C-MP")
            if conflict_state == "NONE":
                conflict_state = "MULTIPATH_SUSPECT"

        n_mod = len(modality_keys)
        single_channel = n_mod <= 1
        if single_channel and conflict_state == "NONE":
            conflict_state = "SINGLE_CHANNEL_ONLY"

        # Clamp raw score into 0..1-ish then apply caps
        kappa = max(0.0, min(1.0, raw_score))

        # pairwise preference bonus already via weights; enforce high_requires
        min_c = int(high_req.get("min_contributors", 2))
        pairs = high_req.get("prefer_independent_pair") or []
        has_pair = False
        present_pts = {c["payload_type"] for c in contributors}
        # map mass
        if has_mass_up:
            present_pts.add("OBS_MASS_DELTA")
        for a, b in pairs:
            # pair entries use logical names
            def _hit(name: str) -> bool:
                if name == "OBS_IR_PASSAGE":
                    return has_ir and ir_dual_ok
                if name == "OBS_IMPULSE":
                    return has_impulse
                if name == "OBS_RFID_TAG":
                    return has_rfid
                return name in present_pts

            if _hit(a) and _hit(b):
                has_pair = True
                break

        if single_channel or len(contributors) < min_c:
            kappa = min(kappa, float(self._dp.get("single_channel_kappa_cap", 0.45)))
            qualitative.append("single_channel_cap")
        if high_req.get("forbid_ir_only") and has_ir and n_mod == 1:
            kappa = min(kappa, float(self._dp.get("single_channel_kappa_cap", 0.45)))
        if high_req.get("forbid_rfid_only") and has_rfid and n_mod == 1:
            kappa = min(kappa, float(self._dp.get("single_channel_kappa_cap", 0.45)))
            qualitative.append("rfid_only_cap")
        if multipath:
            kappa = min(kappa, 0.55)

        # sync cap — worst sync in window
        order = ["LOST", "DEGRADED", "SOFT", "UNKNOWN", "NOMINAL", "HARD"]
        worst = "NOMINAL"
        for sc in sync_classes:
            if sc in order and order.index(sc) < order.index(worst):
                worst = sc
        cap = sync_cap(self.policy, worst)
        if cap <= 0:
            kappa = 0.0
            qualitative.append("sync_lost_cap")
            conflict_state = "UNRESOLVED" if conflict_state == "NONE" else conflict_state
        else:
            kappa = min(kappa, cap)

        # conflict penalty
        if conflict_codes:
            kappa = max(0.0, kappa - 0.08 * len(set(conflict_codes)))

        band = band_for_kappa(self.policy, kappa)
        if kappa <= 0 and worst == "LOST":
            band = "INVALID"

        # severity
        if band == "HIGH" and not single_channel and has_pair:
            severity = "ADVISORY"
        elif band in ("MID", "HIGH"):
            severity = "ADVISORY"
        elif band == "LOW":
            severity = "OBSERVATION"
        elif band == "INVALID":
            severity = "NONE"
        else:
            severity = "OBSERVATION"

        if single_channel:
            # policy: single_channel_severity_max ADVISORY
            if severity == "WARNING":
                severity = "ADVISORY"
            # never elevate
            qualitative.append("severity_capped_single_channel")

        # Forbid HIGH band if single channel or no pair when high_requires
        if band == "HIGH" and (single_channel or not has_pair or len(contributors) < min_c):
            band = "MID"
            kappa = min(kappa, 0.79)
            qualitative.append("high_blocked_insufficient_corroboration")

        summary_parts = [
            "Disposal passage evidence (non-authoritative).",
            f"modalities={sorted(modality_keys)}",
            f"band={band}",
            f"kappa={kappa:.3f}",
        ]
        if conflict_codes:
            summary_parts.append(f"conflicts={conflict_codes}")
        summary = " ".join(summary_parts)
        # ensure no forbidden phrases
        summary = summary.replace("safe to close", "[blocked]")

        decision = self._decision_class(band, conflict_state, worst, single_channel)
        why = self._build_why(
            modality_keys=modality_keys,
            has_ir=has_ir,
            ir_dual_ok=ir_dual_ok,
            has_impulse=has_impulse,
            has_rfid=has_rfid,
            has_cam=has_cam,
            has_mic=has_mic,
            has_mass_up=has_mass_up,
            multipath=multipath,
            single_channel=single_channel,
            has_pair=has_pair,
            min_contributors=min_c,
            n_contributors=len(contributors),
            kappa=kappa,
            band=band,
            conflict_state=conflict_state,
            conflict_codes=sorted(set(conflict_codes)),
            sync_class=worst,
            sync_cap_value=cap,
            qualitative=sorted(set(qualitative)),
            decision=decision,
            policy_id=self.policy_id,
        )

        fus: Dict[str, Any] = {
            "schema_id": "ORSP.IF.FUS.EVIDENCE.v1",
            "evidence_id": _uid("fus"),
            "case_id": case_id,
            "class": "FUS_DISPOSAL_PASSAGE",
            "scope_id": "SCP-SWC-THROAT",
            "ts_global_ms": t0,
            "ts_case_ms": 0,
            "window_ms": self._window_ms,
            "confidence_kappa": round(kappa, 4),
            "confidence_band": band,
            "conflict_state": conflict_state,
            "conflict_codes": sorted(set(conflict_codes)),
            "contributors": contributors,
            "tag_ids_observed": tag_ids,  # NON-AUTHORITATIVE
            "qualitative_flags": sorted(set(qualitative)),
            "sync_class": worst,
            "fusion_policy_id": self.policy_id,
            "severity_hint": severity,
            "human_labelable_summary": summary,
            "decision_class": decision,
            "reason_codes": sorted(set(qualitative + conflict_codes)),
            "why": why,
            "eng_bench_label": "ENGINEERING_FUSION_NOT_CLINICAL_COUNT",
        }

        assert_no_forbidden_fields(fus)
        # Schema allows additionalProperties; validate core contract fields
        core = {
            k: fus[k]
            for k in (
                "schema_id",
                "evidence_id",
                "case_id",
                "class",
                "scope_id",
                "ts_global_ms",
                "confidence_kappa",
                "confidence_band",
                "conflict_state",
                "contributors",
                "sync_class",
                "fusion_policy_id",
                "severity_hint",
                "human_labelable_summary",
                "conflict_codes",
                "tag_ids_observed",
                "qualitative_flags",
                "window_ms",
                "ts_case_ms",
            )
            if k in fus
        }
        ok, errs = validate_fus_evidence(core)
        if not ok:
            raise ValueError(f"fusion produced invalid FUS: {errs}")
        return fus

    @staticmethod
    def _decision_class(
        band: str, conflict_state: str, sync: str, single: bool
    ) -> str:
        if sync == "LOST":
            return "DEGRADED_SYNC"
        if conflict_state == "MULTIPATH_SUSPECT":
            return "CONFLICT"
        if conflict_state == "SINGLE_CHANNEL_ONLY" or single:
            return "DEGRADED"
        if conflict_state == "UNRESOLVED":
            return "CONFLICT"
        if band == "HIGH":
            return "NORMAL"
        if band == "MID":
            return "NORMAL"
        if band == "LOW":
            return "LOW"
        if band == "INVALID":
            return "UNKNOWN"
        return "WEAK"

    @staticmethod
    def _build_why(
        *,
        modality_keys: Set[str],
        has_ir: bool,
        ir_dual_ok: bool,
        has_impulse: bool,
        has_rfid: bool,
        has_cam: bool,
        has_mic: bool,
        has_mass_up: bool,
        multipath: bool,
        single_channel: bool,
        has_pair: bool,
        min_contributors: int,
        n_contributors: int,
        kappa: float,
        band: str,
        conflict_state: str,
        conflict_codes: List[str],
        sync_class: str,
        sync_cap_value: float,
        qualitative: List[str],
        decision: str,
        policy_id: str,
    ) -> Dict[str, Any]:
        """Deterministic machine explanation — not generative AI."""
        all_mods = ["IR", "IMPULSE", "RFID", "MASS", "CAM", "MIC"]
        present = sorted(modality_keys)
        missing = [m for m in all_mods if m not in modality_keys]
        channel_status = {
            "IR": "present_ok" if (has_ir and ir_dual_ok) else ("present_uncertain" if has_ir else "absent"),
            "IMPULSE": "present" if has_impulse else "absent",
            "RFID": ("multipath_suspect" if multipath else "present") if has_rfid else "absent",
            "MASS_UP": "present" if has_mass_up else "absent_or_flat",
            "CAM": "present" if has_cam else "absent",
            "MIC": "present" if has_mic else "absent",
        }
        caps_applied: List[str] = []
        if single_channel or n_contributors < min_contributors:
            caps_applied.append("single_channel_or_min_contributor_cap")
        if multipath:
            caps_applied.append("multipath_kappa_cap_0.55")
        if sync_class == "LOST" or sync_cap_value <= 0:
            caps_applied.append("sync_lost_kappa_zero")
        elif sync_cap_value < 1.0:
            caps_applied.append(f"sync_cap_{sync_class}_{sync_cap_value}")
        if conflict_codes:
            caps_applied.append("conflict_penalty")
        if "high_blocked_insufficient_corroboration" in qualitative:
            caps_applied.append("high_blocked_insufficient_corroboration")

        why_not_high: List[str] = []
        if band != "HIGH":
            if single_channel:
                why_not_high.append("single_channel_or_single_modality")
            if not has_pair:
                why_not_high.append("no_independent_corroboration_pair")
            if n_contributors < min_contributors:
                why_not_high.append(f"contributors_{n_contributors}_lt_min_{min_contributors}")
            if multipath:
                why_not_high.append("rfid_multipath_suspect")
            if sync_class in {"LOST", "DEGRADED", "SOFT"}:
                why_not_high.append(f"sync_{sync_class}")
            if conflict_codes:
                why_not_high.append(f"conflicts_{','.join(conflict_codes)}")
            if not why_not_high:
                why_not_high.append("kappa_below_high_threshold")

        narrative = [
            f"Policy {policy_id} scored disposal-window evidence.",
            f"Present modalities: {present or ['none']}.",
            f"Missing modalities: {missing}.",
            f"Contributors={n_contributors}; independent_pair={has_pair}.",
            f"Sync={sync_class} (cap={sync_cap_value}).",
            f"Conflict={conflict_state} codes={conflict_codes or ['none']}.",
            f"Caps applied: {caps_applied or ['none']}.",
            f"Result band={band} kappa={kappa:.3f} decision={decision}.",
            "Non-authoritative engineering interpretation — not a legal count.",
        ]
        return {
            "policy_id": policy_id,
            "decision_class": decision,
            "band": band,
            "kappa": round(kappa, 4),
            "channel_status": channel_status,
            "contributors_present": present,
            "contributors_missing": missing,
            "n_contributors": n_contributors,
            "independent_pair": has_pair,
            "sync_class": sync_class,
            "sync_cap": sync_cap_value,
            "conflict_state": conflict_state,
            "conflict_codes": conflict_codes,
            "caps_applied": caps_applied,
            "why_not_high": why_not_high if band != "HIGH" else [],
            "qualitative_flags": qualitative,
            "narrative_steps": narrative,
            "source": "DETERMINISTIC_ENGINE_NOT_LLM",
        }


def fuse_events(
    events: Sequence[Dict[str, Any]],
    policy_path: Optional[str] = None,
) -> List[Dict[str, Any]]:
    eng = FusionEngine(load_policy(policy_path) if policy_path else load_policy())
    return eng.fuse_obs_stream(list(events))
