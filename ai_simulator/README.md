# TwinGuard AI -- AI + Synthetic Sensor Simulator Module

> **Branch**: `feature/ai-simulator`
> **Owner**: AI/Simulator role
> **Last updated**: 2026-08-15

---

## Overview

This module generates synthetic industrial sensor data, detects anomalies,
computes an explainable risk score, and exposes everything via a FastAPI
service for the backend (Sofi) to consume.

It is **self-contained** -- no database, no frontend code.  It runs as its
own process and Sofi calls it over HTTP.

---

## Module Structure

```
ai_simulator/
  simulator.py        # Step 1-2: Synthetic sensor data + fault ramp
  anomaly_detector.py # Step 3:   Rolling Z-score anomaly detection
  risk_scoring.py     # Step 4:   0-100 explainable risk score
  explain.py          # Step 5:   Contributing factors + recommended actions
  pipeline.py         # Orchestration: wires all modules together
  api.py              # Step 7:   FastAPI REST service
  requirements.txt    # Python dependencies
  smoke_test.py       # Quick end-to-end test (no server needed)
```

---

## How to Run Locally

### 1. Install dependencies

```bash
cd ai_simulator
pip install -r requirements.txt
```

### 2. Start the API server

```bash
uvicorn api:app --reload --port 8001
```

The interactive API docs are at: http://localhost:8001/docs

### 3. Quick smoke test (no server required)

```bash
python smoke_test.py
```

---

## REST API Reference

Base URL: `http://localhost:8001`

### GET `/reading/{machine_id}`

Returns the latest sensor reading enriched with anomaly detection, risk
score, and recommended action.

**Valid machine IDs**: `M001`, `M002`, `M003`

**Example response:**

```json
{
  "machine_id": "M001",
  "timestamp": "2026-08-15T14:30:00.123456+00:00",
  "temperature": 91.2,
  "vibration": 7.8,
  "speed": 1450.0,
  "power": 3.1,
  "anomaly_detected": true,
  "risk_score": 86,
  "severity": "CRITICAL",
  "anomaly_type": "HIGH_VIBRATION",
  "contributing_factors": [
    "Vibration is significantly above baseline (z-score=4.71)"
  ],
  "explanation": "Vibration is significantly above the normal baseline.",
  "recommended_action": "Inspect motor and bearing for wear. Check alignment and fastener torque."
}
```

---

### POST `/simulate/{machine_id}`

Trigger a fault scenario. The fault ramps up gradually on each subsequent
tick.

**Request body:**

```json
{ "fault_type": "high_vibration" }
```

**Valid `fault_type` values:**

| Value           | Effect                                               |
|-----------------|------------------------------------------------------|
| `normal`        | Return to normal operation (same as /clear)          |
| `overheating`   | Temperature climbs +2.5 °C per tick                  |
| `high_vibration`| Vibration climbs +0.55 mm/s per tick                 |

**Example response:**

```json
{
  "machine_id": "M001",
  "fault_type": "high_vibration",
  "status": "active",
  "message": "Fault scenario 'high_vibration' activated for machine M001."
}
```

---

### POST `/simulate/{machine_id}/clear`

Cancel any active fault and return the machine to normal operation.

---

### GET `/history/{machine_id}?n=50`

Returns the last *n* raw sensor readings (no anomaly data).
`n` defaults to 50; max is 200.

---

### GET `/health`

Liveness probe.

```json
{ "status": "ok", "version": "0.1.0", "machines": ["M001", "M002", "M003"] }
```

---

## Baseline Assumptions (Prototype)

> These are illustrative ranges chosen for demo clarity, **not** real
> industrial specifications.

| Parameter   | Normal Range    | Unit  | Drift σ / tick |
|-------------|-----------------|-------|----------------|
| temperature | 60 – 70         | °C    | 0.3            |
| vibration   | 1.0 – 2.5       | mm/s  | 0.08           |
| speed       | 1440 – 1510     | RPM   | 2.0            |
| power       | 2.5 – 3.5       | kW    | 0.05           |

---

## Anomaly Detection Algorithm

- **Method**: Rolling Z-score threshold
- **Window size**: 30 readings
- **Z-score threshold**: 2.5 (readings more than 2.5 std-devs from rolling
  mean are flagged)
- **Minimum readings before detection**: 10
- **Rationale**: 2.5σ is slightly more sensitive than the classic 3σ
  outlier rule, appropriate for a safety-first demo where missing a fault
  costs more than a false alarm.

---

## Risk Score Thresholds

| Score Range | Severity | Meaning                                        |
|-------------|----------|------------------------------------------------|
| 0 – 25      | NORMAL   | Routine variation; no action needed            |
| 26 – 60     | WARNING  | Investigate soon; check sensor trends          |
| 61 – 100    | CRITICAL | Stop machine or escalate to technician         |

> **Note**: The risk score is a rule-based explainable metric, **not** a
> calibrated probability of failure.

---

## Demo Walkthrough

1. Start the server: `uvicorn api:app --reload --port 8001`
2. Poll `GET /reading/M001` -- risk score should be ~8–15 (NORMAL)
3. Send `POST /simulate/M001` with `{ "fault_type": "high_vibration" }`
4. Keep polling `GET /reading/M001` every second
5. Watch risk score climb: ~12 → 28 → 45 → 67 → 86 over ~7–10 ticks
6. Severity flips WARNING → CRITICAL with explanation and recommended action
7. Send `POST /simulate/M001/clear` to stop the fault

---

## Integration Notes (for Sofi)

- The simulator auto-ticks every 1 second in a background thread.
- Field names in the JSON response are **provisional** -- confirm before
  final backend integration.
- CORS is enabled for all origins so Priya`s dashboard can call directly
  during the demo (Sofi can restrict this before production).
- Machine IDs are hard-coded as M001/M002/M003. Sofi can extend
  `_VALID_MACHINE_IDS` in `pipeline.py` to match the real database.
