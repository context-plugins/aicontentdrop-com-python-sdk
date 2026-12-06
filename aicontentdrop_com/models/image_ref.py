from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageRef(SdkBaseModel):
    url: str
    role: Optional[str] = UNSET
    """e.g. reference_image, first_frame, last_frame"""


class ImageRefDict(TypedDict):
    url: str
    role: NotRequired[str]
