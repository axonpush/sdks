from enum import Enum


class DatasetExportLicenceInputId(str, Enum):
    APACHE_2_0 = "apache-2.0"
    CC0_1_0 = "cc0-1.0"
    CC_BY_4_0 = "cc-by-4.0"
    CC_BY_NC_4_0 = "cc-by-nc-4.0"
    CC_BY_NC_SA_4_0 = "cc-by-nc-sa-4.0"
    CC_BY_SA_4_0 = "cc-by-sa-4.0"
    CDLA_PERMISSIVE_2_0 = "cdla-permissive-2.0"
    CDLA_SHARING_1_0 = "cdla-sharing-1.0"
    CUSTOM = "custom"
    MIT = "mit"
    ODBL = "odbl"
    ODC_BY = "odc-by"
    PROPRIETARY = "proprietary"

    def __str__(self) -> str:
        return str(self.value)
