from app.core.constants import SeverityLevel
from app.integrations.ai.adapter import MockAIAdapter
from app.integrations.database.adapter import InMemoryRepositoryAdapter
from app.integrations.notifications.adapter import MockNotificationAdapter
from app.integrations.simulator.adapter import MockSimulatorAdapter
from app.schemas.alert import AlertResponse
from app.schemas.sensor import SensorDataCreate


def test_mock_ai_adapter_normal():
    ai = MockAIAdapter()
    normal_reading = SensorDataCreate(
        machine_id="M001",
        temperature=68.0,
        vibration=2.2,
        speed=1450.0,
        power=3.0,
    )
    result = ai.analyze(normal_reading)
    assert result.anomaly is False
    assert result.severity == SeverityLevel.LOW
    assert result.risk_score < 40


def test_mock_ai_adapter_overheat_anomaly():
    ai = MockAIAdapter()
    hot_reading = SensorDataCreate(
        machine_id="M001",
        temperature=94.0,
        vibration=4.5,
        speed=1450.0,
        power=4.0,
    )
    result = ai.analyze(hot_reading)
    assert result.anomaly is True
    assert result.severity in (SeverityLevel.HIGH, SeverityLevel.CRITICAL)
    assert "overheating" in result.reason.lower()


def test_mock_simulator_adapter():
    sim = MockSimulatorAdapter()
    data = sim.inject_fault(machine_id="M001", fault_type="overheating")
    assert data.machine_id == "M001"
    assert data.temperature >= 90.0


def test_in_memory_repository_adapter():
    repo = InMemoryRepositoryAdapter(seed=True)
    m = repo.get_machine("M001")
    assert m is not None
    assert m.machine_id == "M001"

    # Save and retrieve sensor
    sensor_in = SensorDataCreate(
        machine_id="M001",
        temperature=73.0,
        vibration=3.0,
        speed=1450.0,
        power=3.2,
    )
    saved = repo.save_sensor_data(sensor_in)
    assert saved.id is not None

    latest = repo.get_latest_sensor_data("M001")
    assert latest.temperature == 73.0


def test_mock_notification_adapter():
    notifier = MockNotificationAdapter()
    alert = AlertResponse(
        machine_id="M001",
        severity=SeverityLevel.HIGH,
        message="Critical motor fault",
    )
    success = notifier.send_alert(alert)
    assert success is True
    assert len(notifier.get_sent_notifications()) == 1
