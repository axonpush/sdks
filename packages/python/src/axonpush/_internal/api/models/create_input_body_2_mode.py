from enum import Enum


class CreateInputBody2Mode(str, Enum):
    ANOMALY = "anomaly"
    THRESHOLD = "threshold"

    def __str__(self) -> str:
        return str(self.value)
