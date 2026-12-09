from enum import Enum


class PromptVersionBodyType(str, Enum):
    CHAT = "chat"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
