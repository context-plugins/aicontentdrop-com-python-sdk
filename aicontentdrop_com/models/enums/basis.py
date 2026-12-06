from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Basis(str, Enum):
    """``own_work``: the caller made it. ``licensed``: the caller holds a licence for it. ``permission``: the rights
    holder agreed to this use."""

    OWN_WORK = "own_work"
    LICENSED = "licensed"
    PERMISSION = "permission"

    __str__ = str.__str__


BasisOrStr: TypeAlias = Annotated[Basis | str, open_enum_validator(Basis)]
