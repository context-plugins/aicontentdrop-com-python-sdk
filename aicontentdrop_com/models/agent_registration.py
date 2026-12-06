from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type import IdentityTypeOrStr


class AgentRegistration(SdkBaseModel):
    """201 from POST /agent/auth/register. One unauthenticated call returns a usable read-scope bearer token — no email,
    no human, no approval."""

    client_id: str
    client_secret: Optional[str] = UNSET
    """Shown once. Needed only to claim the client against a real account later."""

    client_name: Optional[str] = UNSET
    identity_type: Optional[IdentityTypeOrStr] = UNSET
    access_token: str
    """Send as ``Authorization: Bearer <token>``."""

    token_type: Literal["Bearer"] = "Bearer"
    expires_in: int
    """Seconds until expiry (86400)."""

    expires_at: Optional[int] = UNSET
    """Unix seconds."""

    scope: Literal["read"] = "read"
    """Read only. This token cannot spend credits."""

    claim_uri: Optional[str] = UNSET
    revocation_uri: Optional[str] = UNSET
    documentation: Optional[str] = UNSET
    note: Optional[str] = UNSET


class AgentRegistrationDict(TypedDict):
    client_id: str
    client_secret: NotRequired[str]
    client_name: NotRequired[str]
    identity_type: NotRequired[IdentityTypeOrStr]
    access_token: str
    token_type: Literal["Bearer"]
    expires_in: int
    expires_at: NotRequired[int]
    scope: Literal["read"]
    claim_uri: NotRequired[str]
    revocation_uri: NotRequired[str]
    documentation: NotRequired[str]
    note: NotRequired[str]
