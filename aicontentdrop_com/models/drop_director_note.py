from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DropDirectorNote(SdkBaseModel):
    """One of the Director's notes: which direction the drop planned with, and why, in words."""

    skill: str
    why: str


class DropDirectorNoteDict(TypedDict):
    skill: str
    why: str
