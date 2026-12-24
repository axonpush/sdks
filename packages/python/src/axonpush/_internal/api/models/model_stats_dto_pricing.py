from enum import Enum


class ModelStatsDTOPricing(str, Enum):
    NO_USAGE = "no_usage"
    PARTIAL = "partial"
    PRICED = "priced"
    UNPRICED = "unpriced"

    def __str__(self) -> str:
        return str(self.value)
