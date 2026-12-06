from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item_v1_models_cost_response import ItemV1ModelsCostResponse, ItemV1ModelsCostResponseDict


class V1ModelsCostResponseEstimateCostBatch(SdkBaseModel):
    count: int
    credits_total: float
    """Sum across every item that resolved"""

    items: list[ItemV1ModelsCostResponse]


class V1ModelsCostResponseEstimateCostBatchDict(TypedDict):
    count: int
    credits_total: float
    items: list[ItemV1ModelsCostResponseDict]
