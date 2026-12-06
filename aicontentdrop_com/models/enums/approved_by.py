from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovedBy(str, Enum):
    """Present only when the drop's own credit limit approved this price, not a person."""

    RUN_LIMIT = "run_limit"

    __str__ = str.__str__


ApprovedByOrStr: TypeAlias = Annotated[ApprovedBy | str, open_enum_validator(ApprovedBy)]
