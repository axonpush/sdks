from enum import Enum


class IngestRuleDTOAction(str, Enum):
    DROP = "drop"
    SAMPLE = "sample"

    def __str__(self) -> str:
        return str(self.value)
