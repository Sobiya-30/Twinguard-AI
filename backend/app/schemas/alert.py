from datetime import datetime, timezone
import uuid
from typing import List, Optional
from pydantic import BaseModel, Field
from app.core.constants import SeverityLevel


class AlertCreate(BaseModel):
    """Schema for creating or dispatching an alert."""
    machine_id: str = Field(..., min_length=1, examples=["M001"])
    severity: SeverityLevel = Field(..., examples=[SeverityLevel.HIGH])
    message: str = Field(..., examples=["High vibration and rising temperature detected"])
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        examples=["2026-08-16T10:30:00Z"],
    )


class AlertResponse(AlertCreate):
    """Schema for alert read response."""
    id: str = Field(
        default_factory=lambda: f"ALT-{uuid.uuid4().hex[:8].upper()}",
        description="Unique alert identifier",
    )
    resolved: bool = Field(default=False, description="Whether alert has been acknowledged/resolved")
    dispatched_to_notifications: bool = Field(
        default=False,
        description="Whether notification adapter received the alert",
    )


class AlertListResponse(BaseModel):
    total: int
    alerts: List[AlertResponse]
