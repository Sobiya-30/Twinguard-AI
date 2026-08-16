from typing import Optional
from app.core.constants import SeverityLevel
from app.core.errors import MachineNotFoundError
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.integrations.notifications.interface import NotificationInterface
from app.schemas.alert import AlertCreate, AlertResponse, AlertListResponse


class AlertService:
    def __init__(
        self,
        repository: DatabaseRepositoryInterface,
        notification_module: Optional[NotificationInterface] = None,
    ):
        self._repo = repository
        self._notifications = notification_module

    def get_alerts(
        self,
        machine_id: Optional[str] = None,
        severity: Optional[SeverityLevel] = None,
        limit: int = 100,
    ) -> AlertListResponse:
        alerts = self._repo.get_alerts(machine_id=machine_id, severity=severity, limit=limit)
        return AlertListResponse(total=len(alerts), alerts=alerts)

    def create_alert(self, alert_data: AlertCreate) -> AlertResponse:
        machine = self._repo.get_machine(alert_data.machine_id)
        if not machine:
            raise MachineNotFoundError(alert_data.machine_id)

        alert = AlertResponse(
            machine_id=alert_data.machine_id,
            severity=alert_data.severity,
            message=alert_data.message,
            timestamp=alert_data.timestamp,
            resolved=False,
            dispatched_to_notifications=False,
        )

        if self._notifications and alert.severity in (SeverityLevel.HIGH, SeverityLevel.CRITICAL):
            dispatched = self._notifications.send_alert(alert)
            alert.dispatched_to_notifications = dispatched

        return self._repo.save_alert(alert)
