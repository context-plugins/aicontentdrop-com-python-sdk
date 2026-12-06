from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindImage(str, Enum):
    IMAGE = "image"
    VIDEO = "video"

    __str__ = str.__str__


KindImageOrStr: TypeAlias = Annotated[KindImage | str, open_enum_validator(KindImage)]
