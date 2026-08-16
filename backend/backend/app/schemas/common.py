from datetime import datetime, timezone
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class HealthCheckResponse(BaseModel):
    """Health check response schema."""
    status: str = Field(default="healthy", description="System operational status")
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        description="Current server UTC timestamp",
    )
    version: str = Field(default="1.0.0", description="Backend service version")
    environment: str = Field(default="development", description="Execution environment")


class StandardErrorResponse(BaseModel):
    """Uniform structured error response."""
    error: str = Field(..., description="Human-readable error explanation")
    code: str = Field(..., description="Standardized machine error code")
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        description="UTC timestamp when error occurred",
    )
    details: Optional[Dict[str, Any]] = Field(default=None, description="Optional diagnostic details")
