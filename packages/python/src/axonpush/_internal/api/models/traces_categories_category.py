from enum import Enum


class TracesCategoriesCategory(str, Enum):
    AGENT = "agent"
    ALL = "all"
    APPLICATION = "application"

    def __str__(self) -> str:
        return str(self.value)
