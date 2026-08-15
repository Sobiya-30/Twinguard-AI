"""
risk_scoring.py -- Explainable Risk Score for TwinGuard AI
===========================================================
Converts the anomaly signal (Z-scores + flagged parameters) into a 0-100
risk score with three severity buckets.

IMPORTANT: This is a rule-based, explainable score -- NOT a calibrated
probability of failure.  It is designed to rise predictably during a fault
ramp so operators can see a gradual escalation.

SCORING FORMULA:
  base_score = max z-score across all flagged parameters
               mapped linearly onto [0, 100] with a cap at Z=5.0

  Specifically:
    raw_score = (max_z / Z_CAP) * 100        where Z_CAP = 5.0
    score     = min(100, round(raw_score))

  During normal operation (no anomaly) the score is set to the
  "ambient noise" value: round((max_z / Z_CAP) * 20), i.e., capped at 20,
  so the dashboard always shows a small non-zero value and never looks
  artificially flat.

SEVERITY THRESHOLDS (documented):
  Score  0 -  25  ->  NORMAL    (routine variation, no action needed)
  Score 26 -  60  ->  WARNING   (investigate soon; check sensor trends)
  Score 61 - 100  ->  CRITICAL  (stop machine or escalate to technician)

Example progression during HIGH_VIBRATION ramp:
  Tick  1:  z~0.8  -> score~16  -> NORMAL
  Tick  3:  z~1.8  -> score~28  -> WARNING   (approx)
  Tick  5:  z~2.9  -> score~45  -> WARNING
  Tick  7:  z~3.8  -> score~67  -> CRITICAL
  Tick  9:  z~4.7  -> score~86  -> CRITICAL
"""

from dataclasses import dataclass
from typing import Dict


# ------ Constants ------------------------------------------------------------

Z_CAP = 5.0           # z-score mapped to risk score = 100

THRESHOLDS = {
    "NORMAL":   (0,  25),
    "WARNING":  (26, 60),
    "CRITICAL": (61, 100),
}


@dataclass
class RiskResult:
    risk_score: int          # 0-100
    severity:   str          # "NORMAL" | "WARNING" | "CRITICAL"


def compute_risk(z_scores: Dict[str, float], anomaly_detected: bool) -> RiskResult:
    """
    Convert Z-scores into a 0-100 risk score.

    Args:
        z_scores:         dict of param -> z-score (from AnomalyResult)
        anomaly_detected: whether the detector flagged this tick

    Returns:
        RiskResult with risk_score (int) and severity (str).
    """
    max_z = max(z_scores.values()) if z_scores else 0.0

    if anomaly_detected:
        raw = (max_z / Z_CAP) * 100.0
        score = min(100, round(raw))
    else:
        # Ambient noise score -- always a small value so the gauge isn't flat
        raw = (max_z / Z_CAP) * 20.0
        score = min(20, round(raw))

    severity = _classify_severity(score)
    return RiskResult(risk_score=score, severity=severity)


def _classify_severity(score: int) -> str:
    if score <= 25:
        return "NORMAL"
    elif score <= 60:
        return "WARNING"
    else:
        return "CRITICAL"
