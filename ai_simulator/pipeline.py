"""
pipeline.py -- Full AI pipeline: Simulator + Anomaly + Risk + Explanation
=========================================================================
MachineSession owns a background detector loop that feeds the anomaly
detector on every simulator tick (independent of API polling frequency).
This ensures the rolling baseline is always warm, even if the API is rarely
called.
"""

import threading
import time
from typing import Dict, Optional

from simulator import SensorSimulator, FaultType
from anomaly_detector import RollingWindowDetector, AnomalyResult
from risk_scoring import compute_risk, RiskResult
from explain import generate_explanation, Explanation


class MachineSession:
    """Owns the full AI pipeline for one machine_id."""

    def __init__(self, machine_id: str, tick_interval: float = 1.0):
        self.machine_id    = machine_id
        self.tick_interval = tick_interval
        self.simulator     = SensorSimulator(machine_id=machine_id,
                                             tick_interval=tick_interval)
        self.detector      = RollingWindowDetector()

        # Latest computed pipeline result (updated by background loop)
        self._lock:   threading.Lock = threading.Lock()
        self._latest: Optional[dict] = None

        # Start simulator ticks and detector loop
        self.simulator.start()
        self._running = True
        self._det_thread = threading.Thread(target=self._detector_loop, daemon=True)
        self._det_thread.start()

    # ── Background detector loop ─────────────────────────────────────────────

    def _detector_loop(self) -> None:
        """
        Runs every tick_interval seconds.  Reads the latest simulator reading,
        pushes it through detector + risk + explanation, and caches the result.
        This ensures the rolling baseline is always populated, regardless of
        how often the API is polled.
        """
        while self._running:
            time.sleep(self.tick_interval)
            try:
                reading = self.simulator.latest_reading()
                current = {
                    "temperature": reading.temperature,
                    "vibration":   reading.vibration,
                    "speed":       reading.speed,
                    "power":       reading.power,
                }
                anom   = self.detector.update(**current)
                risk   = compute_risk(anom.z_scores, anom.anomaly_detected)
                expl   = generate_explanation(
                    result   = anom,
                    z_scores = anom.z_scores,
                    current  = current,
                    means    = anom.rolling_means,
                )
                result = {
                    "machine_id":           self.machine_id,
                    "timestamp":            reading.timestamp.isoformat(),
                    "temperature":          reading.temperature,
                    "vibration":            reading.vibration,
                    "speed":                reading.speed,
                    "power":                reading.power,
                    "anomaly_detected":     anom.anomaly_detected,
                    "risk_score":           risk.risk_score,
                    "severity":             risk.severity,
                    "anomaly_type":         anom.anomaly_type,
                    "contributing_factors": expl.contributing_factors,
                    "explanation":          expl.explanation,
                    "recommended_action":   expl.recommended_action,
                }
                with self._lock:
                    self._latest = result
            except Exception:
                pass  # never crash the detector loop

    # ── Public API ───────────────────────────────────────────────────────────

    def get_current_output(self) -> dict:
        """Return the most recently computed pipeline result."""
        with self._lock:
            if self._latest is None:
                # Warmup: not enough data yet -- return a safe default
                reading = self.simulator.latest_reading()
                return {
                    "machine_id":           self.machine_id,
                    "timestamp":            reading.timestamp.isoformat(),
                    "temperature":          reading.temperature,
                    "vibration":            reading.vibration,
                    "speed":                reading.speed,
                    "power":                reading.power,
                    "anomaly_detected":     False,
                    "risk_score":           0,
                    "severity":             "NORMAL",
                    "anomaly_type":         "NORMAL",
                    "contributing_factors": [],
                    "explanation":          "Warming up baseline (need 10+ readings).",
                    "recommended_action":   "No action required. Continue monitoring.",
                }
            return dict(self._latest)

    def get_history_output(self, n: int = 50) -> list:
        """Return the last n readings as plain dicts (sensor data only)."""
        return [
            {
                "machine_id":  r.machine_id,
                "timestamp":   r.timestamp.isoformat(),
                "temperature": r.temperature,
                "vibration":   r.vibration,
                "speed":       r.speed,
                "power":       r.power,
            }
            for r in self.simulator.get_history(n)
        ]

    def trigger_fault(self, fault_type: str) -> None:
        try:
            fault = FaultType(fault_type.lower())
        except ValueError:
            raise ValueError(f"Unknown fault_type: ''{fault_type}''. "
                             f"Valid options: {[f.value for f in FaultType]}")
        self.simulator.trigger_fault(fault)

    def clear_fault(self) -> None:
        self.simulator.clear_fault()

    def stop(self) -> None:
        self._running = False
        self.simulator.stop()


# ── Global session registry ──────────────────────────────────────────────────

_SESSIONS: Dict[str, MachineSession] = {}
_VALID_MACHINE_IDS = {"M001", "M002", "M003"}


def get_session(machine_id: str) -> MachineSession:
    if machine_id not in _VALID_MACHINE_IDS:
        raise KeyError(f"Unknown machine_id: ''{machine_id}''. "
                       f"Valid IDs: {sorted(_VALID_MACHINE_IDS)}")
    if machine_id not in _SESSIONS:
        _SESSIONS[machine_id] = MachineSession(machine_id)
    return _SESSIONS[machine_id]
