from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ErrorWithCode(SdkBaseModel):
    code: CodeOrStr
    """Stable machine-readable code. Branch on this, never on the message text."""

    message: str
    """Human-readable explanation that names the failing field or resource, and what to do next."""

    retry_after_seconds: Optional[int] = UNSET
    """Present on 429. Mirrors the Retry-After header. Wait this long before retrying; retrying sooner extends the
    window."""

    documentation: Optional[str] = UNSET
    """URL explaining this class of error."""

    field: Optional[str] = UNSET
    """Present on validation failures: the request field at fault."""


class ErrorWithCodeDict(TypedDict):
    code: CodeOrStr
    message: str
    retry_after_seconds: NotRequired[int]
    documentation: NotRequired[str]
    field: NotRequired[str]
