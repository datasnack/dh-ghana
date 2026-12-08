from datahub.datalayers.datasources.base_layer import LayerValueType
from datahub.datalayers.datasources.dhs_layer import DhsLayer


class DhsHousehold(DhsLayer):
    def __init__(self) -> None:
        super().__init__()
        self.value_type = LayerValueType.FLOAT
        self.format_suffix = "n"

    def get_indicators(self) -> list[str]:
        return ["HC_MEMB_H_MNM"]

    def get_countries(self) -> list[str]:
        return ["GH"]
