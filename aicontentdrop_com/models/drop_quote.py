from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.approved_by import ApprovedByOrStr
from .enums.refusal import RefusalOrStr


class DropQuote(SdkBaseModel):
    """A priced step, signed by this server. ``credits`` is the ceiling; nothing is charged unless the step succeeds."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    credits: float
    expires_at: RFC3339DateTime
    """When the price lapses. On a kept price (``kept``), when it stops being kept."""

    for_: str = Field(alias="for")
    """What this quote buys, in words."""

    approved: Optional[bool] = UNSET
    approved_at: Optional[RFC3339DateTime] = UNSET
    approved_by: Optional[ApprovedByOrStr] = UNSET
    """Present only when the drop's own credit limit approved this price, not a person."""

    approved_limit: Optional[float] = UNSET
    """The credit limit that approved it, beside ``approved_by``."""

    declined: Optional[bool] = UNSET
    refusal: Optional[RefusalOrStr] = UNSET
    """A refusal approving cannot lift: ``over_budget`` (the step would pass the drop's credit limit; raise it with
    PATCH budget_credits) or ``no_limit`` (the drop goes ahead on its own with no limit set)."""

    kept: Optional[bool] = UNSET
    """Only on GET /v1/engine/runs/{id}: a step that made a try on this price keeps it, so it stays answerable until
    ``expires_at``."""

    kept_lapsed: Optional[bool] = UNSET
    """Only on GET /v1/engine/runs/{id}: a kept price whose life is over; its step will not run again."""


class DropQuoteDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    credits: float
    expires_at: RFC3339DateTime
    for_: str
    approved: NotRequired[bool]
    approved_at: NotRequired[RFC3339DateTime]
    approved_by: NotRequired[ApprovedByOrStr]
    approved_limit: NotRequired[float]
    declined: NotRequired[bool]
    refusal: NotRequired[RefusalOrStr]
    kept: NotRequired[bool]
    kept_lapsed: NotRequired[bool]
