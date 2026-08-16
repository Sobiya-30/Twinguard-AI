def test_ingest_sensor_data_valid(client):
    payload = {
        "machine_id": "M001",
        "timestamp": "2026-08-16T10:30:00Z",
        "temperature": 72.5,
        "vibration": 3.2,
        "speed": 1450.0,
        "power": 3.1,
    }
    response = client.post("/api/sensors", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["machine_id"] == "M001"
    assert data["temperature"] == 72.5
    assert data["vibration"] == 3.2
    assert "id" in data

    # Verify machine state updated
    machine_res = client.get("/api/machines/M001")
    assert machine_res.status_code == 200
    machine_data = machine_res.json()
    assert machine_data["latest_temperature"] == 72.5
    assert machine_data["latest_vibration"] == 3.2


def test_get_latest_sensor_data(client):
    # Ingest data first
    payload = {
        "machine_id": "M002",
        "timestamp": "2026-08-16T11:00:00Z",
        "temperature": 68.0,
        "vibration": 2.5,
        "speed": 1750.0,
        "power": 4.0,
    }
    client.post("/api/sensors", json=payload)

    response = client.get("/api/sensors/M002")
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M002"
    assert data["temperature"] == 68.0


def test_get_sensor_history(client):
    for temp in [70.0, 72.0, 75.0]:
        client.post(
            "/api/sensors",
            json={
                "machine_id": "M003",
                "temperature": temp,
                "vibration": 2.1,
                "speed": 1400.0,
                "power": 2.2,
            },
        )

    response = client.get("/api/sensors/M003/history?limit=10")
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M003"
    assert data["count"] >= 3


def test_ingest_sensor_data_invalid_payload(client):
    # Blank machine_id
    response = client.post(
        "/api/sensors",
        json={
            "machine_id": "   ",
            "temperature": 70.0,
            "vibration": 2.0,
            "speed": 1400.0,
            "power": 3.0,
        },
    )
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == "VALIDATION_ERROR"

    # Out of range temperature
    response2 = client.post(
        "/api/sensors",
        json={
            "machine_id": "M001",
            "temperature": 9999.0,
            "vibration": 2.0,
            "speed": 1400.0,
            "power": 3.0,
        },
    )
    assert response2.status_code == 422


def test_get_sensor_data_machine_not_found(client):
    response = client.get("/api/sensors/NON_EXISTENT_MACHINE")
    assert response.status_code == 404
    assert response.json()["code"] == "MACHINE_NOT_FOUND"
