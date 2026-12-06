from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Item(SdkBaseModel):
    model_id: str
    quantity: int = 1


class ItemDict(TypedDict):
    model_id: str
    quantity: NotRequired[int]
