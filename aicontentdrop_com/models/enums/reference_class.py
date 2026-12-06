from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReferenceClass(str, Enum):
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""

    CEL_ANIME = "cel_anime"
    WESTERN_ANIMATION = "western_animation"
    _3D_ANIMATION = "3d_animation"
    LIVE_ACTION = "live_action"
    UGC = "ugc"
    PRODUCT = "product"
    UNKNOWN = "unknown"

    __str__ = str.__str__


ReferenceClassOrStr: TypeAlias = Annotated[ReferenceClass | str, open_enum_validator(ReferenceClass)]
