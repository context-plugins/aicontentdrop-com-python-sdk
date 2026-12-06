from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reference_class import ReferenceClassOrStr


class V1EngineRunsReferenceClassRequest(SdkBaseModel):
    revision: Optional[int] = UNSET
    """Optional. When given it must be the drop's current revision."""

    reference_class: ReferenceClassOrStr
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""


class V1EngineRunsReferenceClassRequestDict(TypedDict):
    revision: NotRequired[int]
    reference_class: ReferenceClassOrStr
