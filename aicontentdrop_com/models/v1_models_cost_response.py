from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class V1ModelsCostResponse(SdkBaseModel):
    model_id: str
    name: Optional[str] = UNSET
    credits_each: float
    quantity: Optional[int] = UNSET
    credits_total: float
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")


class V1ModelsCostResponseDict(TypedDict):
    model_id: str
    name: NotRequired[str]
    credits_each: float
    quantity: NotRequired[int]
    credits_total: float
    type_: NotRequired[TypeOrStr]
