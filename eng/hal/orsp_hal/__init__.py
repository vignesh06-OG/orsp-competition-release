"""Hardware abstraction layer — SIM drivers today, real drivers later.

Fusion must never depend on concrete SIM classes; only on OBS contracts.
"""

from .interfaces import (
    SensorHealth,
    SensorReading,
    RFIDReader,
    IRSensor,
    LoadCell,
    CameraSensor,
    MicrophoneSensor,
    IMUSensor,
    PowerMonitor,
    ClockSource,
    NetworkTransport,
)
from .sim_drivers import SimBundle, build_sim_bundle

__all__ = [
    "SensorHealth",
    "SensorReading",
    "RFIDReader",
    "IRSensor",
    "LoadCell",
    "CameraSensor",
    "MicrophoneSensor",
    "IMUSensor",
    "PowerMonitor",
    "ClockSource",
    "NetworkTransport",
    "SimBundle",
    "build_sim_bundle",
]
