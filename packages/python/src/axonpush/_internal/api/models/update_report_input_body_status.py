from enum import Enum


class UpdateReportInputBodyStatus(str, Enum):
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
