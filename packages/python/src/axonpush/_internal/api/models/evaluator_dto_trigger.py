from enum import Enum


class EvaluatorDTOTrigger(str, Enum):
    INGEST = "ingest"
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
