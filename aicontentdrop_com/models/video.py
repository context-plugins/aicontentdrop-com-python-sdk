from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Video(SdkBaseModel):
    id: str
    status: str
    """generating | completed | failed | timeout"""

    title: OptionalNullable[str] = UNSET
    model: OptionalNullable[str] = UNSET
    prompt: OptionalNullable[str] = UNSET
    duration: OptionalNullable[float] = UNSET
    aspect_ratio: OptionalNullable[str] = UNSET
    credits_used: Optional[float] = UNSET
    video_url: OptionalNullable[str] = UNSET
    """Populated when status is completed"""

    thumbnail_url: OptionalNullable[str] = UNSET
    error_message: OptionalNullable[str] = UNSET
    """Populated when status is failed"""

    created_at: OptionalNullable[RFC3339DateTime] = UNSET


class VideoDict(TypedDict):
    id: str
    status: str
    title: NotRequired[str | None]
    model: NotRequired[str | None]
    prompt: NotRequired[str | None]
    duration: NotRequired[float | None]
    aspect_ratio: NotRequired[str | None]
    credits_used: NotRequired[float]
    video_url: NotRequired[str | None]
    thumbnail_url: NotRequired[str | None]
    error_message: NotRequired[str | None]
    created_at: NotRequired[RFC3339DateTime | None]
