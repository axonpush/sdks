from enum import Enum


class PlainQuerySource(str, Enum):
    MODEL = "model"
    RULES = "rules"

    def __str__(self) -> str:
        return str(self.value)
