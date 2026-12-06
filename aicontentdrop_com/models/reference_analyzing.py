from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_image import KindImageOrStr


class ReferenceAnalyzing(SdkBaseModel):
    """The reference was stored and its reading goes on in the background: a clip longer than 30 seconds, or an image or
    short clip whose reading outlasted the wait. GET /v1/engine/references/{id} reaches ``ready``, or ``failed`` with
    ``error_message``, by itself. ``reference_url`` can go into a brief already: a drop started from it waits for the
    reading, and reads the reference itself if the background reading was lost."""

    reference_id: UUID
    kind: KindImageOrStr
    reference_url: str
    """The same handle a ready answer carries."""

    status: Literal["analyzing"] = "analyzing"


class ReferenceAnalyzingDict(TypedDict):
    reference_id: UUID
    kind: KindImageOrStr
    reference_url: str
    status: Literal["analyzing"]
