from enum import Enum


class UpdateInsightInputBodyStatus(str, Enum):
    ACKNOWLEDGED = "acknowledged"
    IGNORED = "ignored"
    OPEN = "open"
    RESOLVED = "resolved"

    def __str__(self) -> str:
        return str(self.value)
