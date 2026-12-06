from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status_drop_tool_group import StatusDropToolGroupOrStr
from .live import Live, LiveDict
from .source_drop_tool_group import SourceDropToolGroup, SourceDropToolGroupDict
from .tile import Tile, TileDict


class DropToolGroup(SdkBaseModel):
    """The drop's own narration of one piece of work: ``labels`` is [present tense, past tense], ``unit`` and ``count``
    say what was counted. Every capability narrates in this one shape."""

    group_key: str
    labels: list[str]
    unit: str
    status: StatusDropToolGroupOrStr
    count: Optional[float] = UNSET
    query: Optional[str] = UNSET
    stage: Optional[str] = UNSET
    progress: Optional[float] = UNSET
    tiles: Optional[list[Tile]] = UNSET
    live: OptionalNullable[Live] = UNSET
    """While a research step reads its source pages live: the path of this site's own frames route for that view. Null
    once the reading is over."""

    sources: Optional[list[SourceDropToolGroup]] = UNSET
    """The public source pages the step opened, https only."""


class DropToolGroupDict(TypedDict):
    group_key: str
    labels: list[str]
    unit: str
    status: StatusDropToolGroupOrStr
    count: NotRequired[float]
    query: NotRequired[str]
    stage: NotRequired[str]
    progress: NotRequired[float]
    tiles: NotRequired[list[TileDict]]
    live: NotRequired[LiveDict | None]
    sources: NotRequired[list[SourceDropToolGroupDict]]
