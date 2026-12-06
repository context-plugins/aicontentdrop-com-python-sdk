from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1EngineRunsAnswerRequest(SdkBaseModel):
    revision: Optional[int] = UNSET
    """Optional. When given it must be the drop's current revision."""

    answers: dict[str, str]
    """Question id to the answer, as plain strings."""


class V1EngineRunsAnswerRequestDict(TypedDict):
    revision: NotRequired[int]
    answers: dict[str, str]
