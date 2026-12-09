from enum import Enum


class TraceSummaryDTOCategory(str, Enum):
    AGENT = "agent"
    APPLICATION = "application"

    def __str__(self) -> str:
        return str(self.value)
