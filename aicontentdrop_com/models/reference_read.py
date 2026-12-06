from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.kind_image import KindImageOrStr
from .enums.reference_class import ReferenceClassOrStr
from .enums.status_reference_read import StatusReferenceReadOrStr
from .reference_facts import ReferenceFacts, ReferenceFactsDict


class ReferenceRead(SdkBaseModel):
    """What is known about one stored reference, in words only. The media is never returned."""

    reference_id: UUID
    kind: KindImageOrStr
    status: StatusReferenceReadOrStr
    """``analyzing`` while it is being read, ``ready`` once the words are in, ``failed`` when the reading did not finish
    (``error_message`` says why). A reading in the background reaches ``ready`` or ``failed`` by itself."""

    reference_class: Optional[ReferenceClassOrStr] = UNSET
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""

    confidence: Optional[float] = UNSET
    facts: Optional[ReferenceFacts] = UNSET
    """What was seen in a reference, in words only: no frame, thumbnail or link to the media ever appears here. An
    answer always carries every list, empty when nothing of that kind was seen."""

    error_message: Optional[str] = UNSET
    """Only when ``status`` is ``failed``: why, in plain words."""

    created_at: RFC3339DateTime


class ReferenceReadDict(TypedDict):
    reference_id: UUID
    kind: KindImageOrStr
    status: StatusReferenceReadOrStr
    reference_class: NotRequired[ReferenceClassOrStr]
    confidence: NotRequired[float]
    facts: NotRequired[ReferenceFactsDict]
    error_message: NotRequired[str]
    created_at: RFC3339DateTime
