from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SourceDropToolGroup(SdkBaseModel):
    url: str
    title: Optional[str] = UNSET
    capture_url: Optional[str] = UNSET
    """This site's own copy of the page as it was read. Absent when the page was blocked."""

    read_at: Optional[RFC3339DateTime] = UNSET
    blocked: Optional[bool] = UNSET
    """A login wall or an error page: nothing of it was kept."""

    label: str
    """Which source the page belongs to, by its public name."""


class SourceDropToolGroupDict(TypedDict):
    url: str
    title: NotRequired[str]
    capture_url: NotRequired[str]
    read_at: NotRequired[RFC3339DateTime]
    blocked: NotRequired[bool]
    label: str
