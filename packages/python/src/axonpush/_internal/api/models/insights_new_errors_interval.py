from enum import Enum


class InsightsNewErrorsInterval(str, Enum):
    AUTO = "auto"
    VALUE_1 = "1m"
    VALUE_2 = "5m"
    VALUE_3 = "15m"
    VALUE_4 = "1h"
    VALUE_5 = "6h"
    VALUE_6 = "1d"

    def __str__(self) -> str:
        return str(self.value)
