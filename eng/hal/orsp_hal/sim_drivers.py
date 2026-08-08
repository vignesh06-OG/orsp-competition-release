"""SIM implementations of HAL — clearly labeled SIMULATED."""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from .interfaces import (
    CameraSensor,
    ClockSource,
    HealthState,
    IMUSensor,
    IRSensor,
    LoadCell,
    MicrophoneSensor,
    NetworkTransport,
    PowerMonitor,
    RFIDReader,
    SensorHealth,
    SensorReading,
)


@dataclass
class SimContext:
    """Shared SIM context driven by world/faults — not fusion inputs."""

    tags_present: List[str] = field(default_factory=list)
    multipath: bool = False
    rfid_down: bool = False
    ir_break: bool = False
    ir_down: bool = False
    mass_delta_g: float = 0.0
    load_down: bool = False
    cam_conf: float = 0.8
    cam_down: bool = False
    mic_energy: float = 0.5
    mic_down: bool = False
    imu_freefall: bool = False
    imu_stuck: bool = False
    sync_class: str = "NOMINAL"
    network_up: bool = True
    power_soc: float = 90.0
    brownout: bool = False


class SimRFID(RFIDReader):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.rfid_down:
            return SensorHealth(HealthState.FAILED, "rfid_unavailable")
        if self.ctx.multipath:
            return SensorHealth(HealthState.DEGRADED, "multipath")
        return SensorHealth(HealthState.HEALTHY)

    def inventory(self, t_ms: int) -> List[SensorReading]:
        h = self.health()
        if h.state == HealthState.FAILED:
            return []
        out = []
        for tag in self.ctx.tags_present:
            flags = []
            if self.ctx.multipath:
                flags.append("multipath_suspect")
            out.append(
                SensorReading(
                    channel="RFID",
                    payload_type="OBS_RFID_TAG",
                    payload={
                        "tag_id": tag,
                        "antenna_id": "sim-a",
                        "zone_id": "SCP-SWC-THROAT",
                        "rssi_dbm": -50.0,
                        "flags": flags,
                    },
                    t_ms=t_ms,
                    health=h,
                    source_class="SIMULATED",
                )
            )
        return out


class SimIR(IRSensor):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.ir_down:
            return SensorHealth(HealthState.FAILED, "ir_unavailable")
        return SensorHealth(HealthState.HEALTHY)

    def sample_passage(self, t_ms: int) -> Optional[SensorReading]:
        if self.ctx.ir_down or not self.ctx.ir_break:
            return None
        return SensorReading(
            channel="IR",
            payload_type="OBS_IR_PASSAGE",
            payload={"direction": "IN", "dt_beams_ms": 12.0, "beam_quality": "OK"},
            t_ms=t_ms,
            health=self.health(),
            qos="Q1",
            source_class="SIMULATED",
        )


class SimLoad(LoadCell):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.load_down:
            return SensorHealth(HealthState.FAILED, "load_unavailable")
        return SensorHealth(HealthState.HEALTHY)

    def sample_delta(self, t_ms: int) -> Optional[SensorReading]:
        if self.ctx.load_down:
            return None
        return SensorReading(
            channel="LOAD",
            payload_type="OBS_MASS_DELTA",
            payload={
                "array_id": "bag-scale",
                "delta_g": self.ctx.mass_delta_g,
                "window_ms": 200,
                "tare_id": "t1",
                "flags": [],
            },
            t_ms=t_ms,
            health=self.health(),
            source_class="SIMULATED",
        )


class SimCam(CameraSensor):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.cam_down:
            return SensorHealth(HealthState.FAILED, "cam_unavailable")
        if self.ctx.cam_conf < 0.3:
            return SensorHealth(HealthState.DEGRADED, "occluded")
        return SensorHealth(HealthState.HEALTHY)

    def sample_features(self, t_ms: int) -> Optional[SensorReading]:
        if self.ctx.cam_down:
            return None
        return SensorReading(
            channel="CAM",
            payload_type="OBS_CAM_FEATURES",
            payload={"confidence": self.ctx.cam_conf, "feature_ref": "sim"},
            t_ms=t_ms,
            health=self.health(),
            source_class="SIMULATED",
        )


class SimMic(MicrophoneSensor):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.mic_down:
            return SensorHealth(HealthState.FAILED, "mic_unavailable")
        return SensorHealth(HealthState.HEALTHY)

    def sample_event(self, t_ms: int) -> Optional[SensorReading]:
        if self.ctx.mic_down:
            return None
        return SensorReading(
            channel="MIC",
            payload_type="OBS_MIC_EVENT",
            payload={"signature_ref": "sim", "energy": self.ctx.mic_energy},
            t_ms=t_ms,
            health=self.health(),
            source_class="SIMULATED",
        )


class SimIMU(IMUSensor):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def health(self) -> SensorHealth:
        if self.ctx.imu_stuck:
            return SensorHealth(HealthState.FAILED, "stuck_axis")
        return SensorHealth(HealthState.HEALTHY)

    def sample(self, t_ms: int) -> Optional[SensorReading]:
        if self.ctx.imu_stuck:
            return SensorReading(
                channel="IMU",
                payload_type="HLT_IMU",
                payload={"stuck": True},
                t_ms=t_ms,
                health=self.health(),
                qos="Q1",
                source_class="SIMULATED",
            )
        if self.ctx.imu_freefall:
            return SensorReading(
                channel="IMU",
                payload_type="HAZ_IMU_FREEFALL",
                payload={"duration_ms": 40},
                t_ms=t_ms,
                health=self.health(),
                qos="Q0",
                source_class="SIMULATED",
            )
        return None


class SimClock(ClockSource):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx
        self._t0 = int(time.time() * 1000)

    def now_ms(self) -> int:
        return self._t0

    def sync_class(self) -> str:
        return self.ctx.sync_class


class SimPower(PowerMonitor):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def sample(self, t_ms: int) -> Dict[str, Any]:
        return {
            "soc": self.ctx.power_soc,
            "brownout": self.ctx.brownout,
            "source_class": "SIMULATED",
        }


class SimNet(NetworkTransport):
    def __init__(self, ctx: SimContext):
        self.ctx = ctx

    def send(self, msg: Dict[str, Any]) -> bool:
        return self.ctx.network_up

    def healthy(self) -> bool:
        return self.ctx.network_up


@dataclass
class SimBundle:
    ctx: SimContext
    rfid: SimRFID
    ir: SimIR
    load: SimLoad
    cam: SimCam
    mic: SimMic
    imu: SimIMU
    clock: SimClock
    power: SimPower
    net: SimNet


def build_sim_bundle(ctx: Optional[SimContext] = None) -> SimBundle:
    c = ctx or SimContext()
    return SimBundle(
        ctx=c,
        rfid=SimRFID(c),
        ir=SimIR(c),
        load=SimLoad(c),
        cam=SimCam(c),
        mic=SimMic(c),
        imu=SimIMU(c),
        clock=SimClock(c),
        power=SimPower(c),
        net=SimNet(c),
    )
