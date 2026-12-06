from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DropBoardArtifact(SdkBaseModel):
    """The board this drop builds on, with its link."""

    id: str
    created_at: Optional[RFC3339DateTime] = UNSET
    name: str
    card_count: int
    link: str


class DropBoardArtifactDict(TypedDict):
    id: str
    created_at: NotRequired[RFC3339DateTime]
    name: str
    card_count: int
    link: str
