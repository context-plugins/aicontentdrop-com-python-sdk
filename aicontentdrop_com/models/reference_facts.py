from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cast import Cast, CastDict
from .look import Look, LookDict
from .reference_shot import ReferenceShot, ReferenceShotDict


class ReferenceFacts(SdkBaseModel):
    """What was seen in a reference, in words only: no frame, thumbnail or link to the media ever appears here. An
    answer always carries every list, empty when nothing of that kind was seen."""

    summary: str
    """The reference in a few sentences."""

    shots: Optional[list[ReferenceShot]] = UNSET
    """One entry per shot, in order."""

    cast: Optional[list[Cast]] = UNSET
    """The people and characters in it."""

    look: Look
    """The visual style."""

    lines: Optional[list[str]] = UNSET
    """Dialogue or on-screen words heard or read, in order."""

    duration_seconds: Optional[float] = Field(default=UNSET, alias="durationSeconds")
    frame_count: int = Field(alias="frameCount")
    """How many frames were read to write this."""


class ReferenceFactsDict(TypedDict):
    summary: str
    shots: NotRequired[list[ReferenceShotDict]]
    cast: NotRequired[list[CastDict]]
    look: LookDict
    lines: NotRequired[list[str]]
    duration_seconds: NotRequired[float]
    frame_count: int
