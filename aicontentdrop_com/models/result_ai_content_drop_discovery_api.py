from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResultAiContentDropDiscoveryApi(SdkBaseModel):
    url: str
    name: str
    site: str
    score: float
    """Relevance, 0-100"""

    description: str
    schema_object: Optional[dict[str, Any]] = UNSET
    """Schema.org representation of the item"""


class ResultAiContentDropDiscoveryApiDict(TypedDict):
    url: str
    name: str
    site: str
    score: float
    description: str
    schema_object: NotRequired[dict[str, Any]]
