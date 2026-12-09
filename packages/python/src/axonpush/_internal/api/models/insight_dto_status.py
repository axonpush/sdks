from enum import Enum


class InsightDTOStatus(str, Enum):
    ACKNOWLEDGED = "acknowledged"
    IGNORED = "ignored"
    OPEN = "open"
    RESOLVED = "resolved"

    def __str__(self) -> str:
        return str(self.value)
