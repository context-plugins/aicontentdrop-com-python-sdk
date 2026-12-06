from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreditPack(SdkBaseModel):
    id: str
    credits: int
    price_usd: float
    usd_per_credit: Optional[float] = UNSET
    one_time: Optional[bool] = UNSET


class CreditPackDict(TypedDict):
    id: str
    credits: int
    price_usd: float
    usd_per_credit: NotRequired[float]
    one_time: NotRequired[bool]
