from datetime import datetime, timezone
from typing import List, Optional
from app.core.constants import SeverityLevel
from app.integrations.ai.interface import AIInterface
from app.schemas.sensor import SensorDataCreate
from app.schemas.prediction import PredictionResponse


class MockAIAdapter(AIInterface):
    """
    Default Mock AI adapter for prototype development and testing.
    Can be replaced seamlessly with RealAIAdapter once the AI team delivers their model.
    """

    def analyze(
        self,
        sensor_data: SensorDataCreate,
        history: Optional[List[SensorDataCreate]] = None,
    ) -> PredictionResponse:
        temp = sensor_data.temperature
        vib = sensor_data.vibration
        speed = sensor_data.speed
        power = sensor_data.power

        reasons = []
        actions = []
        risk_score = 10

        # Overheating checks
        if temp >= 90.0:
            risk_score += 45
            reasons.append(f"Critical overheating ({temp:.1f}°C > 90°C)")
            actions.append("Emergency shutdown and inspect cooling loop")
        elif temp >= 78.0:
            risk_score += 25
            reasons.append(f"Rising temperature ({temp:.1f}°C)")
            actions.append("Inspect ventilation and thermal paste")

        # Vibration checks
        if vib >= 6.0:
            risk_score += 45
            reasons.append(f"Severe mechanical vibration ({vib:.1f} mm/s)")
            actions.append("Inspect motor/bearing alignment immediately")
        elif vib >= 4.0:
            risk_score += 25
            reasons.append(f"Elevated vibration ({vib:.1f} mm/s)")
            actions.append("Check belt tension and rotor balance")

        # Speed and Power correlation checks
        if speed > 2200.0 or (speed > 1800.0 and power > 5.0):
            risk_score += 20
            reasons.append("Abnormal power draw under elevated rotational load")
            actions.append("Calibrate motor drive inverter")

        # Cap risk score between 0 and 100
        risk_score = min(100, max(5, risk_score))

        # Severity determination
        if risk_score >= 80:
            severity = SeverityLevel.CRITICAL
            anomaly = True
        elif risk_score >= 60:
            severity = SeverityLevel.HIGH
            anomaly = True
        elif risk_score >= 40:
            severity = SeverityLevel.MEDIUM
            anomaly = True
        else:
            severity = SeverityLevel.LOW
            anomaly = False

        if not reasons:
            reasons_text = "All telemetry operating within baseline tolerances"
            actions_text = "Normal routine operation. Continue standard monitoring schedule."
        else:
            reasons_text = "; ".join(reasons)
            actions_text = "; ".join(actions)

        return PredictionResponse(
            machine_id=sensor_data.machine_id,
            risk_score=risk_score,
            severity=severity,
            anomaly=anomaly,
            reason=reasons_text,
            recommended_action=actions_text,
            timestamp=sensor_data.timestamp or datetime.now(timezone.utc).isoformat(),
        )
