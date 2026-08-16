from fastapi import APIRouter, Depends, Query, status
from app.api.deps import get_sensor_service
from app.schemas.sensor import (
    SensorDataCreate,
    SensorDataResponse,
    SensorHistoryResponse,
)
from app.services.sensor_service import SensorService

router = APIRouter()


@router.post(
    "",
    response_model=SensorDataResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Ingest Sensor Telemetry",
    description=(
        "Receives real-time IoT or synthetic sensor telemetry (temperature, vibration, speed, power). "
        "Validates incoming payload, updates machine twin, invokes AI anomaly detection, updates risk score, "
        "and dispatches alerts if severe anomalies are detected."
    ),
)
def ingest_sensor_data(
    data: SensorDataCreate,
    service: SensorService = Depends(get_sensor_service),
):
    stored_sensor, _ = service.process_sensor_data(data)
    return stored_sensor


@router.get(
    "/{machine_id}",
    response_model=SensorDataResponse,
    summary="Get Latest Sensor Telemetry",
    description="Retrieves the most recent sensor reading recorded for the specified machine.",
)
def get_latest_sensor_data(
    machine_id: str,
    service: SensorService = Depends(get_sensor_service),
):
    return service.get_latest_sensor_data(machine_id)


@router.get(
    "/{machine_id}/history",
    response_model=SensorHistoryResponse,
    summary="Get Sensor Telemetry History",
    description="Retrieves chronological time-series sensor data points for historical charting.",
)
def get_sensor_history(
    machine_id: str,
    limit: int = Query(default=50, ge=1, le=500, description="Max records to return"),
    service: SensorService = Depends(get_sensor_service),
):
    return service.get_sensor_history(machine_id, limit=limit)
