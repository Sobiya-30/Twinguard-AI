from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.sensor import SensorDataCreate
from app.schemas.prediction import PredictionResponse


class AIInterface(ABC):
    """
    Abstract contract for the AI / Anomaly Detection module.
    
    The AI Team will replace the Mock adapter by implementing this interface.
    The Backend interacts exclusively through this contract.
    """

    @abstractmethod
    def analyze(
        self,
        sensor_data: SensorDataCreate,
        history: Optional[List[SensorDataCreate]] = None,
    ) -> PredictionResponse:
        """
        Analyze incoming sensor reading and optional historical telemetry to produce:
        - Risk score (0-100)
        - Severity (LOW, MEDIUM, HIGH, CRITICAL)
        - Anomaly boolean flag
        - Explainable diagnostic reasoning
        - Prescriptive maintenance action
        """
        pass
