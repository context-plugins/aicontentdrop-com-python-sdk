from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_run import DropRun, DropRunDict


class DropRunEnvelope(SdkBaseModel):
    """The drop after the write that was asked for."""

    run: DropRun
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""


class DropRunEnvelopeDict(TypedDict):
    run: DropRunDict
