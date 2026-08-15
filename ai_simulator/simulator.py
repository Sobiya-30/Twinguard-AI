"""
simulator.py -- Synthetic Sensor Simulator for TwinGuard AI
============================================================
Generates realistic-looking machine sensor data using a random-walk drift
model, so readings change gradually rather than jumping randomly.

PROTOTYPE BASELINE ASSUMPTIONS (not real industrial specs):
----------------------------------------------------------
  Parameter       | Normal Range   | Unit  | Drift sigma per tick
  temperature     | 60 - 70        | C     | 0.3
  vibration       | 1.0 - 2.5      | mm/s  | 0.08
  speed           | 1440 - 1510    | RPM   | 2.0
  power           | 2.5 - 3.5      | kW    | 0.05

Drift sigma is the std-dev of Gaussian noise added per tick.
Soft clamping keeps values near the nominal range during normal operation
but allows gradual drift during fault simulation.

Fault ramp increments per tick (additive offsets):
  OVERHEATING    : temperature += OVERHEAT_INCREMENT   (2.5 C per tick)
  HIGH_VIBRATION : vibration   += VIBRATION_INCREMENT  (0.55 mm/s per tick)
"""

import random
import threading
import time
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Deque, Optional

# ------ Constants -------------------------------------------------------------

HISTORY_MAXLEN = 200       # max readings in rolling history
TICK_INTERVAL_SEC = 1.0    # seconds between auto-ticks

BASELINE = {
    "temperature": 65.0,
    "vibration":   1.75,
    "speed":       1475.0,
    "power":       3.0,
}

NORMAL_RANGE = {
    "temperature": (60.0,  70.0),
    "vibration":   (1.0,   2.5),
    "speed":       (1440.0, 1510.0),
    "power":       (2.5,   3.5),
}

DRIFT_SIGMA = {
    "temperature": 0.3,
    "vibration":   0.08,
    "speed":       2.0,
    "power":       0.05,
}

OVERHEAT_INCREMENT   = 2.5
VIBRATION_INCREMENT  = 0.55


class FaultType(str, Enum):
    NORMAL         = "normal"
    OVERHEATING    = "overheating"
    HIGH_VIBRATION = "high_vibration"


@dataclass
class SensorReading:
    machine_id:  str
    timestamp:   datetime
    temperature: float
    vibration:   float
    speed:       float
    power:       float


class SensorSimulator:
    def __init__(self, machine_id: str = "M001", tick_interval: float = TICK_INTERVAL_SEC):
        self.machine_id    = machine_id
        self.tick_interval = tick_interval
        self._lock         = threading.Lock()
        self._fault        = FaultType.NORMAL
        self._history: Deque[SensorReading] = deque(maxlen=HISTORY_MAXLEN)
        self._values       = dict(BASELINE)
        self._thread: Optional[threading.Thread] = None
        self._running      = False
        self._tick()

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._thread  = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._running = False

    def trigger_fault(self, fault: FaultType) -> None:
        with self._lock:
            self._fault = fault

    def clear_fault(self) -> None:
        with self._lock:
            self._fault = FaultType.NORMAL

    def latest_reading(self) -> SensorReading:
        with self._lock:
            return self._history[-1]

    def get_history(self, n: Optional[int] = None) -> list:
        with self._lock:
            history = list(self._history)
        return history[-n:] if n else history

    def _loop(self) -> None:
        while self._running:
            time.sleep(self.tick_interval)
            self._tick()

    def _tick(self) -> None:
        with self._lock:
            fault = self._fault
            v     = self._values
            for param, sigma in DRIFT_SIGMA.items():
                v[param] += random.gauss(0, sigma)
            if fault == FaultType.OVERHEATING:
                v["temperature"] += OVERHEAT_INCREMENT
                v["power"]       += random.gauss(0.05, 0.02)
            elif fault == FaultType.HIGH_VIBRATION:
                v["vibration"] += VIBRATION_INCREMENT
                v["speed"]     += random.gauss(0, 5.0)
            if fault == FaultType.NORMAL:
                for param, (lo, hi) in NORMAL_RANGE.items():
                    v[param] = _soft_clamp(v[param], lo, hi)
            v["temperature"] = max(v["temperature"], 0.0)
            v["vibration"]   = max(v["vibration"],   0.0)
            v["speed"]       = max(v["speed"],        0.0)
            v["power"]       = max(v["power"],        0.0)
            reading = SensorReading(
                machine_id  = self.machine_id,
                timestamp   = datetime.now(timezone.utc),
                temperature = round(v["temperature"], 2),
                vibration   = round(v["vibration"],   2),
                speed       = round(v["speed"],       1),
                power       = round(v["power"],       3),
            )
            self._history.append(reading)


def _soft_clamp(value: float, lo: float, hi: float, strength: float = 0.15) -> float:
    if value < lo:
        value += (lo - value) * strength
    elif value > hi:
        value -= (value - hi) * strength
    return value
