from enum import Enum


class CreateOutputBodyState(str, Enum):
    CRITICAL = "critical"
    NO_DATA = "no_data"
    OK = "ok"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
