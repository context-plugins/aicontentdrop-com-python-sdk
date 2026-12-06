from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_question import DropQuestion, DropQuestionDict
from .enums.source_drop_questions_artifact import SourceDropQuestionsArtifactOrStr


class DropQuestionsArtifact(SdkBaseModel):
    """The questions a drop is waiting on, at ``current``. Answer them with POST /v1/engine/runs/{id}/answer, keyed by
    their ids."""

    id: Literal["current"] = "current"
    questions: list[DropQuestion]
    asked_at: RFC3339DateTime
    answered_at: Optional[RFC3339DateTime] = UNSET
    """Present once they were answered."""

    source: SourceDropQuestionsArtifactOrStr
    """``intake`` when the brief itself was unsettled; ``turn`` when a planning turn asked."""


class DropQuestionsArtifactDict(TypedDict):
    id: Literal["current"]
    questions: list[DropQuestionDict]
    asked_at: RFC3339DateTime
    answered_at: NotRequired[RFC3339DateTime]
    source: SourceDropQuestionsArtifactOrStr
