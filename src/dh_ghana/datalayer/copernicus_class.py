from datahub.datalayers.datasources.base_layer import (
    BaseLayer,
    LayerTimeResolution,
    LayerValueType,
    LayerCategoricalType,
)
from datahub.datalayers.datasources.copernicus_layer import CopernicusLayer


class CopernicusClass(CopernicusLayer):
    def __init__(self):
        super().__init__()
        self.value_type = LayerValueType.INTEGER
        self.categorical = LayerCategoricalType.NOMINAL
