from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Cast(SdkBaseModel):
    key: str
    """A short handle for this person or character, the same in every shot."""

    role: str
    look: str
    """How they look, in words."""


class CastDict(TypedDict):
    key: str
    role: str
    look: str
