from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_artifact_action import DropArtifactAction, DropArtifactActionDict
from .enums.kind_drop_research_artifact import KindDropResearchArtifactOrStr


class DropResearchArtifact(SdkBaseModel):
    """One research row: an ad the search returned, or (``kind: format``) one of the platform's proven ad formats ranked
    against the brief. ``demo`` and ``analysed`` travel with every row, so a sample is never shown as observed and a
    metadata pass is never shown as watched."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    platform: Optional[str] = UNSET
    title: Optional[str] = UNSET
    thumbnail: Optional[str] = UNSET
    demo: bool
    """True for a sample row from a source that had no live data. Never presented as observed."""

    analysed: bool
    """True when this row carries a recorded analysis."""

    decoded: Optional[dict[str, Any]] = UNSET
    """The breakdown this drop paid for, when it did."""

    kind: Optional[KindDropResearchArtifactOrStr] = UNSET
    """Absent means an ad the search returned."""

    fit: Optional[float] = UNSET
    """Only on a format row: how well it fits the brief."""

    why_matched: Optional[str] = Field(default=UNSET, alias="whyMatched")
    """Why the row ranked where it did, in one line."""

    group: Optional[str] = UNSET
    confidence: Optional[float] = UNSET
    actions: Optional[list[DropArtifactAction]] = UNSET
    """Only on GET /v1/engine/runs/{id}: what can be done to this item now."""


class DropResearchArtifactDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
    title: NotRequired[str]
    thumbnail: NotRequired[str]
    demo: bool
    analysed: bool
    decoded: NotRequired[dict[str, Any]]
    kind: NotRequired[KindDropResearchArtifactOrStr]
    fit: NotRequired[float]
    why_matched: NotRequired[str]
    group: NotRequired[str]
    confidence: NotRequired[float]
    actions: NotRequired[list[DropArtifactActionDict]]
