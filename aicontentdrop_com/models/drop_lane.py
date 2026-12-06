from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.id import IdOrStr


class DropLane(SdkBaseModel):
    """One recipe a drop can follow, as this account may use it today."""

    id: IdOrStr
    label: str
    """The recipe's name as a person reads it."""

    open: bool
    """Whether this account may use it today."""

    reason: Optional[str] = UNSET
    """Why not, when ``open`` is false."""

    durations: list[int]
    """The running times it serves, in seconds."""


class DropLaneDict(TypedDict):
    id: IdOrStr
    label: str
    open: bool
    reason: NotRequired[str]
    durations: list[int]
