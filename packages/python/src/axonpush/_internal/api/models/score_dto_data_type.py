from enum import Enum


class ScoreDTODataType(str, Enum):
    BOOLEAN = "boolean"
    CATEGORICAL = "categorical"
    CORRECTION = "correction"
    NUMERIC = "numeric"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
