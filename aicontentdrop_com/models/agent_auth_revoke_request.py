from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentAuthRevokeRequest(SdkBaseModel):
    token: str


class AgentAuthRevokeRequestDict(TypedDict):
    token: str
