from abc import ABC, abstractmethod
from typing import List
from app.schemas.alert import AlertResponse


class NotificationInterface(ABC):
    """
    Abstract contract for Alerts / Notifications.
    
    The Notifications team will implement WhatsAppNotificationAdapter or SMSNotificationAdapter
    to connect external messaging services (e.g. Twilio, Meta Graph API).
    """

    @abstractmethod
    def send_alert(self, alert: AlertResponse) -> bool:
        """
        Dispatches high/critical alerts to external SMS/WhatsApp/Email sinks.
        Returns True if delivery succeeded.
        """
        pass

    @abstractmethod
    def get_sent_notifications(self) -> List[AlertResponse]:
        """Returns history of dispatched notifications (useful for inspection/tests)."""
        pass
