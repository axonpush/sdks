from enum import Enum


class SavedViewDTOScope(str, Enum):
    TRACES = "traces"

    def __str__(self) -> str:
        return str(self.value)
