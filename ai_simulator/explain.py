"""
explain.py -- Explanation & Recommended Action Generator for TwinGuard AI
=========================================================================
Maps anomaly results to human-readable contributing factors and maintenance
recommendations.

DISCLAIMER: These are PROTOTYPE recommendations for demo purposes only.
They are rule-based mappings, not engineering diagnoses.  Real maintenance
decisions must involve qualified technicians using actual machine data.

RECOMMENDATION MAP:
  OVERHEATING     -> "Check cooling system, inspect fan and coolant levels.
                      Consider reducing machine load."
  HIGH_VIBRATION  -> "Inspect motor and bearing for wear. Check alignment
                      and fastener torque."
  ABNORMAL_POWER  -> "Review power supply and load. Check for short circuits
                      or abnormal resistance."
  ABNORMAL_SPEED  -> "Inspect drive belt and gearbox. Check speed controller
                      settings."
  MULTI_PARAMETER -> "Multiple sensors abnormal. Perform a full inspection
                      before resuming operation."
  NORMAL          -> "No action required. Continue monitoring."
  default         -> "Investigate abnormal sensor reading."
"""

from dataclasses import dataclass, field
from typing import Dict, List

from anomaly_detector import AnomalyResult

# ------ Recommendation map ---------------------------------------------------

_RECOMMENDATIONS: Dict[str, str] = {
    "OVERHEATING":     (
        "Check cooling system, inspect fan and coolant levels. "
        "Consider reducing machine load."
    ),
    "HIGH_VIBRATION":  (
        "Inspect motor and bearing for wear. "
        "Check alignment and fastener torque."
    ),
    "ABNORMAL_POWER":  (
        "Review power supply and load. "
        "Check for short circuits or abnormal resistance."
    ),
    "ABNORMAL_SPEED":  (
        "Inspect drive belt and gearbox. "
        "Check speed controller settings."
    ),
    "MULTI_PARAMETER": (
        "Multiple sensors abnormal. "
        "Perform a full inspection before resuming operation."
    ),
    "NORMAL":          "No action required. Continue monitoring.",
    "ANOMALY_DETECTED": "Investigate abnormal sensor reading.",
}

# Human-readable parameter labels
_PARAM_LABELS: Dict[str, str] = {
    "temperature": "Temperature",
    "vibration":   "Vibration",
    "speed":       "Speed",
    "power":       "Power",
}


@dataclass
class Explanation:
    contributing_factors: List[str]
    explanation:          str
    recommended_action:   str


def generate_explanation(result: AnomalyResult, z_scores: Dict[str, float],
                          current: Dict[str, float],
                          means: Dict[str, float]) -> Explanation:
    """
    Build human-readable contributing factors, a one-line explanation,
    and a recommended action based on the anomaly result.

    Args:
        result:   AnomalyResult from RollingWindowDetector
        z_scores: dict of param -> z-score
        current:  dict of param -> current reading value
        means:    dict of param -> rolling mean value

    Returns:
        Explanation dataclass.
    """
    factors: List[str] = []

    if not result.anomaly_detected:
        return Explanation(
            contributing_factors=[],
            explanation="All parameters within normal range.",
            recommended_action=_RECOMMENDATIONS["NORMAL"],
        )

    for param in result.flagged_params:
        label  = _PARAM_LABELS.get(param, param.title())
        z      = z_scores.get(param, 0.0)
        val    = current.get(param, 0.0)
        mean   = means.get(param, 0.0)
        direction = "above" if val > mean else "below"
        factors.append(
            f"{label} is significantly {direction} baseline "
            f"(z-score={z:.2f})"
        )

    # One-line summary using the primary anomaly type
    atype = result.anomaly_type
    if atype == "OVERHEATING":
        summary = "Temperature is rising significantly above the normal baseline."
    elif atype == "HIGH_VIBRATION":
        summary = "Vibration is significantly above the normal baseline."
    elif atype == "ABNORMAL_POWER":
        summary = "Power consumption is outside the normal baseline."
    elif atype == "ABNORMAL_SPEED":
        summary = "Speed is outside the normal baseline."
    elif atype == "MULTI_PARAMETER":
        summary = "Multiple parameters are deviating simultaneously."
    else:
        summary = "An anomalous sensor reading has been detected."

    recommendation = _RECOMMENDATIONS.get(atype, _RECOMMENDATIONS["ANOMALY_DETECTED"])

    return Explanation(
        contributing_factors=factors,
        explanation=summary,
        recommended_action=recommendation,
    )
