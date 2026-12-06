from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type import IdentityTypeOrStr


class AgentAuthRegisterRequest(SdkBaseModel):
    client_name: Optional[str] = UNSET
    """How you want to be identified in our logs"""

    identity_type: Optional[IdentityTypeOrStr] = UNSET


class AgentAuthRegisterRequestDict(TypedDict):
    client_name: NotRequired[str]
    identity_type: NotRequired[IdentityTypeOrStr]
