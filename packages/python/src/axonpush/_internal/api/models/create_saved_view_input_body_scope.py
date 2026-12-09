from enum import Enum


class CreateSavedViewInputBodyScope(str, Enum):
    TRACES = "traces"

    def __str__(self) -> str:
        return str(self.value)
