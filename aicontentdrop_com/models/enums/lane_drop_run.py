from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaneDropRun(str, Enum):
    """Which recipe this drop follows. Null while the lane is still a question."""

    CINEMATIC = "cinematic"
    UGC = "ugc"
    MARKETING = "marketing"
    DRAMA = "drama"
    RECREATE = "recreate"

    __str__ = str.__str__


LaneDropRunOrStr: TypeAlias = Annotated[LaneDropRun | str, open_enum_validator(LaneDropRun)]
