from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentAuthClaimRequest(SdkBaseModel):
    client_id: str
    client_secret: str


class AgentAuthClaimRequestDict(TypedDict):
    client_id: str
    client_secret: str
