"""Deterministic multi-modal fusion (engineering bench).

Consumes OBS only — never ground truth.
"""

from .engine import FusionEngine, fuse_events
from .policy import load_policy

__all__ = ["FusionEngine", "fuse_events", "load_policy"]
__version__ = "0.1.0"
