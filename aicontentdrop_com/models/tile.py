from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Tile(SdkBaseModel):
    thumbnail: Optional[str] = UNSET
    title: Optional[str] = UNSET


class TileDict(TypedDict):
    thumbnail: NotRequired[str]
    title: NotRequired[str]
