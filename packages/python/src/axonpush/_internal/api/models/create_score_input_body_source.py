from enum import Enum


class CreateScoreInputBodySource(str, Enum):
    ANNOTATION = "annotation"
    API = "api"

    def __str__(self) -> str:
        return str(self.value)
