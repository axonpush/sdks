from enum import Enum


class DashboardSpecTimeRange(str, Enum):
    VALUE_0 = "15m"
    VALUE_1 = "1h"
    VALUE_2 = "6h"
    VALUE_3 = "24h"
    VALUE_4 = "7d"
    VALUE_5 = "14d"
    VALUE_6 = "30d"

    def __str__(self) -> str:
        return str(self.value)
