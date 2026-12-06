from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_artifact_action import DropArtifactAction, DropArtifactActionDict
from .drop_storyboard_shot import DropStoryboardShot, DropStoryboardShotDict


class DropStoryboardArtifact(SdkBaseModel):
    """A storyboard, shot by shot."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    shot_count: int
    total_duration_seconds: Optional[float] = UNSET
    shots: list[DropStoryboardShot]
    actions: Optional[list[DropArtifactAction]] = UNSET
    """Only on GET /v1/engine/runs/{id}: what can be done to this item now."""


class DropStoryboardArtifactDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    shot_count: int
    total_duration_seconds: NotRequired[float]
    shots: list[DropStoryboardShotDict]
    actions: NotRequired[list[DropArtifactActionDict]]
