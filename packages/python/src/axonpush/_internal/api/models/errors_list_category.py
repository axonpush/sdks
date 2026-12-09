from enum import Enum


class ErrorsListCategory(str, Enum):
    ALL = "all"
    APPLICATION = "application"
    HTTP_CLIENT = "http_client"

    def __str__(self) -> str:
        return str(self.value)
