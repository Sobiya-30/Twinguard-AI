from datetime import datetime, timezone
from typing import Any, Dict, Optional
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


class AppException(Exception):
    """Base application exception."""

    def __init__(
        self,
        message: str,
        code: str = "INTERNAL_ERROR",
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}


class MachineNotFoundError(AppException):
    def __init__(self, machine_id: str):
        super().__init__(
            message=f"Machine '{machine_id}' was not found",
            code="MACHINE_NOT_FOUND",
            status_code=status.HTTP_404_NOT_FOUND,
            details={"machine_id": machine_id},
        )


class InvalidSensorDataError(AppException):
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="INVALID_SENSOR_DATA",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=details,
        )


class SimulationFaultError(AppException):
    def __init__(self, fault_type: str, allowed: list):
        super().__init__(
            message=f"Unsupported fault type '{fault_type}'. Allowed: {', '.join(allowed)}",
            code="INVALID_FAULT_TYPE",
            status_code=status.HTTP_400_BAD_REQUEST,
            details={"fault_type": fault_type, "allowed": allowed},
        )


class AlertNotFoundError(AppException):
    def __init__(self, alert_id: str):
        super().__init__(
            message=f"Alert '{alert_id}' was not found",
            code="ALERT_NOT_FOUND",
            status_code=status.HTTP_404_NOT_FOUND,
            details={"alert_id": alert_id},
        )


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    """Standardized error response handler for custom application exceptions."""
    payload = {
        "error": exc.message,
        "code": exc.code,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    if exc.details:
        payload["details"] = exc.details
    return JSONResponse(status_code=exc.status_code, content=payload)


async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Standardized handler for Pydantic schema validation errors."""
    error_messages = []
    for err in exc.errors():
        field = ".".join(str(loc) for loc in err.get("loc", []))
        msg = err.get("msg", "Invalid value")
        error_messages.append(f"{field}: {msg}")

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Validation error in incoming request",
            "code": "VALIDATION_ERROR",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "details": {"errors": error_messages},
        },
    )


async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Fallback handler to prevent unhandled internal stack traces from leaking."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "An internal server error occurred",
            "code": "INTERNAL_SERVER_ERROR",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    )
