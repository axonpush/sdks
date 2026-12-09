from enum import Enum


class ExperimentTargetKind(str, Enum):
    PROMPT = "prompt"
    WEBHOOK = "webhook"

    def __str__(self) -> str:
        return str(self.value)
