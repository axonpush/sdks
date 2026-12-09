from enum import Enum


class EventQueryOutputBodyKind(str, Enum):
    EVENTS = "events"
    TABLE = "table"
    TIMESERIES = "timeseries"

    def __str__(self) -> str:
        return str(self.value)
