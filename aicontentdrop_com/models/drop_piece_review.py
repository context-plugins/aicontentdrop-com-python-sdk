from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.verdict import VerdictOrStr
from .offer import Offer, OfferDict
from .rubric import Rubric, RubricDict


class DropPieceReview(SdkBaseModel):
    """How a finished piece was reviewed, in words: a 0-100 score, a verdict, the reasons and the notes. It appears
    where ``features.judge`` on GET /v1/engine/lanes is on, once the piece has been looked at. No model id appears here:
    ``offer`` names the alternative by its product label."""

    score: int
    verdict: VerdictOrStr
    """``accept``: the piece stands. ``retry``: a retry with one change to the prompt was proposed. ``switch``: a retry
    on another model was proposed. ``accepted_with_notes``: a retry was wanted but not proposed, so the piece stands and
    ``offer`` says what else to try. ``unscored``: the piece was not reviewed this time."""

    reasons: list[str]
    rubric: Optional[Rubric] = UNSET
    """Each row scored 0 (fails), 1 (partly) or 2 (holds)."""

    notes: Optional[list[str]] = UNSET
    """Director's notes for this piece."""

    retry_of: Optional[str] = UNSET
    """Only on a piece that is itself a retry: the step it made again."""

    retry_task_id: Optional[str] = UNSET
    """The retry step this review proposed, when it proposed one. It is an ordinary step in the drop's ``tasks``: it
    waits for POST /v1/engine/runs/{id}/approve with its own quote, and nothing is charged unless it succeeds."""

    offer: Optional[Offer] = UNSET
    """Another model to try, named by its product label. When ``retry_task_id`` is set, approving that step is taking
    the offer; otherwise the piece's ``actions`` list carries the matching action."""

    judged_at: RFC3339DateTime


class DropPieceReviewDict(TypedDict):
    score: int
    verdict: VerdictOrStr
    reasons: list[str]
    rubric: NotRequired[RubricDict]
    notes: NotRequired[list[str]]
    retry_of: NotRequired[str]
    retry_task_id: NotRequired[str]
    offer: NotRequired[OfferDict]
    judged_at: RFC3339DateTime
