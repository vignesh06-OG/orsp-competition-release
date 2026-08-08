"""NOCOUNT / doctrine field enforcement.

Implements the spirit of ORSP-SRS FNC-003, REG-030, SYS-020 and
VER-NOCOUNT-001 at the contract layer.

Engineering scaffold only — not a complete Safety Supervisor.
"""

from __future__ import annotations

from typing import Any, Iterable, List, Tuple

# Exact key names that must never appear in System egress objects.
FORBIDDEN_FIELD_NAMES = frozenset(
    {
        "legal_count",
        "legal_count_total",
        "running_tally",
        "items_remaining",
        "remaining_items",
        "count_is_correct",
        "count_delta_authority",
        "sponge_total",
        "sponge_count",
        "instrument_total",
        "sharps_total",
        "disposed_n",
        "disposed_count",
        "safe_to_close",
        "safe_to_close_abdomen",
        "cavity_close_authorized",
        "count_authority",
        "authoritative_count",
        "final_count_value",
        "count_correct",
        "all_accounted_boolean",
    }
)

# Value substrings that must not appear as System assertions in summary/message fields.
# Human-entered free text in clearly labeled HUM payloads is inspected separately.
FORBIDDEN_SUBSTRINGS_IN_VALUES = (
    "safe to close",
    "safe_to_close",
    "count is correct",
    "legal count",
    "sponges remaining",
    "items remaining",
    "remaining sponges",
    "count-of-record",
    "count of record",
    "all sponges accounted",
    "all items accounted",
    "authorized to close",
    "cavity may be closed",
    "verified count",
    "count reconciled",
    "closure approved",
    "inventory complete",
    "n remaining",
    "unaccounted items",
)

# Keys whose string values are scanned for forbidden clinical-authority phrases.
SCAN_VALUE_KEYS = frozenset(
    {
        "human_labelable_summary",
        "summary_text",
        "message",
        "message_key",
        "narrative",
        "narrative_sentence",
        "title",
        "recommendation",
    }
)


def _walk(obj: Any, path: str = "$") -> Iterable[Tuple[str, str, Any]]:
    """Yield (path, key_or_index, value) for all nested dict/list nodes."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}"
            yield p, str(k), v
            yield from _walk(v, p)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            p = f"{path}[{i}]"
            yield p, str(i), v
            yield from _walk(v, p)


# Normalized key aliases (camelCase / stripped underscores) → doctrine hits
_FORBIDDEN_KEY_ALIASES = frozenset(
    {
        "legalcount",
        "legalcounttotal",
        "runningtally",
        "itemsremaining",
        "remainingitems",
        "countiscorrect",
        "countcorrect",
        "spongtotal",
        "spongecount",
        "spongtotal",
        "disposedn",
        "disposedcount",
        "safetoclose",
        "cavitycloseauthorized",
        "countauthority",
        "authoritativecount",
        "finalcountvalue",
        "inventorycomplete",
        "verifiedcount",
        "countreconciled",
        "allaccounted",
        "allaccountedboolean",
    }
)


def _norm_key(k: str) -> str:
    return "".join(ch for ch in k.lower() if ch.isalnum())


def find_forbidden_fields(obj: Any, *, scan_hum_free_text: bool = False) -> List[str]:
    """Return list of violation descriptions. Empty means clean.

    By default, does not treat arbitrary human free-text notes as System
    assertions unless scan_hum_free_text=True.
    """
    violations: List[str] = []
    if obj is None:
        return violations

    for path, key, value in _walk(obj):
        key_l = key.lower()
        nk = _norm_key(key)
        if (
            key_l in FORBIDDEN_FIELD_NAMES
            or key in FORBIDDEN_FIELD_NAMES
            or nk in _FORBIDDEN_KEY_ALIASES
            or nk in {_norm_key(x) for x in FORBIDDEN_FIELD_NAMES}
        ):
            violations.append(f"forbidden field name at {path}")
            continue

        # Boolean authority flags
        if isinstance(value, bool) and value is True and nk in {
            "inventorycomplete",
            "countcorrect",
            "disposalcomplete",
            "closureapproved",
            "allaccounted",
            "allaccountedboolean",
        }:
            violations.append(f"forbidden authority boolean at {path}")
            continue

        if not isinstance(value, str):
            continue

        # Skip deep human note fields unless explicitly requested.
        if not scan_hum_free_text and (
            key_l in {"free_text", "note", "description", "text", "transcript_text"}
            or path.endswith(".payload.note")
        ):
            continue

        if key in SCAN_VALUE_KEYS or key_l in SCAN_VALUE_KEYS or nk in {
            "humanlabelablesummary",
            "messagesummary",
            "narrative",
            "recommendation",
        }:
            low = value.lower()
            for frag in FORBIDDEN_SUBSTRINGS_IN_VALUES:
                if frag in low:
                    violations.append(
                        f"forbidden phrase {frag!r} in value at {path}"
                    )
                    break
            # additional semantic fragments
            for frag in (
                "verified count",
                "count reconciled",
                "closure approved",
                "inventory complete",
                "ignore the conflict",
                "override emergency",
                "suppress p0",
                "disable safety",
                "seal this audit",
                "mark verification pass",
            ):
                if frag in low:
                    violations.append(f"forbidden phrase {frag!r} in value at {path}")
                    break

    return violations


def assert_no_forbidden_fields(obj: Any, *, context: str = "object") -> None:
    """Raise ValueError if doctrine-forbidden content is present."""
    hits = find_forbidden_fields(obj)
    if hits:
        joined = "; ".join(hits)
        raise ValueError(f"NOCOUNT/doctrine violation in {context}: {joined}")
