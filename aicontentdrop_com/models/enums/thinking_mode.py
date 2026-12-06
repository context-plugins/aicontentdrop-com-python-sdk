from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThinkingMode(str, Enum):
    """How much effort to spend planning the turn. Depth only — it changes no capability."""

    NORMAL = "normal"
    DEEP = "deep"

    __str__ = str.__str__


ThinkingModeOrStr: TypeAlias = Annotated[ThinkingMode | str, open_enum_validator(ThinkingMode)]
