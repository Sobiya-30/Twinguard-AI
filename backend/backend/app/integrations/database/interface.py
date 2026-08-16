from abc import ABC, abstractmethod
from typing import List, Optional
from app.core.constants import HealthStatus, SeverityLevel
from app.schemas.machine import MachineResponse
from app.schemas.sensor import SensorDataCreate, SensorDataResponse
from app.schemas.prediction import PredictionResponse
from app.schemas.alert import AlertResponse


class DatabaseRepositoryInterface(ABC):
    """
    Abstract Database Repository Contract.
    
    The Database Team can implement PostgresRepositoryAdapter or MongoRepositoryAdapter
    to connect production databases without rewriting service or API layers.
    """

    # Machine operations
    @abstractmethod
    def save_machine(self, machine: MachineResponse) -> MachineResponse:
        pass

    @abstractmethod
    def get_machine(self, machine_id: str) -> Optional[MachineResponse]:
        pass

    @abstractmethod
    def get_all_machines(self) -> List[MachineResponse]:
        pass

    @abstractmethod
    def update_machine_status(
        self,
        machine_id: str,
        health_status: HealthStatus,
        risk_score: int,
        latest_sensor: Optional[SensorDataCreate] = None,
    ) -> MachineResponse:
        pass

    # Sensor data operations
    @abstractmethod
    def save_sensor_data(self, data: SensorDataCreate) -> SensorDataResponse:
        pass

    @abstractmethod
    def get_latest_sensor_data(self, machine_id: str) -> Optional[SensorDataResponse]:
        pass

    @abstractmethod
    def get_sensor_history(self, machine_id: str, limit: int = 50) -> List[SensorDataResponse]:
        pass

    # Prediction operations
    @abstractmethod
    def save_prediction(self, prediction: PredictionResponse) -> PredictionResponse:
        pass

    @abstractmethod
    def get_latest_prediction(self, machine_id: str) -> Optional[PredictionResponse]:
        pass

    @abstractmethod
    def get_prediction_history(self, machine_id: str, limit: int = 50) -> List[PredictionResponse]:
        pass

    # Alert operations
    @abstractmethod
    def save_alert(self, alert: AlertResponse) -> AlertResponse:
        pass

    @abstractmethod
    def get_alerts(
        self,
        machine_id: Optional[str] = None,
        severity: Optional[SeverityLevel] = None,
        limit: int = 100,
    ) -> List[AlertResponse]:
        pass

    @abstractmethod
    def get_alert_by_id(self, alert_id: str) -> Optional[AlertResponse]:
        pass
