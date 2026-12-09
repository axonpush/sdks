from enum import Enum


class CreateOutputBodyMode(str, Enum):
    ANOMALY = "anomaly"
    THRESHOLD = "threshold"

    def __str__(self) -> str:
        return str(self.value)
