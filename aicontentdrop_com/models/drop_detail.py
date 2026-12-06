from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_message import DropMessage, DropMessageDict
from .drop_run import DropRun, DropRunDict
from .drop_task import DropTask, DropTaskDict


class DropDetail(SdkBaseModel):
    """One drop read in full: the drop itself, its transcript with the narration on each line, and its steps."""

    run: DropRun
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""

    messages: list[DropMessage]
    tasks: list[DropTask]


class DropDetailDict(TypedDict):
    run: DropRunDict
    messages: list[DropMessageDict]
    tasks: list[DropTaskDict]
