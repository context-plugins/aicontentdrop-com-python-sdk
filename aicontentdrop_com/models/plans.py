from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credit_pack import CreditPack, CreditPackDict
from .free_tier import FreeTier, FreeTierDict
from .plans_with_id import PlansWithId, PlansWithIdDict


class Plans(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    currency: Literal["usd"] = "usd"
    billing_model: Optional[str] = UNSET
    """Post-deduct: credits are charged only when a generation succeeds, so there is no refund path."""

    free_tier: FreeTier
    plans: list[PlansWithId]
    credit_packs: list[CreditPack]
    """One-time top-ups. Credits from a pack do not expire with the billing period."""

    per_model_costs: Optional[str] = UNSET
    documentation: Optional[str] = UNSET


class PlansDict(TypedDict):
    object_: Literal["list"]
    currency: Literal["usd"]
    billing_model: NotRequired[str]
    free_tier: FreeTierDict
    plans: list[PlansWithIdDict]
    credit_packs: list[CreditPackDict]
    per_model_costs: NotRequired[str]
    documentation: NotRequired[str]
