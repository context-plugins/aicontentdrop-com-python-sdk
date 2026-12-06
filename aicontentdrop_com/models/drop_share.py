from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_run import DropRun, DropRunDict
from .share import Share, ShareDict


class DropShare(SdkBaseModel):
    """The public address for one drop. Minting is idempotent: asking twice returns the same link rather than retiring
    the one already sent."""

    share: Share
    run: DropRun
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""


class DropShareDict(TypedDict):
    share: ShareDict
    run: DropRunDict
