"""
pipeline.py -- Full AI pipeline: Simulator + Anomaly + Risk + Explanation
=========================================================================
Thin orchestration layer that wires the four modules together and returns
the structured JSON output agreed with Sofi (field names as of 2026-08-15;
confirm before final integration).

One MachineSession exists per machine_id and owns:
  - SensorSimulator  (Step 1-2)
  - RollingWindowDetector (Step 3)
  - risk scoring function (Step 4)
  - explanation generator (Step 5)
"""

from datetime import datetime, timezone
from typing import Dict, Optional

from simulator import SensorSimulator, FaultType
from anomaly_detector import RollingWindowDetector
from risk_scoring import compute_risk
from explain import generate_explanation


class MachineSession:
    """Owns the full AI pipeline for one machine_id."""

    def __init__(self, machine_id: str):
        self.machine_id  = machine_id
        self.simulator   = SensorSimulator(machine_id=machine_id)
        self.detector    = RollingWindowDetector()
        self.simulator.start()

    def get_current_output(self) -> dict:
        """Run one full pipeline cycle and return the structured JSON dict."""
        reading = self.simulator.latest_reading()

        current = {
            "temperature": reading.temperature,
            "vibration":   reading.vibration,
            "speed":       reading.speed,
            "power":       reading.power,
        }

        anom_result = self.detector.update(**current)
        risk_result = compute_risk(anom_result.z_scores, anom_result.anomaly_detected)
        explanation = generate_explanation(
            result  = anom_result,
            z_scores= anom_result.z_scores,
            current = current,
            means   = anom_result.rolling_means,
        )

        return {
            "machine_id":           self.machine_id,
            "timestamp":            reading.timestamp.isoformat(),
            "temperature":          reading.temperature,
            "vibration":            reading.vibration,
            "speed":                reading.speed,
            "power":                reading.power,
            "anomaly_detected":     anom_result.anomaly_detected,
            "risk_score":           risk_result.risk_score,
            "severity":             risk_result.severity,
            "anomaly_type":         anom_result.anomaly_type,
            "contributing_factors": explanation.contributing_factors,
            "explanation":          explanation.explanation,
            "recommended_action":   explanation.recommended_action,
        }

    def get_history_output(self, n: int = 50) -> list:
        """Return the last n readings as plain dicts (sensor data only, no anomaly)."""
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
            raise ValueError(f"Unknown fault_type: '{fault_type}'. "
                             f"Valid options: {[f.value for f in FaultType]}")
        self.simulator.trigger_fault(fault)

    def clear_fault(self) -> None:
        self.simulator.clear_fault()

    def stop(self) -> None:
        self.simulator.stop()


# ── Global session registry (one per machine_id) ────────────────────────────
_SESSIONS: Dict[str, MachineSession] = {}
_VALID_MACHINE_IDS = {"M001", "M002", "M003"}


def get_session(machine_id: str) -> MachineSession:
    """Return (or create) the MachineSession for *machine_id*."""
    if machine_id not in _VALID_MACHINE_IDS:
        raise KeyError(f"Unknown machine_id: '{machine_id}'. "
                       f"Valid IDs: {sorted(_VALID_MACHINE_IDS)}")
    if machine_id not in _SESSIONS:
        _SESSIONS[machine_id] = MachineSession(machine_id)
    return _SESSIONS[machine_id]
