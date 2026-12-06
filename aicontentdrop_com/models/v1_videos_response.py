from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .video import Video, VideoDict


class V1VideosResponse(SdkBaseModel):
    count: int
    videos: list[Video]
    has_more: Optional[bool] = UNSET
    """Whether another page exists"""

    next_cursor: OptionalNullable[str] = UNSET
    """Pass as ``cursor`` to fetch the next page; null at the end"""

    next_url: OptionalNullable[str] = UNSET
    """Ready-made URL for the next page"""


class V1VideosResponseDict(TypedDict):
    count: int
    videos: list[VideoDict]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
    next_url: NotRequired[str | None]
