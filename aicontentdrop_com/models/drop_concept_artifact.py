from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_artifact_action import DropArtifactAction, DropArtifactActionDict


class DropConceptArtifact(SdkBaseModel):
    """One angle, bound to the research rows it rests on."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    angle: str
    hook: Optional[str] = UNSET
    rationale: Optional[str] = UNSET
    evidence: Optional[list[str]] = UNSET
    """Ids in ``research`` this concept rests on."""

    actions: Optional[list[DropArtifactAction]] = UNSET
    """Only on GET /v1/engine/runs/{id}: what can be done to this item now."""


class DropConceptArtifactDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    angle: str
    hook: NotRequired[str]
    rationale: NotRequired[str]
    evidence: NotRequired[list[str]]
    actions: NotRequired[list[DropArtifactActionDict]]
