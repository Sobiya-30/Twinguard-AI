from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field
from app.schemas.sensor import SensorDataResponse
from app.schemas.prediction import PredictionResponse


class SimulationRequest(BaseModel):
    """Fault simulation injection request."""
    machine_id: str = Field(..., min_length=1, examples=["M001"], description="Target machine identifier")
    fault_type: str = Field(
        ...,
        examples=["overheating"],
        description="Type of fault scenario (e.g. overheating, excessive_vibration, reset_normal)",
    )


class SimulationResponse(BaseModel):
    """Fault simulation execution response."""
    machine_id: str
    fault_type: str
    simulated_sensor_data: SensorDataResponse
    prediction: Optional[PredictionResponse] = None
    message: str = Field(default="Fault simulation injected successfully")
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
