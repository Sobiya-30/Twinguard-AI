from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from app.api.deps import get_alert_service
from app.core.constants import SeverityLevel
from app.schemas.alert import AlertCreate, AlertListResponse, AlertResponse
from app.services.alert_service import AlertService

router = APIRouter()


@router.get(
    "",
    response_model=AlertListResponse,
    summary="Get System Alerts",
    description="Retrieves a list of generated anomaly and system alerts with optional filtering by machine_id and severity.",
)
def get_alerts(
    machine_id: Optional[str] = Query(default=None, description="Filter alerts by specific machine ID"),
    severity: Optional[SeverityLevel] = Query(default=None, description="Filter alerts by severity"),
    limit: int = Query(default=100, ge=1, le=1000, description="Max alerts to retrieve"),
    service: AlertService = Depends(get_alert_service),
):
    return service.get_alerts(machine_id=machine_id, severity=severity, limit=limit)


@router.post(
    "",
    response_model=AlertResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create / Dispatch Alert",
    description=(
        "Manually or programmatically creates a new alert record. "
        "High and Critical severity alerts are automatically routed to the notification provider."
    ),
)
def create_alert(
    alert_data: AlertCreate,
    service: AlertService = Depends(get_alert_service),
):
    return service.create_alert(alert_data)
