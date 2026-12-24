from enum import Enum


class ItemKind(str, Enum):
    ACTIVITY = "activity"
    CASE = "case"
    ERROR = "error"
    EVENT = "event"
    LOG = "log"
    SPAN = "span"

    def __str__(self) -> str:
        return str(self.value)
