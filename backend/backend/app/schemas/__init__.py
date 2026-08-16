"""Pydantic schemas and contract definitions."""
from app.schemas.common import HealthCheckResponse, StandardErrorResponse
from app.schemas.machine import MachineResponse, MachineListResponse, MachineCreate
from app.schemas.sensor import SensorDataCreate, SensorDataResponse, SensorHistoryResponse
from app.schemas.simulation import SimulationRequest, SimulationResponse
from app.schemas.prediction import PredictionResponse, PredictionHistoryResponse
from app.schemas.alert import AlertCreate, AlertResponse, AlertListResponse

__all__ = [
    "HealthCheckResponse",
    "StandardErrorResponse",
    "MachineResponse",
    "MachineListResponse",
    "MachineCreate",
    "SensorDataCreate",
    "SensorDataResponse",
    "SensorHistoryResponse",
    "SimulationRequest",
    "SimulationResponse",
    "PredictionResponse",
    "PredictionHistoryResponse",
    "AlertCreate",
    "AlertResponse",
    "AlertListResponse",
]
