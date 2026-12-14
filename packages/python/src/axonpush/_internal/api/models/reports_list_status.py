from enum import Enum


class ReportsListStatus(str, Enum):
    DRAFT = "draft"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
