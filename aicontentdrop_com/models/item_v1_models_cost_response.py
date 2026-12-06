from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .error_item import ErrorItem, ErrorItemDict


class ItemV1ModelsCostResponse(SdkBaseModel):
    index: Optional[int] = UNSET
    model_id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    credits_each: Optional[float] = UNSET
    quantity: Optional[int] = UNSET
    credits_total: OptionalNullable[float] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    error: OptionalNullable[ErrorItem] = UNSET


class ItemV1ModelsCostResponseDict(TypedDict):
    index: NotRequired[int]
    model_id: NotRequired[str]
    name: NotRequired[str]
    credits_each: NotRequired[float]
    quantity: NotRequired[int]
    credits_total: NotRequired[float | None]
    type_: NotRequired[str]
    error: NotRequired[ErrorItemDict | None]
