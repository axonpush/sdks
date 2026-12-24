from enum import Enum


class EventDTOOutcome(str, Enum):
    CANCELLED = "cancelled"
    DEGRADED = "degraded"
    FAILED = "failed"
    REJECTED = "rejected"
    SKIPPED = "skipped"
    SUCCEEDED = "succeeded"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
