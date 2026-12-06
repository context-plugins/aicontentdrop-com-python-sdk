from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_image import KindImageOrStr
from .enums.reference_class import ReferenceClassOrStr
from .reference_facts import ReferenceFacts, ReferenceFactsDict


class ReferenceReady(SdkBaseModel):
    """The reference was stored and read. The media itself is never returned, and the file itself is deleted once it is
    read, and only the words are kept: ``reference_url`` names the stored reference for this account so a brief can
    point at it, and it is not a download link."""

    reference_id: UUID
    """Reads the words back with GET /v1/engine/references/{id}."""

    kind: KindImageOrStr
    reference_url: str
    """Goes into POST /v1/engine/chat as ``brief.reference: {"kind": "upload", "url": <reference_url>}``."""

    status: Literal["ready"] = "ready"
    reference_class: ReferenceClassOrStr
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""

    confidence: float
    """How sure the reading is of the class, from 0 to 1."""

    facts: ReferenceFacts
    """What was seen in a reference, in words only: no frame, thumbnail or link to the media ever appears here. An
    answer always carries every list, empty when nothing of that kind was seen."""


class ReferenceReadyDict(TypedDict):
    reference_id: UUID
    kind: KindImageOrStr
    reference_url: str
    status: Literal["ready"]
    reference_class: ReferenceClassOrStr
    confidence: float
    facts: ReferenceFactsDict
