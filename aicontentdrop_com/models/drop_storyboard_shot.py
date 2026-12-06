from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DropStoryboardShot(SdkBaseModel):
    """One shot as a person reads it: its place, kind, length, caption and spoken line."""

    index: Optional[int] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    duration_seconds: Optional[float] = UNSET
    caption: Optional[str] = UNSET
    voice_line: Optional[str] = UNSET


class DropStoryboardShotDict(TypedDict):
    index: NotRequired[int]
    type_: NotRequired[str]
    duration_seconds: NotRequired[float]
    caption: NotRequired[str]
    voice_line: NotRequired[str]
