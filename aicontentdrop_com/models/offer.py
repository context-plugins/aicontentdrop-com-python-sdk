from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Offer(SdkBaseModel):
    """Another model to try, named by its product label. When ``retry_task_id`` is set, approving that step is taking
    the offer; otherwise the piece's ``actions`` list carries the matching action."""

    label: str
    """The words on the offer, e.g. "Try the other model"."""

    model_label: Optional[str] = UNSET
    """The other model's product name."""


class OfferDict(TypedDict):
    label: str
    model_label: NotRequired[str]
