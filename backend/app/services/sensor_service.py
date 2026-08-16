from typing import List, Optional, Tuple
from app.core.constants import HealthStatus, SeverityLevel
from app.core.errors import MachineNotFoundError
from app.core.logging import logger
from app.integrations.ai.interface import AIInterface
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.integrations.notifications.interface import NotificationInterface
from app.schemas.sensor import SensorDataCreate, SensorDataResponse, SensorHistoryResponse
from app.schemas.prediction import PredictionResponse
from app.schemas.alert import AlertResponse


class SensorService:
    def __init__(
        self,
        repository: DatabaseRepositoryInterface,
        ai_module: AIInterface,
        notification_module: Optional[NotificationInterface] = None,
    ):
        self._repo = repository
        self._ai = ai_module
        self._notifications = notification_module

    def process_sensor_data(
        self, data: SensorDataCreate
    ) -> Tuple[SensorDataResponse, PredictionResponse]:
        """
        Core End-to-End Orchestrator:
        Sensor Data -> Persistence -> AI Analysis -> Health Status -> Alert Check -> DB Update
        """
        # 1. Ensure machine exists or track it
        machine = self._repo.get_machine(data.machine_id)
        if not machine:
            # Auto-register newly discovered IoT device in digital twin registry
            self._repo.update_machine_status(
                machine_id=data.machine_id,
                health_status=HealthStatus.NORMAL,
                risk_score=0,
                latest_sensor=data,
            )

        # 2. Persist incoming sensor reading
        stored_sensor = self._repo.save_sensor_data(data)

        # 3. Retrieve recent history for contextual AI analysis
        history = self._repo.get_sensor_history(data.machine_id, limit=10)

        # 4. Invoke AI Module contract
        prediction = self._ai.analyze(sensor_data=data, history=history)
        self._repo.save_prediction(prediction)

        # 5. Map Risk Score to Centralized Health Status
        if prediction.risk_score >= 75 or prediction.severity == SeverityLevel.CRITICAL:
            health_status = HealthStatus.CRITICAL
        elif prediction.risk_score >= 40 or prediction.severity in (SeverityLevel.MEDIUM, SeverityLevel.HIGH):
            health_status = HealthStatus.WARNING
        else:
            health_status = HealthStatus.NORMAL

        # 6. Update Machine State
        self._repo.update_machine_status(
            machine_id=data.machine_id,
            health_status=health_status,
            risk_score=prediction.risk_score,
            latest_sensor=data,
        )

        # 7. Generate and dispatch alerts if high/critical severity
        if prediction.severity in (SeverityLevel.HIGH, SeverityLevel.CRITICAL) and prediction.anomaly:
            alert = AlertResponse(
                machine_id=data.machine_id,
                severity=prediction.severity,
                message=f"Anomaly Alert: {prediction.reason}. Action: {prediction.recommended_action}",
                timestamp=data.timestamp,
                resolved=False,
                dispatched_to_notifications=False,
            )
            if self._notifications:
                dispatched = self._notifications.send_alert(alert)
                alert.dispatched_to_notifications = dispatched
            self._repo.save_alert(alert)

        logger.info(
            f"Processed telemetry for {data.machine_id}: Temp={data.temperature}°C, Vib={data.vibration}mm/s "
            f"-> Health={health_status.value}, Risk={prediction.risk_score}/100"
        )
        return stored_sensor, prediction

    def get_latest_sensor_data(self, machine_id: str) -> SensorDataResponse:
        machine = self._repo.get_machine(machine_id)
        if not machine:
            raise MachineNotFoundError(machine_id)

        latest = self._repo.get_latest_sensor_data(machine_id)
        if not latest:
            raise MachineNotFoundError(machine_id)
        return latest

    def get_sensor_history(self, machine_id: str, limit: int = 50) -> SensorHistoryResponse:
        machine = self._repo.get_machine(machine_id)
        if not machine:
            raise MachineNotFoundError(machine_id)

        readings = self._repo.get_sensor_history(machine_id, limit=limit)
        return SensorHistoryResponse(
            machine_id=machine_id,
            count=len(readings),
            readings=readings,
        )
