from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field
from app.core.constants import HealthStatus


class MachineBase(BaseModel):
    machine_id: str = Field(..., examples=["M001"], description="Unique machine identifier")
    name: str = Field(..., examples=["CNC Milling Unit 1"], description="Descriptive name")
    type: str = Field(default="Motor / Spindle", examples=["Electric Motor"], description="Machine equipment category")
    location: str = Field(default="Workshop Floor A", examples=["Line 1"], description="Physical installation location")


class MachineCreate(MachineBase):
    pass


class MachineResponse(MachineBase):
    health_status: HealthStatus = Field(default=HealthStatus.NORMAL, description="Current health status")
    risk_score: int = Field(default=0, ge=0, le=100, description="Latest AI risk score (0-100)")
    last_updated: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        description="Timestamp of last telemetry or status update",
    )
    latest_temperature: Optional[float] = Field(default=None, description="Latest temperature in °C")
    latest_vibration: Optional[float] = Field(default=None, description="Latest vibration in mm/s")
    latest_speed: Optional[float] = Field(default=None, description="Latest rotation speed in RPM")
    latest_power: Optional[float] = Field(default=None, description="Latest power consumption in kW")


class MachineListResponse(BaseModel):
    total: int
    machines: List[MachineResponse]
