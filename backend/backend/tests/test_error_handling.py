def test_structured_error_format_404(client):
    response = client.get("/api/machines/INVALID_ID_404")
    assert response.status_code == 404
    data = response.json()
    assert "error" in data
    assert "code" in data
    assert "timestamp" in data
    assert data["code"] == "MACHINE_NOT_FOUND"


def test_structured_error_format_422(client):
    response = client.post("/api/sensors", json={"invalid_key": 123})
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == "VALIDATION_ERROR"
    assert "timestamp" in data
    assert "details" in data


def test_structured_error_format_400(client):
    response = client.post(
        "/api/simulation",
        json={"machine_id": "M001", "fault_type": "quantum_fluctuation"},
    )
    assert response.status_code == 400
    data = response.json()
    assert data["code"] == "INVALID_FAULT_TYPE"
    assert "timestamp" in data
