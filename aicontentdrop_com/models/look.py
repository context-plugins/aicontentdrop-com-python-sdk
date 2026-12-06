from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Look(SdkBaseModel):
    """The visual style."""

    register: str
    """The style in a phrase."""

    palette: Optional[list[str]] = UNSET
    notes: Optional[str] = UNSET


class LookDict(TypedDict):
    register: str
    palette: NotRequired[list[str]]
    notes: NotRequired[str]
