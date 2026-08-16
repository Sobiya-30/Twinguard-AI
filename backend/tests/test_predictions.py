def test_get_prediction_endpoint(client):
    # Ingest anomalous reading
    client.post(
        "/api/sensors",
        json={
            "machine_id": "M001",
            "timestamp": "2026-08-16T10:30:00Z",
            "temperature": 93.0,
            "vibration": 6.8,
            "speed": 1450.0,
            "power": 3.5,
        },
    )

    response = client.get("/api/prediction/M001")
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M001"
    assert "risk_score" in data
    assert data["risk_score"] >= 80
    assert data["severity"] == "CRITICAL"
    assert data["anomaly"] is True
    assert "reason" in data
    assert "recommended_action" in data


def test_get_prediction_history(client):
    client.post(
        "/api/sensors",
        json={
            "machine_id": "M002",
            "temperature": 70.0,
            "vibration": 2.0,
            "speed": 1500.0,
            "power": 3.0,
        },
    )
    response = client.get("/api/prediction/M002/history")
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M002"
    assert data["count"] >= 1


def test_get_prediction_machine_not_found(client):
    response = client.get("/api/prediction/UNKNOWN_M_99")
    assert response.status_code == 404
    assert response.json()["code"] == "MACHINE_NOT_FOUND"
