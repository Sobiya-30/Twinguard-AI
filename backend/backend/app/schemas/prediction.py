from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field
from app.core.constants import SeverityLevel


class PredictionResponse(BaseModel):
    """AI Prediction and Risk Score contract."""
    machine_id: str = Field(..., example="M001")
    risk_score: int = Field(..., ge=0, le=100, example=82, description="Risk probability score 0-100")
    severity: SeverityLevel = Field(..., example=SeverityLevel.HIGH, description="Risk severity tier")
    anomaly: bool = Field(..., example=True, description="True if anomaly detected")
    reason: str = Field(..., example="High vibration and rising temperature", description="Explainable AI diagnosis")
    recommended_action: str = Field(
        ...,
        example="Inspect motor/bearing",
        description="Prescriptive maintenance recommendation",
    )
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        example="2026-08-16T10:30:00Z",
    )


class PredictionHistoryResponse(BaseModel):
    machine_id: str
    count: int
    predictions: List[PredictionResponse]
