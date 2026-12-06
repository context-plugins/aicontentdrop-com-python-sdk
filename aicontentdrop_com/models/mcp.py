from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Mcp(SdkBaseModel):
    endpoint: Optional[str] = UNSET
    transport: Optional[str] = UNSET


class McpDict(TypedDict):
    endpoint: NotRequired[str]
    transport: NotRequired[str]
