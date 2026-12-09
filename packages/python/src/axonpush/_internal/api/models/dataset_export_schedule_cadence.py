from enum import Enum


class DatasetExportScheduleCadence(str, Enum):
    DAILY = "daily"
    HOURLY = "hourly"
    NONE = "none"
    WEEKLY = "weekly"

    def __str__(self) -> str:
        return str(self.value)
