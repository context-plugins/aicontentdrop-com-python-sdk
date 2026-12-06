from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_with_code import ErrorWithCode, ErrorWithCodeDict


class ErrorError(SdkBaseModel):
    """Every failure on the agent-facing surfaces (/v1, /graphql, /ask, /agent, /mcp) uses this envelope, on every
    status code. An HTML error page from these paths is a bug."""

    error: ErrorWithCode


class ErrorErrorDict(TypedDict):
    error: ErrorWithCodeDict
