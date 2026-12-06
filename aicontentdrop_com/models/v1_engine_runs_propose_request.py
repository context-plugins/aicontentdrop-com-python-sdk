from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1EngineRunsProposeRequest(SdkBaseModel):
    url: str
    """The page to read."""


class V1EngineRunsProposeRequestDict(TypedDict):
    url: str
