from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.response_type import ResponseTypeOrStr


class Meta(SdkBaseModel):
    response_type: ResponseTypeOrStr
    """Which answer set the query was routed to"""

    version: str
    """NLWeb contract version"""

    site: Optional[str] = UNSET
    protocol: Optional[str] = UNSET
    documentation: Optional[str] = UNSET


class MetaDict(TypedDict):
    response_type: ResponseTypeOrStr
    version: str
    site: NotRequired[str]
    protocol: NotRequired[str]
    documentation: NotRequired[str]
