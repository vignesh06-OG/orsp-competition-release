"""Append-only hash-chained audit log (engineering bench)."""

from .chain import AuditLog, AuditError

__all__ = ["AuditLog", "AuditError"]
__version__ = "0.1.0"
