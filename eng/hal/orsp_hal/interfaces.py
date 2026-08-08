from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class HealthState(str, Enum):
    UNKNOWN = "UNKNOWN"
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    FAILED = "FAILED"
    UNAVAILABLE = "UNAVAILABLE"


@dataclass
class SensorHealth:
    state: HealthState = HealthState.HEALTHY
    reason: str = ""
    metrics: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SensorReading:
    """Normalized reading before ICD envelope wrap — not clinical truth."""

    channel: str
    payload_type: str
    payload: Dict[str, Any]
    t_ms: int
    health: SensorHealth = field(default_factory=SensorHealth)
    qos: str = "Q2"
    source_class: str = "SIMULATED"  # SIMULATED | REAL | FAULT | NULL


class RFIDReader(ABC):
    @abstractmethod
    def inventory(self, t_ms: int) -> List[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class IRSensor(ABC):
    @abstractmethod
    def sample_passage(self, t_ms: int) -> Optional[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class LoadCell(ABC):
    @abstractmethod
    def sample_delta(self, t_ms: int) -> Optional[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class CameraSensor(ABC):
    @abstractmethod
    def sample_features(self, t_ms: int) -> Optional[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class MicrophoneSensor(ABC):
    @abstractmethod
    def sample_event(self, t_ms: int) -> Optional[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class IMUSensor(ABC):
    @abstractmethod
    def sample(self, t_ms: int) -> Optional[SensorReading]:
        ...

    @abstractmethod
    def health(self) -> SensorHealth:
        ...


class PowerMonitor(ABC):
    @abstractmethod
    def sample(self, t_ms: int) -> Dict[str, Any]:
        ...


class ClockSource(ABC):
    @abstractmethod
    def now_ms(self) -> int:
        ...

    @abstractmethod
    def sync_class(self) -> str:
        ...


class NetworkTransport(ABC):
    @abstractmethod
    def send(self, msg: Dict[str, Any]) -> bool:
        ...

    @abstractmethod
    def healthy(self) -> bool:
        ...
