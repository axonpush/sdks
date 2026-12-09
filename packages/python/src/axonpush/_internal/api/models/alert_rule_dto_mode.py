from enum import Enum


class AlertRuleDTOMode(str, Enum):
    ANOMALY = "anomaly"
    THRESHOLD = "threshold"

    def __str__(self) -> str:
        return str(self.value)
