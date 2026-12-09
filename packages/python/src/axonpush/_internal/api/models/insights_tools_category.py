from enum import Enum


class InsightsToolsCategory(str, Enum):
    AGENT = "agent"
    ALL = "all"

    def __str__(self) -> str:
        return str(self.value)
