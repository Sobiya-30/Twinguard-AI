from abc import ABC, abstractmethod
from typing import Optional
from app.schemas.sensor import SensorDataCreate


class SimulatorInterface(ABC):
    """
    Abstract contract for synthetic fault simulation.
    
    Doms can plug in the full simulator engine by implementing this interface.
    """

    @abstractmethod
    def inject_fault(
        self,
        machine_id: str,
        fault_type: str,
        current_data: Optional[SensorDataCreate] = None,
    ) -> SensorDataCreate:
        """
        Generates simulated sensor readings reflecting the requested fault scenario.
        """
        pass
