def test_full_end_to_end_lifecycle(client):
    # Step 1: Verify Initial Machine State (NORMAL)
    res_m = client.get("/api/machines/M001")
    assert res_m.status_code == 200
    assert res_m.json()["health_status"] == "NORMAL"

    # Step 2: Ingest Baseline Sensor Reading
    res_sensor = client.post(
        "/api/sensors",
        json={
            "machine_id": "M001",
            "timestamp": "2026-08-16T10:00:00Z",
            "temperature": 71.0,
            "vibration": 3.0,
            "speed": 1450.0,
            "power": 3.1,
        },
    )
    assert res_sensor.status_code == 201

    # Step 3: Check Baseline Prediction
    res_pred1 = client.get("/api/prediction/M001")
    assert res_pred1.status_code == 200
    assert res_pred1.json()["anomaly"] is False
    assert res_pred1.json()["risk_score"] < 40

    # Step 4: Inject Fault Simulation (Overheating)
    res_sim = client.post(
        "/api/simulation",
        json={"machine_id": "M001", "fault_type": "overheating"},
    )
    assert res_sim.status_code == 200
    sim_data = res_sim.json()
    assert sim_data["simulated_sensor_data"]["temperature"] >= 90.0

    # Step 5: Machine Health has transitioned to CRITICAL / WARNING
    res_m_after = client.get("/api/machines/M001")
    assert res_m_after.status_code == 200
    assert res_m_after.json()["health_status"] in ("WARNING", "CRITICAL")
    assert res_m_after.json()["risk_score"] >= 70

    # Step 6: Prediction endpoint reflects Explainable AI reason and action
    res_pred2 = client.get("/api/prediction/M001")
    assert res_pred2.status_code == 200
    pred2_data = res_pred2.json()
    assert pred2_data["anomaly"] is True
    assert "overheating" in pred2_data["reason"].lower()
    assert len(pred2_data["recommended_action"]) > 0

    # Step 7: Alert automatically generated in Alerts API
    res_alerts = client.get("/api/alerts?machine_id=M001")
    assert res_alerts.status_code == 200
    alerts = res_alerts.json()["alerts"]
    assert len(alerts) >= 1
    assert alerts[0]["machine_id"] == "M001"
    assert alerts[0]["dispatched_to_notifications"] is True

    # Step 8: Reset simulation back to normal
    res_reset = client.post(
        "/api/simulation",
        json={"machine_id": "M001", "fault_type": "reset_normal"},
    )
    assert res_reset.status_code == 200
    res_m_reset = client.get("/api/machines/M001")
    assert res_m_reset.status_code == 200
    assert res_m_reset.json()["health_status"] == "NORMAL"
