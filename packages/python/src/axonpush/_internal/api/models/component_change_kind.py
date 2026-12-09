from enum import Enum


class ComponentChangeKind(str, Enum):
    MODEL = "model"
    PROMPT = "prompt"
    PROVIDER = "provider"
    TOOL = "tool"
    VERSION = "version"

    def __str__(self) -> str:
        return str(self.value)
