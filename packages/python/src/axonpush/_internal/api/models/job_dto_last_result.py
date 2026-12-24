from enum import Enum


class JobDTOLastResult(str, Enum):
    CANCELLED = "cancelled"
    DEGRADED = "degraded"
    FAILED = "failed"
    REJECTED = "rejected"
    RUNNING = "running"
    SKIPPED = "skipped"
    SUCCEEDED = "succeeded"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
