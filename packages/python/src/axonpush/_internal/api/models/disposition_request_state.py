from enum import Enum


class DispositionRequestState(str, Enum):
    ACKNOWLEDGED = "acknowledged"
    ASSIGNED = "assigned"
    CANCELLED = "cancelled"
    DISMISSED = "dismissed"
    OPEN = "open"
    RESOLVED = "resolved"
    WAIVED = "waived"

    def __str__(self) -> str:
        return str(self.value)
