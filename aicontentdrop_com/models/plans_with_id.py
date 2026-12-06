from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class PlansWithId(SdkBaseModel):
    id: str
    name: str
    price_usd_per_month: float
    price_usd_per_month_billed_annually: OptionalNullable[float] = UNSET
    """Monthly rate when billed annually, not a yearly total. Null when the plan has no annual option."""

    credits_per_month: int
    max_quality: Optional[str] = UNSET
    popular: Optional[bool] = UNSET
    features: Optional[list[str]] = UNSET
    checkout_url: Optional[str] = UNSET


class PlansWithIdDict(TypedDict):
    id: str
    name: str
    price_usd_per_month: float
    price_usd_per_month_billed_annually: NotRequired[float | None]
    credits_per_month: int
    max_quality: NotRequired[str]
    popular: NotRequired[bool]
    features: NotRequired[list[str]]
    checkout_url: NotRequired[str]
