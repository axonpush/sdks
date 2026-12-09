from enum import Enum


class EvaluatorBodyTrigger(str, Enum):
    INGEST = "ingest"
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
