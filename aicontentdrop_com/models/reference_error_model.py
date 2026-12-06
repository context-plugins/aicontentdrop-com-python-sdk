from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_insufficientscope import CodeInsufficientscopeOrStr
from .enums.error_vision_unavailable import ErrorVisionUnavailableOrStr


class ReferenceErrorModel(SdkBaseModel):
    """A refusal from the reference routes. ``error`` is the code to branch on and ``message`` the sentence a person
    reads. Every code except ``reference_unreadable`` is answered before anything is stored, and ``vision_unavailable``,
    ``analysis_cap``, ``reference_busy`` and ``insufficient_scope`` before any of the body is read."""

    error: ErrorVisionUnavailableOrStr
    code: Optional[CodeInsufficientscopeOrStr] = UNSET
    """Only on ``insufficient_scope``: the engine's own code for the same refusal."""

    message: str
    """What went wrong, in plain words."""

    reset_at: Optional[RFC3339DateTime] = UNSET
    """Only on ``analysis_cap``: when this account's reference reads for the day start again."""


class ReferenceErrorModelDict(TypedDict):
    error: ErrorVisionUnavailableOrStr
    code: NotRequired[CodeInsufficientscopeOrStr]
    message: str
    reset_at: NotRequired[RFC3339DateTime]
