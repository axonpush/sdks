from enum import Enum


class ImportInputBodyFormat(str, Enum):
    CSV = "csv"
    JSON = "json"
    JSONL = "jsonl"

    def __str__(self) -> str:
        return str(self.value)
