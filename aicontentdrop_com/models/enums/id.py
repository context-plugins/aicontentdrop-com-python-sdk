from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Id(str, Enum):
    CINEMATIC = "cinematic"
    UGC = "ugc"
    MARKETING = "marketing"
    DRAMA = "drama"
    RECREATE = "recreate"

    __str__ = str.__str__


IdOrStr: TypeAlias = Annotated[Id | str, open_enum_validator(Id)]
