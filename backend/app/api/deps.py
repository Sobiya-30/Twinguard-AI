from functools import lru_cache
from app.integrations.ai.adapter import MockAIAdapter
from app.integrations.ai.interface import AIInterface
from app.integrations.database.adapter import InMemoryRepositoryAdapter
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.integrations.notifications.adapter import MockNotificationAdapter
from app.integrations.notifications.interface import NotificationInterface
from app.integrations.simulator.adapter import MockSimulatorAdapter
from app.integrations.simulator.interface import SimulatorInterface
from app.services.machine_service import MachineService
from app.services.sensor_service import SensorService
from app.services.simulation_service import SimulationService
from app.services.prediction_service import PredictionService
from app.services.alert_service import AlertService

# Singleton instances for repository and adapters in local memory
_repository_instance = InMemoryRepositoryAdapter(seed=True)
_ai_instance = MockAIAdapter()
_simulator_instance = MockSimulatorAdapter()
_notification_instance = MockNotificationAdapter()


def get_repository() -> DatabaseRepositoryInterface:
    return _repository_instance


def get_ai_module() -> AIInterface:
    return _ai_instance


def get_simulator_module() -> SimulatorInterface:
    return _simulator_instance


def get_notification_module() -> NotificationInterface:
    return _notification_instance


def get_machine_service() -> MachineService:
    return MachineService(repository=get_repository())


def get_sensor_service() -> SensorService:
    return SensorService(
        repository=get_repository(),
        ai_module=get_ai_module(),
        notification_module=get_notification_module(),
    )


def get_simulation_service() -> SimulationService:
    return SimulationService(
        repository=get_repository(),
        simulator_module=get_simulator_module(),
        sensor_service=get_sensor_service(),
    )


def get_prediction_service() -> PredictionService:
    return PredictionService(repository=get_repository())


def get_alert_service() -> AlertService:
    return AlertService(
        repository=get_repository(),
        notification_module=get_notification_module(),
    )
