from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mcp import Mcp, McpDict


class V1Response(SdkBaseModel):
    name: Optional[str] = UNSET
    version: Optional[str] = UNSET
    documentation: Optional[str] = UNSET
    authentication: Optional[str] = UNSET
    endpoints: Optional[dict[str, str]] = UNSET
    mcp: Optional[Mcp] = UNSET


class V1ResponseDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    documentation: NotRequired[str]
    authentication: NotRequired[str]
    endpoints: NotRequired[dict[str, str]]
    mcp: NotRequired[McpDict]
