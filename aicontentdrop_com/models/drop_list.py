from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_run import DropRun, DropRunDict


class DropList(SdkBaseModel):
    """The account's drops, newest first."""

    runs: list[DropRun]


class DropListDict(TypedDict):
    runs: list[DropRunDict]
