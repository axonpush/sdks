from enum import Enum


class ExperimentResultDTOStatus(str, Enum):
    FAILED = "failed"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)
