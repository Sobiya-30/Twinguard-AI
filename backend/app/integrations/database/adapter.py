from datetime import datetime, timezone
import threading
import uuid
from typing import Dict, List, Optional
from app.core.constants import HealthStatus, SeverityLevel
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.schemas.machine import MachineResponse
from app.schemas.sensor import SensorDataCreate, SensorDataResponse
from app.schemas.prediction import PredictionResponse
from app.schemas.alert import AlertResponse


class InMemoryRepositoryAdapter(DatabaseRepositoryInterface):
    """
    Thread-safe In-Memory Repository Adapter for prototype testing and development.
    Pre-seeded with initial MSME machines (M001, M002, M003).
    """

    def __init__(self, seed: bool = True):
        self._lock = threading.RLock()
        self._machines: Dict[str, MachineResponse] = {}
        self._sensor_records: List[SensorDataResponse] = []
        self._predictions: List[PredictionResponse] = []
        self._alerts: List[AlertResponse] = []

        if seed:
            self._seed_data()

    def _seed_data(self):
        now = datetime.now(timezone.utc).isoformat()
        seeds = [
            MachineResponse(
                machine_id="M001",
                name="CNC Milling Spindle A",
                type="Electric Spindle Motor",
                location="Floor 1 - Line A",
                health_status=HealthStatus.NORMAL,
                risk_score=12,
                last_updated=now,
                latest_temperature=72.0,
                latest_vibration=3.1,
                latest_speed=1450.0,
                latest_power=3.2,
            ),
            MachineResponse(
                machine_id="M002",
                name="Hydraulic Press Pump B",
                type="Hydraulic Pump",
                location="Floor 1 - Line B",
                health_status=HealthStatus.NORMAL,
                risk_score=15,
                last_updated=now,
                latest_temperature=65.5,
                latest_vibration=2.8,
                latest_speed=1780.0,
                latest_power=4.5,
            ),
            MachineResponse(
                machine_id="M003",
                name="Coolant Circulation Motor C",
                type="Three-Phase Induction Motor",
                location="Floor 2 - Unit C",
                health_status=HealthStatus.NORMAL,
                risk_score=8,
                last_updated=now,
                latest_temperature=58.0,
                latest_vibration=1.9,
                latest_speed=1420.0,
                latest_power=2.1,
            ),
        ]
        for m in seeds:
            self._machines[m.machine_id] = m

    # Machine operations
    def save_machine(self, machine: MachineResponse) -> MachineResponse:
        with self._lock:
            self._machines[machine.machine_id] = machine
            return machine

    def get_machine(self, machine_id: str) -> Optional[MachineResponse]:
        with self._lock:
            return self._machines.get(machine_id)

    def get_all_machines(self) -> List[MachineResponse]:
        with self._lock:
            return list(self._machines.values())

    def update_machine_status(
        self,
        machine_id: str,
        health_status: HealthStatus,
        risk_score: int,
        latest_sensor: Optional[SensorDataCreate] = None,
    ) -> MachineResponse:
        with self._lock:
            machine = self._machines.get(machine_id)
            now = datetime.now(timezone.utc).isoformat()
            if not machine:
                machine = MachineResponse(
                    machine_id=machine_id,
                    name=f"Machine {machine_id}",
                    type="Industrial Motor",
                    location="Main Workshop",
                    health_status=health_status,
                    risk_score=risk_score,
                    last_updated=now,
                )
            else:
                machine.health_status = health_status
                machine.risk_score = risk_score
                machine.last_updated = now

            if latest_sensor:
                machine.latest_temperature = latest_sensor.temperature
                machine.latest_vibration = latest_sensor.vibration
                machine.latest_speed = latest_sensor.speed
                machine.latest_power = latest_sensor.power

            self._machines[machine_id] = machine
            return machine

    # Sensor data operations
    def save_sensor_data(self, data: SensorDataCreate) -> SensorDataResponse:
        with self._lock:
            record_id = f"SEN-{uuid.uuid4().hex[:8].upper()}"
            record = SensorDataResponse(
                id=record_id,
                machine_id=data.machine_id,
                timestamp=data.timestamp,
                temperature=data.temperature,
                vibration=data.vibration,
                speed=data.speed,
                power=data.power,
            )
            self._sensor_records.append(record)
            return record

    def get_latest_sensor_data(self, machine_id: str) -> Optional[SensorDataResponse]:
        with self._lock:
            for record in reversed(self._sensor_records):
                if record.machine_id == machine_id:
                    return record
            # If no historical record yet, check machine latest values
            machine = self._machines.get(machine_id)
            if machine and machine.latest_temperature is not None:
                return SensorDataResponse(
                    id="SEN-INIT",
                    machine_id=machine.machine_id,
                    timestamp=machine.last_updated,
                    temperature=machine.latest_temperature,
                    vibration=machine.latest_vibration or 0.0,
                    speed=machine.latest_speed or 0.0,
                    power=machine.latest_power or 0.0,
                )
            return None

    def get_sensor_history(self, machine_id: str, limit: int = 50) -> List[SensorDataResponse]:
        with self._lock:
            results = [r for r in self._sensor_records if r.machine_id == machine_id]
            return list(reversed(results[-limit:]))

    # Prediction operations
    def save_prediction(self, prediction: PredictionResponse) -> PredictionResponse:
        with self._lock:
            self._predictions.append(prediction)
            return prediction

    def get_latest_prediction(self, machine_id: str) -> Optional[PredictionResponse]:
        with self._lock:
            for pred in reversed(self._predictions):
                if pred.machine_id == machine_id:
                    return pred
            # If none, return default normal prediction for known machine
            machine = self._machines.get(machine_id)
            if machine:
                return PredictionResponse(
                    machine_id=machine_id,
                    risk_score=machine.risk_score,
                    severity=SeverityLevel.LOW if machine.risk_score < 40 else SeverityLevel.HIGH,
                    anomaly=machine.risk_score >= 40,
                    reason="Baseline nominal state initialized",
                    recommended_action="Normal monitoring",
                    timestamp=machine.last_updated,
                )
            return None

    def get_prediction_history(self, machine_id: str, limit: int = 50) -> List[PredictionResponse]:
        with self._lock:
            results = [p for p in self._predictions if p.machine_id == machine_id]
            return list(reversed(results[-limit:]))

    # Alert operations
    def save_alert(self, alert: AlertResponse) -> AlertResponse:
        with self._lock:
            self._alerts.append(alert)
            return alert

    def get_alerts(
        self,
        machine_id: Optional[str] = None,
        severity: Optional[SeverityLevel] = None,
        limit: int = 100,
    ) -> List[AlertResponse]:
        with self._lock:
            filtered = self._alerts
            if machine_id:
                filtered = [a for a in filtered if a.machine_id == machine_id]
            if severity:
                filtered = [a for a in filtered if a.severity == severity]
            return list(reversed(filtered[-limit:]))

    def get_alert_by_id(self, alert_id: str) -> Optional[AlertResponse]:
        with self._lock:
            for a in self._alerts:
                if a.id == alert_id:
                    return a
            return None
