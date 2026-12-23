from enum import Enum


class DatasetExportSourceKind(str, Enum):
    TRACES = "traces"

    def __str__(self) -> str:
        return str(self.value)
