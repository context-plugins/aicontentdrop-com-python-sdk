from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentTokenClaim(SdkBaseModel):
    """200 from POST /agent/auth/claim — a refreshed token for an already-registered client."""

    access_token: str
    token_type: Literal["Bearer"] = "Bearer"
    expires_in: int
    expires_at: Optional[int] = UNSET
    scope: Literal["read"] = "read"
    documentation: Optional[str] = UNSET


class AgentTokenClaimDict(TypedDict):
    access_token: str
    token_type: Literal["Bearer"]
    expires_in: int
    expires_at: NotRequired[int]
    scope: Literal["read"]
    documentation: NotRequired[str]
