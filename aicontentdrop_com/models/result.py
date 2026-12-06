from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .error_result import ErrorResult, ErrorResultDict


class Result(SdkBaseModel):
    id: Optional[str] = UNSET
    status: Optional[int] = UNSET
    """HTTP status this operation would have returned on its own."""

    body: OptionalNullable[dict[str, Any]] = UNSET
    """The operation result, or null when it failed."""

    error: OptionalNullable[ErrorResult] = UNSET


class ResultDict(TypedDict):
    id: NotRequired[str]
    status: NotRequired[int]
    body: NotRequired[dict[str, Any] | None]
    error: NotRequired[ErrorResultDict | None]
