import pytest
from fastapi.testclient import TestClient
from app.api.deps import (
    get_ai_module,
    get_alert_service,
    get_machine_service,
    get_notification_module,
    get_prediction_service,
    get_repository,
    get_sensor_service,
    get_simulation_service,
    get_simulator_module,
)
from app.integrations.ai.adapter import MockAIAdapter
from app.integrations.database.adapter import InMemoryRepositoryAdapter
from app.integrations.notifications.adapter import MockNotificationAdapter
from app.integrations.simulator.adapter import MockSimulatorAdapter
from app.main import app
from app.services.alert_service import AlertService
from app.services.machine_service import MachineService
from app.services.prediction_service import PredictionService
from app.services.sensor_service import SensorService
from app.services.simulation_service import SimulationService


@pytest.fixture
def fresh_repo():
    """Provides a fresh seeded in-memory repository for each test."""
    return InMemoryRepositoryAdapter(seed=True)


@pytest.fixture
def mock_ai():
    return MockAIAdapter()


@pytest.fixture
def mock_simulator():
    return MockSimulatorAdapter()


@pytest.fixture
def mock_notifications():
    return MockNotificationAdapter()


@pytest.fixture
def client(fresh_repo, mock_ai, mock_simulator, mock_notifications):
    """Provides a TestClient with cleanly injected dependencies."""
    sensor_srv = SensorService(
        repository=fresh_repo,
        ai_module=mock_ai,
        notification_module=mock_notifications,
    )
    machine_srv = MachineService(repository=fresh_repo)
    sim_srv = SimulationService(
        repository=fresh_repo,
        simulator_module=mock_simulator,
        sensor_service=sensor_srv,
    )
    pred_srv = PredictionService(repository=fresh_repo)
    alert_srv = AlertService(
        repository=fresh_repo,
        notification_module=mock_notifications,
    )

    app.dependency_overrides[get_repository] = lambda: fresh_repo
    app.dependency_overrides[get_ai_module] = lambda: mock_ai
    app.dependency_overrides[get_simulator_module] = lambda: mock_simulator
    app.dependency_overrides[get_notification_module] = lambda: mock_notifications
    app.dependency_overrides[get_machine_service] = lambda: machine_srv
    app.dependency_overrides[get_sensor_service] = lambda: sensor_srv
    app.dependency_overrides[get_simulation_service] = lambda: sim_srv
    app.dependency_overrides[get_prediction_service] = lambda: pred_srv
    app.dependency_overrides[get_alert_service] = lambda: alert_srv

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
