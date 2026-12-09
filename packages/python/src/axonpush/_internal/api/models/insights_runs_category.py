from enum import Enum


class InsightsRunsCategory(str, Enum):
    AGENT = "agent"
    ALL = "all"

    def __str__(self) -> str:
        return str(self.value)
