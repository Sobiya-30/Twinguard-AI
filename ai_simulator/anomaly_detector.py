"""
anomaly_detector.py -- Rolling-window statistical anomaly detector
==================================================================
Algorithm: Z-score threshold on a rolling window.

DESIGN DECISIONS (documented):
  - Rolling window size : 30 readings  (large enough to stabilize mean/std,
                          small enough to react within ~30 ticks)
  - Z-score threshold   : 2.5  (readings more than 2.5 std-devs from the
                          rolling mean are flagged as anomalous.  3.0 is
                          the classic "outlier" cutoff; 2.5 is slightly more
                          sensitive, appropriate for a safety-first industrial
                          demo where missing a fault costs more than a false
                          alarm.)
  - Minimum window for detection: 10 readings  (we need enough data to
                          compute a meaningful mean/std before flagging
                          anything; fewer than MIN_WINDOW readings always
                          returns no anomaly.)

Each parameter is evaluated independently.  An anomaly is raised when ANY
parameter crosses the Z-score threshold.
"""

from collections import deque
from dataclasses import dataclass, field
from typing import Deque, Dict, List

import numpy as np

# ------ Constants ------------------------------------------------------------

ROLLING_WINDOW  = 30    # number of recent readings used for baseline
Z_THRESHOLD     = 2.5   # z-score above which a reading is anomalous
MIN_WINDOW      = 10    # minimum readings needed before detecting

PARAMETERS = ("temperature", "vibration", "speed", "power")


@dataclass
class AnomalyResult:
    anomaly_detected:    bool
    anomaly_type:        str                 # e.g. "OVERHEATING", "NORMAL"
    z_scores:            Dict[str, float]    # z-score per parameter
    flagged_params:      List[str]           # params that crossed threshold
    rolling_means:       Dict[str, float]    # current rolling mean
    rolling_stds:        Dict[str, float]    # current rolling std


class RollingWindowDetector:
    """
    Maintains a separate rolling deque for each sensor parameter and
    flags anomalies via Z-score comparison.
    """

    def __init__(self, window: int = ROLLING_WINDOW):
        self.window = window
        self._buffers: Dict[str, Deque[float]] = {
            p: deque(maxlen=window) for p in PARAMETERS
        }

    def update(self, temperature: float, vibration: float,
               speed: float, power: float) -> AnomalyResult:
        """
        Feed one tick of sensor values into the detector.
        Returns an AnomalyResult with z-scores and flagged parameters.
        """
        current = {
            "temperature": temperature,
            "vibration":   vibration,
            "speed":       speed,
            "power":       power,
        }

        # Append new values to each rolling buffer
        for p in PARAMETERS:
            self._buffers[p].append(current[p])

        # Need at least MIN_WINDOW readings before triggering
        buf_len = min(len(self._buffers[p]) for p in PARAMETERS)
        if buf_len < MIN_WINDOW:
            return AnomalyResult(
                anomaly_detected = False,
                anomaly_type     = "NORMAL",
                z_scores         = {p: 0.0 for p in PARAMETERS},
                flagged_params   = [],
                rolling_means    = {p: current[p] for p in PARAMETERS},
                rolling_stds     = {p: 0.0 for p in PARAMETERS},
            )

        z_scores:      Dict[str, float] = {}
        rolling_means: Dict[str, float] = {}
        rolling_stds:  Dict[str, float] = {}
        flagged: List[str] = []

        for p in PARAMETERS:
            arr  = np.array(self._buffers[p])
            mean = float(np.mean(arr))
            std  = float(np.std(arr))
            rolling_means[p] = round(mean, 4)
            rolling_stds[p]  = round(std,  4)

            if std < 1e-6:
                # All readings identical -- cannot compute z-score meaningfully
                z = 0.0
            else:
                z = abs((current[p] - mean) / std)
            z_scores[p] = round(z, 3)

            if z >= Z_THRESHOLD:
                flagged.append(p)

        anomaly = len(flagged) > 0
        anomaly_type = _infer_anomaly_type(flagged, current, rolling_means)

        return AnomalyResult(
            anomaly_detected = anomaly,
            anomaly_type     = anomaly_type,
            z_scores         = z_scores,
            flagged_params   = flagged,
            rolling_means    = rolling_means,
            rolling_stds     = rolling_stds,
        )

    def reset(self) -> None:
        """Clear all rolling buffers (call after switching fault scenarios)."""
        for p in PARAMETERS:
            self._buffers[p].clear()


def _infer_anomaly_type(flagged: List[str], current: Dict[str, float],
                         means: Dict[str, float]) -> str:
    """
    Map the set of flagged parameters to a human-readable anomaly type.
    Priority: OVERHEATING > HIGH_VIBRATION > ABNORMAL_POWER >
              ABNORMAL_SPEED > MULTI_PARAMETER > NORMAL
    """
    if not flagged:
        return "NORMAL"

    has_temp  = "temperature" in flagged and current["temperature"] > means["temperature"]
    has_vib   = "vibration"   in flagged and current["vibration"]   > means["vibration"]
    has_power = "power"       in flagged
    has_speed = "speed"       in flagged

    if has_temp and has_vib:
        return "MULTI_PARAMETER"
    if has_temp:
        return "OVERHEATING"
    if has_vib:
        return "HIGH_VIBRATION"
    if has_power:
        return "ABNORMAL_POWER"
    if has_speed:
        return "ABNORMAL_SPEED"
    return "ANOMALY_DETECTED"
