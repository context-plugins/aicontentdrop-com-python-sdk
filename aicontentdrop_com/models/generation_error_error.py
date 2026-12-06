from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerationErrorError(SdkBaseModel):
    """Error shape of the generation endpoints (shared with the website UI)."""

    error: str
    """Human-readable message"""

    code: Optional[str] = UNSET
    """Optional machine-readable code, e.g. INVALID_BILLING_MODE"""


class GenerationErrorErrorDict(TypedDict):
    error: str
    code: NotRequired[str]
