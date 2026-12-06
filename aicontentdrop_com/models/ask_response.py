from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .result_ai_content_drop_discovery_api import ResultAiContentDropDiscoveryApi, ResultAiContentDropDiscoveryApiDict


class AskResponse(SdkBaseModel):
    meta: Meta = Field(alias="_meta")
    query: str
    results: list[ResultAiContentDropDiscoveryApi]
    capabilities: Optional[dict[str, Any]] = UNSET


class AskResponseDict(TypedDict):
    meta: MetaDict
    query: str
    results: list[ResultAiContentDropDiscoveryApiDict]
    capabilities: NotRequired[dict[str, Any]]
