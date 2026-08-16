from fastapi import APIRouter
from app.api.health import router as health_router
from app.api.machines import router as machines_router
from app.api.sensors import router as sensors_router
from app.api.simulation import router as simulation_router
from app.api.predictions import router as predictions_router
from app.api.alerts import router as alerts_router

api_router = APIRouter()
api_router.include_router(health_router, tags=["Health"])
api_router.include_router(machines_router, prefix="/machines", tags=["Machines"])
api_router.include_router(sensors_router, prefix="/sensors", tags=["Sensors"])
api_router.include_router(simulation_router, prefix="/simulation", tags=["Simulation"])
api_router.include_router(predictions_router, prefix="/prediction", tags=["Predictions"])
api_router.include_router(alerts_router, prefix="/alerts", tags=["Alerts"])

__all__ = ["api_router"]
