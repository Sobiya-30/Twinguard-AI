from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from app.api import api_router
from app.core.config import settings
from app.core.errors import (
    AppException,
    app_exception_handler,
    generic_exception_handler,
    validation_exception_handler,
)
from app.core.logging import logger
from app.schemas.common import HealthCheckResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown lifecycle event handler."""
    logger.info(f"Starting {settings.APP_NAME} in [{settings.APP_ENV}] mode...")
    logger.info(f"API endpoints available under prefix '{settings.API_PREFIX}'")
    logger.info("Pluggable Adapters loaded: AI, Simulator, Database, Notifications")
    yield
    logger.info(f"Shutting down {settings.APP_NAME}...")


def create_app() -> FastAPI:
    """FastAPI Application Factory."""
    app = FastAPI(
        title="TwinGuard AI — Central Backend & Integration API",
        description=(
            "Predictive Maintenance and AI-powered Digital Twin platform for MSMEs. "
            "Acts as the central integration hub connecting IoT sensor streams, AI anomaly detection, "
            "fault simulation, and frontend dashboards."
        ),
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    # 1. CORS Configuration
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 2. Standardized Global Error Handlers
    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

    # 3. Mount Main API Router (/api/...)
    app.include_router(api_router, prefix=settings.API_PREFIX)

    # 4. Root Health Check for standard load balancers / cloud platforms
    @app.get("/health", response_model=HealthCheckResponse, include_in_schema=False)
    def root_health():
        return HealthCheckResponse(
            status="healthy",
            version="1.0.0",
            environment=settings.APP_ENV,
        )

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.DEBUG,
    )
