from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FreeTier(SdkBaseModel):
    available: bool
    credits: int
    price_usd: Optional[float] = UNSET
    card_required: Optional[bool] = UNSET
    allocation: Literal["one_time"] = "one_time"
    """Granted once, on email confirmation, and stamped so it cannot be replayed."""

    renews: Optional[bool] = UNSET
    email_confirmation_required: Optional[bool] = UNSET
    signup_url: Optional[str] = UNSET
    agent_signup: Optional[str] = UNSET
    """POST here with the human's address to have a magic link sent; an agent cannot complete signup alone."""


class FreeTierDict(TypedDict):
    available: bool
    credits: int
    price_usd: NotRequired[float]
    card_required: NotRequired[bool]
    allocation: Literal["one_time"]
    renews: NotRequired[bool]
    email_confirmation_required: NotRequired[bool]
    signup_url: NotRequired[str]
    agent_signup: NotRequired[str]
