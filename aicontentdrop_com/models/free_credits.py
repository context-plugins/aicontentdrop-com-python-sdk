from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FreeCredits(SdkBaseModel):
    amount: Optional[int] = UNSET
    granted_when: Optional[str] = UNSET
    granted_now: Optional[bool] = UNSET
    """Always false here. Credits are released on email confirmation."""

    card_required: Optional[bool] = UNSET


class FreeCreditsDict(TypedDict):
    amount: NotRequired[int]
    granted_when: NotRequired[str]
    granted_now: NotRequired[bool]
    card_required: NotRequired[bool]
