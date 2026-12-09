from enum import Enum


class QueueItemDTOStatus(str, Enum):
    COMPLETED = "completed"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
