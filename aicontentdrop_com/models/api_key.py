from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ApiKey(SdkBaseModel):
    name: OptionalNullable[str] = UNSET
    scopes: Optional[list[str]] = UNSET
    daily_credit_limit: OptionalNullable[int] = UNSET
    """Max credits this key may spend per UTC day; null = unlimited"""


class ApiKeyDict(TypedDict):
    name: NotRequired[str | None]
    scopes: NotRequired[list[str]]
    daily_credit_limit: NotRequired[int | None]
