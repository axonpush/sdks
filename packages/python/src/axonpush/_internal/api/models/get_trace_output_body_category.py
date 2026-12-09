from enum import Enum


class GetTraceOutputBodyCategory(str, Enum):
    AGENT = "agent"
    APPLICATION = "application"

    def __str__(self) -> str:
        return str(self.value)
