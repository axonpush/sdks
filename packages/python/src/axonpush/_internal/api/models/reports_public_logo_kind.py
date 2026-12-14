from enum import Enum


class ReportsPublicLogoKind(str, Enum):
    CLIENT = "client"
    STUDIO = "studio"

    def __str__(self) -> str:
        return str(self.value)
