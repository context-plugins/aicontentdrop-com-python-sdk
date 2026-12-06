from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item import Item, ItemDict


class V1ModelsCostRequest(SdkBaseModel):
    items: list[Item]


class V1ModelsCostRequestDict(TypedDict):
    items: list[ItemDict]
