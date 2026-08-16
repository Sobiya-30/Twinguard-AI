def test_create_and_get_alerts(client):
    payload = {
        "machine_id": "M001",
        "severity": "HIGH",
        "message": "High vibration and rising temperature detected",
        "timestamp": "2026-08-16T10:30:00Z",
    }
    create_res = client.post("/api/alerts", json=payload)
    assert create_res.status_code == 201
    created_data = create_res.json()
    assert created_data["machine_id"] == "M001"
    assert created_data["severity"] == "HIGH"
    assert created_data["dispatched_to_notifications"] is True
    assert "id" in created_data

    # Query all alerts
    list_res = client.get("/api/alerts")
    assert list_res.status_code == 200
    list_data = list_res.json()
    assert list_data["total"] >= 1


def test_filter_alerts_by_machine_and_severity(client):
    client.post(
        "/api/alerts",
        json={
            "machine_id": "M001",
            "severity": "CRITICAL",
            "message": "Critical motor overheat",
        },
    )
    client.post(
        "/api/alerts",
        json={
            "machine_id": "M002",
            "severity": "LOW",
            "message": "Routine maintenance notice",
        },
    )

    # Filter by machine
    res_m1 = client.get("/api/alerts?machine_id=M001")
    assert res_m1.status_code == 200
    for a in res_m1.json()["alerts"]:
        assert a["machine_id"] == "M001"

    # Filter by severity
    res_crit = client.get("/api/alerts?severity=CRITICAL")
    assert res_crit.status_code == 200
    for a in res_crit.json()["alerts"]:
        assert a["severity"] == "CRITICAL"


def test_create_alert_machine_not_found(client):
    response = client.post(
        "/api/alerts",
        json={
            "machine_id": "NON_EXISTENT",
            "severity": "HIGH",
            "message": "Test alert",
        },
    )
    assert response.status_code == 404
    assert response.json()["code"] == "MACHINE_NOT_FOUND"
