from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Lane(str, Enum):
    """Which recipe to follow. GET /v1/engine/lanes says which ones are open for this account; a closed one is refused
    with its reason."""

    CINEMATIC = "cinematic"
    UGC = "ugc"
    MARKETING = "marketing"
    DRAMA = "drama"
    RECREATE = "recreate"

    __str__ = str.__str__


LaneOrStr: TypeAlias = Annotated[Lane | str, open_enum_validator(Lane)]
