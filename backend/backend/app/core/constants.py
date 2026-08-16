from enum import Enum


class HealthStatus(str, Enum):
    """Centralized machine health status levels."""
    NORMAL = "NORMAL"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"


class SeverityLevel(str, Enum):
    """Centralized severity classification."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class FaultType(str, Enum):
    """Supported fault injection scenarios."""
    OVERHEATING = "overheating"
    EXCESSIVE_VIBRATION = "excessive_vibration"
    BEARING_WEAR = "bearing_wear"
    POWER_SURGE = "power_surge"
    RESET_NORMAL = "reset_normal"
