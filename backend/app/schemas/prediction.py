from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field
from app.core.constants import SeverityLevel


class PredictionResponse(BaseModel):
    """AI Prediction and Risk Score contract."""
    machine_id: str = Field(..., examples=["M001"])
    risk_score: int = Field(..., ge=0, le=100, examples=[82], description="Risk probability score 0-100")
    severity: SeverityLevel = Field(..., examples=[SeverityLevel.HIGH], description="Risk severity tier")
    anomaly: bool = Field(..., examples=[True], description="True if anomaly detected")
    reason: str = Field(..., examples=["High vibration and rising temperature"], description="Explainable AI diagnosis")
    recommended_action: str = Field(
        ...,
        examples=["Inspect motor/bearing"],
        description="Prescriptive maintenance recommendation",
    )
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        examples=["2026-08-16T10:30:00Z"],
    )


class PredictionHistoryResponse(BaseModel):
    machine_id: str
    count: int
    predictions: List[PredictionResponse]
