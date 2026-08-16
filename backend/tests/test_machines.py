def test_get_all_machines(client):
    response = client.get("/api/machines")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert data["total"] >= 3
    machine_ids = [m["machine_id"] for m in data["machines"]]
    assert "M001" in machine_ids
    assert "M002" in machine_ids
    assert "M003" in machine_ids


def test_get_machine_by_id_success(client):
    response = client.get("/api/machines/M001")
    assert response.status_code == 200
    data = response.json()
    assert data["machine_id"] == "M001"
    assert data["health_status"] == "NORMAL"
    assert "latest_temperature" in data
    assert "risk_score" in data


def test_get_machine_not_found(client):
    response = client.get("/api/machines/UNKNOWN_MACHINE_999")
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == "MACHINE_NOT_FOUND"
    assert "UNKNOWN_MACHINE_999" in data["error"]


def test_register_machine(client):
    payload = {
        "machine_id": "M004",
        "name": "Packaging Conveyor 4",
        "type": "Belt Drive Motor",
        "location": "Warehouse C",
    }
    response = client.post("/api/machines", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["machine_id"] == "M004"
    assert data["name"] == "Packaging Conveyor 4"

    # Verify retrieval
    get_res = client.get("/api/machines/M004")
    assert get_res.status_code == 200
    assert get_res.json()["name"] == "Packaging Conveyor 4"
