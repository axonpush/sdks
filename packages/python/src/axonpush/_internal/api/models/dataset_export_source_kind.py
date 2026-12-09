from enum import Enum


class DatasetExportSourceKind(str, Enum):
    DATASET = "dataset"
    QUEUE = "queue"
    TRACES = "traces"

    def __str__(self) -> str:
        return str(self.value)
