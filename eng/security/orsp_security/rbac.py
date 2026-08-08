from __future__ import annotations

from enum import Enum
from typing import Set


class Role(str, Enum):
    CIRCULATOR = "CIRCULATOR"
    CHARGE = "CHARGE"
    BIOMED = "BIOMED"
    QI = "QI"
    ADMIN = "ADMIN"
    AI_SERVICE = "AI_SERVICE"
    ANONYMOUS = "ANONYMOUS"


_PERMS = {
    Role.CIRCULATOR: {"case.write", "attest", "ack", "emergency"},
    Role.CHARGE: {"case.write", "attest", "ack", "emergency", "override"},
    Role.BIOMED: {"bist", "cal", "health.read"},
    Role.QI: {"case.read", "export"},
    Role.ADMIN: {"config", "pair", "case.read", "export"},
    Role.AI_SERVICE: {"advisory.emit"},
    Role.ANONYMOUS: set(),
}


def authorize(role: Role, action: str) -> bool:
    return action in _PERMS.get(role, set())
