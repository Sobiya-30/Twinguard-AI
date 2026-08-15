"""
anomaly_detector.py -- Rolling-window statistical anomaly detector
==================================================================
Algorithm: Z-score threshold on a stable rolling reference window.

DESIGN DECISIONS (documented):
  - Rolling window size : 30 readings
  - Z-score threshold   : 2.5  (2.5 std-devs above/below rolling mean)
  - Minimum window      : 10 readings before any detection
  - Stable baseline     : Anomalous readings are NOT added to the reference
                          buffer. Only readings flagged as NORMAL feed the
                          baseline. This prevents the rolling mean from
                          chasing the fault ramp and deflating z-scores mid-
                          event -- the most common failure mode of naive
                          rolling-window detectors.

Each parameter is evaluated independently.
An anomaly is raised when ANY parameter crosses the Z-score threshold.
"""

from collections import deque
from dataclasses import dataclass
from typing import Deque, Dict, List

import numpy as np

# ------ Constants ------------------------------------------------------------

ROLLING_WINDOW = 30
Z_THRESHOLD    = 2.5
MIN_WINDOW     = 10

PARAMETERS = ("temperature", "vibration", "speed", "power")


@dataclass
class AnomalyResult:
    anomaly_detected:    bool
    anomaly_type:        str
    z_scores:            Dict[str, float]
    flagged_params:      List[str]
    rolling_means:       Dict[str, float]
    rolling_stds:        Dict[str, float]


class RollingWindowDetector:
    """
    Maintains a separate rolling deque for each sensor parameter and
    flags anomalies via Z-score comparison.

    KEY: only NORMAL (non-anomalous) readings update the reference buffer,
    keeping the baseline stable during a sustained fault ramp.
    """

    def __init__(self, window: int = ROLLING_WINDOW):
        self.window = window
        # Reference buffers -- only fed with non-anomalous readings
        self._ref: Dict[str, Deque[float]] = {
            p: deque(maxlen=window) for p in PARAMETERS
        }

    def update(self, temperature: float, vibration: float,
               speed: float, power: float) -> AnomalyResult:
        """
        Feed one tick into the detector. Returns AnomalyResult.
        The reference buffer is only updated when this tick is NOT anomalous.
        """
        current = {
            "temperature": temperature,
            "vibration":   vibration,
            "speed":       speed,
            "power":       power,
        }

        # Need MIN_WINDOW baseline readings before flagging anything
        ref_len = min(len(self._ref[p]) for p in PARAMETERS)
        if ref_len < MIN_WINDOW:
            # Warmup: always feed the buffer, never flag
            for p in PARAMETERS:
                self._ref[p].append(current[p])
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
            arr  = np.array(self._ref[p])
            mean = float(np.mean(arr))
            std  = float(np.std(arr))
            rolling_means[p] = round(mean, 4)
            rolling_stds[p]  = round(std,  4)
            z = 0.0 if std < 1e-6 else abs((current[p] - mean) / std)
            z_scores[p] = round(z, 3)
            if z >= Z_THRESHOLD:
                flagged.append(p)

        anomaly      = len(flagged) > 0
        anomaly_type = _infer_anomaly_type(flagged, current, rolling_means)

        # CRITICAL: only update the reference buffer with clean (normal) readings
        if not anomaly:
            for p in PARAMETERS:
                self._ref[p].append(current[p])

        return AnomalyResult(
            anomaly_detected = anomaly,
            anomaly_type     = anomaly_type,
            z_scores         = z_scores,
            flagged_params   = flagged,
            rolling_means    = rolling_means,
            rolling_stds     = rolling_stds,
        )

    def reset(self) -> None:
        """Clear all reference buffers."""
        for p in PARAMETERS:
            self._ref[p].clear()


def _infer_anomaly_type(flagged: List[str], current: Dict[str, float],
                         means: Dict[str, float]) -> str:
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
