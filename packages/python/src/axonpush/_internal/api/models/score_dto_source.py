from enum import Enum


class ScoreDTOSource(str, Enum):
    ANNOTATION = "annotation"
    API = "api"
    EVAL = "eval"

    def __str__(self) -> str:
        return str(self.value)
