from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class SensorDataCreate(BaseModel):
    """Incoming sensor data ingestion schema."""
    machine_id: str = Field(..., min_length=1, max_length=50, examples=["M001"])
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        examples=["2026-08-16T10:30:00Z"],
    )
    temperature: float = Field(..., ge=-50.0, le=500.0, examples=[72.5], description="Temperature in °C")
    vibration: float = Field(..., ge=0.0, le=100.0, examples=[3.2], description="Vibration velocity in mm/s")
    speed: float = Field(..., ge=0.0, le=30000.0, examples=[1450.0], description="Rotational speed in RPM")
    power: float = Field(..., ge=0.0, le=1000.0, examples=[3.1], description="Power draw in kW")

    @field_validator("machine_id")
    @classmethod
    def validate_machine_id(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("machine_id cannot be empty or blank")
        return v


class SensorDataResponse(SensorDataCreate):
    """Sensor data output schema with database sequence/ID if available."""
    id: Optional[str] = None


class SensorHistoryResponse(BaseModel):
    machine_id: str
    count: int
    readings: List[SensorDataResponse]
