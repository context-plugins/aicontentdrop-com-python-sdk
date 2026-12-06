from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actor import ActorOrStr


class NextStep(SdkBaseModel):
    actor: Optional[ActorOrStr] = UNSET
    action: Optional[str] = UNSET
    why: Optional[str] = UNSET
    fallback_url: Optional[str] = UNSET


class NextStepDict(TypedDict):
    actor: NotRequired[ActorOrStr]
    action: NotRequired[str]
    why: NotRequired[str]
    fallback_url: NotRequired[str]
