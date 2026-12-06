from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .api_key import ApiKey, ApiKeyDict


class V1MeResponse(SdkBaseModel):
    id: UUID
    username: OptionalNullable[str] = UNSET
    email: OptionalNullable[EmailStr] = UNSET
    credits: float
    """Remaining credit balance"""

    plan: str | None
    """free | starter | professional | ultra | enterprise_max"""

    api_key: Optional[ApiKey] = UNSET


class V1MeResponseDict(TypedDict):
    id: UUID
    username: NotRequired[str | None]
    email: NotRequired[EmailStr | None]
    credits: float
    plan: str | None
    api_key: NotRequired[ApiKeyDict]
