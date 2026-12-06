from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Behavior(str, Enum):
    """``queue`` adds a step, ``edit_brief`` changes the brief and lays the board out again, ``requeue`` makes an
    existing piece again."""

    QUEUE = "queue"
    EDIT_BRIEF = "edit_brief"
    REQUEUE = "requeue"

    __str__ = str.__str__


BehaviorOrStr: TypeAlias = Annotated[Behavior | str, open_enum_validator(Behavior)]
