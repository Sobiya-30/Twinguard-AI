# TwinGuard AI — Backend & System Integration Engine

> **Lead Architect & Developer:** SOFI (Project Leader)  
> **Role Scope:** Backend Architecture, REST APIs, Inter-Module Integration Layer, Error Handling, Telemetry Pipeline, and Automated Testing.

---

## 1. System Architecture Overview

TwinGuard AI is an affordable AI-powered Digital Twin and predictive maintenance platform tailored for MSMEs. The backend serves as the central orchestrator connecting sensor streams, AI anomaly detection, simulation tools, databases, notification systems, and the frontend dashboard.

```
       +-------------------------------------------------------------+
       |                 IoT Sensors / Synthetic Streams            |
       +-------------------------------------------------------------+
                                      │
                                      ▼ [POST /api/sensors]
       +-------------------------------------------------------------+
       |               TWINGUARD AI BACKEND ENGINE                   |
       |                                                             |
       |  [API Routers] (FastAPI)                                    |
       |      /health | /machines | /sensors | /simulation |         |
       |      /prediction | /alerts                                  |
       |                                                             |
       |  [Service Layer] (Orchestration & State Management)         |
       |      SensorService  |  SimulationService  |  AlertService   |
       |                                                             |
       |  [Abstract Integration Layer (ABC Contracts)]                |
       |      AIInterface    | SimulatorInterface | RepositoryInterface
       +-------------------------------------------------------------+
           │                    │                     │
           ▼                    ▼                     ▼
     [AI Module]         [Simulator Module]    [Database Module]
   (Anomaly/Risk)      (Doms Fault Engine)   (PostgreSQL/Mongo)
           │
           ▼ (If High/Critical)
   [Notification Module]
    (WhatsApp / SMS)
           │
           ▼ (REST Polling / Fetch)
   [Frontend Dashboard]
```

---

## 2. Getting Started & Installation

### Prerequisites
- Python 3.10+ (Tested on Python 3.14)
- Git

### Installation Steps
```bash
# 1. Navigate to the backend directory
cd backend

# 2. Create and activate a virtual environment (optional but recommended)
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
```

### Running the Backend Server
```bash
# Start local development server with auto-reload
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Once running:
- **Interactive OpenAPI / Swagger Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc Documentation:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Direct Health Check:** [http://localhost:8000/api/health](http://localhost:8000/api/health)

---

## 3. Environment Variables Configuration

Create a `.env` file from `.env.example`:

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `APP_NAME` | string | `TwinGuard AI Backend` | Application display name |
| `APP_ENV` | string | `development` | Runtime environment (`development`, `production`) |
| `APP_PORT` | integer | `8000` | HTTP listening port |
| `APP_HOST` | string | `0.0.0.0` | Bind IP address |
| `DEBUG` | boolean | `True` | Enable auto-reload and verbose logging |
| `API_PREFIX` | string | `/api` | Base URL prefix for all REST routes |
| `CORS_ORIGINS` | string | `http://localhost:3000,http://localhost:5173,...` | Allowed CORS origins for frontend |
| `AI_PROVIDER` | string | `mock` | `mock` or `real` AI module provider |
| `SIMULATOR_PROVIDER` | string | `mock` | `mock` or `real` simulator engine |
| `DATABASE_PROVIDER` | string | `mock` | `mock` or `postgres` repository |
| `NOTIFICATION_PROVIDER`| string | `mock` | `mock` or `whatsapp` provider |

---

## 4. REST API Reference

### Health Check
- **`GET /api/health`**
  - **Response (`200 OK`):**
    ```json
    {
      "status": "healthy",
      "timestamp": "2026-08-16T10:30:00Z",
      "version": "1.0.0",
      "environment": "development"
    }
    ```

---

### Machine Digital Twin
- **`GET /api/machines`**
  - **Response (`200 OK`):**
    ```json
    {
      "total": 3,
      "machines": [
        {
          "machine_id": "M001",
          "name": "CNC Milling Spindle A",
          "type": "Electric Spindle Motor",
          "location": "Floor 1 - Line A",
          "health_status": "NORMAL",
          "risk_score": 12,
          "last_updated": "2026-08-16T10:30:00Z",
          "latest_temperature": 72.0,
          "latest_vibration": 3.1,
          "latest_speed": 1450.0,
          "latest_power": 3.2
        }
      ]
    }
    ```
- **`GET /api/machines/{machine_id}`**
  - Returns detailed status for a single machine twin.

---

### Sensor Telemetry Ingestion
- **`POST /api/sensors`**
  - **Request Body:**
    ```json
    {
      "machine_id": "M001",
      "timestamp": "2026-08-16T10:30:00Z",
      "temperature": 72.5,
      "vibration": 3.2,
      "speed": 1450.0,
      "power": 3.1
    }
    ```
  - **Response (`201 Created`):**
    ```json
    {
      "id": "SEN-A8F19B20",
      "machine_id": "M001",
      "timestamp": "2026-08-16T10:30:00Z",
      "temperature": 72.5,
      "vibration": 3.2,
      "speed": 1450.0,
      "power": 3.1
    }
    ```
- **`GET /api/sensors/{machine_id}`**
  - Retrieves latest recorded sensor telemetry.
- **`GET /api/sensors/{machine_id}/history?limit=50`**
  - Retrieves historical time-series data for charting.

---

### Fault Simulation
- **`POST /api/simulation`**
  - **Request Body:**
    ```json
    {
      "machine_id": "M001",
      "fault_type": "overheating"
    }
    ```
  - **Supported Faults:** `"overheating"`, `"excessive_vibration"`, `"bearing_wear"`, `"power_surge"`, `"reset_normal"`
  - **Response (`200 OK`):**
    ```json
    {
      "machine_id": "M001",
      "fault_type": "overheating",
      "simulated_sensor_data": {
        "id": "SEN-3C28A1",
        "machine_id": "M001",
        "temperature": 92.5,
        "vibration": 4.8,
        "speed": 1450.0,
        "power": 4.2
      },
      "prediction": {
        "machine_id": "M001",
        "risk_score": 85,
        "severity": "CRITICAL",
        "anomaly": true,
        "reason": "Critical overheating (92.5°C > 90°C)",
        "recommended_action": "Emergency shutdown and inspect cooling loop"
      },
      "message": "Simulated fault 'overheating' successfully injected into M001"
    }
    ```

---

### AI Prediction & Health Diagnosis
- **`GET /api/prediction/{machine_id}`**
  - **Response (`200 OK`):**
    ```json
    {
      "machine_id": "M001",
      "risk_score": 85,
      "severity": "CRITICAL",
      "anomaly": true,
      "reason": "Critical overheating (92.5°C > 90°C)",
      "recommended_action": "Emergency shutdown and inspect cooling loop",
      "timestamp": "2026-08-16T10:30:00Z"
    }
    ```
- **`GET /api/prediction/{machine_id}/history`**
  - Retrieves prediction risk score history over time.

---

### Alerts Management
- **`GET /api/alerts?machine_id=M001&severity=CRITICAL`**
  - Query active and historical alerts with optional filters.
- **`POST /api/alerts`**
  - **Request Body:**
    ```json
    {
      "machine_id": "M001",
      "severity": "HIGH",
      "message": "High vibration and rising temperature detected",
      "timestamp": "2026-08-16T10:30:00Z"
    }
    ```
  - **Response (`201 Created`):**
    ```json
    {
      "id": "ALT-6A10FC71",
      "machine_id": "M001",
      "severity": "HIGH",
      "message": "High vibration and rising temperature detected",
      "timestamp": "2026-08-16T10:30:00Z",
      "resolved": false,
      "dispatched_to_notifications": true
    }
    ```

---

## 5. Team Integration Contracts & Adapters

### 🤖 1. AI Team Integration Guide
To connect your ML anomaly detection / risk scoring model:
1. Inherit from `AIInterface` in `app/integrations/ai/interface.py`:
   ```python
   from app.integrations.ai.interface import AIInterface
   from app.schemas.sensor import SensorDataCreate
   from app.schemas.prediction import PredictionResponse

   class RealAIAdapter(AIInterface):
       def analyze(self, sensor_data: SensorDataCreate, history=None) -> PredictionResponse:
           # Call your ML model inference
           return PredictionResponse(
               machine_id=sensor_data.machine_id,
               risk_score=calculated_score,
               severity="HIGH",
               anomaly=True,
               reason="Model detected bearing frequency spike",
               recommended_action="Inspect bearing assembly"
           )
   ```
2. Replace `_ai_instance` in `app/api/deps.py` or toggle `AI_PROVIDER=real`.

---

### 🏭 2. Simulator Team Integration Guide
To plug in Doms' synthetic sensor simulator:
1. Inherit from `SimulatorInterface` in `app/integrations/simulator/interface.py`:
   ```python
   from app.integrations.simulator.interface import SimulatorInterface
   from app.schemas.sensor import SensorDataCreate

   class DomsSimulatorAdapter(SimulatorInterface):
       def inject_fault(self, machine_id: str, fault_type: str, current_data=None) -> SensorDataCreate:
           # Generate physics-based synthetic telemetry
           return SensorDataCreate(...)
   ```

---

### 💾 3. Database Team Integration Guide
To connect PostgreSQL, MongoDB, or TimescaleDB:
1. Inherit from `DatabaseRepositoryInterface` in `app/integrations/database/interface.py`.
2. Implement methods: `save_sensor_data`, `get_sensor_history`, `save_prediction`, `get_machine`, `save_alert`, etc.
3. Switch `_repository_instance` in `app/api/deps.py`.

---

### 🔔 4. Alerts & Notifications Team Guide
To connect Twilio WhatsApp or SMS:
1. Inherit from `NotificationInterface` in `app/integrations/notifications/interface.py`.
2. Implement `send_alert(alert: AlertResponse) -> bool`.

---

### 💻 5. Frontend Dashboard Integration Guide
- Connect dashboard HTTP client (Axios/Fetch) to `http://localhost:8000/api`.
- Fetch machine twins list: `GET /api/machines`
- Fetch live telemetry: `GET /api/sensors/{machine_id}`
- Fetch AI anomaly explanation: `GET /api/prediction/{machine_id}`
- Trigger fault simulations directly from dashboard buttons: `POST /api/simulation`
- Fetch active alert feed: `GET /api/alerts`

---

## 6. Running Automated Tests

All tests are implemented with `pytest` covering all endpoints, error handling, validation, adapters, and end-to-end integration:

```bash
# Run complete test suite
python -m pytest tests -v
```

Test coverage includes:
- `test_health.py`: Liveness and metadata verification
- `test_machines.py`: Machine listing, detail retrieval, and twin creation
- `test_sensors.py`: Telemetry ingestion, history retrieval, and validation
- `test_simulation.py`: Fault injection and error conditions
- `test_predictions.py`: AI anomaly diagnosis and prescriptive action checks
- `test_alerts.py`: Alert creation, severity filtering, and dispatch logic
- `test_error_handling.py`: Standardized JSON error response validation (400, 404, 422)
- `test_integrations.py`: Unit tests for AI, Simulator, Database, and Notification adapters
- `test_e2e_pipeline.py`: Full end-to-end telemetry -> AI -> health status -> alert pipeline
