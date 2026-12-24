from enum import Enum


class ErrorsListSparkline(str, Enum):
    INCLUDE = "include"
    OMIT = "omit"

    def __str__(self) -> str:
        return str(self.value)
