from enum import Enum


class OrganizationDTOAccountType(str, Enum):
    AGENCY = "agency"
    COMPANY = "company"
    INDIVIDUAL = "individual"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)
