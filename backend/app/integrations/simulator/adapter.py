from datetime import datetime, timezone
from typing import Optional
from app.core.constants import FaultType
from app.core.errors import SimulationFaultError
from app.integrations.simulator.interface import SimulatorInterface
from app.schemas.sensor import SensorDataCreate


class MockSimulatorAdapter(SimulatorInterface):
    """
    Default mock fault simulator for prototype demonstration.
    Models distinct physical operational profiles for machines under stress.
    """

    ALLOWED_FAULTS = [f.value for f in FaultType]

    def inject_fault(
        self,
        machine_id: str,
        fault_type: str,
        current_data: Optional[SensorDataCreate] = None,
    ) -> SensorDataCreate:
        normalized_fault = fault_type.strip().lower()

        if normalized_fault not in self.ALLOWED_FAULTS:
            raise SimulationFaultError(fault_type=fault_type, allowed=self.ALLOWED_FAULTS)

        now = datetime.now(timezone.utc).isoformat()

        if normalized_fault == FaultType.OVERHEATING.value:
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=92.5,
                vibration=4.8,
                speed=1450.0,
                power=4.2,
            )
        elif normalized_fault == FaultType.EXCESSIVE_VIBRATION.value:
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=76.0,
                vibration=7.2,
                speed=1520.0,
                power=3.8,
            )
        elif normalized_fault == FaultType.BEARING_WEAR.value:
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=84.0,
                vibration=6.5,
                speed=1380.0,
                power=4.0,
            )
        elif normalized_fault == FaultType.POWER_SURGE.value:
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=82.0,
                vibration=4.4,
                speed=1680.0,
                power=6.8,
            )
        elif normalized_fault == FaultType.RESET_NORMAL.value:
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=68.0,
                vibration=2.4,
                speed=1450.0,
                power=3.0,
            )
        else:
            # Fallback nominal
            return SensorDataCreate(
                machine_id=machine_id,
                timestamp=now,
                temperature=70.0,
                vibration=2.8,
                speed=1450.0,
                power=3.1,
            )
