from enum import Enum


class ReportDTOStatus(str, Enum):
    DRAFT = "draft"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
