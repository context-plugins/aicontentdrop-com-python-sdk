from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DropQuestion(SdkBaseModel):
    """One short question the drop needs answered before it can plan. Answer with POST /v1/engine/runs/{id}/answer,
    keyed by ``id``."""

    id: str
    question: str
    options: Optional[list[str]] = UNSET
    allow_free_text: Optional[bool] = UNSET


class DropQuestionDict(TypedDict):
    id: str
    question: str
    options: NotRequired[list[str]]
    allow_free_text: NotRequired[bool]
