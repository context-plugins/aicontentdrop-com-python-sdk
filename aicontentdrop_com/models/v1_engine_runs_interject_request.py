from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1EngineRunsInterjectRequest(SdkBaseModel):
    text: str
    """What to fold into the current step."""


class V1EngineRunsInterjectRequestDict(TypedDict):
    text: str
