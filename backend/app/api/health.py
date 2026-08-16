from fastapi import APIRouter
from app.core.config import settings
from app.schemas.common import HealthCheckResponse

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    summary="System Health & Status Check",
    description="Returns backend liveness status, server time, version, and running environment.",
)
def get_health_status():
    return HealthCheckResponse(
        status="healthy",
        version="1.0.0",
        environment=settings.APP_ENV,
    )
