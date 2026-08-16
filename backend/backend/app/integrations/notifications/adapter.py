import threading
from typing import List
from app.core.logging import logger
from app.integrations.notifications.interface import NotificationInterface
from app.schemas.alert import AlertResponse


class MockNotificationAdapter(NotificationInterface):
    """
    Mock Notification Adapter that logs alert dispatches and records them in-memory.
    Replaceable with RealWhatsAppAdapter or RealSMSAdapter.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._sent_alerts: List[AlertResponse] = []

    def send_alert(self, alert: AlertResponse) -> bool:
        with self._lock:
            self._sent_alerts.append(alert)
            logger.info(
                f"[NOTIFICATION DISPATCH] [{alert.severity.value}] Machine={alert.machine_id}: {alert.message}"
            )
            return True

    def get_sent_notifications(self) -> List[AlertResponse]:
        with self._lock:
            return list(self._sent_alerts)
