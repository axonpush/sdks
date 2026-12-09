from enum import Enum


class DatasetExportRunDetailDTOStatus(str, Enum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    DELIVERING = "delivering"
    DELIVERY_FAILED = "delivery_failed"
    FAILED = "failed"
    QUEUED = "queued"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
