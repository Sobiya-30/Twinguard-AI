def test_simulation_overheating(client):
    payload = {
        "machine_id": "M001",
        "fault_type": "overheating",
    }
    response = client.post("/api/simulation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M001"
    assert data["fault_type"] == "overheating"
    assert data["simulated_sensor_data"]["temperature"] >= 90.0
    assert data["prediction"]["anomaly"] is True
    assert data["prediction"]["risk_score"] >= 70

    # Machine state check
    m_res = client.get("/api/machines/M001")
    assert m_res.status_code == 200
    assert m_res.json()["health_status"] in ("WARNING", "CRITICAL")


def test_simulation_excessive_vibration(client):
    payload = {
        "machine_id": "M002",
        "fault_type": "excessive_vibration",
    }
    response = client.post("/api/simulation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["simulated_sensor_data"]["vibration"] >= 6.0
    assert data["prediction"]["anomaly"] is True


def test_simulation_invalid_fault_type(client):
    payload = {
        "machine_id": "M001",
        "fault_type": "teleportation_failure",
    }
    response = client.post("/api/simulation", json=payload)
    assert response.status_code == 400
    data = response.json()
    assert data["code"] == "INVALID_FAULT_TYPE"
    assert "Unsupported fault type" in data["error"]


def test_simulation_machine_not_found(client):
    payload = {
        "machine_id": "NON_EXISTENT_MACHINE",
        "fault_type": "overheating",
    }
    response = client.post("/api/simulation", json=payload)
    assert response.status_code == 404
    assert response.json()["code"] == "MACHINE_NOT_FOUND"
