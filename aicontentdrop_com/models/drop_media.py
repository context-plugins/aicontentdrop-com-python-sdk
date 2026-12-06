from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_drop_media import StatusDropMediaOrStr


class DropMedia(SdkBaseModel):
    """Whether a piece of media is ready to show. ``url`` is present only while ``status`` is ``ready``."""

    status: StatusDropMediaOrStr


class DropMediaDict(TypedDict):
    status: StatusDropMediaOrStr
