from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result import Result, ResultDict


class V1BatchResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    """Operations received."""

    succeeded: Optional[int] = UNSET
    """Operations that returned 200."""

    results: Optional[list[Result]] = UNSET


class V1BatchResponseDict(TypedDict):
    count: NotRequired[int]
    succeeded: NotRequired[int]
    results: NotRequired[list[ResultDict]]
