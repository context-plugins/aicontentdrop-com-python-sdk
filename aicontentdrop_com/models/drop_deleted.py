from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drop_run import DropRun, DropRunDict


class DropDeleted(SdkBaseModel):
    success: bool
    run: Optional[DropRun] = UNSET
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""


class DropDeletedDict(TypedDict):
    success: bool
    run: NotRequired[DropRunDict]
