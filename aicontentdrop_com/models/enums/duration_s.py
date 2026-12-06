from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurationS(int, Enum):
    """Running time in seconds. A still image has none."""

    VALUE_5 = 5
    VALUE_10 = 10
    VALUE_15 = 15
    VALUE_20 = 20
    VALUE_30 = 30
    VALUE_60 = 60

    __str__ = str.__str__


DurationSOrInt: TypeAlias = Annotated[DurationS | int, open_enum_validator(DurationS)]
