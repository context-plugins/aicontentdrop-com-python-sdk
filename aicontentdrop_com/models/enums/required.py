from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Required(str, Enum):
    """Only on ``PLAN_REQUIRED``: the lowest plan that may start drops."""

    PROFESSIONAL = "professional"

    __str__ = str.__str__


RequiredOrStr: TypeAlias = Annotated[Required | str, open_enum_validator(Required)]
