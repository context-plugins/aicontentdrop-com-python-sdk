from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_artifact_action import DropArtifactAction, DropArtifactActionDict
from .drop_media import DropMedia, DropMediaDict
from .drop_piece_review import DropPieceReview, DropPieceReviewDict


class DropMediaArtifact(SdkBaseModel):
    """One rendered video, image or ad. ``model_label`` is the product name, never an internal id. ``review`` appears
    once the piece has been reviewed; ``actions`` appears only on GET /v1/engine/runs/{id}, and only when there is
    something to offer."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    status: str
    """Where the piece is: ``queued``, ``generating`` or ``running``, ``done`` or ``succeeded``, or ``failed``.
    ``media.status`` says whether it can be shown."""

    url: Optional[str] = UNSET
    """Present only once ``media.status`` is ``ready``."""

    thumbnail: Optional[str] = UNSET
    media: DropMedia
    """Whether a piece of media is ready to show. ``url`` is present only while ``status`` is ``ready``."""

    model_label: Optional[str] = UNSET
    credits_used: Optional[float] = UNSET
    duration_seconds: Optional[float] = UNSET
    error: Optional[str] = UNSET
    review: Optional[DropPieceReview] = UNSET
    """How a finished piece was reviewed, in words: a 0-100 score, a verdict, the reasons and the notes. It appears
    where ``features.judge`` on GET /v1/engine/lanes is on, once the piece has been looked at. No model id appears here:
    ``offer`` names the alternative by its product label."""

    actions: Optional[list[DropArtifactAction]] = UNSET
    """What can be done to this piece now, for POST /v1/engine/runs/{id}/actions/{actionId}."""


class DropMediaArtifactDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    status: str
    url: NotRequired[str]
    thumbnail: NotRequired[str]
    media: DropMediaDict
    model_label: NotRequired[str]
    credits_used: NotRequired[float]
    duration_seconds: NotRequired[float]
    error: NotRequired[str]
    review: NotRequired[DropPieceReviewDict]
    actions: NotRequired[list[DropArtifactActionDict]]
