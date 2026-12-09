from enum import Enum


class RunTopicsInputBodySource(str, Enum):
    ASKS = "asks"
    FAILURES = "failures"

    def __str__(self) -> str:
        return str(self.value)
