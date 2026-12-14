from enum import Enum


class CreateOrganizationInputBodyClientCountBand(str, Enum):
    VALUE_0 = "1-3"
    VALUE_1 = "4-10"
    VALUE_2 = "10+"

    def __str__(self) -> str:
        return str(self.value)
