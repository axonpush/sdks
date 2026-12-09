from enum import Enum


class EvaluatorBodyLevel(str, Enum):
    CONVERSATION = "conversation"
    SPAN = "span"
    TRACE = "trace"

    def __str__(self) -> str:
        return str(self.value)
