from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_run import DropRun, DropRunDict
from .drop_task import DropTask, DropTaskDict


class DropApproved(SdkBaseModel):
    """The drop and the step, after the decision was recorded."""

    run: DropRun
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""

    task: DropTask
    """One step of a drop. A step that can charge credits is parked in ``waiting_approval`` with ``quoteId`` set until
    it is answered; the inputs and outputs a producer saw are not part of this projection."""


class DropApprovedDict(TypedDict):
    run: DropRunDict
    task: DropTaskDict
