from enum import Enum


class EvaluatorRunDTOStatus(str, Enum):
    FAILED = "failed"
    OK = "ok"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
