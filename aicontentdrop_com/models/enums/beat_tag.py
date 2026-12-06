from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BeatTag(str, Enum):
    ACTION = "action"
    CAMERA = "camera"
    VFX = "vfx"
    DIALOGUE = "dialogue"
    PRODUCT = "product"
    EMOTION = "emotion"
    TRANSITION = "transition"
    PERFORMANCE = "performance"

    __str__ = str.__str__


BeatTagOrStr: TypeAlias = Annotated[BeatTag | str, open_enum_validator(BeatTag)]
