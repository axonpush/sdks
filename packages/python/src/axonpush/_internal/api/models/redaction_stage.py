from enum import Enum


class RedactionStage(str, Enum):
    BOTH = "both"
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
