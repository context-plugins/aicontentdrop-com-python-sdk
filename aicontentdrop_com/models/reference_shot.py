from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.beat_tag import BeatTagOrStr


class ReferenceShot(SdkBaseModel):
    """One shot of a reference, in plain words."""

    index: int
    size: str
    """The shot size: close-up, medium, wide and so on."""

    camera: str
    """What the camera does: static, slow push-in, handheld follow and so on."""

    action: str
    """What happens in the shot."""

    beat_tags: Optional[list[BeatTagOrStr]] = Field(default=UNSET, alias="beatTags")
    """The kinds of beat the shot carries."""

    duration_seconds: Optional[float] = Field(default=UNSET, alias="durationSeconds")


class ReferenceShotDict(TypedDict):
    index: int
    size: str
    camera: str
    action: str
    beat_tags: NotRequired[list[BeatTagOrStr]]
    duration_seconds: NotRequired[float]
