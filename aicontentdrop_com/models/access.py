from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Access(SdkBaseModel):
    allowed: bool
    """Whether this account may start drops."""

    reason: Optional[str] = UNSET
    """Why not, in one sentence. Present only when ``allowed`` is false."""

    required: Literal["professional"] = "professional"
    """The lowest plan that may start drops."""


class AccessDict(TypedDict):
    allowed: bool
    reason: NotRequired[str]
    required: Literal["professional"]
