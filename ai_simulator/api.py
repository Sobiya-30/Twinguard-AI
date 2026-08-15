"""
api.py -- FastAPI entry-point for TwinGuard AI Simulator
=========================================================
Exposes the AI pipeline as a REST API for Sofi (backend) to consume.

Endpoints:
  GET  /reading/{machine_id}          Latest reading + full anomaly result
  POST /simulate/{machine_id}         Trigger a fault scenario
  POST /simulate/{machine_id}/clear   Clear fault, return to normal
  GET  /history/{machine_id}          Recent sensor history (no anomaly)
  GET  /health                        Liveness probe

Error codes:
  404  Unknown machine_id
  422  Unknown fault_type (returned as 400 for clarity)
"""

import sys
import os

# Allow importing sibling modules when run directly
sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from pipeline import get_session, _VALID_MACHINE_IDS
from simulator import FaultType

# ─── App setup ───────────────────────────────────────────────────────────────

app = FastAPI(
    title       = "TwinGuard AI Simulator",
    description = (
        "Synthetic sensor simulator + anomaly detection + risk scoring API "
        "for TwinGuard AI industrial predictive maintenance demo."
    ),
    version     = "0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins  = ["*"],   # Priya's dashboard can call this freely
    allow_methods  = ["*"],
    allow_headers  = ["*"],
)

# ─── Response Models ─────────────────────────────────────────────────────────

class ReadingResponse(BaseModel):
    machine_id:           str
    timestamp:            str
    temperature:          float
    vibration:            float
    speed:                float
    power:                float
    anomaly_detected:     bool
    risk_score:           int
    severity:             str
    anomaly_type:         str
    contributing_factors: List[str]
    explanation:          str
    recommended_action:   str


class HistoryEntry(BaseModel):
    machine_id:  str
    timestamp:   str
    temperature: float
    vibration:   float
    speed:       float
    power:       float


class SimulateRequest(BaseModel):
    fault_type: str   # "normal" | "overheating" | "high_vibration"


class SimulateResponse(BaseModel):
    machine_id:  str
    fault_type:  str
    status:      str
    message:     str


class HealthResponse(BaseModel):
    status:   str
    version:  str
    machines: List[str]

# ─── Helpers ─────────────────────────────────────────────────────────────────

def _resolve_session(machine_id: str):
    """Resolve session or raise 404."""
    try:
        return get_session(machine_id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

# ─── Routes ──────────────────────────────────────────────────────────────────

@app.get("/health", response_model=HealthResponse, tags=["Utility"])
def health_check():
    """Liveness probe."""
    return {
        "status":   "ok",
        "version":  "0.1.0",
        "machines": sorted(_VALID_MACHINE_IDS),
    }


@app.get(
    "/reading/{machine_id}",
    response_model=ReadingResponse,
    tags=["Sensor"],
    summary="Get latest sensor reading + anomaly analysis",
)
def get_reading(machine_id: str):
    """
    Returns the most recent sensor tick for *machine_id*, enriched with
    anomaly detection, risk score, severity, and recommended action.
    """
    session = _resolve_session(machine_id)
    try:
        output = session.get_current_output()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline error: {e}")
    return output


@app.post(
    "/simulate/{machine_id}",
    response_model=SimulateResponse,
    tags=["Simulation"],
    summary="Trigger a fault scenario",
)
def trigger_fault(machine_id: str, body: SimulateRequest):
    """
    Activates a fault scenario.  Valid fault_type values:
    - `normal`         — return to normal operation
    - `overheating`    — gradually ramp temperature up
    - `high_vibration` — gradually ramp vibration up
    """
    session = _resolve_session(machine_id)
    valid   = [f.value for f in FaultType]
    ft      = body.fault_type.lower().strip()
    if ft not in valid:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid fault_type '{ft}'. Valid options: {valid}",
        )
    try:
        session.trigger_fault(ft)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "machine_id": machine_id,
        "fault_type": ft,
        "status":     "active",
        "message":    f"Fault scenario '{ft}' activated for machine {machine_id}.",
    }


@app.post(
    "/simulate/{machine_id}/clear",
    response_model=SimulateResponse,
    tags=["Simulation"],
    summary="Clear fault, return to normal operation",
)
def clear_fault(machine_id: str):
    """Cancel any active fault and return the machine to normal operation."""
    session = _resolve_session(machine_id)
    session.clear_fault()
    return {
        "machine_id": machine_id,
        "fault_type": "normal",
        "status":     "cleared",
        "message":    f"Fault cleared. Machine {machine_id} returning to normal.",
    }


@app.get(
    "/history/{machine_id}",
    response_model=List[HistoryEntry],
    tags=["Sensor"],
    summary="Get recent sensor readings history",
)
def get_history(
    machine_id: str,
    n: int = Query(default=50, ge=1, le=200, description="Number of recent readings to return"),
):
    """
    Returns the last *n* raw sensor readings for *machine_id* (no anomaly
    data -- useful for plotting trends or debugging the simulator).
    """
    session = _resolve_session(machine_id)
    return session.get_history_output(n)
