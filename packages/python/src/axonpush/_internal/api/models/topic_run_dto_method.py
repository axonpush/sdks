from enum import Enum


class TopicRunDTOMethod(str, Enum):
    EMBEDDING = "embedding"
    NGRAM = "ngram"

    def __str__(self) -> str:
        return str(self.value)
